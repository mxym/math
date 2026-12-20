"""Checks the 108 branch ledgers and six low-rank continuations. Python + NumPy."""
from pathlib import Path
import json,subprocess,sys,ast
from collections import Counter
P=Path(__file__).resolve().parent
pre='2026-12-20-rank38-six-prism-low-star-'
for code,r5,r6,r7,nzero,d,qu,idx in [('DHLPR',2,3194,502046,6,5,400,{19,47}),('DJLNR',4,1506,220395,3,4,0,{2,18,20,27})]:
 L=json.loads((P/(pre+code+'.json')).read_text());assert [r['third']for r in L]==list(range(54))
 counts=Counter();loose=set()
 for z in L:
  assert z['pair']==code and len(z['word'])==6
  counts.update(z['rank']);n=sum(z['rank'].values())
  assert z['total']['pass']==n==sum(z['proof'].values())+len(z['unresolved'])
  assert z['rank'].get('5',0)==len(z['unresolved']) and len(z['unresolved'])<=1
  assert z['b2hash'].startswith('sha256:') and len(z['b2hash'])==71
  for rank,rows,mt,*_ in z['unresolved']:
   assert rank==5;loose.add(z['third'])
   arg=json.dumps(dict(rows=rows,match=mt),separators=(',',':'))
   f=P/'2026-12-20-rank38-six-prism-low-rank-star-fallback.py'
   result=ast.literal_eval(subprocess.check_output([sys.executable,str(f),arg],text=True))
   assert (result['rank'],result['disc'],result['live'],result['zero'])==(36,d,0,nzero)
   assert result['fronts'].get('line',0)==qu and result['fronts']['zero']==1
 assert counts=={'5':r5,'6':r6,'7':r7} and loose==idx
 print(code,'third ports',len(L),'total',sum(counts.values()),'direct 49 checks',sorted(loose))
