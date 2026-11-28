#!/usr/bin/env python3
"""Exact small checks for quantitative product-projection localization."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")

def eye(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]
def tr(A):
    return [list(c) for c in zip(*A)]
def add(A,B,s=1,t=1):
    return [[s*x+t*y for x,y in zip(a,b)] for a,b in zip(A,B)]
def mm(A,B):
    bt=tr(B)
    return [[sum(x*y for x,y in zip(a,b)) for b in bt] for a in A]
def ten(A,B):
    return [[x*y for x in a for y in b] for a in A for b in B]
def kron(seq):
    out=[[Q(1)]]
    for A in seq:
        out=ten(out,A)
    return out
def rot(n,i,j,x,y):
    assert x*x+y*y==1
    A=eye(n)
    A[i][i]=A[j][j]=x
    A[i][j]=-y
    A[j][i]=y
    return A
def projector(n,I):
    return [[Q(i==j and i in I) for j in range(n)] for i in range(n)]
def proj(n,I,rotations):
    P=projector(n,I)
    for i,j,x,y in rotations:
        R=rot(n,i,j,x,y)
        P=mm(mm(R,P),tr(R))
    assert mm(P,P)==P==tr(P)
    return P

rng=Random(77821)
shifts=[(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13))]
base_checks=0
for n in range(3,8):
    for _ in range(13):
        Rs=[]
        for _ in range(4):
            i,j=rng.sample(range(n),2)
            Rs.append((i,j,*rng.choice(shifts)))
        P=proj(n,{0,n-1},Rs[:2])
        R=proj(n,set(range(n-1)),Rs[2:])
        X=mm(mm(P,R),P)
        L=mm(mm(mm(mm(P,R),add(eye(n),P,2,-1)),R),P)
        assert L==add(X,mm(X,X),2,-1)
        PX=add(P,X,1,-1)
        assert add(P,L,1,-1)==mm(PX,PX)
        base_checks+=1

# An actual multitarget gate with a qudit control projector and two independent
# target unitaries. The fourth qubit is acted on by a disjoint gate.
d=[3,2,2,2]
I=[eye(n) for n in d]
P=proj(3,{0,2},[(0,1,Q(3,5),Q(4,5))])
R=rot(2,0,1,Q(3,5),Q(4,5))
Z=[[Q(1),0],[0,Q(-1)]]
X=[[0,Q(1)],[Q(1),0]]
G_terms=[(1,I),(-1,[P,I[1],I[2],I[3]]),(1,[P,R,Z,I[3]])]
G=kron(I)
for c,arr in G_terms[1:]:
    G=add(G,kron(arr),1,c)
assert mm(tr(G),G)==eye(len(G))
miss=kron([I[0],I[1],I[2],X])
VV=mm(G,miss)
layer_checks=0
for idx in ({0},{1},{2},{1,2},{0,1,2}):
    phases=[proj(n,{0},[(0,1,Q(5,13),Q(12,13))]) if j in idx else I[j]
            for j,n in enumerate(d)]
    B=kron(phases)
    D=mm(mm(tr(VV),B),VV)
    # Missing layer gate cancels exactly.
    assert D==mm(mm(tr(G),B),G)
    expanded=[[Q(0)]*len(G) for _ in G]
    for c,left in G_terms:
        for e,right in G_terms:
            factors=[mm(mm(tr(a),b),f) for a,b,f in zip(left,phases,right)]
            for j in set(range(4))-idx-{1,2}:
                assert factors[j]==tr(factors[j])==mm(factors[j],factors[j])
            expanded=add(expanded,kron(factors),1,c*e)
    assert expanded==D
    layer_checks+=1

def padd(a,b,s=1,t=1):
    return [(a[j]*s if j<len(a) else 0)+(b[j]*t if j<len(b) else 0)
            for j in range(max(len(a),len(b)))]
def pmul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c
def peval(f,x):
    v=Q(0)
    for a in f[::-1]:
        v=v*x+a
    return v
def cost(f,D):
    return sum(abs(a)*D**i for i,a in enumerate(f))
def t_at(x,m):
    a,b=Q(1),x
    for _ in range(2,m+1):
        a,b=b,2*x*b-a
    return a if m==0 else b

filter_checks=0
GAMMA=36
for a in range(1,7):
    for R0 in range(2*a,2*a+8):
        # Integer ceiling safely above 2 sqrt(a R0) log R0.
        m=2*(isqrt(a*R0)+1)*R0.bit_length()
        U=[Q(R0+a,R0-a),Q(-2,R0-a)]
        F=[Q(1)]
        for j in range(1,a+1):
            F=pmul(F,[Q(1),Q(-1,j)])
        b0,b1=[Q(1)],U
        for _ in range(2,m+1):
            b0,b1=b1,padd(pmul(b1,U),b0,2,-1)
        arb=U[0]
        den=t_at(arb,m)
        assert den==b1[0]>=Q(R0**(4*a),2)
        f=[b/den for b in pmul(F,b1)]
        assert f[0]==1 and all(peval(f,j)==0 for j in range(1,a+1))
        for j in range(a+1,R0+1):
            yy=Q(R0+a-2*j,R0-a)
            assert peval(f,j)==peval(F,j)*t_at(yy,m)/den
            assert abs(peval(f,j))<=Q(2,R0**(3*a))
        N=R0+3
        assert cost(f,N*GAMMA)<=(1+N*GAMMA)**a*(7+8*N*GAMMA)**m
        filter_checks+=1

grid_checks=0
for den in range(2,45):
    for step in range(1,den+1):
        g=Q(step,den)
        for s in (Q(0),(1-g)/2,1-g):
            t=s+g
            eta=g*g/100
            # This inequality raises to 2^(d-1) for every d>=1.
            assert (eta/2)/256>=(g/256)**2
            assert eta/2>=(g/256)**2
            u=Q(2)/g
            visits=(u.numerator+u.denominator-1)//u.denominator
            for i in range(visits+1):
                if t>1:
                    break
                assert t-s==g-3*i*eta>g/2
                b,q=2*t-s-3*eta,s+eta
                assert 0<=q<b<=2
                assert (q+b)/2==t-eta
                assert b-q>=eta
                assert t-eta/2-s>=eta
                s,t=t,b
                grid_checks+=1
            assert t>1

# Exact Walsh identity and Jensen/orthogonal-receiver bound with entangled
# ancillary state and a product readout on two distinct sites.
H0=[[Q(1),Q(1)],[Q(1),Q(-1)]]
HH=kron([H0,H0,H0])
data=8
anc=4
U=eye(data*anc)
for i,j in ((1,16),(4,11),(3,24),(18,10),(1,21),(3,27),(16,28),(8,19)):
    U=mm(rot(data*anc,i,j,Q(3,5),Q(4,5)),U)
B=kron([eye(2),projector(2,{0}),eye(2),eye(2),projector(2,{1})])
J=mm(mm(tr(U),B),U)
P=[[sum(J[anc*i+u][anc*j+v] for u,v in product((0,3),repeat=2))/2
    for j in range(data)] for i in range(data)]
Pbar=mm(mm(HH,P),HH)
Pbar=[[a/data for a in row] for row in Pbar]
coeff=[sum((-1)**((x&s).bit_count())*P[x][x] for x in range(data))/data
       for s in range(data)]
for s in range(data):
    assert coeff[s]==sum(Pbar[y^s][y] for y in range(data))/data
for t in range(4):
    high=[s for s in range(data) if s.bit_count()>=t]
    expect=sum(Pbar[y^s][y]**2 for s in high for y in range(data))/data
    assert sum(coeff[s]**2 for s in high)<=expect

print("PASS",base_checks,"rank-general base identities;",layer_checks,
      "tensor layer identities;",filter_checks,"zero filters;",
      grid_checks,"rational grid steps; entangled-ancilla Fourier identity")
