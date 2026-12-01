"""Exact gate-only feedback interaction algebra certificates for the frozen matchings."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def eye(k):
    return [[F(i==j) for j in range(k)] for i in range(k)]


def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]


def plus(A,B):
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]


def act4():
    e=eye(4)
    # i is bit zero, j bit one.
    X=[[[F(k==b^(1<<i)) for b in range(4)] for k in range(4)] for i in range(2)]
    Z=[[[e[k][b]*(-1)**(b>>i&1) for b in range(4)] for k in range(4)] for i in range(2)]
    P=[[[e[k][b]*(b>>i&1) for b in range(4)] for k in range(4)] for i in range(2)]
    Pij=[[F(i==j==3) for j in range(4)] for i in range(4)]
    W=[[e[i][j]-F((-1)**(i^j).bit_count(),2) for j in range(4)] for i in range(4)]
    assert mul(W,W)==e
    for a,b in ((0,1),(1,0)):
        assert mul(mul(W,Z[b]),mul(W,Z[b]))==X[a]
        assert plus(Pij,mul(X[b],mul(Pij,X[b])))==P[a]


def frozen_matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen=[];M=[]
        for _ in range(3):
            q=list(range(n));rng.shuffle(q)
            T=[tuple(q[i:i+3]) for i in range(0,n,3)]
            z={tuple(sorted(e)) for g in T for e in combinations(g,2)}
            if any(e in seen for e in z):
                break
            seen.extend(z);M.append(T)
        if len(M)==3:return M
    raise ValueError("generator exhausted")


def mask(G):
    return sum(1<<i for i in G)


def ker(n,rows):
    """Exact complete basis and all kernel words for small binary incidence nullity."""
    b={}
    for r in rows:
        while r:
            j=r.bit_length()-1
            if j in b:r^=b[j]
            else:
                b[j]=r
                break
    v=[]
    for j in range(n):
        if j not in b:
            f=1<<j
            for i,r in sorted(b.items()):
                if (f&r).bit_count()&1:
                    f|=1<<i
            v.append(f)
    out=[0]
    for f in v:
        out += [x^f for x in out]
    for f in out:
        assert all(not ((f&r).bit_count()&1) for r in rows)
    assert len(set(out))==1<<(n-len(b))
    return len(b),out[1:]


def resolution(rows,side):
    """Close minority seeds under their same-color majority edges."""
    p=0;E=[]
    for r in rows:
        x=r&side
        # The given coloring is checked before this call.
        if x.bit_count()==1:
            p|=x
        else:
            assert x.bit_count()==2
            E.append(x)
    while True:
        q=p
        for f in E:
            if q&f:
                q|=f
        if q==p:
            return p
        p=q


def single_table(rs,side):
    """Informational comparison only; not used for the full-algebra proof."""
    P=[x&side for x in rs]
    v=side;T=set()
    while True:
        T.add(tuple(v&s==s for s in P))
        if not v:
            return len(T)
        v=(v-1)&side


def verify():
    act4()
    old={15:(23816,214,354,64),18:(233524,772,1205,128)}
    for n,d in ((15,16),(18,10)):
        M=frozen_matchings(n)
        assert set((j%3,j%2) for j in range(d))==set((j%3,j%2) for j in range(6))
        G=[g for T in M for g in T]
        rs=list(map(mask,G))
        r,K=ker(n,rs)
        assert r==n-2 and len(K)==3
        print(n,d,"rank",r)
        for W in K:
            N=0
            for g in rs:
                if (g&W).bit_count()==2:
                    N|=g&~W
            found=next(t for t,g in zip(G,rs) if g&N==g)
            assert all(not (W>>i&1) for i in found)
            print("kernel support mask",W,"forced monochromatic triple",found)
        h,k,g0,g1=old[n]
        full=(1<<n)-1
        B=full^h
        assert single_table(rs,B)==g0 and single_table(rs,h)==g1
        assert resolution(rs,h)==h and resolution(rs,B)==B
        print("previous fixed chart side dimensions",1<<h.bit_count(),1<<B.bit_count(),
              "raw guard label counts",g0,g1)
        # Independent direct check of the graph-resolution property, not a
        # search for a favorable layout or a state simulation.
        cnt=0
        for c in range(1<<n):
            if c>>(n//2)&1 or any((c&g) in (0,g) for g in rs):
                continue
            cnt+=1
            assert resolution(rs,c)==c
            assert resolution(rs,full^c)==full^c
        assert cnt==k
        print("all proper colorings with fixed output-axis convention:",cnt)
    print("No frozen state, readout or timings queried.")


if __name__=="__main__":
    verify()
