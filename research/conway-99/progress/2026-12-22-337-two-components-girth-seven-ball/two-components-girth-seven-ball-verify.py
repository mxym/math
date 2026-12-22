"""Exact radius-three completion for a negative component of girth at least seven.
Pure Python 3.10+, no solver. Counts are ordered-arm labelled completions,
not nonisomorphic graphs. Only an empty list is used for an exclusion.
"""
from itertools import combinations,combinations_with_replacement as cwr,product
from math import comb
import sys,time
def gen(n,e,h):
 Z=2*e-2*h-int(h==0); d0=4 if h else 3; lown=n-2*e+h
 smax=n if h else (n*n-7*n-24*e-2*(5*e-n)-lown*max(0,n-15))//(2*e)
 arms=[(p,b) for p in (0,1) for b in range(2+p)]
 for vec in cwr(arms,d0):
  a=sum(q for q,k in vec); b=sum(k for q,k in vec)
  if (h and a+b<2) or a+b>Z:continue
  V=1+3*d0+2*a+b;s=n-V
  if s<0 or s>smax:continue
  edges=[(0,i) for i in range(1,d0+1)];armsB=[];leaves=[];q=1+d0;start=1+2*d0+a
  for i,(extra,k) in enumerate(vec):
   br=[]
   for j in range(1+extra):
    edges.append((i+1,q));hi=(j<k)
    for tt in range(1+int(hi)):
     edges.append((q,start));br.append(start);leaves.append(start);start+=1
    q+=1
   armsB.append(br)
  assert start==V
  out=list(range(V,n));L=leaves+out;highleft=Z-a-b;nb=len(L)
  if e+s+1>nb*(nb-1)//2:continue
  for otherhats in combinations(L,max(0,h-1)):
   excl=set(otherhats)
   for otherhigh in combinations([x for x in L if x not in excl],highleft):
    H=set(otherhats)|({0} if h else set())
    deg=[2]*n
    deg[0]=d0
    for q,d in enumerate(vec,1):deg[q]=2+d[0]
    q=1+d0
    for a0,k in vec:
     for j in range(1+a0):deg[q]=2+int(j<k);q+=1
    for v in otherhats:deg[v]=4
    for v in otherhigh:deg[v]=3
    rem={v:deg[v]-(v<V) for v in L}
    N=[0]*n
    for i,j in edges:N[i]|=1<<j;N[j]|=1<<i
    def ball(v):
     B=N[v]|(1<<v);u=N[v]
     while u:i=(u&-u).bit_length()-1;B|=N[i];u&=u-1
     return B
    def far(i,j):
     A=ball(i);B=ball(j)
     if A&B:return False
     bb=B
     while bb:
      p=(bb&-bb).bit_length()-1
      if N[p]&A:return False
      bb&=bb-1
     return True
    def rec():
     active=[v for v in L if rem[v]]
     if not active:
      yield tuple(N);return
     sel=None;cost=1000000
     for i in active:
      tar=[j for j in active if i!=j and far(i,j) and not (i in H and j in H)]
      k=rem[i]
      if len(tar)<k:return
      w=comb(len(tar),k)
      if w<cost:sel=(i,k,tar);cost=w
     i,k,tar=sel
     rem[i]=0
     for T in combinations(tar,k):
      ne=[]
      for j in T:
       if not far(i,j) or any((N[hh]>>j)&1 for hh in H if i in H and hh!=i):break
       if j in H and any((N[hh]>>i)&1 for hh in H if hh!=j):break
       N[i]|=1<<j; N[j]|=1<<i; rem[j]-=1;ne.append(j)
      if len(ne)==k:yield from rec()
      for j in ne:N[i]^=1<<j;N[j]^=1<<i;rem[j]+=1
     rem[i]=k
    yield from rec()

if __name__=='__main__':
 cases=((17,5,2,0),(18,6,1,0),(18,6,2,0),(18,6,0,0),(16,4,1,52),(17,5,1,96))
 for n,e,h,expected in cases:
  start=time.monotonic();total=sum(1 for _ in gen(n,e,h));assert total==expected,(n,e,h,total)
  print('sites',n,'excess',e,'hats',h,'labeled completions',total,'seconds',round(time.monotonic()-start,2),flush=True)
