#!/usr/bin/env python3
"""Check split extremizers and residue-degree profiles via labelled partitions."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd, prod

def objective(es,vs):
    us=[e-v for e,v in zip(es,vs)]
    return sum(es)+sum(max(0,sum(v>=r for v in vs)-1)
                       *max(0,sum(u>=r for u in us)-1)
                       for r in range(1,max(es)+1))

@lru_cache(None)
def extremum(es):
    return max((objective(es,vs),int(any(vs) and any(e-v for e,v in zip(es,vs))),vs)
               for vs in product(*(range(e+1) for e in es)))

@lru_cache(None)
def labelled_partitions(n):
    if not n:
        return ((),)
    out=[]
    for p in labelled_partitions(n-1):
        out.append((*p,(n-1,)))
        out.extend(p[:i]+(p[i]+(n-1,),)+p[i+1:] for i in range(len(p)))
    return tuple(out)

@lru_cache(None)
def choices(es):
    m=0
    for e in set(es):
        m=gcd(m,es.count(e))
    return tuple((f, extremum(tuple(e for e in sorted(set(es))
                                  for _ in range(es.count(e)//f)))[0]-1)
                 for f in range(1,m+1) if not m%f)

def pfree(n,p):
    while n%p==0:
        n//=p
    return n

def profile_values(es):
    # First choose a partition of labelled summands; afterwards test each
    # block for common multiplicity divisors, not via the inventory recursion.
    types={tuple(sorted(tuple(es[i] for i in block) for block in pp))
           for pp in labelled_partitions(len(es))}
    return {
        tuple(sorted(profile))
        for typ in types
        for profile in product(*(choices(block) for block in typ))
    }

total_types=total_shapes=total_size_checks=total_copies=0
for n in range(1,8):
    for es in combinations_with_replacement(range(1,5),n):
        if sum(es)>17:
            continue
        d,both,vs=extremum(es)
        assert bool(both)==(es!=(1,))
        for f in range(2,9):
            if es==(1,):
                # Build a balanced split explicitly, rather than copying
                # the only length-one summand to the same side.
                lifted=objective(es*f,(0,)*(f//2)+(1,)*(f-f//2))
                assert (lifted==f*d)==(f in (2,3))
                assert lifted>=f*d
            else:
                lifted=objective(es*f,vs*f)
                assert lifted>=f*d+1
            total_copies+=1
        profiles=profile_values(es)
        total_types+=1; total_shapes+=len(profiles)
        for p,q in ((2,2),(3,3),(2,4),(5,5),(2,8),(3,9)):
            entries={(prod(q**f-1 for f,c in profile),
                      q**sum(f*c for f,c in profile)) for profile in profiles}
            largest=max(a*b for a,b in entries)
            target=q**n-1 if max(es)==1 and n in (2,3) else (q-1)*q**(d-1)
            assert largest==target,(q,es,largest,target)
            assert max(b for a,b in entries)==q**(d-1)
            assert max(a for a,b in entries)==prod(q**es.count(e)-1 for e in set(es))
            # The separation of a profile into prime-to-p order and p-order
            # survives actual multiplication, including q not prime.
            assert all(pfree(a*b,p)==a for a,b in entries)
            total_size_checks+=len(entries)
print('labelled profiles / module types / numeric orders / copy witnesses:',
      total_shapes,total_types,total_size_checks,total_copies)

# Verify an explicit mixed-characteristic unramified lift in a ring with
# extra nilpotents. S=Z/(p^e)[X]/(X^2+X+c), A=S[Y]/Y^2.  The same residue
# root can start at every point alpha+p*u+vY in A; two Newton corrections
# are not assumed sufficient, and the iteration is exact in the finite ring.
def hensel(p,e,c):
    Q=p**e
    def plus(x,y): return tuple((a+b)%Q for a,b in zip(x,y))
    def minus(x,y): return tuple((a-b)%Q for a,b in zip(x,y))
    def times(x,y):
        a,b=x; z,w=y
        return ((a*z-c*b*w)%Q,(a*w+b*z-b*w)%Q)
    z=(0,0); one=(1,0); alpha=(0,1)
    def Aadd(x,y): return (plus(x[0],y[0]),plus(x[1],y[1]))
    def Asub(x,y): return (minus(x[0],y[0]),minus(x[1],y[1]))
    def Amul(x,y):
        return (times(x[0],y[0]),plus(times(x[0],y[1]),times(x[1],y[0])))
    def Ainv(x):
        a,b=x
        aa=next(y for y in product(range(Q),repeat=2) if times(a,y)==one)
        return (aa,minus(z,times(times(aa,aa),b)))
    ans=0
    for a,b in product(range(0,Q,p),repeat=2):
        for y in product(range(Q),repeat=2):
            A=(plus(alpha,(a,b)),y)
            for _ in range(e+2):
                val=Aadd(Aadd(Amul(A,A),A),((c,0),z))
                dv=Aadd(Aadd(A,A),(one,z))
                A=Asub(A,Amul(val,Ainv(dv)))
            assert A==(alpha,z)
            ans+=1
    return ans
print('mixed local Newton lifts:',[hensel(*row) for row in ((2,1,1),(2,2,1),(2,3,1),(3,2,2))])
