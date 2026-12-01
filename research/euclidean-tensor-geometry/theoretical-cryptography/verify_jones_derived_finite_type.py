#!/usr/bin/env python3
"""Exact small checks for derived-series Jones compilation.

No quantum compiler is claimed here: Solovay--Kitaev is used in the proof.
This checks the fixed path sectors, the phase/commutator construction,
and explicit knot fixtures by exact Temperley--Lieb Laurent arithmetic.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache


def inv(w):
    return tuple(-i for i in w[::-1])


def bracket(x, y):
    return x+y+inv(x)+inv(y)


def paths(n):
    a = {(1,)}
    for _ in range(n):
        a = {p+(j,) for p in a for j in (p[-1]-1,p[-1]+1) if 1<=j<=4}
    return {p for p in a if p[-1]==1}


p4, p8 = paths(4), paths(8)
assert p4 == {(1,2,1,2,1),(1,2,3,2,1)}
assert len(p8) == 13 and sum(p[4]==1 for p in p8) == 4
for m, P in ((4,p4),(8,p8)):
    r = len(paths(m-2))
    assert all(len({p[:i]+p[i+2:] for p in P if p[i-1]==p[i+1]}) == r
               for i in range(1,m))
    assert r%2 == 1 and (4*r-len(P))%5 == 2

# Diagonal part of [X,J]=D, checked in exact exponent arithmetic mod 1.
for d in (2,13):
    source = [Fraction(j*j+1,37) for j in range(1,d)]
    source += [-sum(source)]
    x = [sum(source[:i+1]) for i in range(d)]
    x = [z-sum(x)/d for z in x]
    assert sum(x)==0
    assert [x[i]-x[i-1] for i in range(d)]==source
    shift_phases = [Fraction(i,d)-Fraction(d-1,2*d) for i in range(d)]
    assert sum(shift_phases)==0
print("fixed vacuum sectors and determinant-one commutator phase formulas")


def permutation(n,w):
    p=list(range(n))
    for a in w:
        i=abs(a)-1
        p[i],p[i+1]=p[i+1],p[i]
    return p


def pairs(pairs_,n):
    p=list(range(n))
    for a,b in pairs_:
        p[a]=b
        p[b]=a
    return tuple(p)


def components(n, arcs):
    parent=list(range(n))
    def root(i):
        while i!=parent[i]:
            i=parent[i]
        return i
    for a,b in arcs:
        parent[root(a)]=root(b)
    c=defaultdict(list)
    for i in range(n):
        c[root(i)].append(i)
    return list(c.values())


def orient(n,w):
    p=permutation(n,w)
    caps=[(i,i+1) for i in range(0,n,2)]
    arc=caps+[(p[i],p[i+1]) for i in range(0,n,2)]
    assert len(components(n,arc))==1
    s={0:1}
    while len(s)<n:
        old=len(s)
        for i,j in arc:
            if i in s: s[j]=-s[i]
            elif j in s: s[i]=-s[j]
        assert len(s)>old
    assert all(s[i]==-s[j] for i,j in arc)
    return [s[i] for i in range(n)]


def writhe(n,w):
    s=orient(n,w)
    r=0
    for a in w:
        i=abs(a)-1
        r+=(1 if a>0 else -1)*s[i]*s[i+1]
        s[i],s[i+1]=s[i+1],s[i]
    return r


for n in (4,8,12,16,20):
    nn=tuple(range(2,n,2))
    assert len(orient(n,nn))==n
    assert all(0<=i-1<n-1 for i in nn)
    for i in nn:
        # A connector on either a 4-strand block interior or an 8-strand
        # window crossing the common boundary of two neighboring blocks.
        start=4*((i-1)//4)
        width=4 if i%4 else 8
        assert 0< i-start < width and start+width<=n


def identity(n):
    return pairs(((i,n+i) for i in range(n)),2*n)


def capcup(n,i):
    return pairs([(i,i+1),(n+i,n+i+1)]+[(j,j+n) for j in range(n) if j not in (i,i+1)],2*n)


@lru_cache(None)
def stack(D,E):
    n=len(D)//2
    C=components(3*n, list(enumerate(D))+[(i+n,j+n) for i,j in enumerate(E)])
    arcs=[]; loops=0
    for c in C:
        e=[i if i<n else i-n for i in c if i<n or i>=2*n]
        if not e:
            loops+=1
        else:
            assert len(e)==2
            arcs.append(tuple(e))
    return pairs(arcs,2*n),loops


def close(D):
    n=len(D)//2
    return len(components(2*n,list(enumerate(D))+[(i,i+1) for i in range(0,2*n,2)]))


def polyadd(dest, src, shift=0, c=1):
    for i,v in src.items():
        dest[i+shift]+=c*v


def dmul(poly,n):
    for _ in range(n):
        Q=defaultdict(int)
        polyadd(Q,poly,-2,-1)
        polyadd(Q,poly,2,-1)
        poly={i:v for i,v in Q.items() if v}
    return poly


def jones(n,w):
    A={identity(n):{0:1}}
    for a in w:
        sign=1 if a>0 else -1
        E=capcup(n,abs(a)-1)
        B=defaultdict(lambda:defaultdict(int))
        for D,poly in A.items():
            polyadd(B[D],poly,-sign)
            edge,l=stack(D,E)
            polyadd(B[edge],dmul(poly,l),sign)
        A={D:{i:v for i,v in poly.items() if v} for D,poly in B.items()}
    out=defaultdict(int)
    r=writhe(n,w)
    for D,poly in A.items():
        polyadd(out,dmul(poly,close(D)-1),3*r,-1 if r%2 else 1)
    return {i:v for i,v in out.items() if v}


def z5(V):
    out=[0]*5
    for i,v in V.items():
        out[i%5]+=v
    return tuple(a-out[4] for a in out[:4])


def magnitude_sq(V):
    y=defaultdict(int)
    for i,a in V.items():
        for j,b in V.items():
            y[i-j]+=a*b
    return z5(y)


assert jones(4,(2,))=={0:1}
assert jones(8,(2,4,6))=={0:1}
aa,bb=(1,1),(2,2)
alpha,beta=bracket(aa,bb),bracket(aa,bb+bb)
w=bracket(alpha,beta)
for m in (4,8):
    if m==8:
        w=bracket(w,aa+w+inv(aa))
    assert permutation(4,w)==list(range(4))
    word=w+(2,)
    V=jones(4,word)
    assert all(i%4==0 for i in V)   # integral t powers for knots
    assert sum(V.values())==1
    assert all(sum(a*i**k for i,a in V.items())==0 for k in range(1,m))
    sq=magnitude_sq(V)
    assert sq[1]==0 and sq[2]==sq[3]>0
    # zeta^2+zeta^3=-phi, so the real squared norm is sq[0]-sq[2]*phi.
    a,b=sq[0],sq[2]
    c=2*a-b-3
    assert c>0 and c*c>5*b*b     # exact comparison with 3/2
    print("depth",m.bit_length()-1,"crossings",len(word),"cyclotomic squared norm",sq)
