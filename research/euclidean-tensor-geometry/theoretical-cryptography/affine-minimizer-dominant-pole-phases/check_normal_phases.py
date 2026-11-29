#!/usr/bin/env python3
"""Finite rational controls for the affine clock and its width-three family."""
from fractions import Fraction as Q
from itertools import product
from math import floor, ceil, gcd


def graph(k):
    L = list(range(k)); R = list(range(k,2*k)); C = list(range(2*k,3*k))
    A = list(range(3*k,4*k-1)); B = list(range(4*k-1,5*k-2))
    I = list(range(5*k-2,6*k-3)); J = list(range(6*k-3,7*k-4))
    H = list(zip(L,R))
    other = [(R[i],C[i]) for i in range(k)] + [(C[i],L[(i+1)%k]) for i in range(k)]
    leaf = list(zip(A,I))+list(zip(B,J))
    mid = list(zip(A,B))
    ext = [(R[i],A[i]) for i in range(k-1)] + [(B[i],L[i+1]) for i in range(k-1)]
    E = H+other+leaf+mid+ext
    Bs = [[e for i,e in enumerate(H) if i != j]+other+leaf+(mid if j<k-1 else ext)
          for j in range(k)]
    fixed = ([Q(i,k) for i in range(k)]+[Q(k-i-1,k) for i in range(k)]
             +[Q(0)]*k+[Q(i+1,k) for i in range(k-1)]
             +[Q(k-i-1,k) for i in range(k-1)]+[Q(0)]*(2*k-2))
    bounds = [min(Q(i,k), Q(k-i-2,k)) for i in range(k-1)]+[Q(k-1,k)]
    return len(fixed), E, Bs, C, fixed, bounds


def root(p, x):
    while p[x] != x:
        x = p[x]
    return x


def forest(n, E):
    par = list(range(n))
    for u, v in E:
        a, b = root(par,u),root(par,v)
        if a == b:
            return False
        par[a] = b
    return True


def maxforest(n, E, a, L=1):
    par = list(range(n))
    wsum = 0
    for w, u, v in sorted(((L-a[u]-a[v],u,v) for u,v in E), reverse=True):
        if w <= 0:
            break
        i, j = root(par,u),root(par,v)
        if i != j:
            par[i] = j
            wsum += w
    return wsum


def score(n,E,a,L=1):
    return 2*sum(a)+maxforest(n,E,a,L)


k_panels = corners = neighbours = 0
for k in range(2, 12):
    n,E,Bs,C,a,H = graph(k)
    assert all(forest(n,G) for G in Bs)
    assert len(set(map(frozenset,E))) == len(E)
    h = Q(6*k-3)-Q(1,k)
    assert sum(Q(len(G),k) for G in Bs) == h
    V = [i for i,c in enumerate(H) if c > 0]
    assert len(V) == 1+max(0,k-3)
    assert a[1] == Q(1,k) and (k*h).denominator == 1 and h.denominator == k
    assert (k*h).numerator == k*(6*k-3)-1
    for bits in product((0,1), repeat=len(V)):
        b = a[:]
        for i, t in zip(V,bits):
            b[C[i]] = t*H[i]
        assert score(n,E,b) == h
        assert set(x.denominator for x in b).issubset({j for j in range(1,k+1) if k%j==0})
        assert all(b[u]+b[v] <= 1 for u,v in E)
        corners += 1
    interior = a[:]
    for i in V:
        interior[C[i]] = H[i]/2
    assert score(n,E,interior) == h
    for i in range(n):
        if i in [C[j] for j in V]:
            continue
        for sign in (-1,1):
            b = interior[:]
            b[i] += Q(sign,100*k)
            if 0 <= b[i] <= 1:
                assert score(n,E,b) > h
                neighbours += 1
    k_panels += 1

# All forests of G_2, independent of the maximum-forest implementation.
n,E,Bs,C,a,H = graph(2)
a[C[-1]]=Q(1,4)
h=Q(17,2)
Fs = []
for bits in product((False, True),repeat=len(E)):
    S=[e for i,e in enumerate(E) if bits[i]]
    if forest(n,S):
        slope=[2]*n
        for u,v in S:
            slope[u]-=1; slope[v]-=1
        Fs.append((len(S),tuple(slope)))
I=[c for k,c in Fs if k+sum(x*y for x,y in zip(a,c))==h]
assert len(I) > 1 and all(c[C[-1]]==0 for c in I)
coords=[i for i in range(n) if i!=C[-1]]
layers = nozero = 0
for r in (0,1):
    opts=[(0,1) if a[i]==0 else (-1,0,1) for i in coords]
    for us in product(*opts):
        z=[Q(0)]*n
        for i,u in zip(coords,us):
            z[i]=u-(r*a[i]-floor(r*a[i]))
        g=max(sum(c[i]*z[i] for i in coords) for c in I)
        assert g >= 0 and (g==0)==(not any(z))
        for L in (40+r,100+r):
            for ratio in (Q(1,5),Q(1,3)):
                aa=[int(L*a[i]+z[i]) for i in range(n)]
                aa[C[-1]]=floor(L*ratio)
                assert all(0<=x<=L for x in aa)
                assert score(n,E,aa,L)-L*h==g
        layers+=1
        nozero+=bool(any(z))

# Dyadic cancellation at one finite q and extra lower phases at modulus 3.
def profiles(b, a, q, L):
    return sum(Q(1,q**abs(b*x-a*L)) for x in range(L+1))
def limiting(b, s, q):
    s%=b
    return ((1+Q(1,q**b)) if s==0 else
            (Q(1,q**s)+Q(1,q**(b-s))))/(1-Q(1,q**b))
finite = shear = one_side = 0
for b in range(2,12):
    for a in range(1,b):
        if gcd(a,b) != 1:
            continue
        for q in (2,3,7):
            for L in range(1,36):
                v=limiting(b,-a*L,q)
                tail=(Q(1,q**(a*L+b))+Q(1,q**((b-a)*L+b)))/(1-Q(1,q**b))
                direct=profiles(b,a,q,L)
                assert direct == v-tail
                # P=[0,1]x[0,1/3]: exactly the claimed separate tangential factor.
                assert sum(Q(1,q**abs(b*x-a*L))
                       for x in range(L+1) for _ in range(L//3+1)) == (L//3+1)*direct
                finite+=1
for b in range(2,8):
    for L in range(1,21):
        # Primitive normal 2y-x has nonintegral offsets on all nonzero residues.
        val = {}
        for x in range(L+1):
            for y in range(L+1):
                z=2*y-x
                if 0<=z<=L:
                    val[z]=val.get(z,0)+1
        for z in range(L+1):
            assert val.get(z,0)==floor(Q(L+z,2))-ceil(Q(z,2))+1
            assert Q(b*z-L,b)==z-Q(L,b)
            shear+=1
        # Exact geometric normal sum cut by q-independent one-sided endpoint.
        q=3
        p=ceil(Q(L,b))
        k=b*p-L
        term=sum(Q(1,q**(b*z-L)) for z in range(p,L+1))
        assert term == (Q(1,q**k)-Q(1,q**(b*(L+1)-L)))/(1-Q(1,q**b))
        one_side+=1
assert limiting(2,0,2)-Q(1,3)==limiting(2,1,2)
assert all(limiting(2,0,q)-Q(2,3*q)!=limiting(2,1,q) for q in (3,5,7))
# Check primitive cube character at period six using X^2+X+1=0.
v=[Q(0)]*3
for r in range(6):
    v[r%3]+=(1-Q(r%3,3))*limiting(2,r,3)
assert (v[0]-v[2],v[1]-v[2]) != (0,0)

print("Forest-fan panels / optimal box vertices / forced-coordinate perturbations:",k_panels,corners,neighbours)
print("G2 all forests / active forests / exact normal layers / nonzero layers:",len(Fs),len(I),layers,nozero)
print("Finite weighted-clock panels / skew normal lattice checks / one-sided panels:",finite,shear,one_side)
