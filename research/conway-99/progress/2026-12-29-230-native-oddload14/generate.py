from pathlib import Path
from itertools import product,permutations,combinations
from collections import defaultdict,Counter
from time import monotonic

def subs(a,caps):
 n=len(a);half=n//2;b=n.bit_length()-1
 def side(st):
  D=defaultdict(list);ids=range(st,st+half)
  for row in product(*(range(max(0,a[k]-caps[k]),min(a[k],caps[k+n])+1)for k in ids)):
   f=(sum(row),)+tuple(sum(x*((k>>i)&1)for k,x in zip(ids,row))for i in range(b));D[f].append(row)
  return D
 L=side(0);H=side(half)
 for k,rows in L.items():
  for h0,h1 in product(rows,H.get(tuple(i-j for i,j in zip((7,)+(3,)*b,k)),())):
   v=h0+h1;yield tuple(t-u for t,u in zip(a,v))+v
def gen(n):
 n=[v if s.bit_count()not in(0,5) else 0 for s,v in enumerate(n)]
 c4=[n[i]+n[i+16]for i in range(16)]
 c3=[c4[i]+c4[i+8]for i in range(8)]
 for t in range(3):
  a=[(2-t,1+t,3-t,t)[s.bit_count()]for s in range(8)]
  if any(v>c for v,c in zip(a,c3)):continue
  for b in subs(a,c4):yield from subs(b,n)

def configs(n):
 S=set()
 for i in range(5):
  for t in (0,1):
   sites=[s for s,c in enumerate(n)for _ in range(c)if s>>i&1==t]
   assert len(sites)==18
   for H in set(combinations(sites,4)):
    if any(sum(s>>j&1 for s in H)!=2 for j in range(5)if j!=i):continue
    k=Counter(sites);k.subtract(H);c=tuple(k[s]for s in range(32));js=[j for j in range(5)if j!=i]
    cross={(a,b):sum(cnt*(1-2*((s>>a^s>>b)&1))for s,cnt in enumerate(c))for a,b in combinations(js,2)}
    if any(abs(v)!=2 for v in cross.values()):continue
    a=js[0];mo={a:1,**{b:-cross[a,b]//2 for b in js[1:]}}
    if not all(mo[a]*mo[b]*v==-2 for (a,b),v in cross.items()):continue
    S.add(c)
 return S

def maps(n):
 M=[]
 for p in permutations(range(5)):
  y=[sum((s>>i&1)<<p[i]for i in range(5))for s in range(32)]
  for e in range(32):
   v=[s^e for s in y]
   if all(n[i]==n[v[i]]for i in range(32)):M.append(v)
 return M
