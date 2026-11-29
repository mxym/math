#!/usr/bin/env python3
"""Exact forest/dimension checks and two rational LP certificates, no solver."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def subsets(items):
    return (tuple(items[i] for i in range(len(items)) if mask >> i & 1)
            for mask in range(1 << len(items)))


def comps(vertices, edges):
    blocks = [{i} for i in vertices]
    for i,j in edges:
        u = next(B for B in blocks if i in B)
        v = next(B for B in blocks if j in B)
        if u is not v:
            blocks.remove(v)
            u.update(v)
    return len(blocks)


def forests(n, edges):
    return tuple(F for F in subsets(edges) if len(F) == n-comps(range(n),F))


def degrees(n, edges, x):
    out = [0]*n
    for (i,j),w in zip(edges,x):
        out[i] += w
        out[j] += w
    return out


def d_rank(n, edges, d, L):
    return sum(d) + sum(comps([i for i in range(n) if d[i] >= t],
                              [(i,j) for i,j in edges if d[i]+d[j] >= L+t])
                         for t in range(1,L+1))


def d_enum(fs, d, L):
    return 2*sum(d) - max(sum(d[i]+d[j]-L for i,j in F) for F in fs)


def feasible(n, edges, x):
    caps = all(0 <= u <= 2 for u in degrees(n,edges,x)) and all(w >= 0 for w in x)
    if not caps:
        return False
    return all(sum(w for (i,j),w in zip(edges,x) if i in U and j in U) <= len(U)-1
               for U in subsets(tuple(range(n))) if U)


def value(n, edges, x):
    return sum(x) - sum(max(0,u-2) for u in degrees(n,edges,x))


def reduce_overloads(n, edges, x):
    ans = list(x)
    for v in range(n):
        left = sum(w for e,w in zip(edges,ans) if v in e) - 2
        if left <= 0:
            continue
        for j,e in enumerate(edges):
            if v in e:
                cost = min(left, ans[j])
                ans[j] -= cost
                left -= cost
        assert left == 0
    return ans


def check_certificate(n, edges, x, lam, expected, length):
    fs = forests(n,edges)
    assert feasible(n,edges,x)
    assert sum(x) == Q(expected)
    best = max(sum(lam[i]+lam[j]-1 for i,j in F) for F in fs)
    assert 2*n - 2*sum(lam) + best == Q(expected)
    d = tuple(int(length*a) for a in lam)
    assert all(Lv == a*length for Lv,a in zip(d,lam))
    assert d_enum(fs,d,length) == d_rank(n,edges,d,length) == length*(2*n-Q(expected))
    return len(fs)


n_test = n_profiles = n_clip = 0
rng = Random(384451)
for n in range(5):
    for edges in subsets(tuple(combinations(range(n),2))):
        fs = forests(n,edges)
        n_test += 1
        for L in range(1,5):
            for d in product(range(L+1),repeat=n):
                assert d_enum(fs,d,L) == d_rank(n,edges,d,L)
                n_profiles += 1
        for k in range(20):
            choices = rng.choices(fs,k=7)
            x = [Q(sum(e in F for F in choices),7) for e in edges]
            y = reduce_overloads(n,edges,x)
            assert all(0 <= v <= u for u,v in zip(x,y))
            assert feasible(n,edges,y)
            assert sum(y) >= value(n,edges,x)
            n_clip += 1
print("small graph profiles:", n_test, n_profiles, "overload mixtures:", n_clip)

# A net: a triangle with one leaf attached to every triangle vertex.
net = ((0,1),(0,2),(1,2),(0,3),(1,4),(2,5))
net_fs = check_certificate(6,net,[Q(1,2)]*3+[Q(1)]*3,[Q(1,2)]*3+[Q(1)]*3,Q(9,2),2)

# Denominator-three graph. Do not assume the proposed forests are the maximizers.
E = ((0,2),(0,4),(0,6),(1,2),(1,3),(1,9),(3,4),(4,7),(5,6),(6,9),(7,8),(7,9))
W = (3,2,1,2,2,2,3,1,3,2,3,2)
D = (2,1,3,3,2,3,1,1,3,2)
lct = Q(26,3)
eligible = forests(10,E)
tri = [(13,47,69,79),(6,12,47),(4,6,19)]
witness = [tuple(e for e in E if 10*e[0]+e[1] not in omit) for omit in tri]
assert all(F in eligible for F in witness)
assert tuple(sum(e in F for F in witness) for e in E) == W
nforests = check_certificate(10,E,[Q(w,3) for w in W],[Q(d,3) for d in D],lct,3)
highest1 = max(d_rank(10,E,d,1) for d in product(range(2),repeat=10))
packing = max(len(F) for F in eligible if max(degrees(10,F,[1]*len(F))) <= 2)
assert (highest1, packing) == (11,8)
print("certificate forest enumerations (net, denominator-three):", net_fs,nforests)
print("denominator-three certificate: 26/3; depth-three dimension: 34; height: 9; integral packing: 8")


def much_larger_family(k):
    def name(layer,i):
        return str(layer)+":"+str(i)

    def edge(a,b):
        return tuple(sorted((a,b)))

    tracks = [[name(t,i) for i in range(k-(t>=3))] for t in range(7)]
    L,R,C,A,B,Aleaf,Bleaf = tracks
    verts = [v for X in tracks for v in X]
    a = {v: 0 for v in verts}
    for i in range(k):
        a[L[i]],a[R[i]] = i,k-1-i
        if i<k-1:
            a[A[i]],a[B[i]] = i+1,k-1-i
    chosen = tuple(edge(L[i],R[i]) for i in range(k))
    links = tuple(e for i in range(k)
                  for e in (edge(R[i],C[i]),edge(C[i],L[(i+1)%k])))
    outer = tuple(e for i in range(k-1)
                  for e in (edge(R[i],A[i]),edge(B[i],L[i+1])))
    middle = tuple(edge(A[i],B[i]) for i in range(k-1))
    stems = tuple(e for i in range(k-1)
                  for e in (edge(A[i],Aleaf[i]),edge(B[i],Bleaf[i])))
    E = chosen + links + outer + middle + stems
    x = (k-1,)*k + (k,)*len(links) + (1,)*len(outer) + (k-1,)*len(middle) + (k,)*len(stems)
    assert len(verts)==7*k-4 and len(verts)==len(set(verts))
    assert len(E)==len(set(E)) and all(u!=v for u,v in E)
    m = {v:i for i,v in enumerate(verts)}
    numer = [0]*len(E)
    where = {e:i for i,e in enumerate(E)}
    for omitted in range(k):
        F = [e for j,e in enumerate(chosen) if j!=omitted]
        F.extend(links + stems + (outer if omitted==k-1 else middle))
        assert len(F) == len(verts)-comps(verts,F)
        for e in F:
            numer[where[e]] += 1
    assert tuple(numer)==x
    eidx = tuple((m[u],m[v]) for u,v in E)
    deg = degrees(len(verts),eidx,x)
    assert max(degrees(len(verts),eidx,[1]*len(E))) == 3
    assert max(deg)==2*k and all(not a[v] or deg[m[v]]==2*k for v in verts)
    assert comps(verts,E)==1
    cost = tuple(k-a[u]-a[v] for u,v in E)
    # Compute the maximum by greedy forest selection on all graph edges.
    F = []
    for e,t in sorted(zip(E,cost), key=lambda et:-et[1]):
        if t>0 and len(F)+1 == len(verts)-comps(verts,F+[e]):
            F.append(e)
    fweight = sum(cost[where[e]] for e in F)
    assert 2*sum(a.values())+fweight==sum(x)==k*(6*k-3)-1
    # Independently enumerate the full induced-subgraph constraints and
    # every forest for the smallest member.
    if k==2:
        assert feasible(len(verts),eidx,[Q(t,k) for t in x])
        assert fweight==max(sum(cost[where[e]] for e in J)
                            for J in subsets(E) if len(J)==len(verts)-comps(verts,J))
    return k


tested = [much_larger_family(k) for k in range(2,49)]
print("all-denominator family:", len(tested), "exact denominators 2 through 48;",
      sum(tested), "witness forests")
