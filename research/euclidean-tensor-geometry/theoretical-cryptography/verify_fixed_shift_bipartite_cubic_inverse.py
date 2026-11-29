#!/usr/bin/env python3
"""Certified rational interval checks of fixed-shift clock/cap calibration."""
from fractions import Fraction as F
from math import isqrt,lcm

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")

def sqrt_bounds(x,B=150):
    D=1<<B
    n=isqrt((x.numerator*D*D)//x.denominator)
    return F(n,D),F(n+1,D)

def c0(z): return z/(z*z-2)
def seed(z):
    p=1/(z-2*c0(z))
    return 1/(z-2*p)
def tb(z,B=150):
    A=z-c0(z)
    u,v=sqrt_bounds(A*A-4,B)
    return (A-v)/2,(A-u)/2

def f_region(z,B=150):
    a,b=tb(z,B)
    return z*(z-b)-3,z*(z-a)-3

def d(z,L):
    u=seed(z)
    for _ in range(L):
        u=1/(z-c0(z)-u)
    return u

def source(z,L): return z*(z-d(z,L))-3

low,hi=F(268,100),F(269,100)
s0lo,s0hi=[1+a for a in sqrt_bounds(F(2))]
tlo,thi=tb(hi)[0],tb(low)[1]
assert F(659,1000)<tlo<thi<F(670,1000)
assert F(672,1000)<seed(hi)<seed(low)<F(684,1000)
assert f_region(low)[1]<s0lo and f_region(hi)[0]>s0hi
for _ in range(105):
    mid=(low+hi)/2
    a,b=f_region(mid)
    if b<s0lo: low=mid
    else:
        assert a>s0hi
        hi=mid
assert hi-low<F(1,1<<100)

def half_rat(z,T,sgn,probe=False,rootdrop=False,check=False):
    z=F(z)
    c=1/(z-2/(z+1))
    starts=[z-2*c-(F(probe) if probe else 0)]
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


found=0
for L in (3,5,7,9):
    D=1<<64
    zlo=F(source(low,L)*D//1,D)
    zhi=F((source(hi,L)*D//1)+1,D)
    assert zlo<zhi<s0lo
    # Prove the interval enclosures at the actual algebraic shift, rather
    # than comparing rounded floating-point continuants near the pole.
    a,b=0,1
    while half_rat(zhi,2*b,+1,probe=F(2,7)):
        a,b=b,2*b
        assert b<3000
    while b-a>1:
        k=(a+b)//2
        if half_rat(zhi,2*k,+1,probe=F(2,7)):
            a=k
        else:
            b=k
    T=2*(b+1)
    up=half_rat(zlo,T,+1)
    dn=half_rat(zhi,T,+1)
    assert up and dn and F(7,2)<dn<=up<4
    assert half_rat(zlo-F(1,500*(T+1)**3),T,+1,check=True)
    if L>=7:
        other=half_rat(zlo,T,-1)
        assert 0<other<F(33,10)
        aba=half_rat(zhi,T,+1)
        assert (aba-other)/2>F(1,10)
    found+=1

# Exact small physically recursive caps, independent elimination.
def base_cap():
    E=[]
    for a in (0,5):
        for j in [0,3,4]:
            E.extend([(a+j,a+1,+1),(a+j,a+2,+1 if j==0 else -1)])
    return 10,(0,5),E+[(3,8,1),(4,9,-1)]
def combine(A,B):
    n,(u,v),E=A
    m,(x,y),F1=B
    F2=[(n+i,n+j,s) for i,j,s in F1]
    k=n+m
    return k+2,(k,k+1),list(E)+F2+[(u,k,1),(n+x,k,1),(v,k+1,1),(n+y,k+1,1)]
def check_physical(cap,z):
    N,(r,s),E=cap
    A=[{j:F(0) for j in range(N)} for i in range(N)]
    adj=[set() for i in range(N)]
    for i in range(N):A[i][i]=z
    for i,j,u in E:
        assert i!=j and j not in adj[i]
        adj[i].add(j);adj[j].add(i)
        A[i][j]=A[j][i]= F(-u)
    assert all(len(adj[i])==(2 if i in (r,s) else 3) for i in range(N))
    col={r:0}; todo=[r]
    while todo:
        x=todo.pop()
        for u in adj[x]:
            if u not in col:col[u]=1-col[x];todo.append(u)
            assert col[u]!=col[x]
    assert len(col)==N and col[s]==1
    rem=set(range(N))
    for k in range(N):
        if k in (r,s):continue
        assert A[k][k]>0
        near=[j for j in rem if j!=k and A[k][j]]
        for i in near:
            for j in near:
                A[i][j]-=A[i][k]*A[k][j]/A[k][k]
        rem.remove(k)
    assert A[r][r]==A[s][s]>0 and A[r][s]==A[s][r]==0
    return 1/A[r][r]

B=base_cap()
P=combine(B,B)
P=combine(P,P)
physical=0
for L in range(4):
    assert P[0]==46+12*L
    assert check_physical(P,F(67,25))==d(F(67,25),L)
    assert check_physical(P,F(269,100))==d(F(269,100),L)
    physical+=2
    P=combine(P,B)
print("PASS fixed algebraic bracketing, exact integer clock choices, physical caps",found,physical)
