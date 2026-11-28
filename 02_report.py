#!/usr/bin/env python3
"""Step 2: from inventory.jsonl, answer: how many candidates survive, and in which length band?
Usage: python3 02_report.py inventory.jsonl
"""
import sys, json, collections
rows=[json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
ok=[r for r in rows if r.get('ok')]
print('files:',len(rows),'| readable:',len(ok),'| failed:',len(rows)-len(ok))
print('scanned/needs OCR:',sum(r['scanned_suspect'] for r in ok))
uniq={r['sha256']:r for r in ok}
print('unique by file hash:',len(uniq))
txt=[r for r in uniq.values() if not r['scanned_suspect']]
bands=[(0,200),(200,500),(500,2000),(2000,5000),(5000,10**9)]
for lo,hi in bands:
    print(f'words {lo}-{hi}:',sum(lo<=r['words']<hi for r in txt))
print('script of 500-2000 word docs:',collections.Counter(r['script'] for r in txt if 500<=r['words']<=2000).most_common(8))