"""Root shadow: multiset overlap in negative switched families of private-seven supports."""
from pathlib import Path
from itertools import combinations, product
from math import comb
from fractions import Fraction
import runpy
def types():
 f=runpy.run_path(str(Path(__file__).resolve().parent/'finite.py'))
 bo=[]
 for r,M in f['covers']():
  if not any(rr==r and f['iso'](M,m)for rr,m in bo):bo.append((r,M))
 return bo
def opt(r,M,p,maxh):
 n=sum(p);h=len(p);d=sum(comb(a,2)for a in p)if r>=4 else 0
 q=comb(n,2);target=q-3*n-5*d
 # Try only a few integral dual certificates. No optimizer.
 tab=[]
 for mask in range(1,1<<h):
  I=[i for i in range(h)if mask>>i&1];k=sum(p[i]for i in I)
  if any(M[i][j]*M[i][l]*M[j][l]>=0 for i,j,l in combinations(I,3)):continue
  if k>7:return None
  fee=(6*k*(k-1)-22*k+22*(k%2)+7)//8
  if r>=4:fee-=2*sum(comb(p[i],2)for i in I)
  if fee<=0:continue
  # low r all inner pairs are charged as unknown, then subtract at most 2d_actual later.
  pairs={(i,j)for i,j in combinations(I,2)}
  if r<4:pairs|={(i,i)for i in I if p[i]>1}
  tab.append((fee,pairs))
 best=0
 # for opt cert below, maximize simple subset pack of at most four negative classes sharing every pair ≤c times.
 for h0 in range(1,min(maxh,len(tab))+1):
  for j in combinations(tab,h0):
   ct={};nv=0
   for w,P in j:
    nv+=w
    for key in P:ct[key]=ct.get(key,0)+1
   den=max(ct.values() or [1]);best=max(best,(nv+den-1)//den)
 return n,d,q,best
def scan(maxh):
 pts=set();counts=0;bestdiff=None
 for r,M in types():
  h=len(M);pp=[]
  neg=[I for k in range(1,h+1)for I in combinations(range(h),k)if all(M[i][j]*M[i][l]*M[j][l]<0 for i,j,l in combinations(I,3))]
  def go(i):
   nonlocal counts,bestdiff
   if i==h:
    counts+=1;n,d,q,v=opt(r,M,pp,maxh)
    # treat actual d as arbitrary integer up to q if r<=3; for high r use exact d.
    for b in (range(q+1)if r<4 else [d]):
     nn=max(0,v-2*b)if r<4 else v;pts.add((n,b,q,nn))
     t=q-3*n-5*b-nn
     if bestdiff is None or t>bestdiff[0]:bestdiff=(t,tuple(pp),r,nn,q)
    return
   for k in range(1,8):
    pp.append(k)
    ok=all(sum(pp[j]for j in I)<=7 for I in neg if max(I)==i)
    if ok:go(i+1)
    pp.pop()
    if not ok:break
  go(0)
 print('pop',counts,'points',len(pts),'test',bestdiff,flush=True)
 return sorted(pts|{(0,0,0,0)})
def check():
 p=scan(3);assert len(p)==316 and all(c<=3*n+5*d+w for n,d,c,w in p)
if __name__=='__main__':check()
