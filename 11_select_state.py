#!/usr/bin/env python3
"""Pick the STATE (and CENTRAL) Acts out of the RUDXLABS metadata, using metadata["Type"] and ["Location"].
Reads only the small JSONL files. Writes TSV lists of PDF hashes; downloads nothing unless you pass --probe.

Usage:
  python 11_select_state.py metadata/acts.jsonl metadata/acts_new.jsonl metadata/central_acts.jsonl --out selection
  python 11_select_state.py ... --out selection --probe 2 --email you@example.com   # test-fetch 2 PDFs from the Internet Archive

Writes in <out>/: state_acts.tsv, central_acts.tsv, summary.txt (read this).
"""
import sys, os, json, argparse, collections, time, re, random, urllib.request

IA = 'https://archive.org/download/india-central-state-acts'
def sha_of(g): return g.removeprefix('pdfs/').removesuffix('.pdf') if g else ''
def year_of(md):
    y = str(md.get('Act Year') or '').strip()
    if re.fullmatch(r'\d{4}', y): return y
    m = re.search(r'(1[6-9]\d\d|20\d\d)', str(md.get('Short Title') or '')); return m.group(1) if m else ''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='+'); ap.add_argument('--out', default='selection')
    ap.add_argument('--probe', type=int, default=0); ap.add_argument('--email', default='')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    state, central, other_samples = {}, {}, []
    n = collections.Counter(); linked = collections.Counter(); by_type = collections.Counter()
    for fn in a.files:
        base = os.path.basename(fn)
        for line in open(fn, encoding='utf-8'):
            if not line.strip(): continue
            try: d = json.loads(line)
            except Exception: continue
            md = d.get('metadata') or {}
            t = str(md.get('Type') or '').strip()
            is_state = t.upper() == 'STATE'
            is_central = t.upper().startswith('CENTRAL') or base.startswith('central_')
            kind = 'state' if is_state else 'central' if is_central else 'unknown'
            n[f'{kind}_docs'] += 1
            sha = sha_of(d.get('gcs_link'))
            if sha:
                n[f'{kind}_with_pdf'] += 1
                row = dict(sha=sha, kind=kind, state=md.get('Location', ''), title=md.get('Short Title', ''),
                           year=year_of(md), act_no=md.get('Act Number', ''), enacted=md.get('Enactment Date', ''),
                           dept=md.get('Department', ''), long_title=(md.get('Long Title') or '')[:200],
                           src=d.get('source_url', ''), file=base)
                tgt = state if kind == 'state' else central if kind == 'central' else None
                if tgt is not None:
                    if sha in tgt: n[f'{kind}_dup_sha'] += 1
                    else: tgt[sha] = row
            for o in d.get('other_links') or []:
                linked[kind] += 1
                if len(other_samples) < 15 and random.random() < 0.002: other_samples.append((o.get('section'), o.get('title'), kind))
    cols = ['sha', 'state', 'title', 'year', 'act_no', 'enacted', 'dept', 'long_title', 'src', 'file']
    for name, tgt in (('state_acts.tsv', state), ('central_acts.tsv', central)):
        with open(os.path.join(a.out, name), 'w', encoding='utf-8') as f:
            f.write('\t'.join(cols) + '\n')
            for r in tgt.values(): f.write('\t'.join(str(r[c]).replace('\t', ' ').replace('\n', ' ') for c in cols) + '\n')
    st = collections.Counter(r['state'] or '(none)' for r in state.values())
    yrs = collections.Counter(r['year'] or '(none)' for r in state.values())
    decades = collections.Counter((r['year'][:3] + '0s') if r['year'] else '(none)' for r in state.values())
    titles = collections.Counter(r['title'].strip().lower() for r in state.values() if r['title'])
    L = (['COUNTS'] + [f'  {k}: {v}' for k, v in sorted(n.items())] +
    [f'  unique STATE PDFs: {len(state)}', f'  unique CENTRAL PDFs: {len(central)}', '',
         f'linked documents (other_links) attached to entries: {dict(linked)}', '',
         'STATE PDFs BY STATE (top 40)'] + [f'  {k}: {v}' for k, v in st.most_common(40)] + ['',
         'STATE PDFs BY DECADE'] + [f'  {k}: {v}' for k, v in sorted(decades.items())] + ['',
         f'state titles appearing more than once (different PDFs, same title): {sum(1 for c in titles.values() if c > 1)}',
         '', 'SAMPLE other_links (section | title | parent kind)'] + [f'  {s} | {t} | {k}' for s, t, k in other_samples])
    open(os.path.join(a.out, 'summary.txt'), 'w', encoding='utf-8').write('\n'.join(L))
    print('\n'.join(L))

    if a.probe:
        if not a.email: sys.exit('--probe needs --email so the Internet Archive can contact you if needed')
        pool = list(state.values()); random.shuffle(pool)
        os.makedirs(os.path.join(a.out, 'probe'), exist_ok=True)
        for r in pool[:min(a.probe, 3)]:
            url = f"{IA}/pdfs-{r['sha'][:2]}.zip/{r['sha']}.pdf"
            req = urllib.request.Request(url, headers={'User-Agent': f'BharatLexPilot/0.1 (research; {a.email})'})
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    data = resp.read(); ok = data[:4] == b'%PDF'
                    print(f'PROBE {url}\n  HTTP {resp.status}, {len(data)} bytes, looks like PDF: {ok}, title: {r["title"]}')
                    if ok: open(os.path.join(a.out, 'probe', r['sha'][:12] + '.pdf'), 'wb').write(data)
            except Exception as e:
                print(f'PROBE {url}\n  FAILED: {e}')
            time.sleep(3)

if __name__ == '__main__':
    main()