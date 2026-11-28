#!/usr/bin/env python3
"""Step 2: counts after removing garbled text, split by guessed document type.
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
clean=[r for r in txt if not r.get('garbled_suspect')]
print('garbled text suspects:',len(txt)-len(clean),'| clean:',len(clean))
bands=[(0,500),(500,2000),(2000,5000),(5000,10000),(10000, 20000),(20000, 40000) ,(40000, 10**9)]
print('\nCLEAN docs by word band:')
for lo,hi in bands: print(f'  {lo}-{hi}:',sum(lo<=r['words']<hi for r in clean))
print('\nCLEAN docs in 500-2000 by guessed type:')
print(' ',collections.Counter(r.get('doc_type') for r in clean if 500<=r['words']<=2000).most_common())
print('\nCLEAN docs over 2000 (chunkable) by guessed type:')
print(' ',collections.Counter(r.get('doc_type') for r in clean if r['words']>2000).most_common())
print('\nlanguage/script of clean docs:',collections.Counter(r['script'] for r in clean).most_common(6))