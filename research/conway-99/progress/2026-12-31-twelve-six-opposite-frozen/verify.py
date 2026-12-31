"""Exact arithmetic certificate checking for physical twelve-odd/t=6 squares."""
import json,hashlib,zlib,base64,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import banks,cores,tariff
from collections import Counter
from functools import lru_cache
def main():
 h=json.loads((HERE/'cover.json').read_text());r=''.join((HERE/f'cover-{j:02d}.b64').read_text().strip()for j in range(h['pieces']));v=zlib.decompress(base64.b64decode(r,validate=True));assert hashlib.sha256(v).hexdigest()==h['sha256'];d=json.loads(v)
 a=sys.argv[1:];_,p=cores.init(a[0],a[1],a[2]if len(a)>2 and a[2]!='-'else None);assert sorted(p)==d['all']and len(p)==80
 costs=d['prices'];assert set(costs)=={k for c,ls in d['kept'].values()for k in ls};assert h['parents']==len(d['kept'])and h['keys']==len(costs);c=Counter();g=[]
 @lru_cache(None)
 def audit(name):
  typ=name[0];assert typ in 'sp';args=list(map(int,name[1:].split('-')));model=(banks.single if typ=='s'else banks.two)(*args);st,pr=costs[name];c['audits']+=1
  if st=='EMPTY':assert model is None and pr==[];c['empty']+=1;return
  assert st=='CUT'and model is not None and all(type(i)==type(j)==int for i,j in pr);ok,gap=tariff.check(model,pr);assert ok and gap>0;g.append(gap);c['coordinates']+=len(pr);c['columns']+=len(model[2])
 want=sorted(map(int,a[3:]))if len(a)>3 else sorted(map(int,d['kept']))
 for i in want:
  side,keys=d['kept'][str(i)];assert side in(0,1);choices=cores.pairs(i)[side];exp=[{f's{i}-{side}-{j}',f's{i}-{side+2}-{k}',f'p{i}-{side}-{j}-{k}'}for j,k in choices];ks=set(keys);assert ks<=set.union(set(),*exp) and all(e&ks for e in exp)
  for key in sorted(ks):audit(key)
  c['charts']+=len(exp);print('CLOSED',i,side,len(choices),len(ks),flush=True)
 print('END',len(want),dict(sorted(c.items())),min(g,default=0),flush=True)
if __name__=='__main__':main()
