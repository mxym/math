"""Split primary-message convolution against full tensor ideal ranks."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random

ORDER = 5


def jet(a):
    return tuple(Q(a**j, factorial(j)) for j in range(ORDER+1))


def plus(a, b):
    return tuple(x+y for x,y in zip(a,b))


def times(a, b):
    return tuple(sum(a[k]*b[j-k] for k in range(j+1)) for j in range(ORDER+1))


def sc(c, a):
    return tuple(c*x for x in a)


ZERO = sc(0, jet(0))


def rank(rows):
    piv = {}
    for row in rows:
        v = {i: Q(x) for i,x in row.items() if x}
        while v:
            j = min(v)
            if j not in piv:
                z = v[j]
                piv[j] = {i:x/z for i,x in v.items()}
                break
            z = v[j]
            for i,x in piv[j].items():
                a = v.get(i,0)-z*x
                if a:
                    v[i] = a
                else:
                    v.pop(i,None)
    return len(piv)


def ideal_dim(n, rels):
    return 2**n-rank({u|v:a for v,a in p.items() if not u&v}
                    for p in rels for u in range(2**n))


def place(m, src, dst):
    return sum(1<<dst.index(v) for j,v in enumerate(src) if (m>>j)&1)


def comb(a, b):
    o = defaultdict(lambda: ZERO)
    for i, p in a.items():
        for j, q in b.items():
            h = min(i, j)
            o[h] = plus(o[h], times(p, q))
    return o


def messages(bags, parents, local):
    children = [[] for _ in bags]
    for t, p in enumerate(parents):
        if p >= 0:
            children[p].append(t)
    sep = [() if p<0 else tuple(sorted(set(bags[t]) & set(bags[p])))
           for t,p in enumerate(parents)]
    assert all(len(s)<=1 for s in sep)
    mem = {}
    for t in reversed(range(len(bags))):
        B = bags[t]
        msg = defaultdict(lambda: ZERO)
        for label in product((0,1), repeat=len(B)):
            required, a = local[t][label]
            rels = list(required)
            by = {}
            for c in children[t]:
                S = sep[c]
                key = tuple(label[B.index(v)] for v in S)
                z = {j:q for (s,j),q in mem[c].items() if s==key}
                by[S] = comb(by[S], z) if S in by else z
            for selection in product(*(x.items() for x in by.values())):
                P = jet(a)
                I = list(rels)
                for S, (j, p) in zip(by, selection):
                    P = times(P, p)
                    if S and j==1:
                        I.append({1<<B.index(S[0]):1})
                length = ideal_dim(len(B), I)
                if not sep[t]:
                    entries = [((), 1, length)]
                else:
                    v = B.index(sep[t][0])
                    k1 = ideal_dim(len(B), I+[{1<<v:1}])
                    entries = [((label[v],), 1, 2*k1-length),
                               ((label[v],), 2, length-k1)]
                for s, j, m in entries:
                    assert m>=0
                    if m:
                        msg[s,j] = plus(msg[s,j], sc(m,P))
        mem[t] = msg
    return mem[0][(),1]


def global_oracle(bags, local):
    vars = tuple(sorted(set().union(*map(set,bags))))
    counts = defaultdict(int)
    for label in product((0,1), repeat=len(vars)):
        eta, rels = 0, []
        for B, table in zip(bags, local):
            chosen = tuple(label[vars.index(v)] for v in B)
            I, a = table[chosen]
            eta += a
            rels += [{place(m,B,vars):c for m,c in p.items()} for p in I]
        d = ideal_dim(len(vars), rels)
        if d:
            counts[eta] += d
    result = ZERO
    for value, d in counts.items():
        result = plus(result, sc(d,jet(value)))
    return result, counts


rng = Random(171634)
structures = (
    ([(0,1),(0,2),(0,3),(1,4)], [-1,0,0,0]),
    ([(0,1),(1,2),(2,3),(3,4)], [-1,0,1,2]),
    ([(0,1),(0,2),(2,3),(4,)], [-1,0,1,0]),
)
checked = coincident = 0
for bags, parents in structures:
    for run in range(9):
        local = []
        for bag in bags:
            table = {}
            for x in product((0,1), repeat=len(bag)):
                rels = rng.choice(([],[{1:1}],[],[{(1<<len(bag))-1:1}],
                                   [{0:1}],[]))
                # Force an unramified branch or a local length loss via rels.
                table[x] = (rels, rng.randrange(-3,4))
            local.append(table)
        jet_ref, weights = global_oracle(bags,local)
        assert messages(bags,parents,local)==jet_ref
        checked += 1
        coincident += len(weights)<sum(weights.values())

# Unique reduced geometric point but scheme length 5 for the 3-vertex path.
B = [(0,1),(1,2)]
L = [{x: (([{3:1}] if x==(0,0) else [{0:1}]), 7*(i==0))
    for x in product((0,1),repeat=2)} for i in range(2)]
J, counts = global_oracle(B,L)
assert counts=={7:5} and J==messages(B,[-1,0],L)
print(f"split ramified joins: {checked} full-scheme jet comparisons, {coincident} with support/length difference")
print("single-value fixture: support {7}, true scheme multiplicity 5")
