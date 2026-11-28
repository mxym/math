#!/usr/bin/env python3
"""Check the first-order fibre formula using every minor, and tiny full lifts."""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache

def rank_sparse(rows,p):
    piv={}
    for rr in rows:
        d=dict(rr)
        while d:
            i=min(d)
            u=d[i]
            if i not in piv:
                w=pow(u,-1,p)
                piv[i]={k:v*w%p for k,v in d.items()}
                break
            for k,v in piv[i].items():
                x=(d.get(k,0)-u*v)%p
                if x:
                    d[k]=x
                else:
                    d.pop(k,None)
    return len(piv)

def add(d,k,v,p):
    a=(d.get(k,0)+v)%p
    if a:
        d[k]=a
    else:
        d.pop(k,None)

def dimension(p,m,r,a):
    if m==1:
        return 3*r
    x,y=a[:2]
    if m==2:
        return 3*r+2*x+y
    z=a[2]
    return (2*m-2)*x+(m-1)*y+2*z+(r if p==2 else min(r,y+z-x))

def diagnostic(p,m,r,exp):
    # Treat the polynomial coefficients of every perturbation independently.
    # Cycle through all 2x2 minors and all t^d equations.
    D={(k,k):a for k,a in enumerate(exp) if a<r}
    eq=[]
    for i,j in combinations(range(m),2):
        for k,l in combinations(range(3),2):
            for deg in range(r):
                rr={}
                for (u,v),(x,y),sgn in (((i,k),(j,l),1),((i,l),(j,k),-1)):
                    for (a,b),(c,d) in (((u,v),(x,y)),((x,y),(u,v))):
                        if (a,b) in D and deg>=D[a,b]:
                            add(rr,(c*3+d)*r+deg-D[a,b],sgn,p)
                if rr:
                    eq.append(rr)
    return 3*m*r-rank_sparse(eq,p)

def full_lift_counts(p,m,r,exps,equal):
    # Independently multiply all full lifted diagonals plus every pi-perturbation
    # in (Z/p^2)[t]/t^r, or in (F_p[pi]/pi^2)[t]/t^r.
    base=p*p
    def minus(a,b):
        if not equal:
            return (a-b)%base
        return (a%p-b%p)%p+p*((a//p-b//p)%p)
    @lru_cache(None)
    def pmul(x,y):
        ans=[]
        for k in range(r):
            if not equal:
                ans.append(sum(x[i]*y[k-i] for i in range(k+1))%base)
            else:
                L=H=0
                for i in range(k+1):
                    a,b=x[i],y[k-i]
                    L+=(a%p)*(b%p)
                    H+=(a//p)*(b%p)+(a%p)*(b//p)
                ans.append(L%p+p*(H%p))
        return tuple(ans)
    choices=tuple(product(range(p),repeat=r))
    D=[tuple(int(i==j and i<len(exps) and exps[i]==k) for k in range(r))
       for i in range(m) for j in range(3)]
    options=[tuple(tuple(a+p*b for a,b in zip(d,e)) for e in choices) for d in D]
    tests=[(i*3+k,j*3+l,i*3+l,j*3+k)
           for i,j in combinations(range(m),2) for k,l in combinations(range(3),2)]
    good=0
    for X in product(*options):
        if all(not any(minus(a,b) for a,b in zip(pmul(X[i],X[j]),pmul(X[k],X[l])))
               for i,j,k,l in tests):
            good+=1
    return good, p**(3*m*r)

def main():
    all_ranks=0
    for p in (2,3,5):
        for r in range(1,8):
            for m in range(1,8):
                for E in combinations_with_replacement(range(r+1),min(m,3)):
                    if len(E)>1 and E[0]+E[1]<r:
                        continue
                    assert diagnostic(p,m,r,E)==dimension(p,m,r,E)
                    all_ranks+=1
    tests=total=0
    for p,m,r in ((2,1,2),(2,2,1),(2,2,2),(2,3,1),(3,2,1)):
        for eq in (False,True):
            for E in combinations_with_replacement(range(r+1),min(m,3)):
                if len(E)>1 and E[0]+E[1]<r:
                    continue
                got,checked=full_lift_counts(p,m,r,E,eq)
                assert got==p**dimension(p,m,r,E)
                total+=checked
                tests+=1
    assert diagnostic(2,3,3,(2,2,2))==19
    assert diagnostic(3,3,3,(2,2,2))==18
    print("all-minor rank cases / full thick fibres / thick matrices:",
          all_ranks,tests,total)
    print("characteristic-two and odd row exponents:",19,18)
    print("PASS determinantal lift fibres")

if __name__=="__main__":
    main()
