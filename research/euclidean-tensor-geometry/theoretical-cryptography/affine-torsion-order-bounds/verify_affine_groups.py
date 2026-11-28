#!/usr/bin/env python3
"""Exact finite affine actions, projections, orbit sizes, and conductor charges."""

from itertools import combinations, product
from math import gcd, prod
from random import Random


def unit(m):
    return tuple(x for x in range(m) if gcd(x,m)==1)


def phi(m):
    return len(unit(m))


def factors(n):
    ans = []
    p = 2
    while p*p <= n:
        if n%p == 0:
            e = 0
            while n%p == 0:
                n //= p
                e += 1
            ans.append((p,e))
        p += 1
    if n > 1:
        ans.append((n,1))
    return ans


def closure(m, generators):
    start = 1%m,0
    ans = {start}
    todo = [start]
    while todo:
        a,b = todo.pop()
        for c,d in generators:
            g = a*c%m,(a*d+b)%m
            if g not in ans:
                ans.add(g)
                todo.append(g)
    return frozenset(ans)


def orbit_set(m, group, s):
    return frozenset((u*s+v)%m for u,v in group)


def orbits(m, group, s):
    return sorted({orbit_set(m,group,x) for x in s},key=min)


def generates(m, s):
    if not s:
        return False
    a = min(s)
    return gcd(m,*(x-a for x in s)) == 1


def image(m, group):
    return frozenset((u%m,v%m) for u,v in group)


def quotient(m, group, s):
    im = {u for u,v in group}
    trans = {v for u,v in group if u == 1%m}
    period = m//len(trans)
    assert trans == set(range(0,m,period))
    rem = frozenset(x%period for x in s)
    assert len(rem)*len(trans) == len(s) and generates(period,rem)
    out = image(period,group)
    assert all(((u*w)%period,(u*z+v)%period)==((w*u)%period,(w*v+z)%period)
               for u,v in out for w,z in out)
    assert phi(period)//len({u for u,v in out}) <= phi(m)//len(im)
    return len(trans),period,out,rem


rng = Random(609322)
groups_tested = actions = transitive = radical = powers = 0
active = inactive = principal = translation = 0
for m in list(range(1,17))+[21,23,25,27,35,45,49,63,81,105,125,165]:
    ambient = list(product(unit(m),range(m)))
    if m <= 13:
        gens = list(combinations(ambient,2))+[(g,) for g in ambient]
    else:
        gens = [tuple(rng.choice(ambient) for _ in range(rng.randrange(1,5))) for _ in range(240)]
        gens += [((1%m,1%m),),((1%m,0),)]
        for p,e in factors(m):
            if e>1 and gcd(1+p,m)==1:
                gens.extend([((1+p,0),),((1+p,1),)])
    groups = {closure(m,g) for g in gens}
    groups_tested += len(groups)
    for group in groups:
        os = orbits(m,group,range(m))
        sets = set(os)
        sets.add(frozenset(range(m)))
        if len(os) <= 8:
            for n in (2,3):
                sets.update(frozenset().union(*xs) for xs in combinations(os,n))
        else:
            for _ in range(20):
                sets.add(frozenset().union(*rng.sample(os,2)))
        a = phi(m)//len({u for u,v in group})
        for s in sets:
            if not generates(m,s):
                continue
            actions += 1
            if orbit_set(m,group,min(s)) == s:
                t,q,gh,sh = quotient(m,group,s)
                assert len(orbits(q,gh,sh)) == 1
                multipliers = {u for u,v in group}
                kernel = {u for u,v in group if all((u*x+v-x)%q==0 for x in sh)}
                assert len(kernel) <= t and len(multipliers)==len(kernel)*len(sh)
                assert len(multipliers) <= len(s)
                transitive += 1
            m0 = prod(p for p,e in factors(m) if p%2)
            if m0 > 1:
                sm = frozenset(x%m0 for x in s)
                t,q,gh,sh = quotient(m0,image(m0,group),sm)
                translation += t>1
                pp = [p for p,e in factors(q)]
                good = [p for p in pp if len({u%p for u,v in gh})>1]
                bad = [p for p in pp if p not in good]
                aa = prod(p-1 for p in bad)
                bb = prod(p-1 for p in good)//len({tuple(u%p for p in good) for u,v in gh})
                assert aa*bb<=a
                osq = orbits(q,gh,sh)
                assigned = {o:[] for o in osq}
                for p in good:
                    # Algebraically independent check: intersect fixed-point sets.
                    center, = [x for x in range(p)
                               if all((u*x+v-x)%p==0 for u,v in gh)]
                    o = next(o for o in osq if any(x%p != center for x in o))
                    assert all(x%p != center for x in o)
                    assigned[o].append(p)
                for o,ps in assigned.items():
                    if ps:
                        assert sum(p-1 for p in ps) <= prod(p-1 for p in ps) <= bb*len(o)
                assert sum(p-1 for p,e in factors(m0)) <= a*len(s)
                active += bool(good)
                inactive += bool(bad)
                radical += 1
            for p,e in factors(m):
                if p%2==0:
                    continue
                m1 = p**e
                t,q,gh,sh = quotient(m1,image(m1,group),frozenset(x%m1 for x in s))
                if q > 1:
                    bset = {u for u,v in gh}
                    assert max(map(len,orbits(q,gh,sh))) >= len(bset)
                    principal += len(bset)>1 and all(u%p==1 for u in bset)
                assert phi(m1)<=a*len(s)
                powers += 1
assert active and inactive and principal and translation
print(f"affine groups {groups_tested}; generating invariant sets {actions}; transitive quotient checks {transitive}")
print(f"odd radical charges {radical}; odd prime-power charges {powers}")
print(f"active branches {active}; inactive branches {inactive}; principal-unit branches {principal}; with translations {translation}")
