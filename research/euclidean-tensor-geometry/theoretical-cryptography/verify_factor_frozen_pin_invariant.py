
"""Conserved local |+> mass from the fixed NAE cube hypergraph."""
from fractions import Fraction as F
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def planes(directions):
    out=[]
    for a,b in directions:
        P=[[] for _ in range(3)]
        for x in range(3):
            for y in range(3):
                P[(a*x+b*y)%3].append(3*x+y)
        out.append(tuple(tuple(g) for g in P))
    return tuple(out)


def cb(n,M):
    masks={sum(1<<w for w in g) for B in M for g in B}
    return [x for x in range(1<<n) if all((x&z) not in (0,z) for z in masks)]


def project_bounds(n,yes,w):
    L=set(yes)
    V=np.array([x for x in yes if not ((x>>w)&1) and (x^(1<<w)) in L],dtype=np.uint32)
    if not len(V):return 0,F(0),F(0)
    G=1<<np.bitwise_count(V[:,None]&V).astype(np.int64)
    assert np.all(G.diagonal() == 1<<np.bitwise_count(V).astype(np.int64))
    assert np.all(G>0)
    scale=1<<46
    W=np.rint(np.linalg.solve(G.astype(np.float64),np.ones(len(V)))*scale)
    assert np.isfinite(W).all() and float(np.max(np.abs(W)))<2.0**52
    a=W.astype(np.int64).astype(object)
    z=G.astype(object)@a
    val=F(2*sum(a)*scale-a@z,scale**2)
    r=scale-z
    add=F(r@r,scale**2)*F(8,3)**(n-1)
    assert 0<val<=val+add<=1
    return len(V),val,val+add


def independent_gate_check():
    # Direct unnormalized integer vectors in the computational basis,
    # independent from the Gram compression used on the frozen cases.
    n=9
    M=planes(((1,0),(0,1),(1,1)))
    ncolor=set(cb(n,M))
    tags={sum(1<<w for w in g) for B in M for g in B}
    good=set()
    for x in range(1<<n):
        is_fixed=True
        for g in tags:
            # Nonzero entries of the dual product vector on each fibre.
            # A reflected three-bit Walsh signed sum vanishes fibrewise,
            # and an even reflection has its negative 111 line.
            even=0;odd=0
            u=g
            while True:
                if u&x==0:
                    even+=int(u==g)
                    odd+=(-1)**u.bit_count()
                if u==0:break
                u=(u-1)&g
            if even or odd:
                is_fixed=False
                break
        if is_fixed:good.add(x)
    assert good==ncolor
    # Build Gram entries by explicit spectator products on one wire.
    w=3
    V=[x for x in ncolor if not x>>w&1 and (x^(1<<w)) in ncolor]
    pts=[y for y in range(1<<n) if not y>>w&1]
    vectors=[[(1<<x.bit_count()) if x&y==0 else 0 for y in pts] for x in V]
    G=[[F(sum(x*y for x,y in zip(a,b)),len(pts)) for b in vectors] for a in vectors]
    assert all(G[i][j]==1<<(x&y).bit_count() for i,x in enumerate(V) for j,y in enumerate(V))
    # Exact independent Gauss--Jordan in the much smaller control.
    B=[g+[F(1)] for g in G]
    for i,row in enumerate(B):
        t=row[i];assert t
        for k in range(i,len(row)):row[k]/=t
        for j,o in enumerate(B):
            if j==i:continue
            t=o[i]
            for k in range(i,len(o)):o[k]-=t*row[k]
    p=sum(g[-1] for g in B)
    _,lo,hi=project_bounds(n,sorted(ncolor),w)
    assert lo<=p<=hi
    return M, ncolor, len(good), p


def random_orbits(M,yes,rounds=24):
    rng=Random(22180147)
    n=9;N=1<<n;X=list(range(N))
    bound=[project_bounds(n,sorted(yes),w)[1] for w in range(n)]
    assert min(bound)>0
    for _ in range(rounds):
        ans=[1]*N
        for j in range(rng.randrange(1,9)):
            for g in M[rng.randrange(len(M))]:
                mask=sum(1<<w for w in g)
                if not j%2:
                    for i in X:
                        if i&mask==mask:ans[i]=-ans[i]
                else:
                    L=[sum(1<<w for k,w in enumerate(g) if s>>k&1) for s in range(8)]
                    for v in X:
                        if v&mask:continue
                        s=sum((-1)**i.bit_count()*ans[v|x] for i,x in enumerate(L))
                        for i,x in enumerate(L):
                            ans[v|x]=4*ans[v|x]-(-1)**i.bit_count()*s
        Z=sum(a*a for a in ans)
        for w,p in enumerate(bound):
            mask=1<<w
            L=[i for i in X if not i&mask]
            a=F(sum(ans[i]**2 for i in L),Z)-p/2
            b=F(sum(ans[i]*ans[i^mask] for i in L),Z)-p/2
            c=F(sum(ans[i^mask]**2 for i in L),Z)-p/2
            assert a>=0 and c>=0 and a*c>=b*b
    return rounds


def other_schedules():
    four=planes(((1,0),(0,1),(1,1),(1,2)))
    # Each affine-plane direction on both axes, adjacent directions differ.
    colors=(0,1,2,3,1,0,3,2)
    assert set(colors[::2])==set(colors[1::2])==set(range(4))
    S=[four[i] for i in colors]
    for A,B in zip(S,S[1:]+S[:1]):
        assert all(len(set(a)&set(b))<=1 for a in A for b in B)
    assert not cb(9,S)
    return colors


if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--test"]):raise RuntimeError('Invalid flags.')
    for n,tablelow,count in ((15,F(85261,10**6),428),(18,F(63466,10**6),1544)):
        M=matchings(n);yes=cb(n,M)
        B=[project_bounds(n,yes,w) for w in range(n)]
        assert len(yes)==count
        # Cube bits are nontrivial on every wire, uniformly over all words.
        assert min(lo for _,lo,hi in B) > tablelow and tablelow>F(1,20)
        assert max(hi-lo for _,lo,hi in B)<F(1,10**10)
        print(n,dict(common_fixed_dim=len(yes),
                     free_counts=[k for k,lo,hi in B],
                     minimum_mass_lower=float(min(lo for _,lo,hi in B)),
                     maximum_mass_upper=float(max(hi for _,lo,hi in B)),
                     maximum_enclosure_width=float(max(hi-lo for _,lo,hi in B))),
              flush=True)
    if sys.argv[1:]==["--test"]:
        M,yes,c,p=independent_gate_check()
        print('Independent explicit product controls, fixed labels, orbit checks and exact sample p:',
              512,c,random_orbits(M,yes),p,flush=True)
    print('Adjacent-pair-linear programmable schedule without that fixed space:',other_schedules())
