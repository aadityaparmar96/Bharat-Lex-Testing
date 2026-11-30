#!/usr/bin/env python3
"""Look inside the RUDXLABS metadata (acts.jsonl, acts_new.jsonl, central_acts.jsonl) to find out how
central and state Acts can be told apart. Reads only the small JSONL files - downloads no PDFs.

Usage: python 10_inspect_metadata.py metadata/acts.jsonl metadata/acts_new.jsonl metadata/central_acts.jsonl --out meta_report
Writes: meta_report/summary.txt (read this) and meta_report/index.tsv (one row per PDF: sha, file, source_url, metadata json)
"""
import sys, os, json, argparse, collections, urllib.parse

def sha_of(g):
    return g.removeprefix('pdfs/').removesuffix('.pdf') if g else ''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='+'); ap.add_argument('--out', default='meta_report')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    keys = collections.Counter(); vals = collections.defaultdict(collections.Counter)
    url_paths = collections.Counter(); url_params = collections.Counter(); hosts = collections.Counter()
    stats = collections.Counter(); samples = []
    rows = []
    for fn in a.files:
        base = os.path.basename(fn)
        for line in open(fn, encoding='utf-8'):
            line = line.strip()
            if not line: continue
            try: d = json.loads(line)
            except Exception: stats['bad_json'] += 1; continue
            stats[base + ':docs'] += 1
            sha = sha_of(d.get('gcs_link'))
            if sha: stats[base + ':with_pdf'] += 1
            md = d.get('metadata') or {}
            if isinstance(md, dict):
                for k, v in md.items():
                    keys[k] += 1
                    if isinstance(v, (str, int, float)): vals[k][str(v)[:80]] += 1
            u = urllib.parse.urlparse(d.get('source_url') or '')
            hosts[u.netloc] += 1; url_paths[u.path] += 1
            for p in urllib.parse.parse_qs(u.query): url_params[p] += 1
            if len(samples) < 3: samples.append(d)
            if sha: rows.append((sha, base, d.get('source_url', ''), json.dumps(md, ensure_ascii=False)))
            for o in d.get('other_links') or []:
                s2 = sha_of(o.get('gcs_link'))
                stats['other_links_total'] += 1
                if s2: rows.append((s2, base + ':other', o.get('pdf_link', ''), json.dumps({'section': o.get('section'), 'title': o.get('title')}, ensure_ascii=False)))
    with open(os.path.join(a.out, 'index.tsv'), 'w', encoding='utf-8') as f:
        f.write('sha256\tfile\tsource_url\tmetadata\n')
        for r in rows: f.write('\t'.join(x.replace('\t', ' ').replace('\n', ' ') for x in r) + '\n')
    L = ['COUNTS'] + [f'  {k}: {v}' for k, v in sorted(stats.items())] + [f'  PDF rows in index.tsv: {len(rows)}  (unique shas: {len({r[0] for r in rows})})', '',
         'HOSTS', *[f'  {k}: {v}' for k, v in hosts.most_common(10)], '',
         'URL PATHS (top 10)', *[f'  {k}: {v}' for k, v in url_paths.most_common(10)], '',
         'URL QUERY PARAMETER NAMES', *[f'  {k}: {v}' for k, v in url_params.most_common(15)], '',
         'METADATA KEYS (how many docs have each)', *[f'  {k}: {v}' for k, v in keys.most_common(40)], '']
    for k, c in keys.most_common(40):
        distinct = len(vals[k])
        if 1 < distinct <= 80:
            L += [f'VALUES of metadata["{k}"] ({distinct} distinct)'] + [f'  {v}: {n}' for v, n in vals[k].most_common(15)] + ['']
    L += ['THREE SAMPLE DOCUMENTS (trimmed)'] + [json.dumps(s, ensure_ascii=False)[:900] for s in samples]
    open(os.path.join(a.out, 'summary.txt'), 'w', encoding='utf-8').write('\n'.join(L))
    print('\n'.join(L[:60]))
    print(f'\nFull report: {os.path.join(a.out, "summary.txt")}')

if __name__ == '__main__':
    main()