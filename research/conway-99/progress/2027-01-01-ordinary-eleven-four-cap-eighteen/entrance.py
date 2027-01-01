from itertools import product,combinations_with_replacement
from math import comb
from collections import Counter
def compositions(t,n):
 if n==1:yield (t,);return
 for i in range(t+1):
  for q in compositions(t-i,n-1):yield(i,)+q
def tips(k,j):
 un=k-2*j;L=lambda x:comb(x,2)-max(0,x-(k-j-1))
 for e in range(2):
  if(e and not j)or(not e and not un):continue
  n0=(k-2-e)//2
  for c in range(2,k-e):
   for h in compositions(c,n0):
    ls=[l for l,w in enumerate(h,1)for _ in range(w)]
    if sum(2*l>k-3-e for l in ls)>un-(not e):continue
    for b in range(k-e-c):
     g=k-1-e-c-b;t=b+sum(ls)
     if t%3:continue
     a=t//3
     if not a or b>a or 3*a>L(c+b)or 3*a-2*b>L(c):continue
     X=[max(0,2*l+1-c,l-a+b) for l in ls]
     if any(x>min(l,b)for x,l in zip(X,ls)):continue
     f=sorted(max(0,2*l+2-c-x)for x,l in zip(X,ls)if 2*l+2-c<=min(l,b));u=2*max(0,c-k+j+1)
     if len(f)<u or sum(X)+sum(f[:u])>2*b:continue
     yield (e,g,a,b,c,h)
def cone(k,j):
 P=[]; N=[];T=list(tips(k,j));old={};ks=set();un=k-2*j
 import runpy
 opts=runpy.run_path(str(__import__('pathlib').Path(__file__).resolve().parent/'linkmult.py'))['options']
 for e,g,a,b,c,h in T:
  ty=(e,c,a==b);ks.add(ty);L=[n for n,f in enumerate(h,1)for _ in range(f)]
  for X in opts(c,b,h):
   z={'cnt':1,'e':e,'a':a,'b':b,'g':g,'O':min(b,13-k+e),(ty,'n'):a-b}
   lam=Counter(zip(L,X))
   for key,w in lam.items():z[ty,*key]=w;old[ty,*key]=1
   P.append(z);N.append(0)
 nvert=len(P)
 for t,u in combinations_with_replacement(sorted(ks),2):
  e,c,d=t;ee,cc,dd=u
  if not e and not ee and un<2:continue
  for n in range(1,(k-2-e-ee)//2+1):
   
   for x in range(max(0,2*n+1-c,n if d else 0),n+1):
    for y in range(max(0,2*n+1-cc,n if dd else 0),n-x+1):
     if not old.get((t,n,x))or not old.get((u,n,y)):continue
     z=Counter();r=n-x-y
     for w,p in ((t,x),(u,y)):z[w,n,p]-=1;z[w,'n']-=r
     z['edges']=1
     if not e and not ee:z['uu']=1
     P.append(dict(z));N.append(comb(n,2))
 return P,N,nvert
