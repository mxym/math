#!/usr/bin/env python3
"""Exact finite checks for the Hermitian/Baer and kernel obstructions."""
from itertools import product
from math import gcd, prod


def mg(a,b):
    out=0
    while b:
        if b&1:
            out^=a
        b>>=1
        a<<=1
        if a&4:
            a^=7
    return out


def rank4(mat):
    a=[r[:] for r in mat]
    r=0
    for j in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:
            continue
        a[p],a[r]=a[r],a[p]
        c=mg(a[r][j],a[r][j])
        a[r]=[mg(c,x) for x in a[r]]
        for i in range(r+1,len(a)):
            d=a[i][j]
            a[i]=[x^mg(d,y) for x,y in zip(a[i],a[r])]
        r+=1
    return r


def xor_main(seq):
    r=0
    for x in seq:
        r^=x
    return r


def hermitian_checks():
    rows=0
    for m in (1,2,3):
        slots=[(i,j) for i in range(m) for j in range(i+1,m)]
        for dia in product(range(2),repeat=m):
            for off in product(range(4),repeat=len(slots)):
                A=[[0]*m for _ in range(m)]
                for i in range(m):
                    A[i][i]=dia[i]
                for (i,j),a in zip(slots,off):
                    A[i][j],A[j][i]=a,mg(a,a)
                r=rank4(A)
                zero=0
                walsh=0
                for x in product(range(4),repeat=m):
                    h=[xor_main(mg(a,b) for a,b in zip(row,x)) for row in A]
                    zero+=(not any(h))
                    q=xor_main(mg(mg(a,a),b) for a,b in zip(x,h))
                    assert q in (0,1)
                    walsh+=1-2*q
                assert zero==4**(m-r) and walsh==4**(m-r)*(-2)**r
                rows+=1
    return rows


def f2_rank(rows):
    basis={}
    for a in rows:
        while a:
            p=a.bit_length()
            if p not in basis:
                basis[p]=a
                break
            a^=basis[p]
    return len(basis)


def apply(rows,x):
    return sum(((r&x).bit_count()&1)<<j for j,r in enumerate(rows))


def normalize_pair_graphs():
    out=[]
    for m in (2,3,4):
        q=1<<m
        full=q-1
        K=set(range(1,q))
        omega=lambda z:(z>>m) | (((z&full)^(z>>m))<<m)
        forbidden=K|{omega(z) for z in K}|{omega(omega(z)) for z in K}
        tally=0
        for rows in product(range(q),repeat=m):
            gv={apply(rows,x)|(x<<m) for x in K}
            disjoint=not (gv&forbidden)
            scattered=not (gv&{omega(z) for z in gv})
            Tplus=[r^(1<<i) for i,r in enumerate(rows)]
            TT=[xor_main(rows[j] for j in range(m) if r>>j&1) for r in rows]
            TTplus=[a^b for a,b in zip(TT,Tplus)]
            pred1=f2_rank(rows)==m and f2_rank(Tplus)==m
            pred2=f2_rank(TTplus)==m
            assert (disjoint,scattered)==(pred1,pred2)
            tally+=disjoint and scattered
        out.append((m,q**m,tally))
    return out


QPOLY=37  # x^5+x^2+1


def rem(x,g):
    while x.bit_length()>=g.bit_length():
        x^=g<<(x.bit_length()-g.bit_length())
    return x


def gf_mul(a,b):
    x=0
    while b:
        if b&1:
            x^=a
        a<<=1
        b>>=1
    return rem(x,QPOLY)


def power(a,k):
    t=1
    while k:
        if k&1:
            t=gf_mul(a,t)
        a=gf_mul(a,a)
        k>>=1
    return t


def five_orbits():
    irr={i for i in range(32,64) if all(rem(i,f) for f in (2,3,7))}
    assert len(irr)==6 and QPOLY in irr
    def orbit(x):
        return frozenset(power(x,1<<i) for i in range(5))
    obs={orbit(x) for x in range(2,32)}
    assert len(obs)==6 and all(len(o)==5 for o in obs)
    alpha=lambda o:frozenset(power(x^1,30) for x in o)
    beta=lambda o:frozenset(x^1 for x in o)
    a3=0
    for o in obs:
        assert alpha(alpha(alpha(o)))==o and beta(beta(o))==o
        assert beta(alpha(beta(o)))==alpha(alpha(o))
        orb={o,alpha(o),alpha(alpha(o)),beta(o),beta(alpha(o)),beta(alpha(alpha(o)))}
        assert orb==obs
        a3+=1
    assert 6*prod(32-(1<<i) for i in range(5))//(31*3)==645120
    return a3


def exponent_checks():
    families=runs=0
    for m in range(2,11):
        N=(1<<m)-1
        p=[1<<i for i in range(m)]
        diff={(a-b)%N for a in p for b in p if a!=b}
        assert len(diff)==m*(m-1) and 0 not in diff
        runs+=len(diff)
        neg={-a%N for a in p}
        for d in range(1,N):
            if gcd(d,N)!=1:
                continue
            hits=any((a+d*b)%N==0 for a in p for b in p)
            assert hits==(d in neg)
            families+=1
    return runs,families


def pfaffian(rows):
    n=len(rows)
    if not n:
        return 1
    r=0
    for j in range(1,n):
        if (rows[0]>>j)&1:
            ids=[i for i in range(1,n) if i!=j]
            sub=[sum(((rows[i]>>k)&1)<<p for p,k in enumerate(ids)) for i in ids]
            r^=pfaffian(sub)
    return r


def pfaffian_checks():
    cnt=0
    for m in (3,5):
        slots=[(i,j) for i in range(m) for j in range(i+1,m)]
        for a in range(1<<len(slots)):
            Q=[0]*m
            for k,(i,j) in enumerate(slots):
                if (a>>k)&1:
                    Q[i]^=1<<j
                    Q[j]^=1<<i
            qrank=f2_rank(Q)
            if qrank==m-1:
                k=next(j for j in range(1,1<<m) if not apply(Q,j))
            else:
                k=0
            for u in range(1<<m):
                A=[row|((u>>i&1)<<m) for i,row in enumerate(Q)]+[u]
                nn=f2_rank(A)==m+1
                assert nn==bool(pfaffian(A))
                assert nn==bool((u&k).bit_count()&1)
                cnt+=1
    return cnt


def main():
    print("Hermitian rank/zero-frequency sums:",hermitian_checks())
    print("Baer graph checks (m, tested, admissible):",normalize_pair_graphs(),
          "quintic Frobenius orbits:",five_orbits())
    print("inverse exponent runs and monomial exponent obstructions:",exponent_checks())
    print("bordered alternating rank/Pfaffian rows:",pfaffian_checks())


if __name__=="__main__":
    main()
