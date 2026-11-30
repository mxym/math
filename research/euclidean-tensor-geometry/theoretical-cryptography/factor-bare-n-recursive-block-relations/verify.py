#!/usr/bin/env python3
"""Fixed synthetic checks of exact algebraic decomposition-tree lemmas."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from random import Random


def trim(f):
    f = list(f)
    while f and not f[-1]:
        f.pop()
    return tuple(f)


def derivative(f):
    return tuple(i*f[i] for i in range(1, len(f)))


def div(f, g):
    f = list(map(Fraction, f))
    q = [Fraction(0)]*max(0, len(f)-len(g)+1)
    while len(f) >= len(g):
        j = len(f)-len(g)
        a = f[-1]/g[-1]
        q[j] = a
        for i,b in enumerate(g):
            f[i+j] -= a*b
        while f and not f[-1]:
            f.pop()
    return trim(q), trim(f)


def raw_sturm(f):
    t = [trim(f), trim(derivative(f))]
    if not t[-1]:
        return t[:1]
    while t[-1]:
        r = div(t[-2], t[-1])[1]
        if not r:
            break
        t.append(tuple(-q for q in r))
    return t


def ev(f, x):
    out = 0
    for c in reversed(f):
        out = out*x+c
    return out


def integer_roots(f, low, high):
    if len(f) <= 1 or low > high:
        return []
    t = raw_sturm(f)
    f, r = div(f, t[-1])
    assert not r
    t = raw_sturm(f)
    def V(x):
        signs = [v > 0 for g in t if (v := ev(g, x))]
        return sum(a != b for a,b in zip(signs, signs[1:]))
    todo=[(low,high)]
    out=[]
    while todo:
        a,b=todo.pop()
        if a == b:
            if ev(f,a) == 0:
                out.append(a)
            continue
        if V(a)-V(b)+(ev(f, a) == 0) == 0:
            continue
        m=(a+b)//2
        todo.extend(((m+1,b),(a,m)))
    return out


# A polynomial is a tuple of (X-exponent, Y-exponent, signed coefficient).
def restricted(poly, n):
    d = max(j for i,j,c in poly)
    a = [0] * (d + max(i for i,j,c in poly) + 1)
    for i,j,c in poly:
        a[i-j+d] += c*n**j
    return trim(a)


def actual(poly, x, y):
    return sum(c*x**i*y**j for i,j,c in poly)


def relation(a,b,c):
    # b Y - a X = c
    return ((0,1,b),(1,0,-a),(0,0,-c))


def pairs(cat, n):
    s = set()
    for p in cat:
        g = restricted(p, n)
        for x in integer_roots(g, 2, n-1):
            if n%x == 0:
                y = n//x
                assert actual(p, x, y) == 0
                s.add(tuple(sorted((x, y))))
    return tuple(sorted(s))


def brute_pairs(cat, n):
    usable = [p for p in cat if restricted(p, n)]
    s = []
    for x in range(2, isqrt(n)+1):
        if n%x != 0:
            continue
        y = n//x
        if any(actual(p, x, y) == 0 or actual(p, y, x) == 0 for p in usable):
            s.append((x,y))
    return tuple(s)


def root_checks():
    r = Random(39211)
    checked = 0
    for _ in range(500):
        known = set(r.sample(range(-16,23),r.randrange(1,8)))
        f = [r.choice((-2,-1,1,2))]
        for x in known:
            for _ in range(r.randrange(1,4)):
                f = times(f, [-x,1])
        assert set(integer_roots(f, -21, 25)) == known
        checked += 1
    cat0 = ((1,1,1),(0,0,-12))
    assert not restricted(cat0, 12)
    assert pairs((cat0,),12) == ()
    cat1 = ((2,1,1),(1,0,-12))  # x(xy - 12)
    assert not restricted(cat1, 12)
    # Random mixed relations, followed by deliberately attained loci.
    for j in range(400):
        x,y = r.randrange(2,90),r.randrange(2,90)
        poly0 = tuple((i,k,w) for i in range(3) for k in range(3)
                      if (w := r.randrange(-4,5)))
        assert poly0
        poly1 = poly0 + ((0,0,-actual(poly0,x,y)),)
        p2 = relation(r.randrange(1,8),r.randrange(1,8),r.randrange(-12,13))
        n = x*y if j%2 else r.randrange(4,8000)
        c = (poly0,poly1,p2)
        assert pairs(c,n) == brute_pairs(c,n)
        checked += 1
    return checked


def times(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            out[i+j]+=u*v
    return out


def isprime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def pp(n):
    if n == 1:
        return Counter()
    if isprime(n):
        return Counter({n:1})
    for p in range(2,isqrt(n)+1):
        if n%p == 0:
            v,q = 0,n
            while q%p == 0:
                v,q = v+1,q//p
            return Counter({p:v}) if q == 1 else None
    raise AssertionError


def toy_tree(cat, n0, b0):
    count=0
    def visit(n, b):
        nonlocal count
        count+=1
        t=pp(n)
        if t is not None:
            return t
        s=pairs(cat,n)
        w=(2*len(s)-1).bit_length() if s else b+1
        if w>b:
            return None
        for x,y in s:
            xx=visit(x,b-w)
            if xx is None:
                continue
            yy=visit(y,b-w)
            if yy is not None:
                return xx+yy
        return None
    t=visit(n0,b0)
    assert count<=(b0+1)*2**b0
    return t, count


def graph_components(ps, cat):
    marks=set(ps)
    groups=[]
    while marks:
        x=min(marks);marks.remove(x)
        g=[x]
        for a in g:
            ne={b for b in marks if any(actual(F,a,b)==0 or actual(F,b,a)==0 for F in cat)}
            marks.difference_update(ne)
            g.extend(sorted(ne))
        groups.append(tuple(g))
    return groups


def fixture_checks():
    c=tuple(relation(*a) for a in ((1,1,24),(4,3,-5),(1,1,10),(1,1,2)))
    n=37*41*43*47
    assert pairs(c,n) == ((1517,2021),(1739,1763))
    assert pairs(c,1517)==pairs(c,2021)==()
    assert pairs(c,1739)==((37,47),)
    assert pairs(c,1763)==((41,43),)
    assert toy_tree(c,n,2)[0] is None
    found,tests=toy_tree(c,n,3)
    assert found==Counter((37,41,43,47))
    c2=tuple(relation(*p) for p in ((1,1,2),(1,1,6),(1,1,0)))
    ps=(11,13,137,19597)
    assert all(map(isprime,ps))
    n2=11*13*137*19597
    assert graph_components(ps,c2)==[(11,13),(137,),(19597,)]
    assert toy_tree(c2,n2,12)[0]==Counter(ps)
    # Repeated full subtrees, with a fixture-only primality/power test
    # applied just to the small factors, not to the padded synthetic root.
    squares=0
    p_eq=relation(1,1,0)
    for k in range(1,9):
        z=n2**(2**k)
        assert pairs((p_eq,),z) == ((n2**(2**(k-1)),)*2,)
        squares+=1
    return tests, squares


if __name__=='__main__':
    print('PASS finite Sturm and specialization controls =',root_checks())
    print('PASS ambiguous-tree visited calls / padded equal-block controls =',*fixture_checks())
