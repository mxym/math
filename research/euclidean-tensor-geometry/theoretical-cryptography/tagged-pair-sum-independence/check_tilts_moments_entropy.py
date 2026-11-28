"""Independent exact polynomial and entropy-fibre controls."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from random import Random

def cov_raw(points,w):
    normal=sum(w);d=len(points[0])
    m=[sum(wi*x[j] for x,wi in zip(points,w)) for j in range(d)]
    return [[normal*sum(wi*x[i]*x[j] for x,wi in zip(points,w))-m[i]*m[j]
             for j in range(d)] for i in range(d)]
def cov_poly(points,w):
    d=len(points[0]);out=defaultdict(lambda:[[F(0)]*d for _ in range(d)])
    for i,x in enumerate(points):
        for j in range(i):
            y=points[j];key=tuple(a+b for a,b in zip(x,y));dx=[a-b for a,b in zip(x,y)]
            for a in range(d):
                for b in range(d):out[key][a][b]+=w[i]*w[j]*dx[a]*dx[b]
    return out
def powers(z,x):
    r=F(1)
    for a,b in zip(z,x):r*=F(a)**b
    return r

def entropy_table(rows):
    """A rational coefficient table for sum [-p log p] using prime-log atoms."""
    ans=defaultdict(F)
    def factor(x):
        p=2
        while p*p<=x:
            while x%p==0:yield p;x//=p
            p+=1
        if x>1:yield x
    for p in rows:
        if not p:continue
        for a in factor(p.numerator):ans[a]-=p
        for a in factor(p.denominator):ans[a]+=p
    return ans
def quotient_cond(law,key):
    rows=defaultdict(F)
    for z,p in law:rows[key(z)]+=p
    return add(entropy_table(p for _,p in law),entropy_table(rows.values()),-1)
def add(x,y,sign=1):
    z=defaultdict(F,x)
    for k,v in y.items():z[k]+=sign*v
    return {k:v for k,v in z.items() if v}

def tv(mu,nu):
    return sum(abs(mu.get(x,0)-nu.get(x,0)) for x in (set(mu)|set(nu)))/2
def main():
    rng=Random(8357); collisions=tilts=tables=tests=variants=0
    for step in range(120):
        d=2+step%2;points=list(set(tuple(rng.randrange(-2,3) for _ in range(d)) for j in range(7)))
        ws=[rng.randrange(1,31) for _ in points];w=[F(ww,sum(ws)) for ww in ws]
        cp=cov_poly(points,w)
        collisions+=len(points)*(len(points)-1)//2-len(cp)
        for z in [tuple(rng.randrange(1,5) for _ in range(d)) for _ in range(3)]:
            raw=cov_raw(points,[a*powers(z,x) for a,x in zip(w,points)])
            assert raw==[[sum(m[i][j]*powers(z,k) for k,m in cp.items()) for j in range(d)] for i in range(d)]
            tilts+=1
    for k in range(1,34):
        n=2*(k+1);eps=F(1,2*n*2**k);pts=list(product(range(k+1),range(2)))
        ds=[eps*(-1)**(i+j)*comb(k,i) for i,j in pts]
        assert all(F(1,n)+dd>0 for dd in ds)
        for a in range(k+1):
            for b in range(k-a+1):
                assert not sum(dd*i**a*j**b for dd,(i,j) in zip(ds,pts))
                tests+=1
        assert sum(dd*i**k*j for dd,(i,j) in zip(ds,pts))==eps*(-1)**(k+1)*factorial(k)
        tables+=1
    # For a graph subspace in a two-block product, verify the conditional MI
    # decomposition weight-by-weight as a rational combination of prime logs.
    for a,b,shift in product(range(2,7),range(2,6),range(-2,3)):
        p=[F(i+1,a*(a+1)//2) for i in range(a)]
        q=[F(j+1,b*(b+1)//2) for j in range(b)]
        law=[((i,j),x*y) for i,x in enumerate(p) for j,y in enumerate(q)]
        h=quotient_cond(law,lambda xy: xy[0]-shift*xy[1])
        ref=defaultdict(F)
        for (x,y),w in law:ref[x-shift*y]+=w
        mi=add(entropy_table(ref.values()),entropy_table(p),-1)
        assert h==add(entropy_table(q),mi,-1)
        assert tv(dict(enumerate(p)),{x+shift:w for x,w in enumerate(p)})>=F(1,a) if shift else not mi
        variants+=1
    print("rational tilts / coincident sums; moment pairs / equal moments; entropy cuts:",
          tilts,collisions,tables,tests,variants)
main()
