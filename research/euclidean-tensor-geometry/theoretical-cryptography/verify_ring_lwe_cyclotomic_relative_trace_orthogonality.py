#!/usr/bin/env python3
"""Finite exact algebra checks, not a cryptographic program or a proof substitute."""
from functools import lru_cache
from itertools import product
from math import gcd


def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a


def divmonic(a, b):
    a = trim(a)
    n = len(b)-1
    q = [0]*max(0, len(a)-n)
    while len(a) > n:
        d = len(a)-1-n
        q[d] = a[-1]
        for i,x in enumerate(b):
            a[i+d] -= q[d]*x
        a = trim(a)
    return tuple(q), tuple(a)


@lru_cache(None)
def cyclo(n):
    a = (-1,)+(0,)*(n-1)+(1,)
    for d in range(1,n):
        if n%d == 0:
            a,r = divmonic(a,cyclo(d))
            assert r == ()
    return a


@lru_cache(None)
def power(n,i):
    return divmonic((0,)*(i%n)+(1,),cyclo(n))[1]


def factors(n):
    p = 2
    while p*p <= n:
        v=0
        while n%p == 0:
            n//=p
            v+=1
        if v:
            yield p,v
        p+=1
    if n>1:
        yield n,1


def reltrace(f,m,u):
    a = [0]*(len(cyclo(m))-1)
    for v in range(m):
        if gcd(v,m)==1 and (v-1)%f==0:
            for i,x in enumerate(power(m,u*v)):
                a[i]+=x
    assert not any(a[1:])
    return a[0]


def trace_checks():
    count=0
    for f,m in ((1,15),(2,12),(4,12),(8,24),(3,15),(7,21),
                (12,180),(9,189),(8,120),(6,18),(4,20),(15,225),(3,3)):
        fs=tuple(factors(m))
        base=dict(factors(f))
        shape=tuple(p**(a-base[p]) if p in base else p**(a-1)*(p-1)
                    for p,a in fs)
        chart=tuple(product(*(range(d) for d in shape)))
        assert len(chart)==(len(cyclo(m))-1)//(len(cyclo(f))-1)
        cache={}
        forms=set()
        for u,v in product(chart,repeat=2):
            exponent=sum((m//p**a)*(x-y) for (p,a),x,y in zip(fs,u,v))%m
            if exponent not in cache:
                cache[exponent]=reltrace(f,m,exponent)
            want, norm=1,1
            for (p,a),d,x,y in zip(fs,shape,u,v):
                if p in base or p==2:
                    want*= d*int(x==y)
                    norm*=d
                else:
                    s=p**(a-1)
                    want*=s*(p*int(x==y)-1) if (x-y)%s==0 else 0
                    norm*=s
            assert want==cache[exponent]
            assert want%norm==0
            if u==v:
                forms.add((want//norm)%2)
            count+=1
        assert forms == ({0} if any(p>2 and p not in base for p,_ in fs) else {1})
    return count


def mult4(a,b):
    x=0
    while b:
        if b&1:
            x^=a
        b>>=1
        a<<=1
        if a&4:
            a^=7
    return x


def sum2(xs):
    x=0
    for y in xs:
        x^=y
    return x


def h4(H,x,y):
    r=len(H)
    return sum2(mult4(mult4(x[i],x[i]),y[j])
                for i,j in product(range(r),repeat=2) if H[i][j])


def vecadd4(u,v,a):
    return tuple(x^mult4(a,y) for x,y in zip(u,v))


def gf_checks():
    count=0
    for r in (2,4,6,8,10):
        H=[[int(i!=j) for j in range(r)] for i in range(r)]
        basis=[tuple(int(i==j) for i in range(r)) for j in range(r)]
        for x in product((0,1),repeat=r):
            assert h4(H,x,x)==0
            count+=1
        # The same form over F_4 with Frobenius conjugation is Hermitian,
        # rather than alternating.
        orth=[]
        while basis:
            direct=next((i for i,x in enumerate(basis) if h4(H,x,x)),None)
            if direct is None:
                ij=next((i,j) for i in range(len(basis)) for j in range(i)
                        if h4(H,basis[i],basis[j]))
                i,j=ij
                basis[i]=next(vecadd4(basis[i],basis[j],a) for a in range(4)
                              if h4(H,vecadd4(basis[i],basis[j],a),
                                         vecadd4(basis[i],basis[j],a)))
                direct=i
            x=basis.pop(direct)
            assert h4(H,x,x)==1
            orth.append(x)
            basis=[vecadd4(v,x,h4(H,x,v)) for v in basis]
        assert all(h4(H,x,y)==int(i==j)
                   for i,x in enumerate(orth) for j,y in enumerate(orth))
        # Paired, rather than self-conjugate, residue places use opposite
        # choices I and H^-1. The matrix H here equals its inverse in F_2.
        assert all(sum(H[i][k]*H[k][j] for k in range(r))%2==int(i==j)
                   for i,j in product(range(r),repeat=2))
        count += 2*r*r
    # The two irreducible reciprocal factors of Phi_7 over F_2 witness
    # the swapped-residue case, while Phi_3 gives the F_4 case.
    A,B=(1,1,0,1),(1,0,1,1)
    assert B==A[::-1] and sum(A)%2==sum(B)%2==1
    assert all(sum(A[j]*B[i-j] for j in range(4) if 0<=i-j<4)%2==1
               for i in range(7))
    return count


def alg_ops(c):
    n=2**(c-1)
    z=(0,1)+(0,)*(n-2)
    def cons(x):
        return (x,)+(0,)*(n-1)
    def add(x,y):
        return tuple(a+b for a,b in zip(x,y))
    def neg(x):
        return tuple(-a for a in x)
    def mul(x,y):
        a=[0]*n
        for i,u in enumerate(x):
            for j,v in enumerate(y):
                a[(i+j)%n]+=(1 if i+j<n else -1)*u*v
        return tuple(a)
    def conj(x):
        return x[:1]+tuple(-v for v in x[:0:-1])
    def val(x):
        assert any(x)
        v=0
        while sum(x)%2==0:
            z0=(x[0]-sum(x[1:]))//2
            out=[z0]
            for t in x[1:]:
                out.append(out[-1]+t)
            assert x==mul(tuple(out),add(cons(1),neg(z)))
            x=tuple(out)
            v+=1
        return v
    return z,cons,add,neg,mul,conj,val


def valuation_checks():
    count=0
    for c in (2,3,4,5):
        z,k,add,neg,mul,conj,val=alg_ops(c)
        zero=k(0)
        vectors=tuple(product((zero,k(1),z,add(k(1),z)),repeat=2))
        for a,b,e in product(range(-2,3),(-3,-1,1,3),range(-2,3)):
            def row(x):
                u,v=map(conj,x)
                return (add(mul(k(2*a),u),mul(k(b),v)),
                        add(mul(k(b),u),mul(k(2*e),v)))
            def pair(x,y):
                u,v=row(x)
                return add(mul(u,y[0]),mul(v,y[1]))
            for x in vectors:
                q=pair(x,x)
                assert conj(q)==q and (q==zero or val(q)>=2)
                count+=1
            if c==2:
                x=next(v for v in ((k(1),zero),(zero,k(1)),(k(1),k(1)))
                       if pair(v,v)!=zero and val(pair(v,v))==2)
            else:
                x=(k(1),z)
            r1,r2=row(x)
            y=(neg(r2),r1)
            determinant=add(mul(x[0],y[1]),neg(mul(x[1],y[0])))
            assert pair(x,y)==zero and determinant==pair(x,x)
            assert val(determinant)==2
            count+=1
    return count


if __name__=="__main__":
    print("PASS: exact relative trace Gram entries:",trace_checks())
    print("PASS: finite alternating/Hermitian and paired-residue checks:",gf_checks())
    print("PASS: dyadic diagonal valuations and exact binary frame checks:",valuation_checks())
