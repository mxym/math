#!/usr/bin/env python3
from itertools import product, permutations
from math import isqrt, gcd
Q=[(1,30,197,-420),(1,2,-251,630),(1,2,-251,-448),(1,2,-251,-546),(1,2,-251,-742)]
def val(c,t):
 a=0
 for b in c:a=a*t+b
 return a
def inner(A,x,y):return sum(v*a*b for row,a in zip(A,x)for v,b in zip(row,y))
def tern(D):
 keep=set()
 for a,b,c in product(range(4,14,2),repeat=3):
  if not a<=b<=c or a*b*c>2*D:continue
  for f,e,g in product(range(-a//2,a//2+1),range(-a//2,a//2+1),range(-b//2,b//2+1)):
   if a*b*c+2*f*e*g-a*g*g-b*e*e-c*f*f!=D:continue
   M=[[a,f,e],[f,b,g],[e,g,c]]
   bounds=[isqrt(4*d//D)for d in [b*c-g*g,a*c-e*e,a*b-f*f]]
   X=[u for u in product(*(range(-z,z+1)for z in bounds))if u>(0,0,0) and inner(M,u,u)<=4]
   if any(inner(M,u,u)<4 for u in X)or any(abs(inner(M,u,v))>1 for u in X for v in X if u!=v):continue
   keep.add(min(tuple(M[p[i]][p[j]]*s[i]*s[j] for i in range(3)for j in range(i,3))for p in permutations(range(3))for s in product((-1,1),repeat=3)))
 return keep
J={d:tern(d)for d in (60,90,64,78,106)}
assert [len(J[d])for d in (60,90,64,78,106)]==[1,4,2,0,3]
assert J[60]=={(4,-1,0,4,0,4)} and not any(x%2 for a in J[64]for x in a)
assert 73920==176*15*28==165*64*7 and 176==16*11
pows={p:[i for i in range(1,7) if (7*pow(4,-1,p)*2**i)%p in {x*x%p for x in range(1,p)}]for p in (3,5)}
assert pows=={3:[2,4,6],5:[1,3,5]}
def gau(H):
 z=[0,0];g=[(1,0),(0,1),(-1,0),(0,-1)]
 for l in product((0,1),repeat=len(H)):
  a,b=g[inner(H,l,l)%4];z[0]+=a;z[1]+=b
 return tuple(z)
def angle(z):return [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)].index(tuple((n>0)-(n<0)for n in z))
def phase(c):
 # Characteristic polynomial after splitting off the simple even root mod 4.
 rr=[i for i in (0,2)if val(c,i)%4==0];assert len(rr)==1
 x=rr[0];s=(c[1]+x)%4;d=(c[2]+x*s)%4; assert (c[3]+d*x)%4==0
 eps=[e for e in (1,-1)if val(c,e)%3==0]
 sign=1 if c[3]>0 else -1;out=set();nb=0
 for a,b,g in product((0,2),(1,3),(0,2)):
  den=pow(a*g-b*b,-1,4)
  for A,B,G in product(range(4),repeat=3):
   n=A*G-B*B
   if n%2==0 or (den*n-d)%4 or (den*(g*A+a*G-2*b*B)+s)%4:continue
   nb+=1
   # det H=sign/3, so scalar H0 is sign*3*(det H1)^-1=sign*3*n mod4.
   H0=[[sign*3*n%4]]
   u=angle(gau(H0))+angle(gau([[A,B],[B,G]]))
   for e in eps:out.add((u+2+4*(e==1))%8)
 return out,nb
assert [(phase(c)[0])for c in [Q[1],Q[4]]]==[{3},{5}]
for c,intervals,sign in [(Q[1],[(-18,-17),(2,3),(13,14)],-1),(Q[4],[(-16,-15),(-3,-2),(16,17)],1)]:
 assert all(val(c,a)*val(c,b)<0 for a,b in intervals)
 actual=sum(1 if a*(a*a-49)>0 else -1 for a,b in intervals)
 assert actual==sign and actual%8 not in phase(c)[0]
 print('Q constant, raw binary pairs, permitted signature mod 8, actual:',c[-1],phase(c)[1],phase(c)[0],actual%8)
print('PASS five cubics excluded: eigenline 3/5, ternary Gram 78, Smith 64, two determinant-three phases.')
