from pathlib import Path
from collections import Counter
from itertools import combinations,product
from functools import lru_cache
import runpy,json
gg=runpy.run_path('j5_transfer.py');g=gg['g'];A=g['A'];Z=g['zz'];R=g['row'];pop=g['pop'];ids=g['ids'];f=[1]*8+[-1]*8
mp=(1,0,2,6,5,4,3,8,7,9)
def ty(b):
 p=b.index(0);q=b.index(1)
 return tuple((Z[t]+(3 if i==p else -int(A[i]>>p&1))-(3 if i==q else -int(A[i]>>q&1)))//2-f[i]for i,t in enumerate(b))
def unit(b):return all(abs(x)<=1 for x in ty(b))
@lru_cache(None)
def labelled(p,q,j):
 B=set()
 for b in g['boards'](p,q,(j,)):
  if not unit(b):continue
  for h in g['pe']:
   if {h[p],h[q]}!={p,q}:continue
   v=tuple((mp[b[h[i]]]if h[p]==q else b[h[i]])for i in range(16))
   assert v[p]==0 and v[q]==1;B.add(v)
 return sorted(B)
def prospective(F):
 if set(F)-{-1,0,1}or F.count(1)>8 or F.count(-1)>8:return False
 op=8-F.count(1);on=8-F.count(-1)
 for i,t in enumerate(F):
  pp=sum(F[k]==1 for k in ids(A[i]));nn=sum(F[k]==-1 for k in ids(A[i]))
  if t==1 and (pp or not nn<=4<=nn+on):return False
  if t==-1 and (nn or not pp<=4<=pp+op):return False
  if not t and(max(pp,nn)>2 or pp>nn+on or nn>pp+op):return False
 return True
def cases():
 count=Counter()
 for p,q in g['orbs']:
  for b in g['boards'](p,q,(1,)):
   if not unit(b):continue
   Y=ty(b);pr=[i for i in ids(A[p])if Y[i]==1];qr=[i for i in ids(A[q])if Y[i]==-1]
   for x,y in product(pr,qr):
    if not A[x]>>y&1:continue
    for j in (1,2,3):
     for c in labelled(y,x,j):
      T=ty(c);F=tuple(-v-w-vv for v,w,vv in zip(T,Y,f))
      assert F[x]==1 and F[y]==-1
      if not prospective(F):continue
      assert sum(ff*ss for ff,ss in zip(F,f))==1-j
      count[(j,F.count(1)+F.count(-1))]+=1
      yield b,c,Y,T,F,x,y,j
 print('retained cases',count,flush=True)