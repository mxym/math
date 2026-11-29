#!/usr/bin/env python3
"""Synthetic checks for real negacyclic Gram planes and exact row equivalence."""
from functools import lru_cache
from itertools import permutations, product
from fractions import Fraction as F
from random import Random


def shift(a,r):
    n=len(a)
    z=[0]*n
    for j,w in enumerate(a):
        t=(j+r)%(2*n)
        z[t%n] = w*(1 if t<n else -1)
    return tuple(z)


def auto(a,u):
    n=len(a)
    z=[0]*n
    for j,w in enumerate(a):
        t=(j*u)%(2*n)
        z[t%n]=w*(1 if t<n else -1)
    return tuple(z)


def mul(a,b):
    n=len(a)
    return tuple(sum(a[j]*b[(i-j)%n]*(1 if i>=j else -1) for j in range(n))
                 for i in range(n))


def gram(a):
    return mul(a,auto(a,-1))


def regular(a):
    return any(gram(a)[1::2])


def rank(A):
    A=[list(map(F,r)) for r in A]
    if not A:
        return 0
    r=0
    for j in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is not None:
            A[r],A[k]=A[k],A[r]
            for i in range(r+1,len(A)):
                if A[i][j]:
                    c=A[i][j]/A[r][j]
                    A[i]=[x-c*y for x,y in zip(A[i],A[r])]
            r+=1
    return r


rng=Random(17555)
def vcheck(n):
    c=0
    # Independent cross-Gram linear map with the odd half fixed.
    vs=list(product((-1,0,1),repeat=n//2)) if n<=8 else [
        tuple(rng.randrange(-2,3) for _ in range(n//2)) for k in range(30)]
    for v in vs:
        if not any(v):
            continue
        base=tuple(w for s in v for w in (0,s))
        mat=[]
        for j in range(n//2):
            b=list(base)
            b[2*j]=1
            mat.append(gram(tuple(b))[1::2])
        assert rank(mat)==n//4
        c+=1
    return c

print('PASS exact rational cross-Gram ranks:',sum(vcheck(n) for n in (4,8,16)))

sp=0
for n,q in ((4,3),(4,5),(4,9),(8,3),(16,5)):
    r=q//2
    rows=(product(range(-r,r+1),repeat=n) if n<=8 else
          [tuple(rng.randrange(-r,r+1) for _ in range(n)) for k in range(120)])
    for a in rows:
        h=gram(a)
        assert auto(h,-1)==h
        # Check all real Galois conjugates rather than just the unique involution.
        k=len({auto(h,u) for u in range(1,2*n,2)})
        assert (k==n//2)==regular(a)
        sp+=1
print('PASS exact real-spectrum conjugate collision checks:',sp)


def signed(n):
    for p in permutations(range(n)):
        for e in product((-1,1),repeat=n):
            yield p,e


def isaff(P,n):
    p,e=P
    j=[p[i]+(n if e[i]<0 else 0) for i in range(n)]
    u=(j[1]-j[0])%(2*n)
    return bool(u%2) and all(v==(j[0]+u*i)%(2*n) for i,v in enumerate(j))


def cpoly(n,e):
    ret=[0]*n
    for j in (e,-e):
        a=j%(2*n)
        ret[a%n] += 1 if a<n else -1
    return tuple(ret)


def planecheck(U,n):
    p,e=U
    P={j:tuple(tuple(cpoly(n,j*(k-l)) for l in range(n)) for k in range(n))
       for j in range(1,n,2)}
    # Scale n away from the orthogonal projector. All coefficients integral.
    for j,proj in P.items():
        for k,targ in P.items():
            if all(tuple(e[r]*e[s]*v for v in proj[r][s])==targ[p[r]][p[s]]
                   for r in range(n) for s in range(n)):
                return True
    return False


tested=0
for n in (4,8):
    if n==4:
        examples=signed(n)
    else:
        examples=[]
        for s in range(2*n):
            for u in range(1,2*n,2):
                w=[(s+u*i)%(2*n) for i in range(n)]
                examples.append((tuple(j%n for j in w),tuple(1 if j<n else -1 for j in w)))
        examples.extend((tuple(rng.sample(range(n),n)),tuple(rng.choice((-1,1)) for _ in range(n)))
                        for _ in range(180))
    for U in examples:
        assert planecheck(U,n)==isaff(U,n)
        tested+=1
print('PASS signed polygon/projector checks:',tested)


@lru_cache(None)
def matr(a):
    n=len(a)
    return tuple(tuple(shift(a,j)[i] for j in range(n)) for i in range(n))


def signature(A,P):
    ps,pe=P
    W=[tuple(row[ps[j]]*pe[j] for j in range(len(row))) for row in A]
    return tuple(sorted(min(w,tuple(-v for v in w)) for w in W))


def canon(a):
    n=len(a[0])
    return min(tuple(min(shift(auto(v,u),j) for j in range(2*n)) for v in a)
               for u in range(1,2*n,2))


def exhaustive_equiv(a,b,perms,unit):
    B=[signature(matr(v),unit) for v in b]
    # Scan all possible identity-row rotations/permutations/signs; collapse
    # the independent signed permutations in every other row by sorting.
    return sum(all(signature(matr(v),P)==S for v,S in zip(a,B)) for P in perms)


n=4
unit=(tuple(range(n)),(1,)*n)
perms=list(signed(n))
sets=list(product((-1,0,1),repeat=n))
cases=0
regs=[a for a in sets if regular(a)]
for a in regs:
    aut=exhaustive_equiv((a,),(a,),perms,unit)
    refl=any(a==shift(auto(a,-1),j) for j in range(2*n))
    assert aut==2*n*(1+refl)
    tests=rng.sample(sets,6)
    tests.extend(shift(auto(a,rng.randrange(1,2*n,2)),rng.randrange(2*n)) for _ in range(3))
    for b in tests:
        assert bool(exhaustive_equiv((a,),(b,),perms,unit))==(canon((a,))==canon((b,)))
        cases+=1
for q in (3,5,9):
    alphabet=range(-(q//2),q//2+1)
    for j in range(50):
        a=(rng.choice(regs),tuple(rng.choice(alphabet) for _ in range(n)),
           tuple(rng.choice(alphabet) for _ in range(n)))
        b=tuple(shift(auto(v,rng.choice((1,3,5,7)) if j%2 else 3),rng.randrange(2*n)) for v in a)
        assert bool(exhaustive_equiv(a,b,perms,unit))==(canon(a)==canon(b))
        cases+=1
print('PASS exhaustive small signed equivalence comparisons:',cases)
