#!/usr/bin/env python3
"""Independent exact Walsh and coset-reduction checks for the precision addendum."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run without optimization so that assertions check every case.")


def bit(x):
    return x.bit_count() & 1


def fwht(a):
    a = list(a)
    d = 1
    while d < len(a):
        for j in range(0, len(a), 2*d):
            for i in range(j, j+d):
                a[i],a[i+d] = a[i]+a[i+d],a[i]-a[i+d]
        d *= 2
    return a


def row_apply(rows,x):
    return sum(bit(x&c)<<j for j,c in enumerate(rows))


def phases(k,m,rows,b):
    n=3*k+2*m+2
    mask_x=(1<<k)-1
    mask_u=(1<<m)-1
    f=[];g=[]
    for s in range(1<<n):
        x,y,w=(s>>j&mask_x for j in (0,k,2*k))
        u,v=(s>>j&mask_u for j in (3*k,3*k+m))
        t,z=(s>>j&1 for j in (n-2,n-1))
        e=row_apply(rows,x)^(b*z)
        f.append(t*z ^ bit(y&w) ^ bit(e&u&v))
        g.append(t*(bit(x&y)^z))
    return n,f,g


def rank(a):
    bases={}
    for r in a:
        while r:
            j=r.bit_length()-1
            if j in bases:
                r^=bases[j]
            else:
                bases[j]=r
                break
    return len(bases)


def polar_rank(f,a,n):
    def derivative(s):
        return f[s^a]^f[s]

    c=derivative(0)
    return rank([sum((derivative((1<<i)^(1<<j))^derivative(1<<i)
                      ^ derivative(1<<j)^c)<<j for j in range(n)) for i in range(n)])


def physical_check(k,m,rows,b,details):
    n,f,g=phases(k,m,rows,b)
    phys=fwht([1]+[0]*((1<<n)-1))
    phys=fwht((-a if r else a) for a,r in zip(phys,f))
    phys=fwht((-a if r else a) for a,r in zip(phys,g))
    assert sum(a*a for a in phys)==1<<(3*n)
    tgt=1<<(n-2)
    sign=lambda s: -1 if s&tgt else 1
    got=Q(sum(sign(s)*a*a for s,a in enumerate(phys)),1<<(3*n))
    weights=[(row_apply(rows,x)^b).bit_count() for x in range(1<<k)]
    eq=Q(sum(Q(1,1<<j) for j in weights),1<<k)
    assert got==eq>0
    if details:
        mg=fwht((-1)**(g[s^tgt]^g[s]) for s in range(1<<n))
        assert polar_rank(g,tgt,n)==2*k
        ids={a for a,d in enumerate(mg) if d}
        assert ids=={(1<<(n-1))|j for j in range(1<<(2*k))}
        viable=[]
        for a in sorted(ids):
            ax,ay=a&((1<<k)-1),a>>k&((1<<k)-1)
            assert mg[a]==((-1)**bit(ax&ay))*(1<<(n-k))
            mf=sum((-1)**(f[s^a]^f[s]^(bool(s&tgt))) for s in range(1<<n))
            if ay:
                assert mf==0
            else:
                assert mf==1<<(n-weights[ax])
                viable.append(polar_rank(f,a,n))
                assert viable[-1]==2*weights[ax]
        assert min(viable)==2*min(weights)
    return eq


def affine_solutions(rows,b,n):
    A=[a | (((b>>i)&1)<<n) for i,a in enumerate(rows)]
    P=[]
    for j in range(n):
        ix=next((k for k in range(len(P),len(A)) if (A[k]>>j)&1),None)
        if ix is None:
            continue
        r=len(P)
        A[ix],A[r]=A[r],A[ix]
        for h in range(len(A)):
            if h != r and A[h]>>j&1:
                A[h]^=A[r]
        P.append(j)
    if any(a==1<<n for a in A[len(P):]):
        return None
    p=sum((A[i]>>n&1)<<j for i,j in enumerate(P))
    free=[j for j in range(n) if j not in P]
    bases=[(1<<u) | sum((A[i]>>u&1)<<j for i,j in enumerate(P)) for u in free]
    out={p}
    for x in bases:
        out|={a^x for a in out}
    assert len(out)==1<<len(bases)
    return out,len(bases)


def discrete_checks():
    circ,ranked,graphs=0,0,0
    rng=Random(7201235)
    for k,m,j in product(range(3),range(3),range(8)):
        rows=[rng.randrange(1<<k) for _ in range(m)]
        b=rng.randrange(1<<m)
        details=j<3
        physical_check(k,m,rows,b,details)
        circ+=1
        ranked+=details

    for graph in range(1<<9):
        edges=[(i,j) for i,j in product(range(3),repeat=2) if graph>>(3*i+j)&1]
        m=len(edges)
        p_count=sum(all((i,perm[i]) in edges for i in range(3))
                    for perm in permutations(range(3)))
        rows=[sum(1<<l for l,(j,k) in enumerate(edges) if j==i) for i in range(3)]
        rows+=[sum(1<<l for l,(j,k) in enumerate(edges) if k==i) for i in range(3)]
        got=affine_solutions(rows,63,m)
        if got is None:
            assert p_count==0
        else:
            solutions,k=got
            L=k+2
            counts=Counter(e.bit_count() for e in solutions)
            A=sum(Q(1,1<<(L*e.bit_count())) for e in solutions)/(1<<k)
            d=min(e.bit_count() for e in solutions)
            assert Q(1,1<<(k+L*d)) <= A <= Q(1,1<<(L*d))
            if d:
                base=Q(1,1<<(k+L*(d-1)))
                assert A*Q(4,3)<=base/3
            base=Q(1,1<<(k+L*d))
            assert A*Q(2,3)>=2*base/3
            I=A*(1<<(k+L*m))
            assert I.denominator==1
            counts2={i:(I.numerator>>(L*(m-i)))% (1<<L) for i in range(m+1)}
            assert all(counts2[i]==counts[i] for i in range(m+1))
            assert counts[3]==p_count
        graphs+=1
    assert (circ,ranked,graphs)==(72,27,512)
    print("PASS",circ,"physical Walsh circuits;",ranked,"full derivative ranks;",
          graphs,"bipartite digit/relative reductions")


if __name__=="__main__":
    discrete_checks()
