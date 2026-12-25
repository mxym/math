from itertools import combinations_with_replacement,product
from fractions import Fraction as F
from functools import lru_cache
def minimum(n,s):
 q,r=divmod(s,n);return n*q*q+(2*q+1)*r
@lru_cache(None)
def cap(j,z):
 if j==13:return 22
 if j==14:return 8
 if j==15:return 4
 if j==12:z=min(z,8)
 if j==16:return 1
 assert 7<=j<=14
 S=220-4*j;Q=880-18*j-minimum(44,4*j)
 return min((330-4*j+z)//6,(440-3*S+Q+4*z)//12)
@lru_cache(None)
def tri(a,b,c):
 if max(a,b,c)*2>=a+b+c:return F(max(a,b,c),4)
 den=2*(a*b+b*c+a*c)-a*a-b*b-c*c
 return F(a*b*c,den)
def search(d):
 best=F(0);rec=None
 for J in combinations_with_replacement(range(7,17),3):
  Z=[(0,0,0)] if sum(J)>=33 else []
  if d and sum(J)>=33:
   Z+= [(14,0,0),(0,14,0),(0,0,14)]
   if sum(J)>=36:Z+=[(14-a,14-b,a+b)for a in range(15)for b in range(15-a)]
  for z in Z:
   w=tuple(cap(j,x)for j,x in zip(J,z));m=tri(*w)
   if m>best:best=m;rec=(J,z,w)
 return best,rec

from functools import lru_cache
from itertools import product,combinations_with_replacement
P=((1,4),(2,3),(2,4),(3,3),(3,4),(4,4))
def sq(n,s):
 if n<0 or s<0 or s>6*n:return 10**6
 if n==0:return 0
 q,r=divmod(s,n);return q*q*n+(2*q+1)*r
@lru_cache(None)
def cand(j,a,b,D,slots=None):
 S=220-4*j;Q=880-18*j-sq(44,4*j)
 S-=sum(a)+sum(b);Q-=sum(k*k for k in a+b)
 for F in product((0,1),repeat=4):
  ha,hb=F[:2],F[2:];t=sum(F);c=15+t-D//2
  if D%2 or not 0<=c<=13:continue
  n=(c,13-c-sum(hb),13-c-sum(ha));o=51-sum(n)
  if min(n+(o,))<0:continue
  z1=44+sum(a)-2*j-sum(v*p for v,p in zip(b,hb))
  z2=44+sum(b)-2*j-sum(v*p for v,p in zip(a,ha))
  for h in range(min(4*c,z1,z2)+1):
   s=(h,z1-h,z2-h);outer=S-sum(s)
   if any(sv>4*nv for sv,nv in zip(s,n)):continue
   if sum(sq(nn,ss)for nn,ss in zip(n+(o,),s+(outer,)))>Q:continue
   if slots is not None and t not in slots:continue
   return F,c,h
 return None

from math import comb
def radius(j):
 S=220-4*j;Q=880-18*j-minimum(44,4*j)
 return 15-F(121,55)-F((55*(2*j-44)+11*S)**2,55*(55*Q-S*S))
def beta(s,n):
 q,r=divmod(s,n);return n*comb(q,2)+r*q
def can(m,R,f):
 allpairs=comb(m,2)
 for e in range(m*m//4+1):
  for z in range(allpairs-e+1):
   if beta(2*e,m)<=allpairs+2*z and 20*allpairs-4*e-6*f+6*z<=m*m*R:return True
 return False
def check():
 R=[radius(j) for j in (12,13,14,15)]
 assert R==[F(2372,241),F(16130,1783),F(6500,811),F(9586,1445)]
 assert [int(8/(F(23,2)-r))for r in R]==[4,3,2,1]
 assert 4*R[2]<34 and 4*R[1]<42
 for a,b in combinations_with_replacement(P,2):
  for D in [30,32]:assert cand(14,a,b,D) is None
 assert F(52,26-12)<4
 for m,r,f in [(23,R[1],3),(21,R[1],0),(9,R[2],1),(5,R[3],1)]:
  assert not can(m,r,f)
 assert [search(0),search(1)]==[(F(1936,129),((9,12,12),(0,0,0),(47,44,44))),(F(47,3),((12,12,12),(12,8,8),(47,47,47)))]
 for n,v in [(334,[1674204,1747710]),(223,[746320,779087])]:
  assert [int(search(d)[0]*n*n)for d in (0,1)]==v;print(n,v)
 print("PASS common-sphere budgets; j12 Fano edges 4, j13 all 22 / no disjoint Fano 20, j14 all 8, j15 all 4; weighted whole-graph price.")
if __name__=='__main__':check()
