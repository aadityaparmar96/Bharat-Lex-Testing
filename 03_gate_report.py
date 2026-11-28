#!/usr/bin/env python3
"""Summarise gate results. Usage: python 03_gate_report.py inventory.jsonl [--show 15]"""
import sys, json, random, collections
rows=[json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
rows=[r for r in rows if r.get('ok')]
print('files:',len(rows)); print('gate:',collections.Counter(r['gate'] for r in rows))
print('reject reasons:',collections.Counter(x for r in rows if r['gate']=='reject' for x in r['gate_reasons']).most_common())
seen=collections.Counter((r['title_guess'] or '').lower() for r in rows if r['gate']=='pass' and r['title_guess'])
print('pass with title:',sum(seen.values()),'| distinct titles:',len(seen))
n=int(sys.argv[sys.argv.index('--show')+1]) if '--show' in sys.argv else 0
for g in ('pass','review','reject'):
    pool=[r for r in rows if r['gate']==g]
    for r in random.sample(pool,min(n,len(pool))):
        print(g.upper(),r['words'],r['gate_reasons'],'|',(r['title_guess'] or r['text_sample'])[:110])