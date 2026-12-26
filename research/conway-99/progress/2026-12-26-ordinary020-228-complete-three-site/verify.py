from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,permutations,product
from collections import Counter
from math import factorial,prod
import sys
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

def profiles228(e,k,a,x,r):
 # Synthetic h<=2 node valencies reproduce the exact degree moments up to order two; actual h=3 is allowed.
 pp=24+2*e;zz=18-4*e;kj=6-e-k
 nodes=[(3-2*e,1,{-1:8,0:6}),(2*e,1,{1:1,-1:9,0:4})]
 for typ,count,deg,s2 in [(-1,25,pp,k),(0,71,zz,kj)]:
  for h,m in enumerate([count-deg+s2,deg-2*s2,s2]):
   dm=h+4*(typ+1);nodes.append((m,typ,{1:h,-1:dm,0:14-h-dm}))
 tri={(1,1,1):0,(-1,1,1):a,(0,1,1):e-a,(-1,-1,1):x,(-1,-1,-1):r}
 tri[(-1,0,1)]=pp-2*a-2*x
 tri[(0,0,1)]=(zz-2*(e-a)-tri[(-1,0,1)])//2
 tri[(-1,-1,0)]=12+e-x-3*r
 tri[(-1,0,0)]=(302-4*e-tri[(-1,0,1)]-2*tri[(-1,-1,0)])//2
 tri[(0,0,0)]=231-sum(tri.values())
 return nodes,tri

def profile020(e):
 p=[]
 for t in (-1,1):
  for h,n in [(0,10-2*e),(1,2*e)]:
   p.append((n,t,{t:h,-t:4+h,0:10-2*h}))
 # For a non-unit-valued height h on a zero site, all ordered-degree products in the three-site data are quadratic in h. Any signed distribution reproducing the first two factorial moments is equivalent here.
 H=100-4*e;K=30-9*e
 for h,n in enumerate([79-H+K,H-2*K,K]):p.append((n,0,{1:h,-1:h,0:14-2*h}))
 return p,{(-1,1,1):e,(-1,-1,1):e,(-1,0,1):40-2*e,(0,0,1):30-e,(-1,0,0):30-e,(0,0,0):131+2*e}
def scan(ids,q,n,profiles):
 out={};miss=0
 for j,t in enumerate(('T0','T1','T2','T3')):
  mass=(590436,99792,16632,1386)[j];mask=(0,1,5,7)[j];tot=[0]*len(profiles)
  for label in product((-1,0,1),repeat=3):
   nums=[ordered(mask,label,p)for p in profiles];tot=[x+y for x,y in zip(tot,nums)];a=nums[0]
   coef=tuple(F(b,mass)for b in [a,*[x-a for x in nums[1:]]])
   c=canon(t,q,n,label);iw=ids.get((t,'W',c));ic=ids.get((t,'C',c))
   if iw is None:assert not any(coef),(t,label,coef);miss+=1;continue
   assert (iw,ic)not in out or out[iw,ic]==coef,(t,label,iw,ic)
   out[iw,ic]=coef
  assert tot==[mass]*len(tot)
 return out,miss
def main(path):
 import gzip,tarfile,json,hashlib
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(path,mode='r:gz')as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 ids={(t[0],t[1],tuple(t[2])):i for i,t in enumerate(raw)if isinstance(t,list)}
 O20,m20=scan(ids,0,20,[profile020(0),profile020(1)])
 O28,m28=scan(ids,2,28,[profiles228(e,k,e,x,0)for e,k,x in [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]])
 def coord(t,q,n,mark):
  can=canon(t,q,n,tuple(mark));return (ids.get((t,'W',can)),ids.get((t,'C',can)))
 e20=coord(1,0,20,[1,1]);e28=coord(1,2,28,[1,1])
 ka=coord('T2',2,28,[1,-1,1]);kb=coord('T3',2,28,[1,1,-1]);xc=coord('T3',2,28,[-1,-1,1])
 print('Raw W,C original indices for E020,E228,K228a,K228b,X228:',e20,e28,ka,kb,xc)
 assert O28[kb]==(0,F(1,693),0,0) and O28[xc]==(0,0,0,F(1,693))
 assert O28[ka]==(0,F(-1,8316),F(1,8316),0)
 print('PASS ordinary 020:',len(O20),'rows,',m20,'absent orientations; ordinary 228:',len(O28),'rows,',m28,'absent orientations. Each block normalized over all 108 ordered color patterns.')
 if '--rows' in sys.argv:
  for shell,tab in [('020',O20),('228',O28)]:print(shell,json.dumps([[i,j,*list(map(str,row))]for(i,j),row in tab.items()],separators=(',',':')))
 return O20,O28
if __name__=='__main__':main(Path(sys.argv[1]))
