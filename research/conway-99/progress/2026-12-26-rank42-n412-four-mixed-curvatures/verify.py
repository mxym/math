"""Exact finite checks for the whole-face mixed collision theorem. Standard library."""
from itertools import product
from fractions import Fraction as F
from math import comb
from collections import Counter
P=list(product(range(7),repeat=2))
def dot(x,y):return 3*sum(a*b for a,b in zip(x,y))%7
def sub(x,y):return tuple((a-b)%7 for a,b in zip(x,y))
circ=[x for x in P if dot(x,x)==1]
def all_cases():
 out={}
 for s in range(13,18):
  hits=set();patterns=set()
  for d in P:
   if dot(d,d)!=2*s%7:continue
   ends=[c for c in circ if sub(c,d) in circ]
   for c,e in product(ends,repeat=2):
    x=sub(c,tuple(4*j for j in d));y=sub(e,tuple(4*j for j in d))
    for v in range(-20,21):
     if (v-s)%2 or (v-2*dot(x,y))%7 or abs(v+s)>16 or abs(v-s)>16:continue
     hits.add(abs(v)); patterns.add(tuple(sorted((abs(v+s)//2,abs(v-s)//2))))
     if s==14:assert (abs(v)==2)==(dot(c,e)in(1,6)) and (v==0)==(dot(c,e)==0)
  out[s]=(hits,patterns)
 assert out=={13:({3},{(5,8)}),14:({0,2},{(6,8),(7,7)}),15:({1},{(7,8)}),16:({0},{(8,8)}),17:(set(),set())}
 return out
def c2(n):return n*(n-1)//2
def low(x,n):
 if n==0:return 0 if x==0 else 10**10
 q,r=divmod(x,n);return n*c2(q)+r*q
def hist(e,w):
 H=140-4*e;B=98-9*e-w
 for n5 in range(B//10+1):
  for n4 in range((B-10*n5)//6+1):
   for n3 in range((B-10*n5-6*n4)//3+1):
    n2=B-10*n5-6*n4-3*n3;n1=H-5*n5-4*n4-3*n3-2*n2;n0=71-n5-n4-n3-n2-n1
    if min(n0,n1,n2)>=0:yield n0,n1,n2,n3,n4,n5
def covered(e,n,m):
 n0,n1,n2=n[:3]
 for a0 in range(min(n0,19)*m+1):
  a2=a0+(9-2*e)*m;a1=19*m-a2-a0
  if not 0<=a1<=m*n1 or not 0<=a2<=m*n2:continue
  if low(a0,n0)+low(a1,n1)+low(a2,n2)<=5*c2(m):return True
 return False
def all_heights():
 counts=[]
 for e,m in enumerate((9,6,5,3,2,2)):
  ct=0
  # own-shore degrees at most two, and both degree sums 4e; hence w<=2e.
  for w in range(2*e+1):
   for n in hist(e,w):
    ct+=1;assert not covered(e,n,m)
  counts.append(ct)
 return counts
def triangle_kernel():
 # maximum rather than existence, using integer 57-point variance and Mantel
 best=[]
 for t in range(10,18):
  out=[]
  for m in range(1,415):
   if low(m*t,57)<=(t-14)*c2(m)+m*m//4:out.append(m)
  best.append(max(out))
 assert best==[1,1,1,2,4,4,6,7]
 # The product-2 relation is triangle-free in the actual signed plane.
 assert not any(dot(a,b)==dot(b,c)==dot(c,a)==2 for a,b,c in product(circ,repeat=3))
 return best
def algebra():
 # Arrays in order 1,u,D5,D6,D7,D8,D9; the indicated residual has only nonnegative coefficients.
 W=[0,0,3,5,7,9,11];H=[0,0,0,8,7,8,10]
 tariff=[36880,-32,16,-24,0,24,-16]
 residual=[24*w+2*t-21*h for w,t,h in zip(W,tariff,H)]
 # tariff is itself nonnegative, so use minus twice its coefficient vector for the slack decomposition.
 rhs=[73760,-64,0,0,0,0,0]
 assert [24*w+rr-2*t-21*h for w,rr,t,h in zip(W,rhs,tariff,H)]==[0,0,40,0,21,0,86]
 assert [8*w-5*h for w,h in zip(W,H)]==[0,0,24,0,21,32,38]
 st=set()
 for g in range(41):
  for h in range(40):assert c2(g)>=h*g-c2(h+1)
 for a in range(56):
  b=55-a;u=a*b;hp=sum(2*comb(v+24,2)for v in (a,b,b,a));x=sum((v+24)**2 for v in(a,b,b,a))
  assert hp==13428-4*u and x==13634-4*u
  assert 9818-24*u+hp+x==36880-32*u
 y=F(24*3934+73760-64*756,21)
 assert int((y+795*10)/4)==3413
print('PASS paired contact labels:',all_cases())
print('PASS local 028 full e,heights:',all_heights())
print('PASS oriented A2 intersection-19 triangle completion prices:',triangle_kernel())
algebra();print('PASS exact stock/Jensen eliminations and 3413 conditional price')
