#!/usr/bin/env python3
"""Exact checks of the uniform signed cubic inverse reduction."""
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


from math import lcm
from random import Random
rt=Q2(F(0),F(1))
z0=1+rt

def absq(x): return x if x>=0 else -x
def cap_g(z): return 1/(z-2/(z+1))

def cable_g(z):
    d,p=q(1),q(0)
    for j in range(7):
        d,p=(z-(-1 if j%2==0 else 1))*d-p,d
    a=z-2*p/d
    b=2/d
    assert a>b and b>0
    return a/(a*a-b*b),b/(a*a-b*b)

cb=cap_g(z0)
aa,bb=cable_g(z0)
assert cb==Q2(F(1,7),F(2,7))
assert aa==Q2(F(113,1054),F(390,1054))
assert bb==Q2(F(-11,1054),F(18,1054))
assert F(54,100)<cb<F(56,100)
assert F(62,100)<aa<F(64,100)
assert F(1,100)<bb<F(2,100)

def cap_edges():
    out=[(i,j,-1 if (i,j)==(2,5) else 1)
         for i in range(3) for j in range(3,6) if (i,j)!=(0,3)]
    out += [(0,6,1),(6,3,-1)]
    out += [(7,8,1),(7,9,1),(8,9,-1),(8,10,1),(9,10,-1),(10,6,1)]
    return out

def cable_edges():
    E=[]
    for i in range(7):
        E.append((2*i,2*i+1,-1 if i%2==0 else 1))
        if i:
            for a in (0,1): E.append((2*i-2+a,2*i+a,1))
    E += [(14,0,1),(14,1,1),(15,12,1),(15,13,1)]
    return E

def sparse_inv(A,z,last,order,ret_mins=False):
    G=[{j:q(-s) for j,s in adj.items()} for adj in A]
    for i in range(len(A)): G[i][i]=q(z)
    gone=set()
    d=q(1)
    mins=[]
    for j in order:
        assert j!=last and j not in gone
        p=G[j][j]
        assert p>0
        d*=p;mins.append(d)
        neighbors=[k for k,a in G[j].items() if k!=j and k not in gone and a.sign()]
        for m,i in enumerate(neighbors):
            for k in neighbors[m:]:
                zz=G[i].get(k,q(0))-G[i][j]*G[j][k]/p
                G[i][k]=G[k][i]=zz
        gone.add(j)
    assert G[last][last]>0 and len(gone)==len(A)-1
    mins.append(d*G[last][last])
    return (1/G[last][last],mins) if ret_mins else 1/G[last][last]

def adjacency(N,E):
    A=[{} for _ in range(N)]
    for u,v,s in E:
        assert u!=v and v not in A[u] and s in (-1,1)
        A[u][v]=A[v][u]=s
    return A

B=adjacency(7,cap_edges()[:10])
g,mins=sparse_inv(B,z0,6,range(6),True)
assert g==Q2(F(21,17),F(-5,17))
assert mins==[Q2(F(x),F(y)) for x,y in [(1,1),(3,2),(7,5),(11,8),(8,6),(7,6),(9,7)]]
assert sparse_inv(adjacency(11,cap_edges()),z0,7,list(range(7))+[8,9,10])==cb
assert sparse_inv(adjacency(16,cable_edges()),z0,14,list(range(14))+[15])==aa

def half_green(z,T,sgn):
    w=1 if T%2==0 else rt
    h=z-sgn*w
    assert h>0
    for t in range(T-1,-1,-1):
        h=(z-2*cap_g(z) if t==0 else z)-(1 if t%2==0 else 2)/h
        assert h>0
    return h.inverse()

def value(z,d,f,R):
    a,b=cable_g(z)
    c=cap_g(z)
    y=f*R
    xp=d+y
    xm=d-y
    return (xp/(1-(a-c+b)*xp)+xm/(1-(a-c-b)*xm))/2

rng=Random(105667)
graph_test=0
vertices=0
for n,T in [(1,2),(1,4),(2,2),(2,3),(1,5),(2,4)]:
    D=1<<n
    gates=[(j%n,[rng.randrange(-1,2,2) for x in range(D)]) for j in range(T)]
    def l(t,x): return 2*(t*D+x)
    def r(t,x): return l(t,x)+1
    count=2*(T+1)*D
    E=[(l(t,x),r(t,x),1) for t in range(T+1) for x in range(D)]
    M=[q(1)]+[q(0)]*(D-1)
    for t,(bit,ph) in enumerate(gates):
        p=[q(0)]*D
        for x in range(D):
            for y in (x,x^(1<<bit)):
                s=ph[x]*(-1 if x&y&(1<<bit) else 1)
                E.append((r(t,x),l(t+1,y),s))
                p[y]+=s*(rt/2)*M[x]
        M=p
    amp=M[0]
    # Use even/odd correction sign chosen to let the toy source include negative amplitudes
    # as well; the exact inverse identity works for all amplitudes in [-1,1].
    assert -1<=amp<=1
    marked=l(0,0),r(T,0)
    core_count=count
    for e in [l(0,x) for x in range(D)]+[r(T,x) for x in range(D)]:
        for _ in range(1 if e in marked else 2):
            E += [(count+i,count+j,s) for i,j,s in cap_edges()]
            E.append((e,count+7,1))
            count+=11
    E += [(count+i,count+j,s) for i,j,s in cable_edges()]
    E += [(marked[0],count+14,1),(marked[1],count+15,1)]
    count+=16
    A=adjacency(count,E)
    assert all(len(x)==3 for x in A)
    seen={0};todo=[0]
    while todo:
        for y in A[todo.pop()]:
            if y not in seen: seen.add(y);todo.append(y)
    assert len(seen)==count
    gg=sparse_inv(A,z0,marked[0],
         list(range(core_count,count))+[i for i in range(core_count) if i!=marked[0]])
    a,b=half_green(z0,T,1),half_green(z0,T,-1)
    assert gg==value(z0,(a+b)/2,(a-b)/2,amp)
    graph_test+=1;vertices+=count

# With T even, the compact half-chain has rational continuants at rational z.
# A common numerator scale avoids repeated gcd work in its positivity tests.
def half_rat(z,T,sgn,probe=False,rootdrop=False,check=False):
    z=F(z)
    c=1/(z-2/(z+1))
    starts=[z-2*c-(F(1,4) if probe else 0)]
    ends=z-sgn
    D=lcm(z.denominator,ends.denominator,starts[0].denominator)
    Z=int(z*D)
    d,p=1,0
    for j in range(T+1):
        entry=int(ends*D) if j==T else Z if j else int(starts[0]*D)
        off=0 if j==0 else (1 if j%2 else 2)*D*D
        d,p=entry*d-off*p,d
        if d<=0: return None
    if probe or check: return True
    e,p=1,0
    for j in range(1,T+1):
        entry=int(ends*D) if j==T else Z
        off=0 if j==1 else (1 if j%2 else 2)*D*D
        e,p=entry*e-off*p,e
    return F(D*e,d)

calibrated=constant_checks=0
for T in (16,32,64,128,256):
    lo,hi=F(239,100),F(243,100)
    assert half_rat(lo,T,1,probe=True) is None
    assert half_rat(hi,T,1,probe=True)
    for _ in range(44):
        z=(lo+hi)/2
        if half_rat(z,T,1,probe=True):
            hi=z
        else:
            lo=z
    z=hi
    g0,g1=half_rat(z,T,1),half_rat(z,T,-1)
    assert F(399,100)<g0<=4 and g1>0
    assert half_rat(z-F(1,1000*(T+1)**3),T,1,check=True)
    assert z0-z>0
    calibrated+=1
    if T>=64:
        assert g1 < F(33,10)
        d,f=(g0+g1)/2,(g0-g1)/2
        assert f>F(1,3)
        f0=value(z,d,f,F(1,3))
        h=value(z,d,f,F(1,2))
        f1=value(z,d,f,F(2,3))
        assert f0+F(1,1800)<h<f1-F(1,1800)
        constant_checks+=1

print("PASS cap determinants and exact two-port cable constants")
print("PASS physical cubic inverse identities",graph_test,vertices)
print("PASS scalar shift calibrations and constant-gap examples",calibrated,constant_checks)
