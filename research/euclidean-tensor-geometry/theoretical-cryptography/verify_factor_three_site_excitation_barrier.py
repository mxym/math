"""Exact flattening and propagation checks for FactorThreeSiteExcitationBarrier.md."""
from itertools import combinations, permutations, product
from math import comb
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("run in normal Python mode, not with -O")


def tensor(a):
    t=set()
    for i,j in combinations(range(a),2):
        for k in range(a,2*a):
            for q in permutations((i,j,k)):
                assert q not in t
                t.add(q)
    assert len(t)==6*comb(a,2)*a
    return t


def verify_flattening():
    c=0
    for a in (2,3,4,5,7,8,12,16):
        inv=F(1,comb(a,2))
        V=tensor(a)
        for r in range(3):
            rows=[set() for _ in range(2*a)]
            for q in V:
                rows[q[r]].add(tuple(q[j] for j in range(3) if j!=r))
            G=[[len(x&y) for y in rows] for x in rows]
            for i,j in product(range(2*a),repeat=2):
                if (i<a)!=(j<a):
                    assert G[i][j]==0
                elif i>=a:
                    assert G[i][j]==a*(a-1)
                else:
                    assert G[i][j]==2*a*(a-1 if i==j else a-2)
                c+=1
            spectrum=[2*a*(a-1)**2]+[2*a]*(a-1)+[a*a*(a-1)]+[0]*(a-1)
            assert sum(spectrum)==sum(G[i][i] for i in range(2*a))
            assert sum(x*x for x in spectrum)==sum(y*y for v in G for y in v)
            # Cauchy bound for (sqrt lambda+ + (a-1)sqrt lambda- +
            # sqrt lambda_target)^2, giving nuclear^2 <= K/a uniformly.
            sqbound=3*inv*inv*(spectrum[0]+(a-1)**2*spectrum[1]+spectrum[a])
            assert sqbound <= F(72,a)
    return c


def verify_dicke():
    bits=0
    eq=0
    for a in range(2,12):
        for k in range(a):
            co={}
            for S in combinations(range(a),k):
                mask=sum(1<<i for i in S)
                for j in range(a):
                    if not mask>>j&1:
                        v=mask|(1<<j)
                        co[v]=co.get(v,0)+1
                        bits+=1
            assert len(co)==comb(a,k+1) and set(co.values())=={k+1}
            norm2=F(sum(x*x for x in co.values()),comb(a,k))
            assert norm2==(k+1)*(a-k)
            if k==a//2:
                assert norm2 >= F(a*a,4)
            eq+=1
    return eq,bits


def verify_controls():
    cases=0
    for a in range(2,9):
        triples=[(i,j,t) for i,j in combinations(range(a),2) for t in range(a,2*a)]
        for old in range(1<<a):
            hs={}
            for i,j,t in triples:
                if ((old>>i)&1) and ((old>>j)&1):
                    hs[t]=hs.get(t,0)+1
            h=F(comb(old.bit_count(),2),comb(a,2))
            assert all(F(hs.get(t,0),comb(a,2))==h for t in range(a,2*a))
            if old==0:
                assert not hs
            if old==(1<<a)-1:
                desired=old
                # -i X on every target after the unit field orbit.
                for t in sorted(hs):
                    desired ^= (1<<t)
                assert desired==(1<<(2*a))-1
            cases+=1
    # Even and odd j in the geometric series time bound, replacing
    # 2^{-j/2} by 2^{-floor(j/2)} to work in exact rationals.
    charge=sum(F(1,1<<(l//2)) for l in range(1,129))
    assert charge<3
    return cases


if __name__=="__main__":
    print("flattened Gramian entries:",verify_flattening())
    print("Dicke count cases and explicit transitions:",*verify_dicke())
    print("exact control sectors, including vacuum/fill:",verify_controls())
    print("PASS")
