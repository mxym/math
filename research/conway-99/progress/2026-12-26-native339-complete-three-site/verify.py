from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import prod,factorial
from collections import Counter
import sys,gzip,tarfile,hashlib,json
from pathlib import Path
from itertools import permutations,product,combinations
from functools import lru_cache
@lru_cache(None)
def canon(t,q,n,ks):
 adjmap={0:((0,0),(0,0)),1:((0,1),(1,0)),'T0':((0,0,0),(0,0,0),(0,0,0)),'T1':((0,1,0),(1,0,0),(0,0,0)),'T2':((0,1,0),(1,0,1),(0,1,0)),'T3':((0,1,1),(1,0,1),(1,1,0))};ad=adjmap[t];k=len(ks);aut=[p for p in permutations(range(k)) if all(ad[i][j]==ad[p[i]][p[j]]for i in range(k) for j in range(k))]
 A=[[1]*k+[-9]]+[[3 if i==j else -ad[i][j]for j in range(k)]+[1]for i in range(k)]
 def solve(b):
  m=[list(map(F,r))+[F(v)]for r,v in zip(A,b)]
  for i in range(k+1):
   j=next(j for j in range(i,k+1)if m[j][i]);m[i],m[j]=m[j],m[i];aa=m[i][i];m[i]=[v/aa for v in m[i]]
   for j in range(k+1):
    if j!=i:
     f=m[j][i];m[j]=[x-f*y for x,y in zip(m[j],m[i])]
  return [v[-1]for v in m]
 out=[]
 for p in aut:
  for sign in (-1,1):
   q0=sign*q;y=[sign*ks[i]for i in p];*u,hh=[-(a.numerator//a.denominator)for a in solve([q0,*y])]
   qq=q0+sum(u)
   dt=23*sum(x*x for x in u)+2*sum(x*(7*j+2*q0)for x,j in zip(u,y))+2*sum(u[i]*u[j]*(2-7*ad[i][j])for i,j in combinations(range(k),2))
   out.append((qq-9*hh,n+dt-22*qq*hh+99*hh*hh,*[y[i]+3*u[i]-sum(ad[i][j]*u[j]for j in range(k))+hh for i in range(k)]))
 return min(out)

def ordered(mask,cols,prof):
 sites,tri=prof;cnt=Counter()
 for n,c,d in sites:cnt[c]+=n
 def req(bits):
  edges=[y for i,y in enumerate(((0,1),(0,2),(1,2)))if bits>>i&1];nn=len(edges)
  if nn==3:return tri.get(tuple(sorted(cols)),0)*prod(factorial(n)for n in Counter(cols).values())
  if nn==2:
   a=next(iter(set(edges[0])&set(edges[1])));b,c=(cols[j]for j in range(3)if j!=a)
   return sum(n*d.get(b,0)*(d.get(c,0)-(b==c))for n,t,d in sites if t==cols[a])
  if nn==1:
   a,b=edges[0];c=3-a-b
   return sum(n*d.get(cols[b],0)for n,t,d in sites if t==cols[a])*(cnt[cols[c]]-(cols[c]==cols[a])-(cols[c]==cols[b]))
  return prod(cnt[t]-cols[:i].count(t)for i,t in enumerate(cols))
 return sum((-1)**((i^mask).bit_count())*req(i)for i in range(8)if i&mask==mask)

def census339():
 true=[(3,1,{1:2,-1:12}),(36,-1,{1:1,-1:3,0:10}),(60,0,{1:0,-1:6,0:8})]
 tritrue={(1,1,1):1,(-1,-1,1):18,(-1,-1,0):36,(-1,0,0):144,(0,0,0):32}
 dbl=[(2,1,{1:1,-2:1,-1:9,0:3}),(1,-2,{1:2,0:12}),(18,-1,{1:1,-1:3,0:10}),(15,-1,{-1:2,0:12}),(6,0,{1:1,-1:7,0:6}),(12,0,{-2:1,-1:4,0:9}),(45,0,{-1:6,0:8})]
 tridbl={(-2,1,1):1,(-2,0,0):6,(-1,-1,1):6,(-1,0,1):6,(-1,-1,0):36,(-1,0,0):141,(0,0,0):35}
 ed=[(2,1,{1:1,-1:11,0:2}),(1,1,{-1:10,0:4}),(5,-1,{1:2,-1:4,0:8}),(22,-1,{1:1,-1:3,0:10}),(9,-1,{-1:2,0:12}),(8,0,{1:1,-1:7,0:6}),(52,0,{-1:6,0:8})]
 tried={(-1,1,1):1,(-1,-1,1):11,(-1,0,1):8,(-1,-1,0):41,(-1,0,0):139,(0,0,0):31}
 rs={(-1,-1,-1):1,(-1,-1,0):-3,(-1,0,0):3,(0,0,0):-1}
 ls={(-1,-1,1):1,(-1,0,1):-2,(0,0,1):1,(-1,-1,0):-1,(-1,0,0):2,(0,0,0):-1}
 profiles=[(true,tritrue),(dbl,tridbl),(ed,tried),([],rs),([],ls)]
 out={};extra=[]
 for i,t in enumerate(('T0','T1','T2','T3')):
  mask=(0,1,5,7)[i];sz=(6*98406,2*49896,2*8316,6*231)[i];tot=[0]*5
  for co in product((-2,-1,0,1,2),repeat=3):
   counts=[ordered(mask,co,pr)for pr in profiles];tot=[a+b for a,b in zip(tot,counts)]
   assert min(counts[:3])>=0,(t,co,counts)
   idx=ids.get((t,'C',canon(t,3,39,co)))
   if idx is None:extra.append((t,co,counts));continue
   coefs=tuple(F(v,sz)for v in counts);out.setdefault(idx,[]).append(coefs)
  assert tot==[sz,sz,sz,0,0],(tot,sz)
 return out,extra

def verify(path):
 global ids
 d=path.read_bytes();assert hashlib.sha256(d).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(path,mode='r:gz')as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
 ids={(s[0],s[1],tuple(s[2])):k for k,s in enumerate(raw)if isinstance(s,list)}
 profiles,missing=census339()
 assert all(not any(cc)for t,co,cc in missing),(len(missing),[(t,co,cc)for t,co,cc in missing if any(cc)][:6])
 assert len(profiles)==136 and len(missing)==164 and all(len(set(ls))==1 for ls in profiles.values())
 p=ids['T3','C',canon('T3',3,39,(-1,-1,-1))];q=ids['T3','C',canon('T3',3,39,(1,0,0))]
 assert (p,q)==(3967,3715)
 assert profiles[p][0]==(0,0,0,F(1,231),0) and profiles[q][0]==(0,0,0,0,F(1,693))
 out={str(i):[str(t)for t in a[0]]for i,a in sorted(profiles.items())}
 print('PASS 500 typed colorings / 136 original coordinates; rho=231*a3967 lambda=693*a3715. No positivity witness is claimed.')
 if '--rows' in sys.argv:print(json.dumps(out,separators=(',',':')))
 return out
if __name__=='__main__':verify(Path(sys.argv[1]))
