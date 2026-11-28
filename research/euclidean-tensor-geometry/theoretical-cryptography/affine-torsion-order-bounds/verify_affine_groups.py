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
full_charges = split_coupling = nonsplit_coupling = two_parity = two_coupled = restored_two = 0
for m in list(range(1,17))+[21,23,25,27,35,45,49,63,81,105,125,165,24,40,56,72,88,120,144]:
    ambient = list(product(unit(m),range(m)))
    if m <= 13:
        gens = list(combinations(ambient,2))+[(g,) for g in ambient]
    else:
        gens = [tuple(rng.choice(ambient) for _ in range(rng.randrange(1,5))) for _ in range(240)]
        gens += [((1%m,1%m),),((1%m,0),)]
    if m in (8,24,40,56,88,120):
        def emb(q,u,v):
            a = next(x for x in unit(m) if x%q==u%q and x%(m//q)==1%(m//q))
            b = next(x for x in range(m) if x%q==v%q and x%(m//q)==0)
            return a,b
        if m%8==0 and m%16!=0:
            a2,b2 = emb(8,3,0),emb(8,5,4)
            gs=[a2,b2]
            if m//8>1:
                odd=m//8
                u=next(x for x in unit(odd) if x!=1)
                og=emb(odd,u,0)
                glued=(a2[0]*og[0]%m,0)
                gens.append((glued,b2))
                gs.append(og)
            gens.append(tuple(gs))
    if m>=4 and m%4==0:
        gens.append(((1%m,m//2),))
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
            # Full finite degree cost, including 2-primary and translations.
            direct_cost = sum((p-1)*p**(e-1) for p,e in factors(m) if p!=2 or e>=2)
            t,q,gh,sh = quotient(m,group,s)
            assert direct_cost <= a*len(s)
            restored_two += m%4==0 and q%4==2
            factorq = [(p,e) for p,e in factors(q) if p!=2 or e>=2]
            pp = {p:p**e for p,e in factorq}
            g = [p for p,e in factorq if p!=2 and len({u%p for u,v in gh})>1]
            b = [p for p,e in factorq if p not in g]
            gg = {tuple(u%pp[p] for p in g) for u,v in gh}
            bb = {tuple(u%pp[p] for p in b) for u,v in gh}
            all_u = {u for u,v in gh}
            c = len(gg)*len(bb)//len(all_u)
            assert len(gg)*len(bb)==c*len(all_u)
            split_coupling += bool(c==1 and g and b)
            nonsplit_coupling += c>1
            cost = sum(phi(pp[p]) for p in pp)
            assert cost <= phi(q)//len(all_u)*len(sh)
            for p in b:
                u_p = {u%pp[p] for u,v in gh}
                ghp = gh if c>1 else [pair for pair in gh
                       if all(pair[0]%pp[r]==1 for r in pp if r!=p)]
                assert {u%pp[p] for u,v in ghp}==u_p
                loc = image(pp[p],ghp)
                loc_orbits = orbits(pp[p],loc,{x%pp[p] for x in sh})
                if any(len(o)%len(u_p)==0 for o in loc_orbits):
                    continue
                # The only fallback needs two separate parity orbits.
                assert p==2 and len(u_p)==4
                assert all(v%2==0 for u,v in gh)
                assert all(any(len(o)%2==0 and min(o)%2==r for o in loc_orbits)
                           for r in (0,1))
                two_parity += 1
                two_coupled += c>1
            full_charges += 1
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
assert split_coupling and nonsplit_coupling and two_parity and two_coupled and restored_two
print(f"combined finite charges {full_charges}; split mixed actions {split_coupling}; coupled actions {nonsplit_coupling}")
print(f"two-parity actions {two_parity}; two-parity coupled {two_coupled}; restored 2-primary weight {restored_two}")
