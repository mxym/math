from itertools import product
from fractions import Fraction as F
from math import ceil
def run():
 V=[v for v in product(range(7),repeat=4)if(sum(i*i for i in v)+2*v[3]**2)%7==2 and next((i for i in v if i),0)in (1,2,3)]
 n=len(V);assert n==175
 dot=lambda x,y:(sum(a*b for a,b in zip(x,y))+2*x[3]*y[3])%7
 P=[[dot(v,w)for w in V]for v in V]
 make=lambda t,d:[[d if i==j else t[x] for j,x in enumerate(r)]for i,r in enumerate(P)]
 C=make((0,1,2,-4,4,-2,-1),16)
 N=make((0,-4,-1,2,-2,1,4),20)
 Q=make((0,2,-1,0,0,1,-2),6) # 42E
 I=make([0]*7,1)
 def mm(A,B):
  cols=list(zip(*B));return [[sum(map(int.__mul__,r,t))for t in cols]for r in A]
 def plus(A,B,s):
  return [[x+s*y for x,y in zip(a,b)]for a,b in zip(A,B)]
 def zero(A):return all(not any(x)for x in A)
 assert zero(plus(mm(C,N),I,392))
 assert zero(plus(mm(Q,Q),Q,-42))
 assert zero(mm(plus(C,I,-14),Q))
 Z=[[x*y for x,y in zip(a,b)]for a,b in zip(Q,N)] # 42Z
 assert set(map(sum,Z))=={-168}
 J=[[1]*n for i in I]; # on constant eigenvector replace -168 by 7 = -168+175; use projected spectral polynomial below, no division
 T=mm(mm(plus(Z,I,-126),plus(Z,I,-56)),plus(Z,I,-182))
 assert all(len(set(row))==1 for row in T) # columns off constant vanish; T symmetric
 base=[];pairs=[]
 for r in range(1,76):
  u=n-r;p0=13*F(u,3)-F(u*u,21);assert (p0>=-28*(75-r))==(r<=73)
  for D in range(r,r+45):
   for t in range(min(r,D-r)+1):
    if bool(t)!=bool(D-r):continue
    s=r-t;g=44-D+r
    if 256*s>g*(336+6*s):continue
    # Same positive coefficient on all t repeated axes, none on the s singletons.
    w=F(u,259-t);assert 0<w<1
    q=F(13*u,3)+F(37*t,3)*w*w-F(1,21)*(u+t*w)**2
    if q>=-28*(75-r):pairs.append((D,r,t))
 assert max(x[0] for x in pairs)==94
 at=sorted((r,t)for D,r,t in pairs if D==94)
 assert at==[(69,25)]+[(70,t)for t in range(21,25)]+[(71,t)for t in range(17,22)]
 print('PASS N=-392C^-1, rank-25 orthogonal projector, constant and nonconstant spectrum; r<=73, D<=94; D94 necessary (r,t):',at)
if __name__=='__main__':
 if not __debug__:raise ValueError('requires assertions')
 run()
