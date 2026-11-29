#!/usr/bin/env python3
"""Exact Q(sqrt(2)) checks of the variable-gap cubic cap estimates."""
from fractions import Fraction as F
from dataclasses import dataclass

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")

@dataclass(frozen=True)
class Q2:
    a: F=F(0)
    c: F=F(0)
    def __add__(x,y):
        y=q(y)
        return Q2(x.a+y.a,x.c+y.c)
    __radd__=__add__
    def __neg__(x): return Q2(-x.a,-x.c)
    def __sub__(x,y): return x+-q(y)
    def __rsub__(x,y): return q(y)+-x
    def __mul__(x,y):
        y=q(y)
        return Q2(x.a*y.a+2*x.c*y.c,x.c*y.a+x.a*y.c)
    __rmul__=__mul__
    def inverse(x):
        s=x.a*x.a-2*x.c*x.c
        return Q2(x.a/s,-x.c/s)
    def __truediv__(x,y): return x*q(y).inverse()
    def __rtruediv__(x,y): return q(y)*x.inverse()
    def sign(x):
        a,c=x.a,x.c
        if a>=0 and c>=0: return int(a>0 or c>0)
        if a<=0 and c<=0: return -int(a<0 or c<0)
        return (1 if a>0 else -1)*(1 if a*a>2*c*c else -1)
    def __lt__(x,y): return (x-y).sign()<0
    def __le__(x,y): return (x-y).sign()<=0
    def __gt__(x,y): return (x-y).sign()>0
    def __ge__(x,y): return (x-y).sign()>=0

def q(x): return x if isinstance(x,Q2) else Q2(F(x))
rt=Q2(F(0),F(1))
b=2*rt

def floor2(x):
    a,d=0,1
    assert x>=0
    while q(d)<=x: d*=2
    while d-a>1:
        c=(a+d)//2
        if q(c)<=x: a=c
        else: d=c
    return a

def g(z,L,sgn):
    h=1/(z-sgn)
    for _ in range(L-1): h=1/(z-h)
    return h

def grad_down(z,R,L,s):
    d=[1/(z-s-g(z,L,s))]
    for _ in range(R-1): d.append(1/(z-2*d[-1]))
    return d

def rooted_inverse(z,R,L,s,j):
    d=grad_down(z,R,L,s)
    if not j: return 1/(z-3*d[R-1])
    u=1/(z-2*d[R-1])
    for k in range(1,j): u=1/(z-u-d[R-k-1])
    return 1/(z-u-2*d[R-j-1])


def scaled_det(z,n,first_bond,check=False):
    from math import lcm
    D=lcm(z.a.denominator,z.c.denominator)
    Z=int(z.a*D),int(z.c*D)
    V,W=(1,0),(0,0)
    for k in range(1,n+1):
        a,b=Z
        x,y=V
        g=(first_bond if k==2 else 2)*D*D
        V,W=(a*x+2*b*y-g*W[0],a*y+b*x-g*W[1]),V
        if check:
            aa,bb=V
            assert (aa>=0 and bb>=0 and (aa!=0 or bb!=0)) or (aa>0 and bb<0 and aa*aa>2*bb*bb) or (aa<0 and bb>0 and 2*bb*bb>aa*aa)
    return Q2(F(V[0]),F(V[1])),Q2(F(W[0]),F(W[1])),D

def fast_schur(z,R,L,s,ang=False,check=False):
    d,e,D=scaled_det(z,R-1 if ang else R,2 if ang else 3,check)
    assert d>0
    return ((z-s-g(z,L,s))*d-2*D*e)/d

def fast_sign(z,R,L,s):
    d,e,D=scaled_det(z,R,3)
    return ((z-s-g(z,L,s))*d-2*D*e).sign()

def determinants(z,n):
    p=[q(1),z]
    for j in range(2,n+1):
        p.append(z*p[-1]-(3 if j==2 else 2)*p[-2])
    return p[:n+1]

def tree_kernel(x,z,n):
    a,b=determinants(x,n),determinants(z,n)
    return sum(a[j]*b[j]/(1 if j==0 else 3*2**(j-1)) for j in range(n+1))

separations=identities=shifts=0
for L in (1,2,3):
    nu=rt/(g(b,L,1)-(rt-1))
    R=floor2(nu)-4
    M=R+3
    low=b-F(24,M**3)
    high=b-F(1,M**3)
    assert fast_sign(low,R,L,1)<0 and fast_sign(high,R,L,1)>0
    for _ in range(29):
        z=(low+high)/2
        if fast_sign(z,R,L,1)>0:
            high=z
        else:
            low=z
    assert high-low< F(1,2**20*M**3)
    below=low-F(1,10*M**3)
    assert fast_schur(below,R,L,1,ang=True,check=True)>0
    assert fast_schur(below,R,L,-1,check=True)>0 and below>2
    separations+=1
    for z in (b,low,high,below):
        dd,ee,scl=scaled_det(z,R-1,2)
        D,E=dd/scl**(R-1),ee/scl**(R-2)
        gamma=3/z
        offsq=2**(R-2)/(D*D)
        detden=1-gamma*E/D
        assert detden>0
        delta=2*gamma*offsq/detden
        assert fast_schur(z,R,L,1,ang=True)-fast_schur(z,R,L,1)==delta
        assert delta>F(1,M**2)
        identities+=1
    j=R//2
    m=max(1,R//5)
    for ell in (5,10,15):
        step=F(1,M**3*2**ell)
        z=high+step
        assert z>high and z<b
        Pz=tree_kernel(z,z,m)
        P0=tree_kernel(low,z,m)
        P1=tree_kernel(high,z,m)
        assert 0<P0<=P1<=Pz
        assert F(M**3,20000)<Pz<5*M**3
        if L==3:
            continue
        go=(rooted_inverse(z,R,L,1,0)+rooted_inverse(z,R,L,-1,0))/2
        gv=(rooted_inverse(z,R,L,1,j)+rooted_inverse(z,R,L,-1,j))/2
        assert F(1,10)<(go-gv)*step*M**3<50
        shifts+=1

print("PASS spectral isolations, exact root/angle identities, variable shifts",
      separations,identities,shifts)
