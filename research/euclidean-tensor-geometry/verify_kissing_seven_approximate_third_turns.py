#!/usr/bin/env python3
"""Seven-dimensional independent third turns at max inner product 501/1000. Standard library only."""
from fractions import Fraction as Q
from math import isqrt
from itertools import combinations,combinations_with_replacement,product
if not __debug__:raise RuntimeError("Run without -O or -OO.")
D=32;S=100000
c1,c2=78,1507 # rigorous thousandth bounds for triple height coupling and scaled inner product
def coslo(j):
    # Angle j*pi/(3D), 0<=j<=D. cos decreases on this interval and
    # the alternating Taylor polynomial ending in degree 10 is a lower bound.
    if j==D:return S//2
    u=Q(355*j,113*3*D);term=tot=Q(1)
    for k in range(1,6):
        term*= -u*u/((2*k)*(2*k-1));tot+=term
    return (S*tot).__floor__()
COS=tuple(coslo(i)for i in range(D+1))
SQ=tuple(isqrt(i*S*S//D)for i in range(2*D+1))
def info(v,w):
    A,B,l,r=v
    if A+B>D:return None
    x,y=SQ[D+A],SQ[D+B];z=SQ[max(0,D-A-B-2*w)]
    ub=isqrt((D-A-B)*S*S//D)+1
    if 1000*(x*COS[l+w]+y*COS[r+w])>c2*S*S+c1*ub*S:return None
    return x,y,z
def compatible(v,u,w):
    x,y,z=info(v,w);X,Y,Z=info(u,w)
    def c(i):
        t=v[i]+u[i]
        return COS[min(D,t+2*w,2*D-t)]
    return 1000*(x*X*c(2)+y*Y*c(3)+z*Z*S)<=c2*S**3
w=D//4;boxes=[v for v in product(range(0,D,w),repeat=4)if info(v,w)!=None]
pairs=[(v,u)for v,u in combinations_with_replacement(boxes,2)if compatible(v,u,w)]
history=[len(pairs)]
while pairs and w>1:
    w//=2
    def child(u):
        q=[tuple(a+b for a,b in zip(u,ds))for ds in product((0,w),repeat=4)]
        return [v for v in q if info(v,w)!=None]
    subs={v:child(v)for pair in pairs for v in pair};new=[]
    for a,b in pairs:
        p=combinations_with_replacement(subs[a],2)if a==b else product(subs[a],subs[b])
        new.extend((v,u)for v,u in p if compatible(v,u,w))
    pairs=new;history.append(len(pairs))

assert history==[376,100,14,0]
print('Closed same-hemisphere shared-support boxes:',history)
# Exact coefficient arithmetic in the dimension-five normalized Gegenbauer basis.
def mul(a,b):
 r=[Q(0)]*(len(a)+len(b)-1)
 for i,v in enumerate(a):
  for j,w in enumerate(b):r[i+j]+=v*w
 return r
def poladd(x,y):
 return [(x[j]if j<len(x)else 0)+(y[j]if j<len(y)else 0)for j in range(max(len(x),len(y)))]
U=[[Q(1)],[Q(0),Q(1)]]
for k in range(1,6):
 U.append(poladd([0]+[Q(2*k+3,k+3)*a for a in U[-1]],[-Q(k,k+3)*a for a in U[-2]]))
t=Q(501,1000);f=[Q(1)]
for u in [1,Q(2,3),Q(2,3),Q(1,10),Q(1,10),-t]:f=mul(f,[u,1])
rr=f[:];coeff=[]
for k in reversed(range(7)):
 c=rr[k]/U[k][k];coeff.append(c)
 for j in range(k+1):rr[j]-=c*U[k][j]
assert not any(rr) and min(coeff)>0 and sum(f)/coeff[-1]==Q(105663250,2163333)<49
L=Q(1500,499);M=t*L
assert M<Q(1507,1000) and L-3<Q(61,10000) and (L-3)*(L-2)<Q(78,1000)**2
assert Q(3,2)*(1+Q(141,100))+1>3*M and Q(141,100)**2<2
# Rational trigonometric lower bounds for degrees <=60, with pi<355/113.
def lowcos(deg):
 a=Q(355*deg,113*180);z=s=Q(1)
 for k in range(1,6):z=-z*a*a/((2*k)*(2*k-1));s+=z
 return s
assert lowcos(59)>M+(L-3)-1
assert Q(1,2)+lowcos(1)>Q(14998,10000)
assert Q(355,113*180)<Q(18,1000)
bound=Q(317,100)
assert 2*(M+Q(78,1000))<bound and bound/Q(14998,10000)<Q(2114,1000)
h=Q(87,100);assert L-1-Q(1114,1000)**2>h*h and h*h>t*t*L
assert lowcos(18)+lowcos(42)>bound-Q(14998,10000)+Q(18,1000)
assert h*h+lowcos(36)>M
# For a one-axis point of unsigned height z, the lower bound is c*sqrt(1-z^2)+.87*z,
# concave on [0,1]. Endpoints at z=.53/.27 and .82 suffice.
rhs=Q(869,1000);assert t*t*L<rhs*rhs and 1-1/L<Q(82,100)**2
for c,z0 in [(Q(1,2),Q(53,100)),(lowcos(48),Q(27,100))]:
 for z in [z0,Q(82,100)]:
  assert rhs-h*z>=0 and c*c*(1-z*z)>(rhs-h*z)**2
a=Q(53,100);b=Q(27,100)
assert (1-a*a)*lowcos(30)>t and (1-a*a)*(1-b*b)*lowcos(30)**2>(t+a*b)**2
assert (1-b*b)*lowcos(40)-b*b>t
assert (Q(1,2)+Q(1,1501))/(1-Q(1,1501))==t
print('PASS: 5D LP, two-triple layers, single-axis counts, and variance transfer.')
