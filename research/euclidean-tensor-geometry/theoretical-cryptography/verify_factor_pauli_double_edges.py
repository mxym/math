#!/usr/bin/env python3
"""Exact finite checks for the double-edge Pauli flip graph theorem."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

import verify_factor_pauli_information_packing as pack
import verify_factor_pauli_all_subcubic as sub

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z = (F(0), F(0))
roots = pack.roots
add, mul = pack.plus, pack.mul
scale, char = sub.scale, sub.char


def offsets(ds):
    o = 0
    for d in ds:
        yield o
        o += d


def assignments(ds):
    for a in product(*(range(1 << d) for d in ds)):
        yield a, sum(x << o for x, o in zip(a, offsets(ds)))


def fields(laws):
    return [len(row).bit_length() - 1 for row in laws]


def norm2(z):
    return sum(v*v for v in z)


def exact_product(c, a, E, laws):
    ds = fields(laws)
    K, t, U = sub.support_data(c, a, E)
    L = sub.coset(U, 0)
    ws = [[sum(v*char(y, x) for x, v in enumerate(p))
           for y in range(len(p))] for p in laws]
    ans = Z
    for y in sub.coset(K, t):
        coef = sub.fourier(c, a, E, L, y)
        assert norm2(coef) == F(1, 1 << len(K))
        z = F(1)
        for o, d, w in zip(offsets(ds), ds, ws):
            z *= w[(y >> o) & ((1 << d)-1)]
        ans = add(ans, scale(coef, z))
    return ans


def brute_product(c, a, E, laws):
    out = Z
    for xs, x in assignments(fields(laws)):
        w = F(1)
        for t, row in zip(xs, laws):
            w *= row[t]
        out = add(out, scale(roots[sub.qvalue(c, a, E, x)], w))
    return out


def mask_audit(c, a, E, laws, p):
    theta = 2*p-p*p
    ds = fields(laws)
    cells = [((1 << d)-1) << o for d, o in zip(ds, offsets(ds))]
    B = sub.col_mat(a, E)
    r = pack.rank(B)
    assert all(min(row)*len(row) >= theta for row in laws)
    mask_prob = [theta**s.bit_count()*(1-theta)**(len(ds)-s.bit_count())
                 for s in range(1 << len(ds))]
    ranks = {}
    for s in range(1 << len(ds)):
        u = sum(x for i, x in enumerate(cells) if s >> i & 1)
        ranks[s] = pack.rank(B[i] & u for i in range(len(B)) if u >> i & 1)
    t = sum(w*F(3, 4)**ranks[s] for s,w in enumerate(mask_prob))
    # Choose a column minor and row pivots from its transpose.
    J = []
    for i, v in enumerate(B):
        if pack.rank([B[z] for z in J]+[v]) > len(J):
            J.append(i)
    I = []
    for i in range(len(B)):
        row = sum(((B[j] >> i)&1) << l for l,j in enumerate(J))
        if pack.rank([v for _,v in I]+[row]) > len(I):
            I.append((i,row))
    assert len(I) == len(J) == r
    d = max(ds)
    W = [p**s.bit_count()*(1-p)**(len(ds)-s.bit_count())
         for s in range(1 << len(ds))]
    exp_rational_bound = F(0)
    for s1, w in enumerate(W):
        u = sum(x for i,x in enumerate(cells) if s1 >> i & 1)
        k = sum(u >> i & 1 for i, _ in I)
        cap = (1-p/4)**((k+d-1)//d)
        assert sum(w2*F(3,4)**ranks[s1|s2] for s2,w2 in enumerate(W)) <= cap
        exp_rational_bound += w*cap
    assert t <= exp_rational_bound
    v = exact_product(c, a, E, laws)
    assert v == brute_product(c, a, E, laws)
    assert norm2(v) <= t*t
    return r


def comps(n, edges, avoid=-1):
    A = [set() for _ in range(n)]
    for e,(i,j) in edges.items():
        if e == avoid:
            continue
        A[i].add(j)
        A[j].add(i)
    C, id0 = [], {}
    for i in range(n):
        if i in id0:
            continue
        id0[i] = len(C)
        q = [i]
        for k in q:
            for l in A[k]:
                if l not in id0:
                    id0[l] = len(C)
                    q.append(l)
        C.append(q)
    return C,id0


def signs(x):
    return x.bit_count() & 1


def solve_n(n, edges, rhs):
    I = sorted(edges)
    X = [(1<<edges[e][0])^(1<<edges[e][1]) for e in I]
    K,t = pack.kernel_and_solve(X,rhs)
    def reorder(v):
        return sum(((v>>i)&1)<<e for i,e in enumerate(I))
    return [reorder(v) for v in K],None if t is None else reorder(t)


def layout(n, E, rhs):
    raw = defaultdict(list)
    ed = {}
    for j, (x, _, _, _) in enumerate(E):
        a = x.bit_length()-1
        b = (x & -x).bit_length()-1
        assert a != b and x.bit_count()==2
        raw[b,a].append(j)
        ed[j]=(b,a)
    degree = [sum(i in e for e in ed.values()) for i in range(n)]
    assert max(degree, default=0) <= 3 and max(map(len,raw.values()),default=0)<=2
    markers = {}
    image = list(range(n))
    singles = {}
    for (i,j),v in raw.items():
        if len(v)==2:
            image[j]=i
            markers[i]=v
        else:
            singles[v[0]]=(i,j)
    pre = defaultdict(list)
    for i,v in enumerate(image):
        pre[v].append(i)
    bit = {v:sum(1<<i for i in L) for v,L in pre.items()}
    def qr(h):
        return sum(signs(B&h)<<v for v,B in bit.items())
    X = {e:tuple(sorted((image[i],image[j]))) for e,(i,j) in singles.items()}
    assert all(i!=j for i,j in X.values())
    cs, ca = comps(n,X)
    y = qr(rhs)
    if any(signs(y & sum(1<<i for i in comp)) for comp in cs):
        return None
    fixed = 0
    for e,(u,v) in list(X.items()):
        ds, da = comps(n,X,e)
        if da[u]!=da[v]:
            w=signs(y & sum(1<<i for i in ds[da[u]]))
            if w:
                fixed |= 1<<e
    brid = []
    for e,(u,v) in list(X.items()):
        if comps(n,X,e)[1][u]!=comps(n,X,e)[1][v]:
            brid.append(e)
    for e in brid:
        del X[e]
    h = rhs
    for e in brid:
        if fixed >> e & 1:
            h ^= E[e][0]
    y = qr(h)
    cs, ca = comps(n,X)
    isolated = []
    k4 = []
    outside_markers = set(markers)
    dead = set()
    for v in cs:
        edges=[e for e,(i,j) in X.items() if i in v]
        if len(v)==2 and len(edges)==2:
            mk = [i for i in v if i in markers]
            assert mk
            outside_markers.difference_update(mk)
            isolated.append((edges,mk))
            dead.update(edges)
        if len(v)==4 and len(edges)==6:
            assert not set(v)&markers.keys()
            assert len({X[e] for e in edges})==6
            k4.append(edges)
            dead.update(edges)
    core = {e:w for e,w in X.items() if e not in dead}
    assert len(set(core.values()))==len(core)
    yh = y
    for edges,mk in isolated+[(p,[]) for p in k4]:
        # All quotient constraints in a removed component are internally solved.
        covered = set().union(*(set(X[e]) for e in edges))
        yh &= ~sum(1<<i for i in covered)
    return ed,markers,core,brid,fixed,h,yh,isolated,k4,outside_markers


def masks_of(E, ed, query, h, dimensions):
    subed = {i: ed[i] for i in query}
    vertices = set().union(*(set(v) for v in subed.values()))
    kernel,t = solve_n(0,subed,h & sum(1<<x for x in vertices))
    assert t is not None and len(kernel)==dimensions
    return pack.all_affine(kernel,t)


def w(e, s, E):
    v = F(1)
    for i in e:
        if s >> i & 1:
            v *= abs(E[i][-1])
    return v


def weight_sqr_denom(E,es):
    v=F(1)
    for e in es:
        v*=1+E[e][-1]**2
    return v


def circuit_audit(n,E,a,b,apply_cut=False):
    rhs=a^b
    plan=layout(n,E,rhs)
    X=[x for x,_,_,_ in E]
    K,t=pack.kernel_and_solve(X,rhs)
    if plan is None:
        assert t is None
        return None
    ed,markers,core,brid,fixed,h,y,isolated,k4,outside_markers = plan
    qedges = sorted(core)
    qX=[(1<<core[e][0])^(1<<core[e][1]) for e in qedges]
    Kr,tr=pack.kernel_and_solve(qX,y)
    assert tr is not None and t is not None
    # Reset X labels of single gates to those in the contracted graph.
    qg=[(x,0,0,E[e][-1]) for x,e in zip(qX,qedges)]
    I=pack.find_pack(qX,9,4)
    assert I is not None
    eps=F(7,8)
    retained,_=pack.heavy(qX,Kr,tr,qg,I,9,4,eps)
    out=Z
    core_mass_raw = F(0)
    seen=set()
    for u in pack.all_affine(Kr,tr):
        ur=sum(((u>>i)&1)<<e for i,e in enumerate(qedges))
        h_fixed=h
        for i,e in enumerate(qedges):
            if u >> i & 1:
                h_fixed ^= E[e][0]
        choices=[]
        W=[]
        def block(L,d):
            ss=masks_of(E,ed,L,h_fixed,d)
            mass=[w(L,s,E) for s in ss]
            M=sum(mass)
            assert M**2 <= weight_sqr_denom(E,L)
            choices.append(ss)
            W.append((M,[x/M for x in mass]))
        for edges,mk in isolated:
            block(edges+[e for j in mk for e in markers[j]],1+len(mk))
        for j in outside_markers:
            block(markers[j],1)
        for L in k4:
            block(L,3)
        core_mass_raw+=w(qedges,ur,E)
        for aa,v in assignments(fields([q for _,q in W])):
            s=fixed|ur|sum(B[p] for p,B in zip(aa,choices))
            assert s not in seen
            seen.add(s)
            y0=0
            for e,x in enumerate(X):
                if s >> e & 1:
                    y0 ^= x
            assert y0==rhs
        if apply_cut and u not in retained:
            continue
        def qfun(x):
            s=fixed|ur
            for L,o,d in zip(choices,offsets(fields([q for _,q in W])),
                             fields([q for _,q in W])):
                s |= L[(x>>o)&((1<<d)-1)]
            return sub.mod2phase(E,s,a)
        c,aa,EE=sub.desc(sum(fields([q for _,q in W])),qfun)
        prob=[q for _,q in W]
        v=exact_product(c,aa,EE,prob)
        z=w(qedges+brid,ur|fixed,E)
        for M,_ in W:
            z*=M
        out=add(out,scale(v,z))
    expected=set(pack.all_affine(K,t))
    assert seen==expected
    assert core_mass_raw**2 <= weight_sqr_denom(E,qedges)
    direct=Z
    for s in expected:
        direct=add(direct,scale(roots[sub.mod2phase(E,s,a)],w(range(len(E)),s,E)))
    if apply_cut:
        assert norm2(add(direct,scale(out,-1))) <= (eps/4)**2*weight_sqr_denom(E,range(len(E)))
    else:
        assert out==direct
    return (len(k4),len(isolated),sum(len(mk)==2 for _,mk in isolated),len(brid))


def k4_check():
    one=sub.dichotomy([F(1)]*6,0)
    assert one[0]=="uniform"
    moderate=sub.dichotomy([F(1,2)]*6,0)
    assert moderate[0]=="bad"
    small=sub.dichotomy([F(1,10**10)]*6,0)
    assert small[0]=="deterministic"
    d=small[1][-1]
    assert (sum(small[1][2][1:]))**2 <= 4900*d**3
    return 3


def main():
    rng=Random(86119)
    mr=0
    for j in range(64):
        ds=[rng.randrange(1,4) for _ in range(1+j%4)]
        n=sum(ds)
        p=F(1+j%4,5)
        theta=2*p-p*p
        laws=[]
        for d in ds:
            raw=[rng.randrange(1,30) for _ in range(1<<d)]
            laws.append([theta/(1<<d)+(1-theta)*F(x,sum(raw)) for x in raw])
        a=[rng.randrange(4) for _ in range(n)]
        E=[1<<i|1<<j for i,j in combinations(range(n),2) if rng.randrange(2)]
        mr=max(mr,mask_audit(rng.randrange(4),a,E,laws,p))
    fixtures = [
        [(0,1),(0,1),(0,2),(1,2),(2,3),(3,4),(4,5),(5,3)],
        [(0,1),(0,1),(2,3),(2,3),(0,2),(1,3)],
        [(0,1),(0,1),(1,2),(2,3),(3,0)],
        list(combinations(range(4),2))+[(4,5),(4,5),(4,6),(5,6),
                                        (6,7),(7,8),(8,9),(9,7)],
        [(0,1),(0,1),(2,3),(2,3),(4,5),(4,5)],
        [(0,1),(0,1),(1,2),(2,3),(3,4),(4,5),(4,5),
         (0,6),(6,7),(7,8),(8,5),(2,7),(3,8)],
        []]
    records=set()
    trials=0
    for j in range(84):
        if j%2==0:
            P=fixtures[j//2%len(fixtures)].copy()
        else:
            P=[]
            D=[0]*9
            candidates=list(combinations(range(9),2))
            for _ in range(13):
                a,b=rng.choice(candidates)
                if D[a]<3 and D[b]<3 and P.count((a,b))<2:
                    P.append((a,b));D[a]+=1;D[b]+=1
        n=max((i for e in P for i in e),default=1)+1
        rng.shuffle(P)
        vals=[F(-2),F(-1,2),F(1),F(3,2)]
        E=[((1<<i)|(1<<j),rng.randrange(1<<n),rng.randrange(2),rng.choice(vals))
           for i,j in P]
        # Arbitrary extreme tangents on the uncontracted K4 as allowed by scope.
        if j%2==0 and j//2%len(fixtures)==3:
            E=[(x,z,k,(F(1,10**9) if j%4 else F(-1,10**9)) if max(P[i])<4 else t)
               for i,(x,z,k,t) in enumerate(E)]
        a=rng.randrange(1<<n)
        b=a
        for x,_,_,_ in E:
            if rng.randrange(2):
                b^=x
        records.add(circuit_audit(n,E,a,b))
        circuit_audit(n,E,a,b,True)
        assert circuit_audit(n,E,a,b^1) is None
        trials+=1
    assert any(k and p for k,p,mm,bb in records)
    assert any(mm for k,p,mm,bb in records)
    assert any(p and bb for k,p,mm,bb in records)
    print("PASS", {"mask_cases":64,"max_polar_rank":mr,"graphs":trials,
                   "mixed_sign_paths":2*trials,"inconsistent":trials,
                   "K4_types":k4_check(),"quotient_profiles":len(records)})


if __name__=="__main__":
    main()
