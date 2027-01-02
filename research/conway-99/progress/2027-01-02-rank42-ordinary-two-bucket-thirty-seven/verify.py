from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here))
from model import sites,dat,global_dat
def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))
bank=json.loads((here/'proofs.json').read_text());assert [x[:2] for x in bank]==[[19,19],[20,18],[21,17],[22,16]]
for a,b,rows,g in bank:
 S=set(sites(a,b));nc=0;gaps=[]
 for u,v,p in rows:
  assert (u,v) in S
  t,cols=dat(a,b,u,v)
  gap=-dot(p,t);assert gap>0
  gaps.append(gap)
  for c in cols:assert dot(p,c)>=0;nc+=1
  S.remove((u,v))
 t,cols=global_dat(a,b,S)
 assert all(dot(g,c)>=0 for c in cols) and dot(g,t)<0
 print((a,b),len(rows),'local receipts;',nc,'rows;', 'least gap',min(gaps),'global gap',-dot(g,t))
print('PASS: rank 42 ordinary D <= 37')
