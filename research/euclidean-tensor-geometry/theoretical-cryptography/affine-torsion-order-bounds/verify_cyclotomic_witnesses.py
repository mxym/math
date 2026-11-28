#!/usr/bin/env python3
"""Independent exact computations in Z[X]/Phi_m and prime-exponent hosts."""

from itertools import combinations
from functools import lru_cache
from math import gcd, lcm, prod


def divide(f,g):
    f=list(f)
    assert g[-1]==1 and len(f)>=len(g)
    h=[0]*(len(f)-len(g)+1)
    for i in range(len(h)-1,-1,-1):
        h[i]=f[i+len(g)-1]
        for j,x in enumerate(g):
            f[i+j] -= h[i]*x
    assert not any(f)
    return tuple(h)


@lru_cache(maxsize=None)
def cyclo(m):
    a=(-1,)+(0,)*(m-1)+(1,)
    for d in range(1,m):
        if m%d==0:
            a=divide(a,cyclo(d))
    return a


def power_table(m):
    f=cyclo(m)
    n=len(f)-1
    one=(1,)+(0,)*(n-1)
    rr=[one]
    for _ in range(m):
        v=rr[-1];a=v[-1]
        rr.append(tuple(t-a*s for t,s in zip((0,)+v[:-1], f)))
    assert rr.pop()==one
    return rr


def summed(*rows):
    return tuple(map(sum,zip(*rows)))


shifts = comparisons = even_checked = 0
for m in range(3,81):
    R=power_table(m)
    units=[i for i in range(m) if gcd(i,m)==1]
    assert len(R[0])==len(units)
    signatures={u:summed(R[u],R[-u%m]) for u in units}
    incl = []
    for u,v in combinations(units,2):
        # Exact equality of squared archimedean moduli.
        same=signatures[u]==signatures[v]
        assert same==((u+v)%m==0)
        if same:
            # X^u(1+X^v)=1+X^u in the field.
            assert summed(R[u],R[(u+v)%m])==summed(R[0],R[u])
            incl.append(m//gcd(m,u))
        comparisons+=1
    assert lcm(*incl)==m
    ordinary=lcm(*(m//gcd(m,u-v) for u,v in combinations(units,2)))
    assert ordinary==(m if m%2 else m//2)
    even_checked+=m%2==0
    shifts+=1

m=105
R=power_table(m)
units=[u for u in range(m) if gcd(u,m)==1]
ps=(3,5,7)
H=[u for u in units if all(u%p in (1,p-1) for p in ps) and
                     sum(u%p==p-1 for p in ps)%2==0]
assert len(R[0])==len(units)==48 and len(H)==4
B={u:summed(*(R[(u*h)%m] for h in H)) for u in units}
M=10**5
coeff={u:summed(tuple(M*x for x in R[u]),*(R[(u+u*h)%m] for h in H))
       for u in units}
assert len(set(coeff.values()))==48 and len(set(B.values()))==12
assert 8*(2*48**2) < 4*(M-4)
orders=set()
equalperiod=differentperiod=0
for u,v in combinations(units,2):
    equal=B[u]==B[v]
    assert equal==((u*pow(v,-1,m))%m in H)
    if equal:
        assert coeff[u]==summed(tuple(M*x for x in R[u]),
                               *(R[(v*h+v+u-v)%m] for h in H))
        orders.add(m//gcd(m,u-v))
        equalperiod+=1
    else:
        differentperiod+=1
assert orders=={15,21,35} and lcm(*orders)==105 and 105 not in orders

lower=0
for pset in [(3,),(3,5),(3,5,7),(3,7,11),(5,7,13),(3,5,7,11,13)]:
    modulus=prod(pset)
    exponents={j*modulus//p for p in pset for j in range(1,p)}
    assert len(exponents)==sum(p-1 for p in pset)
    assert lcm(*(modulus//gcd(modulus,a-b) for a,b in combinations(exponents,2)))==modulus
    lower+=1
print(f"shifted cyclotomic orders {shifts}; exact conjugate-pair checks {comparisons}; even unshifted checks {even_checked}")
print(f"Gaussian-period degree {len(coeff)}; equal-period pairs {equalperiod}; different-period pairs {differentperiod}; orders {sorted(orders)}; lcm {lcm(*orders)}")
print(f"prime-product sharp-budget fixtures {lower}")


def primepowers(m):
    t=m
    out=[]
    p=2
    while p*p<=t:
        e=0; v=1
        while t%p==0:
            t//=p; e+=1; v*=p
        if e:
            out.append((p,e,v))
        p+=1
    if t>1:
        out.append((t,1,t))
    return out


exact = 0
three_arms = [0,0,0]
rotations = 0
for m in range(3,121):
    R=power_table(m)
    ps=primepowers(m)
    even=next((e for p,e,v in ps if p==2),0)
    ncost=sum(len(cyclo(v))-1 for p,e,v in ps if p!=2 or e>=2)
    family=[(v,False) for p,e,v in ps if p!=2]
    if even>=2:
        family.append((2**even,True))
    if even==1:
        v,_=family[0]
        family[0]=2*v,True
    terms=[(0,j*m//v) if shifted else (j*m//v,)
           for v,shifted in family for j in range(v) if gcd(j,v)==1]
    assert len(terms)==ncost
    allroots={summed(*(R[j] for j in t)) for t in terms}
    assert len(allroots)==ncost
    found=[]
    for t in terms:
        for k in range(1,m):
            if summed(*(R[(j+k)%m] for j in t)) in allroots:
                found.append(m//gcd(m,k))
            rotations+=1
    assert lcm(*found)==m
    three_arms[min(even,2)]+=1
    exact+=1
print(f"exact minimum-degree constructions {exact}; odd / twice-odd / divisible-by-4 {three_arms}; root rotations {rotations}")
