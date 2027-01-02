from itertools import combinations
from pathlib import Path
from functools import lru_cache
from collections import Counter
import json,sys,time,runpy
UP=Path(sys.argv[1])/'verify.py' if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2027-01-02-rank40-fano-twenty-nine'/'verify.py'
o=runpy.run_path(str(UP));old=o['a'];P=range(7);N=range(7,14)
def ed(i,j):
 if i>=7:i,j=j,i
 return i<7<=j and ((i+1)&(j-6)).bit_count()%2==1
def mask(v):return sum(1<<i for i in v)
def ii(h):return [i for i in range(14)if h>>i&1]
def build():
 opts={1:[],2:[],4:old}
 for x in range(14):
  for b in combinations((set(P if x<7 else N)-{x}),3):opts[1].append(((1<<x)if x<7 else 0,(1<<x)if x>=7 else 0,mask(b)))
 for x in P:
  for y in N:
   if ed(x,y):
    for u in P:
     for v in N:
      if x!=u and y!=v and not(ed(u,y)or ed(x,v)or ed(u,v)):opts[2].append((1<<x,1<<y,(1<<u)|(1<<v)))
 return opts
opts=build()
def ok(k,a,l,b,x):
 if k==l==4 and not o['ok'](a,b,x):return False
 p,n,h=opts[k][a];q,m,c=opts[l][b]
 if x<0:q,m=m,q
 if p&m or n&q:return False
 if (h&c).bit_count()>{1:3,2:2,4:5}[abs(x)]:return False
 if abs(x)==1:
  for p0,p1,q0,q1 in ((p,n,q,m),(n,p,m,q)):
   if (p0&q0).bit_count()<=1 and not((p1&q1)|(p1&c)|(q1&h)):return True
  return False
 if (p&q).bit_count()>abs(x)//2 or (n&m).bit_count()>abs(x)//2:return False
 if any((v&b0).bit_count()>1 for v,b0 in [(p,c),(n,c),(q,h),(m,h)]):return False
 if abs(x)in(2,4) and any(not ed(i,j)for i in ii(p&q)for j in ii(n&m)):return False
 return True
@lru_cache(None)
def row(k,a,l,x):return sum(1<<b for b in range(len(opts[l])) if ok(k,a,l,b,x))
def solve(M,root,pin=True,budget=100000):
 n=len(M);a=[i for i in range(n)if i!=root];cs=[abs(M[root][i]) for i in a];s=[1 if M[root][i]>0 else -1 for i in a]
 m=[[M[i][j]*s[h]*s[k]for k,j in enumerate(a)]for h,i in enumerate(a)]
 assert set(cs)<={1,2,4}
 domain=[(1<<len(opts[k]))-1 for k in cs];strong=cs.index(4)if 4 in cs else None
 if pin and strong is not None:domain[strong]=1
 calls=0
 def rec(left,d):
  nonlocal calls
  calls+=1
  if calls>budget:return None
  if not left:return True
  ix=min(left,key=lambda i:(d[i].bit_count(),-cs[i],i))
  dd=d[ix];r=left-{ix}
  while dd:
   b=dd&-dd;dd-=b;j=b.bit_length()-1;t=d.copy()
   for h in r:
    t[h]&=row(cs[ix],j,cs[h],m[ix][h])
    if not t[h]:break
   else:
    z=rec(r,t)
    if z is not False:return z
  return False
 return rec(set(range(len(cs))),domain),calls
