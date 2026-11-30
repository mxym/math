"""Exact certificates for unequal incidence disks on cubic phase graphs."""
if not __debug__:
    raise RuntimeError("Run without -O")
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

def roots():
    # Read-three disks for one distinguished incidence and the two equal ones.
    r=F(9,25)
    s=2*r
    a=1/(1-s*s)
    b=s/(1-s*s)
    A=a*a+b*b
    B=2*a*b
    U=B*B+4*b*b
    V=2*A*B+4*a*b
    W=A*A+2*a*a-2*b*b+1
    u=max(F(-1),min(F(1),-V/(2*U)))
    low=(U*u*u+V*u+W)/4
    assert (a,b,u,low)==(F(625,301),F(450,301),
                         F(-8546575,8662068),F(214369,481226))
    assert low>F(13,20)**2
    # Read-two bilinear root test over both angular endpoints.
    D=F(39,50)
    rm=min((1+D)/(1+2*D),(1-D)/(2*D-1))
    assert rm==F(11,28)>F(19,50)
    assert F(7,10)**2<F(1,2)
    quad=F(13,20)*F(39,50)
    xc=F(9,25)*F(7,10)
    yc=F(19,50)*F(7,10)
    branch=F(7,10)**3
    assert min(2*quad,4*xc,4*yc,4*branch)==F(126,125)
    print("PASS all exact local disks, common interpolation radius 126/125")

def masks(perms):
    m=len(perms[0])
    n=8*m
    L=[1<<i for i in range(3*m)]
    terms=[]
    rc=[0]*m
    for i in range(m):
        x=1<<(3*m+i)
        y=1<<(4*m+i)
        terms.append(x|y)
        for j in range(3):
            e=3*i+j
            terms.append((x if j<2 else y)|L[e]|1<<(5*m+e))
            rc[perms[j][i]] |= L[e]
    assert all(q.bit_count()==3 for q in rc)
    terms.extend(rc)
    assert len(set(terms))==5*m
    deg=Counter(i for t in terms for i in range(n) if t>>i&1)
    assert Counter(deg.values())=={1:3*m,2:4*m,3:m}
    assert Counter(sum((t>>i&1) for t in terms if t.bit_count()==2)
                   for i in range(n))=={0:6*m,1:2*m}
    return n,terms,rc

def explicit(perms,closed=True):
    m=len(perms[0])
    n,terms,rc=masks(perms)
    total=0
    for ell in range(1<<(3*m)):
        sign=(-1)**sum(ell&t==t for t in rc)
        s=1
        for i in range(m):
            a,b,c=[(ell>>(3*i+j))&1 for j in range(3)]
            if closed:
                s*=2-int((a or b) and c)
            else:
                s*=sum((-1)**(x*y) for x,y in product(range(2),repeat=2)
                       if not (x*a or x*b or y*c))
        total+=sign*s
    return F(total,1<<(5*m))

def expansion(perms,check_budget=False):
    n,terms,rc=masks(perms)
    R=[(0,0)]
    for t in terms:R += [(a|t,s+1) for a,s in R]
    total=sum((-1)**s*(1<<(n+s-a.bit_count())) for a,s in R)
    if check_budget:
        best=n
        for J in range(1,1<<len(terms)):
            d=Counter(i for u,t in enumerate(terms) if J>>u&1
                      for i in range(n) if t>>i&1)
            slack=sum(z<3 for z in d.values())-J.bit_count()
            best=min(best,slack)
        assert best>0
    return F(total,1<<n)

def main():
    roots()
    r=Random(376)
    cases=[]
    for m in range(1,6):
        shift=[[(i+j)%m for i in range(m)] for j in range(3)]
        cases.append(shift)
        other=[list(range(m)) for _ in range(3)]
        for row in other:r.shuffle(row)
        cases.append(other)
    for i,ps in enumerate(cases):
        a=explicit(ps,True)
        assert 0<a<1
        if len(ps[0])<=3:
            assert a==explicit(ps,False)==expansion(ps,i==4)
    a=explicit(cases[4])
    print("PASS ten exact signed graph fixtures, three-way replay on six, K3,3 bias",a)

if __name__=="__main__":
    main()
