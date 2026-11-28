#!/usr/bin/env python3
"""Step 1: inventory every PDF and decide pass / review / reject with reasons.
Usage: python 01_inventory.py PDF_DIR inventory.jsonl [--workers 4]
Resumable. Thresholds are first guesses - check them on your own samples.
"""
import sys, os, json, hashlib, re, argparse
from multiprocessing import Pool

try:
    import fitz
    def read_pdf(p):
        d = fitz.open(p)
        return len(d), [pg.get_text() for pg in d]
except ImportError:
    import pdfplumber
    def read_pdf(p):
        with pdfplumber.open(p) as d:
            return len(d.pages), [(pg.extract_text() or "") for pg in d.pages]

SCRIPTS = {'latin':(0x41,0x24F),'devanagari':(0x900,0x97F),'bengali':(0x980,0x9FF),'gurmukhi':(0xA00,0xA7F),
 'gujarati':(0xA80,0xAFF),'odia':(0xB00,0xB7F),'tamil':(0xB80,0xBFF),'telugu':(0xC00,0xC7F),
 'kannada':(0xC80,0xCFF),'malayalam':(0xD00,0xD7F),'arabic':(0x600,0x6FF),'ol_chiki':(0x1C50,0x1C7F),'meetei':(0xABC0,0xABFF)}
STOP = set("the of and to in a is that for shall be or by any as on with this under which from are an at it not may such if has have been his her their person act section".split())

def script_profile(text):
    counts = {k:0 for k in SCRIPTS}; tot = 0
    for ch in text:
        o = ord(ch)
        for k,(a,b) in SCRIPTS.items():
            if a <= o <= b: counts[k]+=1; tot+=1; break
    if not tot: return None, 0.0
    k = max(counts, key=counts.get); return k, round(counts[k]/tot,3)

def page_bad(text):
    """True if a page with enough text looks garbled (legacy font, symbol noise, or no English function words)."""
    w = text.split()
    if len(w) < 60: return None            # too short to judge
    n = max(len(text),1)
    legacy = sum(1 for c in text if 0xC0 <= ord(c) <= 0x24F or 0x2C6 <= ord(c) <= 0x2DC)/n*1000
    sym = sum(1 for c in text if c in '~^«»¥£¢¤¦§¨©ª¬®°±²³´µ¶·¸¹º¼½¾|{}<>')/n*1000
    toks = [t.lower().strip('.,;:()[]"\'') for t in w[:600]]
    stop = sum(t in STOP for t in toks)/len(toks)
    indic = sum(1 for c in text if 0x900 <= ord(c) <= 0xD7F)/n
    if indic > 0.4 and legacy < 5 and sym < 5: return False   # clean Unicode Indic page
    long_toks = [t for t in toks if len(t) >= 3]
    common = sum(t in COMMON for t in long_toks)/max(len(long_toks),1)
    return legacy > 15 or sym > 8 or stop < STOP_MIN or common < COMMON_MIN

COMMON = set("""the and for shall any such under with this that which from are not may been have has his her their person act section rules rule court state government provided authority order made time within before after case other all each every where when who whom whose than then there these those also only into upon between without including purposes purpose power powers officer office board committee commission application clause date year days notice means shall such sub provision provisions company tax amount fee payment rate rates property land law laws central rules regulations appointed appointment members member chairman act's person's whether whenever unless otherwise respect respect thereof therein thereto hereby herein hereof pursuant according conferred exercise subject apply applies applicable liable offence punishable imprisonment fine""".split())
COMMON_MIN = 0.15   # share of 3+ letter tokens that are common legal-English words; clean pages are usually well above this
STOP_MIN = 0.20   # min share of English function words on a Latin page; tune using stop_rate_med in the output
MARK = {
 'enact': r'\bbe it enacted\b', 'short_title': r'short title', 'powers': r'in exercise of the powers conferred',
 'definitions': r'unless the context otherwise requires|in this (act|rules?|regulations?|order)',
 'numbered': r'(?m)^\s*\d{1,3}[A-Z]?\.\s+[A-Z\[(]', 'shall': r'\bshall\b',
 'gsr_so': r'\b(G\.?S\.?R\.?|S\.?O\.?)\s*\d+', 'commencement': r'come into force|commencement',
}
NEG = {'appointment': r'is hereby appointed|are hereby appointed|posted as|transferred and posted|deputation',
       'tender': r'tender notice|notice inviting|name change|change of name|corrigendum'}
TITLE_LINE = re.compile(r"^\s*(?:THE\s+)?[A-Za-z][A-Za-z0-9 ,'\-\(\)&.\[\]/]{3,150}?\b(?:Act|Rules|Regulations|Ordinance|Code)\b[, ]*(?:\(?(?:No\.?\s*)?\d{1,3}\s+of\s+)?\d{4}\)?\.?\s*$", re.I)
ACT_NO = re.compile(r"ACT\s+NO\.?\s*\d+\s+OF\s+\d{4}", re.I)
BAD_START = ('of ','in ','this ','these ','under ','section ','and ','the said','b-','a-','e powers','powers','assess')
TITLE_ANY = re.compile(r"((?:THE\s+)?[A-Z][A-Za-z0-9 ,'\-\(\)&.\[\]]{3,120}?\b(?:ACT|RULES|REGULATIONS|ORDINANCE|CODE)\b[, ]*\d{4}\)?)", re.I)

SHORT_CLAUSE = re.compile(r"(?:This|These)\s+(?:Act|Rules|Regulations|Ordinance)\s+(?:may|shall)\s+be\s+(?:called|cited\s+as)\s+(?:the\s+)?([A-Z][^.]{5,170}?\b(?:Act|Rules|Regulations|Ordinance)\b[, ]*(?:\(?\d{1,3}\s+of\s+)?\d{4}\)?)", re.I)

def _ok_start(l):
    return l[:1].isupper() or l.lower().startswith('the ')

def find_title(text):
    """Returns (title, quality). quality: strong = whole title line (wrapped lines joined), clause = short-title clause, weak = fragment."""
    head = text[:6000]
    lines = [re.sub(r'\s+',' ', x).strip() for x in head.splitlines()[:100]]
    for i, l in enumerate(lines):
        if 8 <= len(l) <= 170 and TITLE_LINE.match(l) and not l.lower().startswith(BAD_START):
            cand = l
            # title wrapped over up to 2 previous short lines, e.g. "SPECIAL COURT (TRIAL OF OFFENCES RELATING TO" / "TRANSACTIONS IN SECURITIES) ACT, 1992"
            if not _ok_start(cand) or cand.count(')') > cand.count('('):
                for back in (1, 2):
                    if i-back >= 0 and 3 <= len(lines[i-back]) <= 90 and not lines[i-back].rstrip().endswith('.'):
                        cand = lines[i-back] + ' ' + cand
                        if cand.count(')') <= cand.count('(') and _ok_start(cand): break
            if _ok_start(cand): return cand[:200], 'strong'
    m = ACT_NO.search(head)
    if m:
        pre = re.sub(r'\s+',' ', head[max(0,m.start()-120):m.start()]).strip()
        return (pre[-100:] + ' ' + m.group(0)).strip(), 'strong'
    m = SHORT_CLAUSE.search(head)
    if m: return re.sub(r'\s+',' ', m.group(1)).strip()[:150], 'clause'
    m = TITLE_ANY.search(head)
    return (re.sub(r'\s+',' ', m.group(1)).strip()[:150], 'weak') if m else (None, None)

def gate(rec):
    reasons = []
    cw = rec['clean_words']
    if rec['scanned_suspect']: reasons.append('needs_ocr')
    # garbled only if too little clean text is left AFTER dropping bad pages
    if cw < 500 and (rec['bad_page_frac'] or 0) > 0.5: reasons.append('garbled_text')
    elif cw < 500: reasons.append('too_short')   # short Acts stay for review, flagged
    m, ng = rec['markers'], rec['neg_markers']
    structure = (m['enact']>0) + (m['powers']>0) + (m['short_title']>0) + (m['definitions']>0) + (m['numbered']>=3) + (m['gsr_so']>0 and m['shall']>=3)
    rec['structure_score'] = structure
    strong_title = rec['title_quality'] in ('strong','clause')
    if structure == 0 and not strong_title: reasons.append('no_legislative_structure')
    if (ng['appointment'] or ng['tender']) and not strong_title: reasons.append('administrative_notice')
    if not rec['title_guess']: reasons.append('no_title')
    elif not strong_title: reasons.append('weak_title')
    if rec['words'] > 60000: reasons.append('oversized_bundle')   # probably several instruments in one PDF; needs splitting
    if re.match(r'\s*an act to amend', rec['text_sample'], re.I): rec['amending_act'] = True
    rec['kind_guess'] = 'subordinate' if (m['powers']>0 and not strong_title) or m['gsr_so']>0 else 'act_or_rules'
    hard = {'needs_ocr','garbled_text','no_legislative_structure','administrative_notice'}
    if any(r in hard for r in reasons): return 'reject', reasons
    if reasons: return 'review', reasons
    if strong_title and structure >= 1: return 'pass', []
    return 'review', ['weak_structure']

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
        rec.update(pages=n, words=len(words), chars_per_page=round(len(text)/max(n,1),1))
        rec['scanned_suspect'] = rec['chars_per_page'] < 100
        rec['script'], rec['script_ratio'] = script_profile(text)
        verdicts = [page_bad(p) for p in pages]
        judged = [v for v in verdicts if v is not None]
        rec['bad_page_frac'] = round(sum(judged)/len(judged),3) if judged else None
        rec['clean_words'] = sum(len(p.split()) for p,v in zip(pages,verdicts) if v is not True)
        rec['markers'] = {k: len(re.findall(v, text, re.I)) for k,v in MARK.items()}
        rec['neg_markers'] = {k: len(re.findall(v, text, re.I)) for k,v in NEG.items()}
        rec['title_guess'], rec['title_quality'] = find_title(text)
        rec['text_sample'] = " ".join(words[:60])
        rec['gate'], rec['gate_reasons'] = gate(rec)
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
            if i % 100 == 0: out.flush(); print(i, file=sys.stderr)

if __name__ == '__main__':
    main()