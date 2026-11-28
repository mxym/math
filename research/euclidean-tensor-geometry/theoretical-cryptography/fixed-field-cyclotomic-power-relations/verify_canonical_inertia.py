#!/usr/bin/env python3
"""Independent valuation-merge, affine group and elementary Smith checks."""
from itertools import combinations, product
from math import gcd, lcm, prod
from random import Random


def iroot(n,m):
    lo,hi=1,1<<(n.bit_length()+m-1)//m
    while hi-lo>1:
        z=(lo+hi)//2
        if z**m<=n:
            lo=z
        else:
            hi=z
    return hi if hi**m==n else lo


def canonical(nums,dens):
    lists=[[x] if x>1 else [] for z in zip(nums,dens) for x in z]
    while True:
        atoms=sorted({a for row in lists for a in row})
        bad=next(((a,b,gcd(a,b)) for a,b in combinations(atoms,2) if gcd(a,b)>1),None)
        if bad is None:
            break
        a,b,g=bad
        old=sum(map(len,lists))
        lists=[[q for x in row for q in ((g,x//g) if x in (a,b) else (x,)) if q>1]
               for row in lists]
        assert sum(map(len,lists))>old
    result={}
    for a in atoms:
        v=[row.count(a) for row in lists]
        for m in range(a.bit_length(),0,-1):
            root=iroot(a,m)
            if root**m==a:
                break
        z=tuple(m*(v[i]-v[i+1]) for i in range(0,len(v),2))
        t=gcd(*z)
        if t:
            d=tuple(x//t for x in z)
            result.setdefault(d,[]).append((root,t))
    blocks={}
    for d,data in result.items():
        h=gcd(*(t for _,t in data))
        blocks[d]=(prod(a**(t//h) for a,t in data),h)
    return blocks


rng=Random(62569)
primes=(2,3,5,7,11,13,17,19,23,29,31,37)
ideal_panels=action_checks=0
for _ in range(320):
    n=rng.choice((2,3,4))
    k=rng.randrange(1,4)
    primes0=primes[:3*n]
    reds=tuple(rng.randrange(-4,5) for _ in range(k*n))
    blues=tuple(rng.randrange(-4,5) for _ in range(k*n))
    scales=(rng.randrange(1,5),rng.randrange(1,5),rng.randrange(-4,6))
    rows=[tuple(c*z for z in basis) for c,basis in zip(scales,(reds,reds,blues)) for _ in range(n)]
    signed=[]
    for j in range(k):
        for t in range(n):
            signed.append(tuple(row[j*n+(i-t)%n] for i,row in enumerate(rows)))
    nums=[prod(p**max(z,0) for p,z in zip(primes0,col)) for col in signed]
    dens=[prod(p**max(-z,0) for p,z in zip(primes0,col)) for col in signed]
    actual=canonical(nums,dens)
    direct={}
    for p,v in zip(primes0,zip(*signed)):
        q=gcd(*v)
        if q:
            direct.setdefault(tuple(x//q for x in v),[]).append((p,q))
    want={}
    for delta,terms in direct.items():
        q=gcd(*(z for p,z in terms))
        want[delta]=(prod(p**(z//q) for p,z in terms),q)
    assert actual==want
    for delta,terms in direct.items():
        for t in range(n):
            target_delta=tuple(delta[(j//n)*n+(j-t)%n] for j in range(len(delta)))
            target_primes={primes0[(primes0.index(p)//n)*n+(primes0.index(p)+t)%n]
                           for p,z in terms}
            assert target_primes=={p for p,z in direct[target_delta]}
            assert dict((p,z) for p,z in direct[target_delta])=={
                primes0[(primes0.index(p)//n)*n+(primes0.index(p)+t)%n]:z
                for p,z in terms}
            assert actual[delta][1]==actual[target_delta][1]
            action_checks+=1
    ideal_panels+=1


# Independent affine model for Q(zeta_36, 2^(1/18)).
units=[u for u in range(36) if gcd(u,36)==1]
dl=[((1-v)*a-(1-u)*b)%18 for u,v in product(units,repeat=2)
    for a,b in product(range(18),repeat=2)]
assert set(dl)==set(range(0,18,2)) and gcd(18,*dl)==2
fix_theta={v for v in dl if v%3==0}
assert fix_theta=={0,6,12}
assert all(all((v*j)%18==0 for v in fix_theta)==(j%3==0) for j in range(-99,100))


def smith_degree(rows,m):
    u=gcd(*(x for row in rows for x in row))
    if not u:
        return 1
    minor=gcd(*(x[i]*y[j]-x[j]*y[i] for x,y in combinations(rows,2)
                for i,j in combinations(range(len(rows[0])),2)))
    q=m//gcd(m,u)
    if minor:
        q*=m//gcd(m,minor//u)
    return q


rank_panels=big_queries=0
for _ in range(240):
    triples=[(rng.randrange(-7,8),rng.randrange(-7,8),rng.randrange(1,7))
             for _ in range(rng.randrange(1,5))]
    m=lcm(*(d for a,b,d in triples))
    xy=[(a*(m//d),b*(m//d)) for a,b,d in triples]
    rows=tuple(tuple(q) for q in zip(*((2*x,2*y,x+y) for x,y in xy)))
    # The direct saturated basis for (p,v) is (p, sqrt(p*v)).
    small={(0,0)}
    for x,y in xy:
        small={((r+i*(x-y))%m,(s+i*2*y)%m) for r,s in small for i in range(m)}
    assert len(small)==smith_degree(rows,m)
    rank_panels+=1
    m=2**(rng.randrange(2,1100)) + rng.choice((0,1,2,6))
    assert smith_degree(rows,m)==smith_degree(
        tuple(tuple(q) for q in zip(*((x-y,2*y) for x,y in xy))),m)
    big_queries+=1
print(f"integer ideal-coordinate panels/actions: {ideal_panels} {action_checks}; "
      f"affine commutators checked: {len(dl)}; mixed Smith/direct/binary: {rank_panels} {big_queries}")



def jacobi(a,b):
    assert b>0 and b%2
    a%=b
    z=1
    while a:
        while a%2==0:
            a//=2
            if b%8 in (3,5):
                z=-z
        if (a%4,b%4)==(3,3):
            z=-z
        a,b=b%a,a
    return z if b==1 else 0


def v2(n):
    return (n&-n).bit_length()-1


# Independent exact rational computation, direct character on a full cyclotomic layer.
def direct_rational(B,z,m,M):
    D=B if B%4==1 else 4*B
    L=lcm(2*m,D,M)
    for u in range(1,L,M):
        if gcd(u,L)==1 and jacobi(B,u)!=(-1 if z*((u-1)//m)%2 else 1):
            return False
    return True


def local_rational(B,z,m,M):
    # All odd valuations in B supporting tame inertia must be removed by M.
    v=v2(B)
    odd=B>>v
    if gcd(odd,M)!=odd:
        return False
    a,b=v2(m),v2(M)
    N=2**max(3,a+1)
    f=2**min(max(3,a+1),b)
    for u in range(1,N+1,max(2,f)):
        free=(odd//2)*((u-1)//2)+v*((u*u-1)//8)
        torsion=z*((u-1)//2**a) # the odd part m/2^a is 1 modulo 2
        if (free+torsion)%2:
            return False
    return True


rational=0
for M in range(1,120):
    for m in range(1,M+1):
        if M%m:
            continue
        for B in (1,2,3,5,6,7,10,11,14,15,21,30,33,35,42,70):
            for z in (0,1):
                assert direct_rational(B,z,m,M)==local_rational(B,z,m,M),(B,z,m,M)
                rational+=1
assert direct_rational(3,1,2,6)
assert not direct_rational(3,0,2,6) and not direct_rational(1,1,2,6)
for a in (0,1,2,3,271,994):
    for f in range(4):
        b=max(a,f)
        assert local_rational(1,1,2**a,2**b)==(a==0 or b>a)


# Remove the entire M-supported ideal part, with no factoring inside the algorithm.
# The known synthetic primes are used only by the independent comparison.
delete_panels=0
for _ in range(720):
    ps=rng.sample(primes,rng.randrange(1,len(primes)+1))
    val=[rng.randrange(1,13) for p in ps]
    I=prod(p**u for p,u in zip(ps,val))
    M=prod(p**rng.randrange(1,8) for p in rng.sample(primes,rng.randrange(len(primes)+1)))
    M*=2**rng.randrange(0,55)
    T=I.bit_length()
    J=I//gcd(I,M**T)
    retained=[u for p,u in zip(ps,val) if M%p]
    assert J==prod(p**u for p,u in zip(ps,val) if M%p)
    if J>1:
        for k in range(J.bit_length(),0,-1):
            if iroot(J,k)**k==J:
                break
        assert k==gcd(*retained)
        for w in (2,4,6,8,12,24):
            assert gcd(w,k)==gcd(w,*retained)
    else:
        assert not retained
    delete_panels+=1
print(f"rational full-character/local queries: {rational}; tame ideal deletion/aggregation: {delete_panels}")
