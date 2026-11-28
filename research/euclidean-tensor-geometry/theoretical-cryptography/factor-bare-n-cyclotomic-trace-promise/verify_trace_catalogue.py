"""Reconstruct the small fixed proofs from N,b,P without supplying its primes."""
from math import gcd, isqrt
from functools import reduce


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def plus(a, b, c=1):
    t = [0]*max(len(a), len(b))
    for j,v in enumerate(a):
        t[j] += v
    for j,v in enumerate(b):
        t[j] += c*v
    return trim(t)


def mul(a, b):
    t = [0]*(len(a)+len(b)-1)
    for j,u in enumerate(a):
        for k,v in enumerate(b):
            t[j+k] += u*v
    return trim(t)


def evaluate(a, x):
    y = 0
    for t in reversed(a):
        y = y*x+t
    return y


def compose(a, b):
    r = [0]
    for t in reversed(a):
        r = plus(mul(r,b), [t])
    return r


def quotient(a,b):
    assert b[-1] == 1
    r = a[:]
    z = [0]*(len(a)-len(b)+1)
    while r != [0] and len(r) >= len(b):
        d,t = len(r)-len(b),r[-1]
        z[d] = t
        r = plus(r, [0]*d+b, -t)
    assert r == [0]
    return z


def traces(limit):
    phi = {}
    recurrence = [[2],[0,1]]
    for j in range(2, limit+1):
        recurrence.append(plus([0]+recurrence[-1],recurrence[-2],-1))
    c = {1:[-2,1],2:[2,1]}
    for m in range(1,limit+1):
        v = [-1]+[0]*(m-1)+[1]
        for j in range(1,m):
            if m%j == 0:
                v = quotient(v,phi[j])
        phi[m]=v
        if m >= 3:
            assert v == v[::-1] and len(v)%2 == 1
            h = len(v)//2
            r = [v[h]]
            for j in range(1,h+1):
                r = plus(r, recurrence[j], v[h+j])
            c[m] = r
            assert len(r) == h+1 and r[-1] == 1
        ph = sum(gcd(i,m)==1 for i in range(1,m+1))
        assert len(v)-1 == ph and m <= 2*ph*ph
    return c


def tiny_factor(g):
    # Complete only for the degrees occurring in the fixed fixture catalogue.
    if len(g)==2:
        return [g]
    if len(g)==3:
        a,b,c=g[2],g[1],g[0]
        assert a==1
        d=b*b-4*c
        if d>=0 and isqrt(d)**2==d:
            s=isqrt(d)
            assert (b-s)%2==0
            return [[(b-s)//2,1],[(b+s)//2,1]]
        return [g]
    assert len(g)==5
    for shift in range(-8,9):
        q=compose(g,[shift,1])
        if any(q[0]%(p*p) and all(v%p==0 for v in q[:-1])
               for p in (2,3,5,7,11)):
            return [g]
    raise AssertionError("missing irreducibility certificate in fixture")


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def replay(n,b,p,allow_scaled,limit):
    r=n
    counts={}
    def consume(q):
        nonlocal r
        while r%q==0:
            r//=q
            counts[q]=counts.get(q,0)+1
    for q in range(2,b):
        if prime(q):
            consume(q)
    orders=0
    for m,c in traces(limit).items():
        orders+=1
        for h in tiny_factor(compose(c,p)):
            for a in range(1,b if allow_scaled else 2):
                v=[x*a**j for j,x in enumerate(h)]
                v=[x//reduce(gcd,v) for x in v]
                if v[-1]!=a or not all(0<=x<b for x in v):
                    continue
                q=evaluate(v,b)
                if r%q==0 and prime(q):
                    consume(q)
        if r==1:
            break
    assert r==1
    return sorted(counts.items()),orders


catalogue = traces(128)
assert catalogue[4]==[0,1] and catalogue[5]==[-1,1,1]
print("PASS 128 exact cyclotomic-to-trace catalogue entries and order inequalities")
for n,b,p,scaled,limit in [
    (4395899355121,125,[6,6,1],False,5),
    (576073818689896808,125,[6,6,1],False,5),
    (140681967061937363,125,[6,6,1],True,5),
    (25,2,[0,0,1],False,3),
]:
    factors,orders=replay(n,b,p,scaled,limit)
    assert all(prime(q) for q,_ in factors)
    recovered=1
    for q,e in factors:
        recovered*=q**e
    assert n==recovered
    print(f"PASS N={n} b={b} scaled={int(scaled)} m<={orders}: {factors}")
