#!/usr/bin/env python3
"""Pilot: run the whole code-only pipeline (inventory -> gate -> clean -> chunk) on N random PDFs.
No LLM, no network. Safe to run on files you already have for private testing.

Usage (from the bharatlex folder, venv active):
    python 09_pilot.py "C:\\path\\to\\india-central-state-acts" --n 50 --out pilot50
Writes into <out>/:
    inventory.jsonl   one record per PDF (gate verdict + reasons)
    units.jsonl       the dataset units (whole docs / chunks) for pass+review files
    report.md         per-file table, summary, and automatic quality checks
    samples/          a few units as text files so you can eyeball them
"""
import sys, os, re, json, random, argparse, importlib.util, collections

here = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(here, fn))
    m = importlib.util.module_from_spec(spec); sys.modules[name] = m; spec.loader.exec_module(m); return m
inv = load('inv', '01_inventory.py')
seg = load('seg', '04_segment.py')
if not hasattr(inv, 'gate') or not hasattr(inv, 'page_bad'):
    sys.exit('Your 01_inventory.py is an OLD version (it has no gate). Replace it with the latest 01_inventory.py and run again.')

SECNUM = re.compile(r'(?m)^\s*(\d{1,3})([A-Z]{0,2})\.\s+(?=[A-Z\[(])')

def section_numbers(text):
    return [int(m.group(1)) for m in SECNUM.finditer(text) if not m.group(2)]

def continuity(text):
    """Rough check that no sections were lost: how many plain section numbers 1..max are present."""
    nums = sorted(set(section_numbers(text)))
    if len(nums) < 5: return None
    top = max(nums)
    if top > 400: return None          # probably numbered lists, not sections
    return round(len([n for n in range(1, top + 1) if n in set(nums)]) / top, 2)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf_dir', nargs='?', default='india-central-state-acts'); ap.add_argument('--n', type=int, default=50)
    ap.add_argument('--out', default='pilot50'); ap.add_argument('--seed', type=int, default=7)
    a = ap.parse_args()
    pdfs = [os.path.join(r, f) for r, _, fs in os.walk(a.pdf_dir) for f in fs if f.lower().endswith('.pdf')]
    if not pdfs: sys.exit(f'No PDFs found under {a.pdf_dir}')
    random.Random(a.seed).shuffle(pdfs)
    pick = sorted(pdfs[:a.n])
    os.makedirs(os.path.join(a.out, 'samples'), exist_ok=True)
    print(f'{len(pdfs)} PDFs found, testing {len(pick)}', file=sys.stderr)

    recs = []
    with open(os.path.join(a.out, 'inventory.jsonl'), 'w', encoding='utf-8') as f:
        for i, p in enumerate(pick, 1):
            r = inv.process(p); recs.append(r)
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
            print(f'  {i}/{len(pick)} {os.path.basename(p)} -> {r.get("gate", "ERROR " + str(r.get("error", "no gate in record")))}', file=sys.stderr)

    rows, units = [], []
    for r in recs:
        row = {'file': os.path.basename(r['path']), 'gate': r.get('gate', 'error'),
               'reasons': ','.join(r.get('gate_reasons', [])) or r.get('error', ''),
               'pages': r.get('pages'), 'words': r.get('words'), 'clean_words': r.get('clean_words'),
               'title': r.get('title_guess'), 'units': 0, 'sizes': '', 'cont': None, 'flags': []}
        if r.get('ok') and r.get('gate') in ('pass', 'review'):
            try:
                _, pages = inv.read_pdf(r['path'])
                text = seg.clean_text(pages); w = len(text.split())
                parts = [('', text, w)] if w <= seg.WHOLE_MAX else seg.chunk_doc(text)
                row['units'] = len(parts); row['sizes'] = '/'.join(str(p[2]) for p in parts[:8]) + ('…' if len(parts) > 8 else '')
                row['cont'] = continuity(text)
                if w < seg.CH_MIN: row['flags'].append('short(<500)')
                if row['cont'] is not None and row['cont'] < 0.9: row['flags'].append('missing_sections?')
                if r['gate'] == 'review': row['flags'].append('review')
                for i, (ctx, t, n) in enumerate(parts):
                    first = t.lstrip()[:200]
                    starts_ok = bool(SECNUM.match(first) or seg.CHAPTER.match(first) or i == 0)
                    ends_ok = t.rstrip()[-1:] in '.;:)]”"'
                    if len(parts) > 1 and not starts_ok: row['flags'].append(f'chunk{i}_mid_section_start')
                    if len(parts) > 1 and not ends_ok: row['flags'].append(f'chunk{i}_ends_mid_sentence')
                    if n > 1800: row['flags'].append(f'chunk{i}_oversize')
                    units.append({'unit_id': f"{r['sha256'][:12]}-{i:03d}", 'doc_sha256': r['sha256'],
                                  'title': r.get('title_guess'), 'gate': r['gate'], 'chunk_idx': i,
                                  'n_chunks': len(parts), 'words': n, 'context': ctx,
                                  'header': seg.make_header(r.get('title_guess'), ctx, i, len(parts)), 'is_partial': len(parts) > 1, 'text': t,
                                  'source_file': os.path.basename(r['path'])})
            except Exception as e:
                row['flags'].append('segment_error:' + str(e)[:60])
        rows.append(row)

    with open(os.path.join(a.out, 'units.jsonl'), 'w', encoding='utf-8') as f:
        for u in units: f.write(json.dumps(u, ensure_ascii=False) + '\n')

    # duplicate titles inside the sample
    titles = collections.Counter((r['title'] or '').lower() for r in rows if r['title'])
    dups = [t for t, c in titles.items() if c > 1]
    g = collections.Counter(r['gate'] for r in rows)
    sizes = [u['words'] for u in units]
    inband = sum(1 for s in sizes if 500 <= s <= 2000)

    L = ['# BharatLex pilot report', '', f'Files tested: {len(rows)} (random sample, seed {a.seed})', '',
         '## Summary', '',
         f'- Gate: ' + ', '.join(f'{k} {v}' for k, v in g.most_common()),
         f'- Units produced (pass + review files): {len(units)} from {sum(1 for r in rows if r["units"])} documents',
         f'- Units inside 500-2000 words: {inband} of {len(sizes)}' + (f' ({100*inband//len(sizes)}%)' if sizes else ''),
         f'- Files with any quality flag: {sum(1 for r in rows if r["flags"])}',
         f'- Duplicate titles inside the sample: {len(dups)}' + (' -> ' + '; '.join(dups[:5]) if dups else ''),
         '', '## Per file', '',
         '| file | gate | pages | words | clean | units (words) | sections found | flags | title |',
         '|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        L.append(f"| {r['file'][:34]} | {r['gate']} | {r['pages']} | {r['words']} | {r['clean_words']} | "
                 f"{r['units']} ({r['sizes']}) | {r['cont'] if r['cont'] is not None else '-'} | "
                 f"{', '.join(dict.fromkeys(r['flags'])) or '-'} | {(r['title'] or r['reasons'])[:60]} |")
    L += ['', '## How to read this', '',
          '- **gate reject** = would be dropped (scan, garbled, administrative notice). Open a few and confirm they really should be dropped.',
          '- **sections found** = share of section numbers 1..max actually present in the text. Below 0.9 suggests lost or merged sections.',
          '- **chunkN_mid_section_start / ends_mid_sentence** = a chunk boundary that is not clean. These are the cases the chunker still needs work on.',
          '- Open `samples/` and read a few units start to finish.']
    open(os.path.join(a.out, 'report.md'), 'w', encoding='utf-8').write('\n'.join(L))

    # a few samples to read: first unit of up to 4 docs, plus a boundary view of the longest chunked doc
    seen = set(); k = 0
    for u in units:
        if u['doc_sha256'] in seen or k >= 4: continue
        seen.add(u['doc_sha256']); k += 1
        open(os.path.join(a.out, 'samples', f'{k}_{u["source_file"][:30]}.txt'), 'w', encoding='utf-8').write(
            f'TITLE: {u["title"]}\nGATE: {u["gate"]}  UNIT {u["chunk_idx"]+1}/{u["n_chunks"]}  WORDS {u["words"]}\n\n{u["text"]}')
    multi = [u for u in units if u['n_chunks'] > 1]
    if multi:
        best = max(multi, key=lambda u: u['n_chunks']); did = best['doc_sha256']
        with open(os.path.join(a.out, 'samples', 'chunk_boundaries.txt'), 'w', encoding='utf-8') as f:
            f.write(f'{best["title"]}\n\n')
            for u in [x for x in units if x['doc_sha256'] == did]:
                t = u['text'].strip()
                f.write(f'--- chunk {u["chunk_idx"]+1}/{u["n_chunks"]} ({u["words"]} words) context={u["context"]!r}\n')
                f.write('START: ' + t[:300].replace('\n', ' ') + '\n')
                f.write('END:   ' + t[-300:].replace('\n', ' ') + '\n\n')
    print(f'Done. Open {os.path.join(a.out, "report.md")}', file=sys.stderr)

if __name__ == '__main__':
    main()