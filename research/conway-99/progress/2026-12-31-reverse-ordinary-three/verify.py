from pathlib import Path
import sys
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from geometry import census,columns,boards,masks
from join import one,join,outer
from itertools import combinations
import json
p=json.loads((P/'native-prices.json').read_text())
pr={}
for nm in ['outside-0.json','outside-1.json']:pr.update(json.loads((P/nm).read_text()))
assert len(p)==18 and len(pr)==2
def cold(b,A,zz):
 vv=list(b);y={vv[i]:v for i,v in zz}
 assert len(y)==len(zz)and all(type(i)==type(v)==int and 0<=i<len(b)and v!=0 for i,v in zz)
 h=-sum(b[k]*v for k,v in y.items());assert h>=1 and all(sum(t*y.get(k,0)for k,t in col.items())>=0 for col in A)
 return h,len(A)
def outside(g,f,zz):
 pp=tuple(combinations(range(18),2));idx=tuple(range(18));MM=masks(g)
 b=[53]+[14-G.bit_count()-sum(v>>i&1 for v in f)for i,G in enumerate(g)]+[2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()-sum(v>>i&v>>j&1 for v in f)for i,j in pp]
 assert min(b)>=0 and len(f)==28
 y=dict(zz);assert len(y)==len(zz)and all(type(i)==type(z)==int and 0<=i<len(b)and z for i,z in zz)
 d=-sum(b[i]*z for i,z in y.items());assert d>0
 used=0
 for h in MM:
  if any((h&r).bit_count()>2 for r in f):continue
  col=[1]+[h>>i&1 for i in idx]+[h>>i&h>>j&1 for i,j in pp]
  if any(xx>bb for xx,bb in zip(col,b)):continue
  used+=1;assert sum(col[i]*z for i,z in y.items())>=0
 return d,used
T=[0]*8;seen=set();seen2=set();gaps=[]
for j,rr in enumerate(boards):
 g,tab=census(rr,4);T[0]+=sum(tab.values());T[1]+=len(tab)
 for c in sorted(tab):
  if not all(((a&b&511).bit_count(),((a&b)>>9).bit_count()) in ((1,1),(2,2))for a,b in combinations(c,2)):continue
  T[2]+=1;key=','.join(map(str,[j,*c]))
  if key in p:
   b,A=columns(g,c,None);h,n=cold(b,A,p[key]);T[3]+=n;gaps.append(h);seen.add(key);continue
  R=[]
  for m in c:
   z=one(g,m);R.append(z[-1])
  E=[(a,b)for a,b in combinations(range(4),2)if(c[a]&c[b]).bit_count()==4]
  assert len(E)==2 and len(set(x for e in E for x in e))==4
  groups=[join(g,c[a],c[b],R[a],R[b])for a,b in E]
  f=outer(g,*groups);T[4]+=1;T[5]+=len(f)
  if f:
   seen2.add(key);Z={tuple(s):vv for s,vv in pr[key]};assert set(f)==set(Z)and len(f)==len(Z)==len(pr[key])
   for h in f:
    d,n=outside(g,h,Z[h]);T[6]+=n;gaps.append(d)
  print('actual gluing',j,c,[len(z)for z in R],[len(z)for z in groups],len(f),flush=True)
assert seen==set(p) and seen2==set(pr) and T[:3]==[1304,462,23] and T[4:6]==[5,72]
print('PASS:',T,'strict rows',len(gaps),'min gap',min(gaps),'no four angle-ten partners at one genuine 018.')

