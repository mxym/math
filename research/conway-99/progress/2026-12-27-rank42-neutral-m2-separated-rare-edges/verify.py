from pathlib import Path
import sys,ast,json
from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from collections import Counter
from importlib.util import spec_from_file_location,module_from_spec
def mother():
 up,ra,k=map(Path,sys.argv[1:4]);s=spec_from_file_location('previous',k/'verify.py');q=module_from_spec(s);s.loader.exec_module(q);rec=json.loads((k/'prices.json').read_text());first,second=[q.expand(rec[i])for i in ('first','second')];boards=q.make35()
 bs={i:b for i,b in enumerate(boards)if i not in first and(i not in second or second[i][0]=='physical35')};assert len(boards)==2046 and len(bs)==129;return bs
def run():
 tr=ast.parse((Path(sys.argv[4])/'physical.py').read_text());tr.body=[o for o in tr.body if isinstance(o,ast.FunctionDef) and o.name=='p2cases'];assert len(tr.body)==1;exec(compile(tr,'p2cases','exec'),globals())
 cases=list(p2cases());assert len(cases)==274;ov=[];counts={}
 for i in range(137,148):
  ends,L3,L4,FF=cases[i];assert all(ends[j^1]==0 for j in L4)
  sr=[sum(ends[a]==3 for a in row)-1-ends[L3[j]^1] for j,row in enumerate(FF)]
  assert all(-1<=a<=1 for a in sr)
  assert all(sr[j]!=1 or all(L3[j]in row for row in FF)for j in range(2))
  counts[i]=sum((ends[k^1]==1)+(s==1)for k,s in zip(L3,sr))
  if any(j in FF[0] and j in FF[1] and ends[j]==1 for j in range(14)):ov.append(i)
 assert ov==[138,140,143,145] and {i:c for i,c in counts.items()if c}=={137:2,142:1,147:1}
 bs=mother();cir=[p for p in product(range(7),repeat=2)if sum(u*u for u in p)%7==6];stocks={}
 for i,t in bs.items():
  z=next((a,b)for a,b,n in t if(a*a+b*b)%7==1);d={(a,b):n for a,b,n in t};pairs=[(v,w)for v,w in combinations(cir,2)if all((v[j]+w[j]+z[j])%7==0 for j in range(2))];assert len(pairs)==1
  stocks[i]=sorted(d.get(v,0)for v in pairs[0])
 for k,expected in [(3,74),(4,46)]:
  good=[i for i,(a,b)in stocks.items()if a>=k and b>=4];assert len(good)==expected;print(k,4,expected,'of',len(bs))
 print('PASS: four shared/seven disjoint roots; eight have no C-positive incidence.')
if __name__=='__main__':run()
