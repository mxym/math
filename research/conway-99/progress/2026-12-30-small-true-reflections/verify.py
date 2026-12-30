from pathlib import Path
from collections import Counter
from itertools import product,combinations
from math import prod,factorial
from fractions import Fraction as F
import json,gzip,tarfile,sys,runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parent
import sys
S=(Path(sys.argv[1]) if len(sys.argv)==3 else ROOT.parent/'2026-12-21-rank38-six-type-convex/replay.tar.gz')
HELP=(Path(sys.argv[2]) if len(sys.argv)==3 else ROOT.parent/'2026-12-29-no026-complete337flags/flags.py')
import hashlib
assert hashlib.sha256(S.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
c=runpy.run_path(str(HELP))['canonical']
with tarfile.open(S) as tt:
 ary=json.load(gzip.GzipFile(fileobj=tt.extractfile('./shells.json.gz')))['raw']
ids={(ty,s,tuple(w)):i for i,row in enumerate(ary)if isinstance(row,list)for ty,s,w in (row,)}
edges=[(0,1),(1,2),(0,2)];den=[590436,99792,16632,1386]
def count(q0,n0,chi,mu,theta):
 if n0==28:
  p,n=3,25;z=71
  profile=[(1,0,p),(-1,0,1+chi),(-1,1,24-2*chi),(-1,2,chi),(0,0,59-chi),(0,1,6+2*chi),(0,2,6-chi)]
  tr={(-1,-1,-1):theta,(-1,-1,0):12-mu-3*theta,(-1,0,0):127+2*mu+3*theta,(0,0,0):71-mu-theta,(-1,-1,1):mu,(-1,0,1):24-2*mu,(0,0,1):mu-3}
 elif n0==35:
  p,n,z=1,34,64;profile=[(1,0,1),(-1,0,24),(-1,1,10),(0,0,60),(0,1,4)]
  tr={(-1,-1,-1):theta,(-1,-1,0):39-mu-3*theta,(-1,0,0):150+2*mu+3*theta,(0,0,0):35-mu-theta,(-1,-1,1):mu,(-1,0,1):10-2*mu,(0,0,1):mu-3}
 else:raise ValueError
 assert sum(tr.values())==231
 h={1:p,0:z,-1:n};E=edges
 def deg(r,a):return {1:a,-1:a+4*r+2*q0,0:14-2*a-4*r-2*q0}
 def sub(mask,cc):
  if not mask:return h[cc[0]]*(h[cc[1]]-(cc[0]==cc[1]))*(h[cc[2]]-cc[:2].count(cc[2]))
  ed=[p for i,p in enumerate(E) if mask>>i&1]
  if len(ed)==1:
   (u,v),=ed;k=3-u-v
   return sum(n*deg(r,a)[cc[v]]*(h[cc[k]]-(cc[u]==cc[k])-(cc[v]==cc[k]))for r,a,n in profile if r==cc[u])
  if len(ed)==2:
   (u,),=[tuple(set(ed[0])&set(ed[1]))];v,w=tuple(set(range(3))-{u})
   return sum(n*deg(r,a)[cc[v]]*(deg(r,a)[cc[w]]-(cc[v]==cc[w]))for r,a,n in profile if r==cc[u])
  return tr.get(tuple(sorted(cc)),0)*prod(factorial(z)for z in Counter(cc).values())
 def get(m,cc):return sum((-1)**(k.bit_count()-m.bit_count())*sub(k,cc)for k in range(8)if k&m==m)
 out={(j,x):get((1<<j)-1,x)for j in range(4)for x in product((-1,0,1),repeat=3)}
 assert [sum(w for (kk,cc),w in out.items()if kk==j)for j in range(4)]==den
 return out
def go(q,n):
 basis=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
 fc=[count(q,n,*a)for a in basis];rr={};missing=[]
 for (j,cc),v in fc[0].items():
  z=tuple(c(q,n,set(edges[:j]),cc));w=ids.get(('T'+str(j),'W',z));n0=ids.get(('T'+str(j),'C',z));row=[v]+[s[j,cc]-v for s in fc[1:]]
  if w is None:
   assert n0 is None
   if any(row):missing.append([None,None,den[j],*row]);print("absent",q,n,j,cc,row,flush=True)
   continue
  if (w,n0) in rr:assert rr[w,n0]==[den[j],*row],(w,cc,row,rr[w,n0])
  rr[w,n0]=[den[j],*row]
 return [[i,j,*ls]for(i,j),ls in rr.items()]+missing
if __name__=='__main__':
 for q,n in ((2,28),(3,35)):
  rows=go(q,n);print(n,len(rows),'native',sum(y[1]!=None for y in rows),flush=True);assert rows==json.loads((ROOT/('j1signed'+str(n)+'.json')).read_text())


from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import runpy,json,sys

solve=runpy.run_path(str(HELP))['solve']
n=4;V=range(n);per=list(permutations(V));pairs=list(combinations(V,2));out=[]
for mask in range(1<<6):
 A=[[int(i!=j and mask>>pairs.index(tuple(sorted((i,j))))&1) if i!=j else 0 for j in V]for i in V]
 if any(sum(A[i][k]*A[j][k]for k in V)>2-A[i][j]for i,j in pairs):continue
 trans=lambda p:sum(A[p[i]][p[j]]<<r for r,(i,j)in enumerate(pairs))
 if any(trans(p)<mask for p in per):continue
 aut=[p for p in per if trans(p)==mask]
 W=[[1]*4+[-9]]+[[3*(i==j)-A[i][j]for j in V]+[1]for i in V]
 inv=[solve(W,[int(i==j)for j in range(5)])for i in range(5)]
 for v in product((-1,0,1),repeat=4):
  if v.count(1)>3 or any(v[i]==v[j]==1 and A[i][j]for i,j in pairs):continue
  if any(tuple(v[i]for i in p)<v for p in aut):continue
  sa=[p for p in aut if tuple(v[i]for i in p)==v]
  for p in aut:
   u=tuple(v[i]for i in p);h=[4]+[a+b for a,b in zip(u,v)]
   k=[sum(h[i]*inv[i][j]for i in range(5))for j in range(5)]
   if any(x.denominator!=1 for x in k)or not all(k[:4])or not any(int(x)%2 for x in k):continue
   if any(k[i]!=k[a[i]]for a in sa+[p]for i in V):continue
   row=[mask,v,list(map(int,k)),p,u]
   if any(r[:3]==row[:3]for r in out):continue
   out.append(row)
print('Npatterns',len(out),Counter((tuple(sorted(x[2][:4])),x[2][-1])for x in out),flush=True)
for x in out:print(x,flush=True)
assert json.loads(json.dumps(out))==json.loads((ROOT/'expected-switches.json').read_text())
print('PASS all signed flags (2x108), three four-pins and conditional one-field restrictions')

assert 39+35-2*(7+18)==24 and 39+24-2*14==35 and 24+23-28<21
assert [(nn,nz,zz) for nn in range(8) for nz in range(8) for zz in range(8) if 2*nn+nz==10 and 2*zz+nz==4 and nn+nz+zz==7]==[(3,4,0),(4,2,1),(5,0,2)]
print('PASS all-rank nu−3K exactly zero-capped positive 024 edge marks; no024 gives nu=3K')
