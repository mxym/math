"""Complete affine five/four-star catalogue; companion to cover.cpp."""
from pathlib import Path
from itertools import product,combinations,permutations
import runpy,hashlib
def make(up,path,extra3=False):
 q=up/'verify.py'
 assert hashlib.sha256(q.read_bytes()).hexdigest()=='c0dde6dd721d026d9948a4bdbd90e95ede9bea0a611894a316f4f0181f7b7a0b'
 ns=runpy.run_path(str(q));D,K,test=map(ns.__getitem__,('D','key','test'))
 S=[(0,)];charts={}
 for k,expected in [(2,4),(3,12),(4,22),(5,11)]:
  new={K(p+(x,))for p in S for x in range(1,49)if x not in p and all(D(i,x)not in(1,6)for i in p)}
  S=[p for p in sorted(new)if test(list(p))];assert len(S)==expected;charts[k]=S
 raw=charts[5]+charts[4]
 T=set()
 for z in raw+(charts[3]if extra3 else[]):
  for a,b in product(range(7),repeat=2):
   if (a*a+b*b)%7!=1:continue
   for d in (1,-1):
    L=[(a*(i//7)-b*d*(i%7),b*(i//7)+a*d*(i%7))for i in z]
    for i,j in product(range(7),repeat=2):
     T.add(tuple(sorted((x+i)%7*7+(y+j)%7 for x,y in L)))
 assert len(T)==(21364 if extra3 else 16268)
 f0=(1,0,0,0)
 v=[f0]+[(-(i*i+j*j)%7,4,i,j)for i,j in product(range(7),repeat=2)]
 W=[tuple(y*a%7 for y in x)for a in(1,2,3)for x in v];idx={w:i for i,w in enumerate(W)}|{tuple(-t%7 for t in w):i for i,w in enumerate(W)}
 def md(x,y):return(x[0]*y[1]+x[1]*y[0]+x[2]*y[2]+x[3]*y[3])%7
 R=[[md(x,y)for y in W]for x in W]
 U=list(product(range(7),repeat=4))
 def fields(L):
  L=list(L);assert len(set(L))==len(L)
  return tuple(sum(1<<(j%50)for j in L if j//50==t)for t in range(3))
 with path.open('w')as out:
  def row(*s):print(*s,file=out)
  for r in R:row(*fields(i for i,k in enumerate(r)if k in(3,4)))
  for r in R:row(*r)
  for k in (3,4,5):
   codes=set()
   for z in charts[k]:
    for p in permutations(z):
     n=0
     for i in range(k):
      for j in range(i):n=n*7+R[p[i]+1][p[j]+1]
     codes.add(n)
   row(len(codes),*sorted(codes))
  row(len(raw))
  for j,f in enumerate(W):
   if j==0 or j>=50:row(0);continue
   w=next(x for x in idx if md(x,f)==1)
   s=next(x for x in U if md(x,f)==md(x,w)==0 and md(x,x)==1)
   t=next(x for x in U if md(x,f)==md(x,w)==md(x,s)==0 and md(x,x)==1)
   dest=[idx[tuple((-(a*a+b*b)*h+4*z+a*m+b*n)%7 for h,z,m,n in zip(f,w,s,t))]for a,b in product(range(7),repeat=2)]
   assert set(dest)=={i for i,k in enumerate(R[j])if k in(3,4)}
   i0=dest.index(0)
   outstars=sorted(fields(dest[i]for i in z)for z in T if i0 in z)
   row(len(outstars))
   for x in outstars:row(*x)
  for st in raw:row(len(st),*(j+1 for j in st))
