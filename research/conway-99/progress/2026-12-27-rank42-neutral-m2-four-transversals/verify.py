from pathlib import Path
import sys,ast,json
from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from collections import Counter
from importlib.util import spec_from_file_location,module_from_spec
def mother():
 up,ra,k=map(Path,sys.argv[1:4]);s=spec_from_file_location('previous',k/'verify.py');q=module_from_spec(s);s.loader.exec_module(q);rec=json.loads((k/'prices.json').read_text());first,second=[q.expand(rec[i])for i in ('first','second')];boards=q.make35()
 bs={i:b for i,b in enumerate(boards)if i not in first and(i not in second or second[i][0]=='physical35')};assert len(boards)==2046 and len(bs)==129;return bs
from itertools import product,combinations,permutations
def foursets(case):
 ends,L3,L4,FF=case
 assert all(ends[j^1]==0 for j in L3+L4)
 U=[j^1 for j in L3];pos=[next(x for x in k if ends[x]==1)for k in FF]
 assert len(set(U+pos))==4
 opts=[];a=[]
 for bits in product((0,1),repeat=4):
  local=tuple(sorted([x for b,x in zip(bits,U+pos)if not b]))
  if len(local)not in(1,2):continue
  choices=[(local,())]if len(local)==2 else [(tuple(sorted(local+(k,))),(j,))for j,k in enumerate(L4)]
  for slot,at in choices:
   if slot in FF or slot==L4 or slot[0]^1==slot[1]:continue
   a.append((bits,slot,at))
 for x,y in permutations(a,2):
  if sum(i!=j for i,j in zip(x[0],y[0]))!=2:continue
  if x[1]==y[1] or ((1 in x[2])!=(0 in y[2])):continue
  # The two distinct F4 have already exhausted their two common neighbors in X; common p-anchor C4 would be an additional ordinary common neighbor.
  if set(x[2])&set(y[2]):continue
  opts.append((x,y))
 return opts
def run():
 tr=ast.parse((Path(sys.argv[4])/'physical.py').read_text());tr.body=[o for o in tr.body if isinstance(o,ast.FunctionDef)and o.name=='p2cases'];assert len(tr.body)==1;exec(compile(tr,'p2cases','exec'),globals())
 cases=list(p2cases());assert len(cases)==274
 cir=[v for v in product(range(7),repeat=2)if sum(a*a for a in v)%7==6];assert len(cir)==8
 pair={}
 for i,a in enumerate(cir):
  for b in cir[i:]:
   k=tuple((a[j]+b[j])%7 for j in range(2))
   if any(k):assert k not in pair;pair[k]=(a,b)
 for i in [139,141,144,146]:
  opts=foursets(cases[i]);leg=[o for o in opts if o[0][0][:2]==o[1][0][:2]]
  assert len(opts)==48 and len(leg)==8
  assert Counter(tuple(len(v[2])for v in o)for o in leg)=={(0,0):4,(1,1):4}
  assert all(sum(o[0][0][2:])==1 and sum(o[1][0][2:])==1 for o in leg)
 for i in [142,147]:
  sig,cs,c4,ff=cases[i];sr=[sum(sig[x]==3 for x in row)-1-sig[cs[j]^1]for j,row in enumerate(ff)]
  assert sr==[0,1]and all(sig[j]==3 for j in ff[1])
 out=[]
 for ix,T in mother().items():
  z=next((a,b)for a,b,n in T if(a*a+b*b)%7==1);d={(a,b):n for a,b,n in T};a,b=pair[tuple(-t%7 for t in z)]
  if all(d.get(v,0)>=5 and d.get(tuple(-t%7 for t in v),0)>=1 for v in(a,b)):out.append(ix)
 assert out==[655,806,1410,1411,1428,1613,1626,1627,1651,1671,1855,1875,1894,1909,1923,1932,1935,1938,2019]
 print('PASS all 8 circle points and',len(pair),'nonzero pair sums; 48->8 F4 assignments x four roots, 4 at tau6; 19/129 radial boards',out)
if __name__=='__main__':run()
