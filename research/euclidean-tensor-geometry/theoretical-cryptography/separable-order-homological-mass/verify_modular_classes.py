#!/usr/bin/env python3
"""Whole finite congruence counts and class orbits, using presentations."""
from collections import Counter, deque
from itertools import product

I=(1,0,0,1)
Z=(0,0,0,0)
CENTERS=((1,0,0,1),(-1,0,0,-1),(1,0,0,-1),(1,1,0,-1))


def mat(A,m):
    return tuple(a%m for a in A)


def mul(A,B,m):
    a,b,c,d=A; e,f,g,h=B
    return (a*e+b*g)%m,(a*f+b*h)%m,(c*e+d*g)%m,(c*f+d*h)%m


def inv(A,m):
    a,b,c,d=A
    w=pow(a*d-b*c,-1,m)
    return mat((d*w,-b*w,-c*w,a*w),m)


def orbit(A,m):
    # These generate GL2(Z/2^L): elementary operations reduce a unit pivot,
    # and the remaining diagonal units are given together with a swap.
    generators=[(1,1,0,1),(1,0,1,1),(0,1,1,0)]
    generators.extend((u,0,0,1) for u in range(3,m,2))
    pairs=[(P,inv(P,m)) for P in generators]
    seen={A}; Q=deque([A])
    while Q:
        B=Q.popleft()
        for P,R in pairs:
            C=mul(mul(P,B,m),R,m)
            if C not in seen:
                seen.add(C)
                Q.append(C)
    return seen


def partition(xs,m):
    xs=set(xs)
    ret=[]
    while xs:
        C=orbit(min(xs),m)
        assert C <= xs
        xs-=C
        ret.append(C)
    return sorted(ret,key=min)


def involutions(L):
    m=2**L
    return {A for A in product(range(m),repeat=4) if mul(A,A,m)==I}


def cyclic():
    label_sizes=sorted(map(len,partition(product(range(2),repeat=4),2)))
    assert label_sizes==[1,1,2,3,3,6]
    assert sum(1 for x in range(4) if x*x%4==1)==2
    for L in (3,4,5):
        m=2**L
        residual_orbits=[orbit(mat(A,4),4) for A in CENTERS]
        assert sum(map(len,residual_orbits))==len(set.union(*residual_orbits))
        actual=[[] for _ in CENTERS]
        for C in partition(involutions(L),m):
            r=mat(min(C),4)
            i=next(i for i,X in enumerate(residual_orbits) if r in X)
            assert all(mat(B,4) in residual_orbits[i] for B in C)
            actual[i].append(len(C))
            # Every finite class reduces one layer to its exact integral class
            # when both levels are in the stabilized range (2 kills HH^2).
            if L>=4:
                assert mat(min(C),m//2) in orbit(mat(CENTERS[i],m//2),m//2)
        assert [sorted(o) for o in actual]==[
            label_sizes,label_sizes,[6*2**(2*L-4)]*4,[3*2**(2*(L-1))]]
        print(f"C2 L={L}: classes {sum(map(len,actual))}, elements "
              f"{sum(map(sum,actual))}, scalar HH2 sizes {label_sizes}")


def dual_target():
    for L in (2,3,4,5):
        m=2**L
        hits=sum((u*u-1)%m==0 and 2*u*v%m==0
                 for u in range(m) for v in range(m))
        assert hits==(4 if L==2 else 8)
        print(f"C2 to dual numbers L={L}: classes and elements {hits}")


def symmetric_group():
    for L in (3,4):
        m=2**L
        bs=involutions(L)
        ass=[A for A in product(range(m),repeat=4) if mul(mul(A,A,m),A,m)==I]
        nonidentity=0
        for A in ass:
            if A==I:
                continue
            Ai=mul(A,A,m)
            for B in bs:
                nonidentity+=mul(B,A,m)==mul(Ai,B,m)
        # The a=1 branch is exactly C2. The a!=1 branch is the full
        # matrix-algebra component of Z2[S3], with centralizer scalar.
        assert nonidentity==6*2**(3*(L-1))
        print(f"S3 L={L}: presentations {len(bs)+nonidentity}, standard {nonidentity}")


def eichler():
    for p,c,L in [(2,1,3),(2,2,4),(2,2,6),(3,2,6),(2,3,9),(2,4,13)]:
        m=p**L
        if m>10000:
            raise AssertionError("unexpected fixture size")
        pairs=Counter()
        residues=[set() for _ in range(c+1)]
        # Count arrow pairs by solving a scalar congruence in each unit class;
        # independently record all idempotent-line-stabilizer orbits on the
        # normalized slice by acting with their actual units.
        for A in range(1,m):
            a,U=0,A
            while U%p==0:
                U//=p
                a+=1
            if a>c:
                continue
            S=p**(L-a)
            B0=p**(c-a)*pow(U,-1,S)%S
            for B in range(B0,m,S):
                assert (A*B-p**c)%m==0
                pairs[a]+=1
        for a in range(c+1):
            S=p**(L-a)
            all_B={p**(c-a)+S*z for z in range(p**a)}
            while all_B:
                B=min(all_B)
                C={B*pow(1+S*z,-1,m)%m for z in range(p**a)}
                assert C<=all_B
                all_B-=C
                residues[a].add(min(C))
            assert len(residues[a])==p**min(a,c-a)
            assert pairs[a]==(p-1)*p**(L-1)
        if L-1>=3*c and L-1>2*c:
            for a in range(c+1):
                # Normalize at both levels using the same generator A.
                S=p**(L-a)
                for B in residues[a]:
                    z=(B-p**(c-a))//S
                    m0=p**(L-1); S0=S//p
                    reduced=B%m0
                    expect=(p**(c-a)+S0*((p*z)%p**a))%m0
                    assert reduced==expect
                # A thick label really survives one reduction, but not two.
                if p==2 and c==4 and a==2:
                    assert len(residues[a])==4 and {z*2%4 for z in range(4)}=={0,2}
        # For small fixtures directly enumerate complementary rank-one
        # idempotents to obtain the independent factor of the full count.
        decomp=(p*p-1)*(p*p-p)*p**(2*(L-1))//(p-1)**2
        if m<=16:
            actual=sum(mul(P,P,m)==P and (P[0]+P[3])%m==1
                       for P in product(range(m),repeat=4))
            assert actual==decomp
        print(f"Eichler p={p} c={c} L={L}: elements {sum(pairs.values())*decomp}, "
              f"classes {[len(S) for S in residues]}")


if __name__=="__main__":
    cyclic()
    dual_target()
    symmetric_group()
    eichler()
