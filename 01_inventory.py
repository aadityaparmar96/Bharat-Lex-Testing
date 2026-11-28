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
    import importlib
    try:
        pdfplumber = importlib.import_module('pdfplumber')  # slower fallback
    except ImportError as e:
        raise ImportError(
            "PDF support requires PyMuPDF ('fitz') or pdfplumber; "
            "install one with: pip install pymupdf pdfplumber"
        ) from e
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
        for line in open(a.out):
            try: done.add(json.loads(line)['path'])
            except Exception: pass
    todo = [os.path.join(r,f) for r,_,fs in os.walk(a.pdf_dir) for f in fs
            if f.lower().endswith('.pdf') and os.path.join(r,f) not in done]
    print(f'{len(todo)} to process, {len(done)} already done', file=sys.stderr)
    with open(a.out,'a') as out, Pool(a.workers) as pool:
        for i, rec in enumerate(pool.imap_unordered(process, todo, chunksize=8), 1):
            out.write(json.dumps(rec, ensure_ascii=False)+'\n')
            if i % 500 == 0: out.flush(); print(i, file=sys.stderr)

if __name__ == '__main__':
    main()