#!/usr/bin/env python3
"""Step 1: inventory every PDF in a folder (or unzipped IA shards).
For each PDF: sha256, pages, extractable text?, word count, dominant script, scanned flag.
Writes inventory.jsonl (resumable). No labelling, no selection here.
Usage: python3 01_inventory.py PDF_DIR inventory.jsonl [--workers 4]
"""
import sys, os, json, hashlib, re, argparse
from multiprocessing import Pool

try:
    import fitz  # PyMuPDF (fast)
    def read_pdf(p):
        d = fitz.open(p)
        return len(d), [pg.get_text() for pg in d]
except ImportError:
    import pdfplumber  # slower fallback
    def read_pdf(p):
        with pdfplumber.open(p) as d:
            return len(d.pages), [(pg.extract_text() or "") for pg in d.pages]

SCRIPTS = {  # Unicode ranges for Scheduled-language scripts + Latin
 'latin': (0x41,0x24F), 'devanagari': (0x900,0x97F), 'bengali': (0x980,0x9FF),
 'gurmukhi': (0xA00,0xA7F), 'gujarati': (0xA80,0xAFF), 'odia': (0xB00,0xB7F),
 'tamil': (0xB80,0xBFF), 'telugu': (0xC00,0xC7F), 'kannada': (0xC80,0xCFF),
 'malayalam': (0xD00,0xD7F), 'arabic': (0x600,0x6FF), 'ol_chiki': (0x1C50,0x1C7F),
 'meetei': (0xABC0,0xABFF)}

def script_profile(text):
    counts = {k:0 for k in SCRIPTS}; tot = 0
    for ch in text:
        o = ord(ch)
        for k,(a,b) in SCRIPTS.items():
            if a <= o <= b:
                counts[k]+=1; tot+=1; break
    if not tot: return None, 0.0
    k = max(counts, key=counts.get); return k, round(counts[k]/tot,3)

STOP = set("the of and to in a is that for shall be or by any as on with this under which from are an at it not may such if has have been his her their person act section".split())

def quality_flags(text, words):
    """Cheap garbage detectors. Not perfect; tune thresholds on your own samples."""
    n = max(len(text), 1)
    legacy = sum(1 for c in text if 0xC0 <= ord(c) <= 0x24F or 0x2C6 <= ord(c) <= 0x2DC) / n * 1000
    sym = sum(1 for c in text if c in '~^«»¥£¢¤¦§¨©ª¬®°±²³´µ¶·¸¹º¼½¾|{}<>') / n * 1000
    toks = [w.lower().strip('.,;:()[]"\'') for w in words[:3000]]
    stop_rate = round(sum(t in STOP for t in toks) / max(len(toks), 1), 3)
    return round(legacy, 1), round(sym, 1), stop_rate

def guess_type(head):
    h = head.upper()
    if 'CIRCULAR' in h[:600]: return 'circular'
    if 'RULES' in h[:300] or 'REGULATIONS' in h[:300]: return 'rules_or_regulations'
    if 'ARRANGEMENT OF SECTIONS' in h or ' ACT,' in h[:400] or ' ACT ' in h[:200]: return 'act'
    if 'GAZETTE' in h[:400] or 'EXTRAORDINARY' in h[:400]: return 'gazette_notice'
    return 'other'

def process(path):
    rec = {'path': path}
    try:
        h = hashlib.sha256()
        with open(path,'rb') as f:
            for chunk in iter(lambda: f.read(1<<20), b''): h.update(chunk)
        rec['sha256'] = h.hexdigest()
        n, pages = read_pdf(path)
        text = "\n".join(pages)
        words = re.findall(r'\S+', text)
        rec.update(pages=n, words=len(words),
                   chars_per_page=round(len(text)/max(n,1),1))
        rec['scanned_suspect'] = rec['chars_per_page'] < 100   # needs OCR
        rec['script'], rec['script_ratio'] = script_profile(text)
        # legacy-font garbage heuristic: lots of Latin letters inside a "Hindi" doc
        rec['text_sample'] = " ".join(words[:60])
        rec['legacy_per_1k'], rec['symbols_per_1k'], rec['stopword_rate'] = quality_flags(text, words)
        # garbled if: legacy-font signature, heavy symbol noise, or English-looking text with almost no stopwords
        rec['garbled_suspect'] = bool(rec['legacy_per_1k'] > 15 or rec['symbols_per_1k'] > 8 or
                                      (rec['script'] == 'latin' and rec['stopword_rate'] < 0.12))
        rec['doc_type'] = guess_type(text[:800])
        rec['ok'] = True
    except Exception as e:
        rec.update(ok=False, error=str(e)[:200])
    return rec

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf_dir'); ap.add_argument('out'); ap.add_argument('--workers', type=int, default=4)
    a = ap.parse_args()
    done = set()
    if os.path.exists(a.out):
        for line in open(a.out, encoding='utf-8'):
            try: done.add(json.loads(line)['path'])
            except Exception: pass
    todo = [os.path.join(r,f) for r,_,fs in os.walk(a.pdf_dir) for f in fs
            if f.lower().endswith('.pdf') and os.path.join(r,f) not in done]
    print(f'{len(todo)} to process, {len(done)} already done', file=sys.stderr)
    with open(a.out,'a',encoding='utf-8') as out, Pool(a.workers) as pool:
        for i, rec in enumerate(pool.imap_unordered(process, todo, chunksize=8), 1):
            out.write(json.dumps(rec, ensure_ascii=False)+'\n')
            if i % 500 == 0: out.flush(); print(i, file=sys.stderr)

if __name__ == '__main__':
    main()