"""Exact tests for signed odd-prime stabilizer moments (standard Python)."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

RNG=Random(4174455)


def words(p,m):
    return product(range(p),repeat=m)


def add(x,y,p):
    return tuple((a+b)%p for a,b in zip(x,y))


def sub(x,y,p):
    return tuple((a-b)%p for a,b in zip(x,y))


def scale(x,k,p):
    return tuple(k*a%p for a in x)


def form(x,y,n,p):
    return (sum(x[i+n]*y[i]-x[i]*y[i+n] for i in range(n)))%p


def linear(b,t,p,m):
    return tuple(sum(x[j]*c for x,c in zip(b,t))%p for j in range(m))


def rref_spaces(p,nd,k):
    for piv in combinations(range(nd),k):
        loc=[(i,j) for i,t in enumerate(piv) for j in range(t+1,nd) if j not in piv]
        base=[[int(i==j) for i in range(nd)] for j in piv]
        for seq in words(p,len(loc)):
            rows=[row[:] for row in base]
            for (i,j),c in zip(loc,seq):
                rows[i][j]=c
            yield [tuple(row) for row in rows]


def canonical_root_sum(c,p):
    return tuple(c[j]-c[p-1] for j in range(p-1))


def direct_trace_point_against_shifted_parity(u,v,j,n,p):
    """Cyclotomic count Tr(A_u P_{j,v}) independently in the y basis."""
    fq,fp=u[:n],u[n:]
    vq,vp=v[:n],v[n:]
    tab=[0]*p
    for y in words(p,n):
        w=tuple((2*vq[i]-y[i])%p if i<j else y[i] for i in range(n))
        base=sum(2*vp[i]*(vq[i]-y[i]) for i in range(j))
        if tuple((2*fq[i]-w[i])%p for i in range(n))==y:
            e=(base+sum(2*fp[i]*(fq[i]-w[i]) for i in range(n)))%p
            tab[e]+=1
    return tab


def wigner_cases():
    tested=zero=nonzero=trace=0
    for p,n in ((3,1),(3,2),(5,1),(5,2)):
        nd=2*n
        zs=list(words(p,nd))
        lag=0
        for b in rref_spaces(p,nd,n):
            if any(form(x,y,n,p) for x,y in combinations(b,2)):
                continue
            lag+=1
            d0={linear(b,t,p,nd) for t in words(p,n)}
            assert len(d0)==p**n
            # A fixed random shift per Lagrangian; additionally exercise the
            # entire affine collection at p=3.
            offsets=zs if p==3 else RNG.sample(zs,3)
            for o in offsets:
                L={add(x,o,p) for x in d0}
                for j in range(n+1):
                    if j not in (0,1,n):
                        continue
                    if p==3 and n==2 and j==0 and o!=(0,)*nd:
                        continue
                    v=tuple(RNG.randrange(p) if i%n<j else 0 for i in range(nd))
                    idx=[i for i in range(nd) if i%n<j]
                    subspace=lambda u:tuple((2*v[i]-u[i])%p if i in idx else u[i] for i in range(nd))
                    assert all(subspace(subspace(u))==u for u in L)
                    verify=[u for u in L if all(u[i]==v[i] for i in idx)]
                    both=[u for u in L if subspace(u) in L]
                    val=F(p**j*len(verify),p**n)
                    assert val**2==F(len(both),p**n)
                    assert val>=0 and (-val)**2==val**2
                    assert all(not any(form(a,sub(subspace(u),o,p),n,p) for a in b)
                               for u in both)
                    # On one offset for each direction, compute the numerator
                    # of Tr(rho P) using exact odd-prime computational matrices.
                    if o==offsets[0]:
                        tab=[0]*p
                        for u in L:
                            c=direct_trace_point_against_shifted_parity(u,v,j,n,p)
                            tab=[a+b for a,b in zip(tab,c)]
                        assert canonical_root_sum(tab,p)==(p**j*len(verify),)+(0,)*(p-2)
                        trace+=1
                    tested+=1
                    zero+=int(not both)
                    nonzero+=int(0<len(both)<p**n)
        assert lag== (p+1)*((p*p+1) if n==2 else 1)
    return tested,zero,nonzero,trace


def convolve(a,b,p):
    return [sum(a[i]*b[(j-i)%p] for i in range(p)) for j in range(p)]


def moments():
    done=0
    for p in (3,5,7):
        for z in range(p):
            b=[(1,z),(z,z*z%p),(0,0)]
            a=(z*z%p,(z+2)%p)
            g=lambda u: tuple((-x)%p for x in u)
            count=0
            hist=[0]*p
            for t in words(p,len(b)):
                u=add(a,linear(b,t,p,2),p)
                r=[form(v,sub(g(u),a,p),1,p) for v in b]
                count+=int(not any(r))
                for w in words(p,len(b)):
                    hist[sum(u*v for u,v in zip(r,w))%p]+=1
            assert len(set(add(a,linear(b,t,p,2),p) for t in words(p,len(b))))==p
            acc=[1]+[0]*(p-1)
            for m in range(1,6):
                acc=convolve(acc,hist,p)
                assert canonical_root_sum(acc,p)==((count*p**len(b))**m,)+(0,)*(p-2)
                done+=1
    return done


def poly_times_lin(v,a):
    ans=[F(0)]*(len(v)+1)
    for j,x in enumerate(v):
        ans[j]-=a*x
        ans[j+1]+=x
    return ans


def qpow(p,m):
    return F(1,p**m) if m>=0 else F(p**(-m))


def sqroot(p,j):
    return (qpow(p,j//2),F(0)) if j%2==0 else (F(0),qpow(p,(j+1)//2))


def ascale(u,s):
    return (u[0]*s,u[1]*s)


def sign(u,p):
    a,b=u
    if not a:
        return (b>0)-(b<0)
    if not b or (a>0)==(b>0):
        return (a>0)-(a<0)
    test= a*a-p*b*b
    assert test
    return ((test>0)-(test<0))*((a>0)-(a<0))


def aminus(a,b):
    return (a[0]-b[0],a[1]-b[1])


def aplus(a,b):
    return (a[0]+b[0],a[1]+b[1])


def aval(c,x):
    a=(F(0),F(0))
    for v in c[::-1]:
        a=aplus(ascale(a,x),v)
    return a


def interpolation():
    tested=0
    for p in (3,5,7,11):
        for k in range(11):
            nodes=[qpow(p,j) for j in range(k+1)]
            coef=[(F(0),F(0)) for _ in range(k+2)]
            for i,x in enumerate(nodes):
                pol=[F(0),1/x]
                for j,y in enumerate(nodes):
                    if j!=i:
                        pol=[a/(x-y) for a in poly_times_lin(pol,y)]
                coef=[aplus(a,ascale(sqroot(p,i),b)) for a,b in zip(coef,pol)]
            assert aval(coef,F(0))==(0,0)
            for j,x in enumerate(nodes):
                assert aval(coef,x)==sqroot(p,j)
                tested+=1
            for j in range(k+1,k+15):
                x=qpow(p,j)
                v=aval(coef,x)
                bd=ascale(sqroot(p,-k),12*x)
                assert sign(aminus(bd,v),p)>=0 and sign(aplus(bd,v),p)>=0
                delta=aminus(v,sqroot(p,j))
                bd2=ascale(sqroot(p,k+1),13)
                assert sign(aminus(bd2,delta),p)>=0 and sign(aplus(bd2,delta),p)>=0
                tested+=1
    return tested



def raw_moment_norm():
    total=0
    for p in (3,5,11):
        q=F(1,p*p)
        for m in range(2,12):
            c=[F(1)]
            for r in range(m):
                c=poly_times_lin(c,q**r)
            val=lambda x: sum(a*x**r for r,a in enumerate(c))
            assert sum(map(abs,c))==val(F(-1))*(-1)**m
            assert all(val(q**r)==0 for r in range(m))
            for r in range(m,m+12):
                assert abs(val(q**r))<=q**(m*(m-1)//2)
            assert abs(val(F(1,p)))>=F(1,3)*F(1,p**m)
            total+=1
    return total


if __name__=="__main__":
    out=wigner_cases(),moments(),interpolation(),raw_moment_norm()
    assert all(out[0])
    print(out,"odd-prime sign, exact character moments, and geometric grid PASS")
