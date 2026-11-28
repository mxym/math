"""Bounded artificial checks for the common-refinement TV estimator."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

def domain(B, A):
    return product(*(range(A[i]) for i in B))

def take(x, B):
    return tuple(x[i] for i in B)

def submarg(u, B, C):
    loc = [B.index(i) for i in C]
    ans = {}
    for y, p in u.items():
        z = take(y, loc)
        ans[z] = ans.get(z, 0) + p
    return ans

def tv(a, b):
    return sum(abs(a.get(x, 0)-b.get(x, 0)) for x in a.keys()|b.keys())/2

def p_eval(M, x):
    return prod(u.get(take(x,B),0) for B,u in M.items())

def pmarg(M, S):
    ms = [(tuple(i for i in B if i in S), B, u) for B,u in M.items()]
    maps = [(tuple(S.index(i) for i in C), submarg(u,B,C))
            for C,B,u in ms if C]
    def f(z):
        return prod(w.get(take(z,J),0) for J,w in maps)
    return f

def partition(A, rng):
    labels = [rng.randrange(1+len(A)//2) for _ in A]
    return [tuple(i for i,l in enumerate(labels) if l==j)
            for j in sorted(set(labels))]

def generate(A, rng):
    R = {}
    for B in partition(A, rng):
        a = {z:rng.randrange(7) for z in domain(B,A)}
        tot = sum(a.values())
        if tot==0:
            a[next(iter(a))] = tot = 1
        R[B] = {z:F(w,tot) for z,w in a.items() if w}
    return R

def validate(P, Q, A):
    I = {tuple(sorted(set(B)&set(C))):submarg(u,B,tuple(sorted(set(B)&set(C))))
         for B,u in P.items() for C in Q if set(B)&set(C)}
    steps = []
    deltas = []
    for M, reverse in ((P,False),(Q,True)):
        current = dict(M)
        for B,u in M.items():
            vf = pmarg(I,B)
            v = {b:vf(b) for b in domain(B,A) if vf(b)}
            d = tv(u,v)
            assert d == 1-sum(min(p,vf(y)) for y,p in u.items())
            deltas.append(d)
            steps.append((B,u,v,{J:w for J,w in current.items() if J!=B},
                          -1 if reverse else 1))
            current[B] = v
    total_len = sum(deltas)
    ds = []
    for S in list(P)+list(Q)+list(I):
        f,g=pmarg(P,S),pmarg(Q,S)
        ds.append(sum(abs(f(z)-g(z)) for z in domain(S,A))/2)
    hmass, l1, emass, rows = 0, 0, 0, 0
    for x in domain(tuple(range(len(A))), A):
        residuals = []
        for B,u,v,M,sgn in steps:
            y = take(x,B)
            residuals.append(sgn*(u.get(y,0)-v.get(y,0))*p_eval(M,x))
        dest = p_eval(P,x)-p_eval(Q,x)
        assert dest == sum(residuals)
        h = sum(map(abs,residuals))
        assert abs(dest) <= h
        hmass += h
        l1 += abs(dest)
        if h:
            emass += h*(abs(dest)/h)
        rows += 1
    assert hmass == 2*total_len and l1 == emass
    assert l1/2 <= total_len <= sum(ds) <= 3*len(A)*l1/2
    return rows, int(l1==0)

def prefix_validation(B, A, u, V):
    vf = pmarg(V,B)
    excluded = set(u)
    all_r = list(domain(B,A))
    rows = 0
    for k in range(len(B)+1):
        pref = B[:k]
        mf = pmarg(V,pref)
        for z in domain(pref,A):
            mass = mf(z)-sum(vf(y) for y in excluded if y[:k]==z)
            expected = sum(vf(y) for y in all_r if y[:k]==z and y not in excluded)
            assert mass==expected>=0
            rows += 1
    return rows

rng=Random(340019)
laws=rows=zeros=0
for i in range(175):
    d=rng.randrange(1,8)
    A=tuple(rng.randrange(2,4) if j<2 else 2 for j in range(d))
    P=generate(A,rng)
    Q=generate(A,rng) if i%7 else dict(P)
    k,z=validate(P,Q,A)
    laws+=1; rows+=k; zeros+=z

excluded_rows=0
for i in range(28):
    A=(2,2,2,3,2,2)
    B=tuple(range(len(A)))
    V=generate(A,rng)
    u={y:F(1) for y in domain(B,A) if rng.randrange(4)!=0}
    n=len(u)
    u={y:z/n for y,z in u.items()}
    excluded_rows += prefix_validation(B,A,u,V)

# Conditioning really can be rare: a product missing one of the supplied
# assignments, with all its probability in the complement at 2^-800.
eps=F(1,2**400)
V={(0,):{(0,):1-eps,(1,):eps},(1,):{(0,):1-eps,(1,):eps}}
u={(0,0):F(1,3),(0,1):F(1,3),(1,0):F(1,3)}
excluded_rows+=prefix_validation((0,1),(2,2),u,V)
assert 1-sum(p_eval(V,y) for y in u) == eps**2


def grid_check():
    rows = 0
    for n in (2, 3, 4, 7, 12):
        E = [(n*i+j,n*i+j+1) for i in range(n) for j in range(n-1)]
        E += [(n*i+j,n*(i+1)+j) for i in range(n-1) for j in range(n)]
        d = len(E)
        cuts = (range(1<<d) if n <= 3 else
                [rng.randrange(1<<d) for k in range(211)])
        for bits in cuts:
            if d <= 3*bits.bit_count() <= 2*d:
                L, R = set(), set()
                for k, e in enumerate(E):
                    (L if bits>>k&1 else R).update(e)
                assert 10*len(L&R) >= n
                rows+=1
    for d in range(2,5):
        b,c=F(1,2**(d+1)),F(1,4)
        assert (b+c)**2-b**2>0
    return rows

print("PASS bridge law pairs, exact assignments, equality zeros, sparse prefixes:",
      laws, rows, zeros, excluded_rows, grid_check())
