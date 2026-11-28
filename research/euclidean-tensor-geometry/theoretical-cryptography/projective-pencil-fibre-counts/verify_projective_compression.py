#!/usr/bin/env python3
"""Trace-free projective line compression on exact split-domain tree instances."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from random import Random


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def direction(a):
    lead = next((x for x in a if x), None)
    assert lead is not None, "zero final vector violates fixture assumptions"
    z = Q(lead)
    return tuple(Q(x)/z for x in a)


class Excess(Exception):
    pass


def collect(domains,bags,neighbors,local,k,q,stats):
    zero = (Q(0),)*k
    assigns = {t: list(product(*(domains[v] for v in vs))) for t,vs in bags.items()}
    bagpos = {t: {v:i for i,v in enumerate(vs)} for t,vs in bags.items()}
    sep = {(t,u):tuple(sorted(set(bags[t]) & set(bags[u])))
           for t in bags for u in neighbors[t]}

    def restrict(t,u,x):
        return tuple(x[bagpos[t][v]] for v in sep[t,u])

    @lru_cache(None)
    def witness(t,u,st):
        for a in assigns[t]:
            if u is not None and restrict(t,u,a) != st:
                continue
            vec = local[t].get(a)
            if vec is None:
                continue
            for v in neighbors[t]:
                if v != u:
                    z = witness(v,t,restrict(t,v,a))
                    if z is None:
                        break
                    vec = add(vec,z)
            else:
                return vec
        return None

    def normalize(data,e):
        lights = {}
        heavy = {}
        for p,d,m in data:
            h = direction(add(p,e))
            if d is not None:
                if d != h:
                    raise Excess("off-pencil heavy")
                if h in heavy:
                    p0,c = heavy[h]
                    heavy[h] = (p0,c+m)
                    stats["line-union"] += 1
                else:
                    heavy[h] = (p,m)
            else:
                P = lights.setdefault(h,Counter())
                P[p] += m
        if len(set(lights)|set(heavy)) > q:
            raise Excess("too many pencil lines")
        out = []
        for h,(p,c) in heavy.items():
            P = lights.pop(h,Counter())
            if P:
                stats["absorb point"] += 1
            out.append((p,h,c+sum(P.values())))
        for h,P in lights.items():
            if len(P) > q:
                stats["compress"] += 1
                out.append((next(iter(P)),h,sum(P.values())))
            else:
                out.extend((p,None,c) for p,c in P.items())
        assert len(out) <= q*q+q
        return out

    def join(left,right,e):
        rows = []
        for p,d,m in left:
            for z,h,n in right:
                if d is not None and h is not None:
                    if d != h:
                        raise Excess("nonparallel heavy join")
                    stats["parallel join"] += 1
                rows.append((add(p,z),d if d is not None else h,m*n))
        return normalize(rows,e)

    def table(t,u):
        children = [v for v in neighbors[t] if v != u]
        incoming = {v: table(v,t) for v in children}
        out = {}
        for a,local_vec in local[t].items():
            st = restrict(t,u,a) if u is not None else ()
            e = witness(u,t,st) if u is not None else zero
            if e is None:
                continue
            states = [restrict(t,v,a) for v in children]
            outside = [witness(v,t,x) for v,x in zip(children,states)]
            if any(z is None for z in outside):
                continue
            cur = [(local_vec,None,1)]
            for i,(v,key) in enumerate(zip(children,states)):
                ref = e
                for z in outside[i+1:]:
                    ref = add(ref,z)
                cur = join(cur,incoming[v][key],ref)
            out[st] = normalize(out.get(st,[])+cur,e)
        return out

    root = next(iter(bags))
    if witness(root,None,()) is None:
        return Counter()
    try:
        root_entries = table(root,None)[()]
    except Excess:
        return None
    out = Counter()
    for p,d,m in root_entries:
        h = direction(p)
        assert d is None or d == h
        out[h] += m
    return out


def brute(dom,bags,local,k):
    out = Counter()
    for a in product(*dom):
        vec = (0,)*k
        for t,vs in bags.items():
            p = local[t].get(tuple(a[v] for v in vs))
            if p is None:
                break
            vec = add(vec,p)
        else:
            out[direction(vec)] += 1
    return out


rng = Random(3409178)
bags = {0:(0,1),1:(1,2),2:(1,3),3:(0,4),4:(2,5)}
nbr = {0:[1,2,3],1:[0,4],2:[0],3:[0],4:[1]}
stats = Counter()
tests = atoms = 0
for _ in range(80):
    k = 2+rng.randrange(2)
    local = {}
    dom = [[0,1,2]]+[[0,1] for _ in range(5)]
    for t,vs in bags.items():
        local[t] = {}
        for v in product(*(dom[q] for q in vs)):
            if rng.randrange(7):
                # The first coordinate is positive globally, the others
                # include signed rationals and may vary over all cases.
                local[t][v] = (Q(rng.randrange(1,4)) if t == 0 else Q(0),)+tuple(
                    Q(rng.randrange(-4,5),rng.randrange(1,4)) for _ in range(k-1))
    exact = brute(dom,bags,local,k)
    for q in sorted({1,2,3,max(1,len(exact)-1),max(1,len(exact)),len(exact)+1}):
        got = collect(dom,bags,nbr,local,k,q,stats)
        assert (got is None) == (len(exact) > q)
        if got is not None:
            assert got == exact
        tests += 1
    atoms += len(exact)

# Two 48-bit arms with an actual shared selector. Each arm's affine line
# does not pass through the origin: its transverse translation is cancelled
# by its sibling, so the completion offset is essential. Selector 2 adds a
# light point to the same root direction as the heavy selector-0 arm sum.
n = 48
dom = [[0,1,2]]+[[0,1] for _ in range(2*n)]
bags = {0:(0,),**{j:(0,j) for j in range(1,2*n+1)}}
nbr = {j:[] for j in bags}
for j in range(1,2*n+1):
    p = 0 if j in (1,n+1) else j-1
    nbr[p].append(j)
    nbr[j].append(p)
rays = {(0,):(1,0,0), (1,):(1,1,1), (2,):(1,0,0)}
local = {0:rays}
for j in range(1,2*n+1):
    local[j] = {}
    for z,b in product(range(3),range(2)):
        p = tuple(c*b*2**(j-1)*(z!=2) for c in rays[z,])
        shift = (0,0,17 if j==1 else -17 if j==n+1 else 0)
        local[j][z,b] = add(p,shift)
large_stats = Counter()
assert collect(dom,bags,nbr,local,3,1,large_stats) is None
got = collect(dom,bags,nbr,local,3,2,large_stats)
assert got == {(1,0,0):2**(2*n+1),(1,1,1):2**(2*n)}
assert large_stats["parallel join"] and large_stats["compress"] and large_stats["absorb point"]
print(f"PASS: {tests} projected tree thresholds over {atoms} brute directions; exact 96-bit two-arm projective counts with line/line joins and point absorption")
