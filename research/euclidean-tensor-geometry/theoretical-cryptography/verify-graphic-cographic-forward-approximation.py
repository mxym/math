#!/usr/bin/env python3
"""Exact small-instance checks, not an approximation routine."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod
from operator import xor
from functools import reduce

def bits(n):
    return product(range(2), repeat=n)

def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s-1) & mask

def masks(n):
    return range(1 << n)

def members(s):
    while s:
        b = s & -s
        yield b.bit_length()-1
        s ^= b

def match_count(n, edges, removed=()):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        assert u != v
        adj[u].append((v,w))
        adj[v].append((u,w))

    @cache
    def go(s):
        if not s:
            return 1
        i = min(members(s), key=lambda i: sum(bool(s & (1<<j)) for j,w in adj[i]))
        b = 1<<i
        return sum(w * go(s ^ b ^ (1<<j)) for j,w in adj[i] if s & (1<<j))

    return go(((1<<n)-1) ^ sum(1<<j for j in removed))

def gate(d, target):
    if d == 0:
        assert target == 0
        return 0, []
    if d == 1:
        return (1, []) if target else (2, [(0,1)])
    if d == 2:
        return (3, [(0,2),(1,2)]) if target else (2, [(0,1)])
    if d == 3:
        return ((3, [(0,1),(0,2),(1,2)]) if target
                else (4, [(0,3),(1,3),(2,3),(0,1)]))
    raise ValueError(d)

def check_gates():
    ct = 0
    for d in range(1,4):
        for t in range(2):
            n, ed = gate(d,t)
            for s in masks(d):
                assert match_count(n, [(u,v,1) for u,v in ed], list(members(s))) == (s.bit_count()%2 == t)
                ct += 1
    for d in range(4,8):
        for x in bits(d):
            for t in range(2):
                matches = 0
                for y in bits(d-2):
                    good = (x[0]^x[1]^y[0]) == 0
                    good &= all((y[j-2]^x[j]^y[j-1]) == 0 for j in range(2,d-1))
                    good &= (y[-1]^x[-1]) == t
                    matches += good
                assert matches == ((sum(x)%2) == t)
                ct += 1
    return ct

def unit():
    return 4, [(0,2),(2,3),(3,1)], (0,1)

def compose(gadgets, parallel=False):
    edges, next_i = [], 2
    joins = list(range(next_i,next_i+len(gadgets)-1)) if not parallel else []
    next_i += len(joins)
    endpoints = [0]+joins+[1]
    for i,(n,ge,(a,b)) in enumerate(gadgets):
        mapping = {a:0,b:1} if parallel else {a:endpoints[i],b:endpoints[i+1]}
        for j in range(n):
            if j not in mapping:
                mapping[j] = next_i
                next_i += 1
        edges.extend(tuple(sorted((mapping[u],mapping[v]))) for u,v in ge)
    assert len(edges) == len(set(edges)) and (0,1) not in edges
    assert next_i%2 == 0
    return next_i, edges, (0,1)

def integer_gadget(a):
    g = unit()
    for bit in bin(a)[3:]:
        g = compose((g,unit(),compose((unit(),unit()),True)))
        if bit == '1':
            g = compose((g,unit()),True)
    return g

def check_weights():
    count = 0
    for a in range(1,13):
        for b in range(1,13):
            n,ed,ts = compose((integer_gadget(a),integer_gadget(b),unit()))
            ed = [(u,v,1) for u,v in ed]
            assert match_count(n,ed,ts) == b
            assert match_count(n,ed) == a
            assert all(match_count(n,ed,[u]) == 0 for u in ts)
            count += 1
    return count

def check_graphic():
    ct = 0
    possible = list(combinations(range(4),2))
    for s in masks(len(possible)):
        es = [possible[i] for i in members(s)]
        inc = [[i for i,e in enumerate(es) if v in e] for v in range(4)]
        weights = [F(j%5+1, j%3+2) for j in range(len(es))]
        hist = defaultdict(F)
        for sel in masks(len(es)):
            x = reduce(xor, ((1<<es[i][0])^(1<<es[i][1]) for i in members(sel)),0)
            hist[x] += prod(weights[i] for i in members(sel))
        for x in masks(4):
            if any(not inc[v] and x & (1<<v) for v in range(4)):
                assert hist[x] == 0
                continue
            n,ed,ports = 0,[],{}
            for v in range(4):
                k,local = gate(len(inc[v]), (x>>v)&1)
                for j,e in enumerate(inc[v]):
                    ports[v,e] = n+j
                ed.extend((n+u,n+w,1) for u,w in local)
                n += k
            ed.extend((ports[v,i],ports[w,i],weights[i]) for i,(v,w) in enumerate(es))
            assert match_count(n,ed) == hist[x]
            ct += 1
    return ct

def cut(es, x):
    return sum(1<<i for i,(u,v) in enumerate(es) if ((x>>u)^(x>>v))&1)

def probability(z, ps):
    return prod(p if (z>>i)&1 else 1-p for i,p in enumerate(ps))

def check_cut_sums():
    c = 0
    poss = list(combinations(range(4),2))
    for s in masks(len(poss)):
        es = [poss[i] for i in members(s)]
        cs = {cut(es,x) for x in masks(4)}
        mult = (1<<4)//len(cs)
        ps = [F(1+(i%3),5) for i in range(len(es))]
        for z in masks(len(es)):
            expected = sum(probability(z^d,ps) for d in cs)
            assert sum(probability(z^cut(es,x),ps) for x in masks(4)) == mult*expected
            c += 1
    m = ((F(1,2),F(1)),(F(1),F(1,2)))
    for x,y in product(range(2),repeat=2):
        assert sum(m[x][b]*m[b][a]*m[a][y] for b,a in bits(2)) == F(13+(x!=y),8)
        c += 1
    for n in range(101):
        k = 16*(n+4)
        assert F(14,13)**k > 2**(n+4)
        c += 1
    return c

def exact_ratio(V, edges, unary, v):
    result = [F(0),F(0)]
    V = tuple(sorted(V))
    for mask in bits(len(V)):
        s = dict(zip(V,mask))
        w = prod(unary[u][s[u]] for u in V)
        w *= prod((b if s[a]!=s[d] else f) for (a,d),(f,b) in edges.items())
        result[s[v]] += w
    return result[0]/result[1]

def cavity_ratio(V, edges, unary, v):
    nxt = {e:t for e,t in edges.items() if v not in e}
    ne = [(b if a==v else a,w) for (a,b),w in sorted(edges.items()) if v in (a,b)]
    cur = unary.copy()
    for u,(a,b) in ne:
        c,d = cur[u]
        cur[u]=(c*b,d*a)
    y = unary[v][0]/unary[v][1]
    for u,(a,b) in ne:
        c,d = unary[u]
        cur[u]=(c,d)
        r = cavity_ratio(V-{v},nxt,cur,u)
        y *= (a*r+b)/(b*r+a)
        cur[u]=(c*a,d*b)
    return y

def check_cavity():
    c = 0
    poss = list(combinations(range(4),2))
    for s in masks(len(poss)):
        V = set(range(4))
        for switch in range(3):
            ed={}
            for i in members(s):
                p=F(2+(i%2),6)
                ed[poss[i]]=(p,1-p) if (i+switch)%3 else (1-p,p)
            unary = {u:(F(1+(u+switch)%3,3),F(2+(u+2*switch)%3,4)) for u in V}
            for v in V:
                assert exact_ratio(V,ed,unary,v)==cavity_ratio(V,ed,unary,v)
                c += 1
    return c

def spans(a,s):
    out = {0}
    for i in members(s):
        out |= {x^a[i] for x in out}
    return out

def check_span():
    c=0
    alph=[F(0),F(1,4),F(1,3),F(1,2)]
    for A in product(range(4),repeat=3):
        for ps in (tuple(alph[(i+shift)%4] for i in range(3)) for shift in range(4)):
            direct=defaultdict(F)
            span_terms=[]
            for s in masks(3):
                direct[reduce(xor,(A[i] for i in members(s)),0)] += probability(s,ps)
                V=spans(A,s)
                span_terms.append((V,probability(s,[2*p for p in ps])/len(V)))
            assert all(sum(w for V,w in span_terms if x in V)==direct[x] for x in range(4))
            for s in masks(3):
                b=prod(ps[i]/(1-ps[i]) for i in members(s))
                assert all(direct[x] >= b*direct[0] for x in spans(A,s))
                c += 1
    return c

if __name__ == "__main__":
    print("PASS gate+split, rational weights, matching, cut-sum, cavity, span:",
          check_gates(), check_weights(), check_graphic(), check_cut_sums(), check_cavity(), check_span())
