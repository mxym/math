#!/usr/bin/env python3
"""Exhaust every endomorphism, then every maximal commuting clique of units."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt

def D(es):
    if not es:
        return 0
    E=max(es); m=Counter(es); s=m.pop(E)
    return (sum(es)+(E//2)*(s-1)**2+(E%2)*((s-2)**2//4)
            +(s-1)*sum(r*a for r,a in m.items())
            +sum((r//2)*a*a+(r%2)*(a*a//4) for r,a in m.items())
            +sum(min(r,t)*a*b for r,a in m.items() for t,b in m.items() if r<t))

@lru_cache(None)
def hosts(q, es):
    if not es:
        return (1,)
    E=max(es); m=tuple(es.count(r) for r in range(1,E+1))
    ans=set()
    for sub in product(*(range(t+1) for t in m)):
        if not sub[-1]:
            continue
        for f in range(1,min(t//a for t,a in zip(m,sub) if a)+1):
            block=tuple(r for r,a in enumerate(sub,1) for _ in range(a))
            rem=tuple(r for r,(t,a) in enumerate(zip(m,sub),1) for _ in range(t-f*a))
            size=(q**f-1)*q**(f*(D(block)-1))
            ans.update(size*g for g in hosts(q,rem))
    return tuple(sorted(ans))

def divisors(n):
    return {d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)}

def spectrum(sizes):
    return set().union(*(divisors(n) for n in sizes))

def ring(mode,q,E):
    Q=q**E
    if mode=='Z':
        return (tuple(tuple((x*y)%Q for y in range(Q)) for x in range(Q)),
                lambda xs: sum(xs), lambda a,k: a%k)
    assert q in (2,4)
    def prod_field(x,y):
        ans=0
        for bit in (1,2):
            if y&bit:
                ans ^= x*(bit)
        return ans if ans<4 else ans^7
    digits=[tuple(x//q**j%q for j in range(E)) for x in range(Q)]
    def multiply(x,y):
        out=0
        for i,a in enumerate(digits[x]):
            for j,b in enumerate(digits[y][:E-i]):
                out ^= prod_field(a,b)*q**(i+j)
        return out
    def xor(xs):
        ans=0
        for x in xs:
            ans ^= x
        return ans
    return (tuple(tuple(multiply(x,y) for y in range(Q)) for x in range(Q)),
            xor,lambda a,k: a%k)

def units_marked(mode,q,es,marked):
    n=len(es)
    tab,add,red=ring(mode,q,max(es))
    mods=tuple(q**e for e in es)
    points=tuple(product(*(range(m) for m in mods)))
    entries=[range(0,mods[i],q**max(0,ei-ej))
             for i,ei in enumerate(es) for ej in es]
    def matvec(a,x):
        return tuple(red(add(tab[a[i*n+j]][x[j]] for j in range(n)),mods[i])
                     for i in range(n))
    def commutes(a,b):
        return all(red(add(tab[a[i*n+k]][b[k*n+j]] for k in range(n)),mods[i])
                   ==red(add(tab[b[i*n+k]][a[k*n+j]] for k in range(n)),mods[i])
                   for i in range(n) for j in range(n))
    all_mats=tuple(product(*entries))
    # Test actual bijections on the finite additive module, not a determinant rule.
    mats=[a for a in all_mats if len({matvec(a,x) for x in points})==len(points)]
    neighbors=[0]*len(mats)
    for i,a in enumerate(mats):
        for j in range(i):
            if commutes(a,mats[j]):
                neighbors[i]|=1<<j
                neighbors[j]|=1<<i
    result=Counter(); fixed=Counter()
    mark=-1 if marked is None else mats.index(marked)
    if marked is not None:
        assert any(matvec(marked,x)!=x for x in points)
        assert all(matvec(marked,matvec(marked,matvec(marked,x)))==x for x in points)
    def elements(mask):
        while mask:
            lo=mask&-mask
            yield lo.bit_length()-1
            mask^=lo
    def visit(P,X,d,has_mark):
        if not P:
            if not X:
                result[d]+=1
                if has_mark:
                    fixed[d]+=1
            return
        pivot=max(elements(P|X),key=lambda i:(P&neighbors[i]).bit_count())
        for i in elements(P&~neighbors[pivot]):
            visit(P&neighbors[i],X&neighbors[i],d+1,has_mark or i==mark)
            P^=1<<i; X|=1<<i
    visit((1<<len(mats))-1,0,0,False)
    return len(all_mats),len(mats),result,fixed

cases=(
    ('Z',2,(1,)),('Z',2,(4,)),('Z',2,(1,1)),('Z',2,(1,1,1)),
    ('Z',2,(1,2)),('Z',2,(1,3)),('Z',2,(2,2)),('Z',2,(2,3)),
    ('Z',2,(1,1,2)),('Z',2,(1,1,3)),('Z',2,(1,2,2)),
    ('Z',3,(1,1)),('Z',3,(1,2)),('Z',3,(1,3)),
    ('F',2,(1,2)),('F',2,(1,1,2)),('F',2,(2,2)),('F',2,(1,3)),
    ('F',4,(1,1)),('F',4,(1,2)),
)
# Matrices of chosen order-three cyclic groups, in row-major module coordinates.
# If the primitive quadratic companion is over Z/4, its last diagonal entry
# is -1, not +1.  The last two entries are over the coefficient module's ring.
marks={
    ('Z',2,(1,1,1)): ((0,1,0,1,1,0,0,0,1),1),
    ('Z',2,(2,2)): ((0,3,1,3),4),
    ('Z',2,(1,1,2)): ((0,1,0,1,1,0,0,0,1),2),
    ('Z',2,(1,1,3)): ((0,1,0,1,1,0,0,0,1),4),
    ('Z',2,(1,2,2)): ((1,0,0,0,0,3,0,1,3),4),
    ('F',2,(2,2)): ((0,1,1,1),4),
    ('F',4,(1,2)): ((2,0,0,1),4),
}
seen=[]
for mode,q,es in cases:
    marked,up=marks.get((mode,q,es),(None,0))
    end,aut,maximal,fixed=units_marked(mode,q,es,marked)
    if marked is not None:
        assert fixed and all(n%3==0 for n in fixed)
        # A containing clique has a 2-Sylow subgroup that can be joined to
        # the chosen order-three group, regardless of its own larger odd part.
        assert max(n&-n for n in fixed)==up,(mode,q,es,fixed,up)
        seen.append(3*up)
    h=hosts(q,es)
    ss=spectrum(maximal)
    b=q**len(es)-1 if es in ((1,1),(1,1,1)) else (q-1)*q**(D(es)-1)
    assert ss==spectrum(h), (mode,q,es,ss,h)
    assert max(maximal)==b
    print(mode,q,''.join(map(str,es)),end,aut,sum(maximal.values()),
          ':',','.join(map(str,sorted(ss))))
print('complete commutation-graph spectra:',len(cases))
print('fixed odd-part maxima:',','.join(map(str,seen)))
