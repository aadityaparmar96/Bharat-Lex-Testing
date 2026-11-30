#!/usr/bin/env python3
"""Step 4: turn every PASS document into dataset units.
 - <= 2000 words: kept whole (one unit)
 - >  2000 words: split at chapter/section boundaries into 500-1500 word chunks
Only clean pages are used (garbled pages of bilingual files are dropped).
Usage: python 04_segment.py inventory.jsonl chunks.jsonl [--gate pass] [--limit N]
"""
import sys, json, re, argparse, importlib.util, os
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('inv', os.path.join(here, '01_inventory.py'))
inv = importlib.util.module_from_spec(spec); spec.loader.exec_module(inv)

WHOLE_MAX, CH_MIN, CH_MAX, TARGET = 2000, 500, 1500, 1100
SECTION = re.compile(r'(?m)^\s*(\d{1,3}[A-Z]{0,2})\.\s+(?=[A-Z\[(])')
CHAPTER = re.compile(r'(?m)^\s*((?:CHAPTER|PART)\s+[IVXLC\d]+[A-Z]?\b.*)$', re.I)

def clean_text(pages):
    keep = [p for p in pages if inv.page_bad(p) is not True]
    t = "\n".join(keep)
    t = re.sub(r'(\w)-\n(\w)', r'\1\2', t)           # de-hyphenate line breaks
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()

def units(text):
    """Split into (chapter_context, unit_text) at section starts; chapter headings update the context."""
    marks = sorted(set([m.start() for m in SECTION.finditer(text)] + [m.start() for m in CHAPTER.finditer(text)]))
    if not marks or marks[0] != 0: marks = [0] + marks
    out, ctx = [], ''
    for a, b in zip(marks, marks[1:] + [len(text)]):
        piece = text[a:b].strip()
        if not piece: continue
        cm = CHAPTER.match(piece)
        if cm: ctx = re.sub(r'\s+', ' ', cm.group(1))[:120]
        out.append((ctx, piece))
    return out

def split_long(piece):
    """A single unit over CH_MAX words: break at paragraph, then sentence boundaries."""
    parts, cur, n = [], [], 0
    for sent in re.split(r'(?<=[.;:])\s+', piece):
        w = len(sent.split())
        if n + w > TARGET and cur:
            parts.append(' '.join(cur)); cur, n = [], 0
        cur.append(sent); n += w
    if cur: parts.append(' '.join(cur))
    return parts

def chunk_doc(text):
    chunks, cur, n, ctx0 = [], [], 0, ''
    def flush():
        nonlocal cur, n, ctx0
        if cur: chunks.append((ctx0, '\n'.join(cur), n)); cur, n = [], 0
    for ctx, piece in units(text):
        pieces = split_long(piece) if len(piece.split()) > CH_MAX else [piece]
        for p in pieces:
            w = len(p.split())
            if n + w > CH_MAX and n >= CH_MIN: flush()
            if not cur: ctx0 = ctx
            cur.append(p); n += w
            if n >= TARGET: flush()
    flush()
    # merge a short tail into the previous chunk when it still fits under 1800 words
    if len(chunks) > 1 and chunks[-1][2] < CH_MIN and chunks[-2][2] + chunks[-1][2] <= 1800:
        c0, t0, n0 = chunks[-2]; c1, t1, n1 = chunks[-1]
        chunks[-2:] = [(c0, t0 + '\n' + t1, n0 + n1)]
    return chunks

def make_header(title, ctx, i, n):
    """One-line header carried with every unit: which Act, which chapter, which part."""
    bits = [title or 'Untitled']
    if ctx: bits.append(ctx)
    if n > 1: bits.append(f'part {i + 1} of {n}')
    return ' | '.join(bits)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inventory'); ap.add_argument('out')
    ap.add_argument('--gate', default='pass'); ap.add_argument('--limit', type=int, default=0)
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(a.inventory, encoding='utf-8')]
    rows = [r for r in rows if r.get('ok') and r.get('gate') == a.gate]
    if a.limit: rows = rows[:a.limit]
    n_docs = n_chunks = 0
    with open(a.out, 'w', encoding='utf-8') as out:
        for r in rows:
            try:
                _, pages = inv.read_pdf(r['path'])
            except Exception as e:
                print('skip', r['path'], e, file=sys.stderr); continue
            text = clean_text(pages); words = len(text.split())
            if words <= WHOLE_MAX: parts = [('', text, words)]
            else: parts = chunk_doc(text)
            n_docs += 1
            for i, (ctx, t, w) in enumerate(parts):
                n_chunks += 1
                out.write(json.dumps({
                    'chunk_id': f"{r['sha256'][:12]}-{i:03d}", 'doc_sha256': r['sha256'],
                    'title': r.get('title_guess'), 'title_quality': r.get('title_quality'),
                    'kind_guess': r.get('kind_guess'), 'chunk_idx': i, 'n_chunks': len(parts),
                    'words': w, 'context': ctx, 'header': make_header(r.get('title_guess'), ctx, i, len(parts)),
                    'is_partial': len(parts) > 1, 'text': t,
                    'short_flag': w < CH_MIN, 'source_path': r['path']}, ensure_ascii=False) + '\n')
    print(f'{n_docs} documents -> {n_chunks} chunks', file=sys.stderr)

if __name__ == '__main__':
    main()