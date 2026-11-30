#!/usr/bin/env python3
"""Exact finite tests, on generated abstract rings and public matrices only."""
from itertools import product, permutations
from collections import Counter
from math import gcd, prod
from random import Random


class C:
    # Integer modulus q, X degree n (dyadic), Z conductor l or l=1 for no Z.
    def __init__(self, q, n, l):
        self.q, self.n, self.l = q, n, l
        self.d = max(1, l-1)
        self.zero = (0,) * (n*self.d)
        self.one = (1,) + self.zero[1:]

    def elt(self, i):
        return (i % self.q,) + self.zero[1:]

    def add(self, a, b):
        return tuple((x+y)%self.q for x,y in zip(a,b))

    def neg(self, a):
        return tuple(-x%self.q for x in a)

    def mul(self, a, b):
        q,n,l,d = self.q,self.n,self.l,self.d
        out = [0]*(n*d)
        for i,x in enumerate(a):
            if not x:
                continue
            for j,y in enumerate(b):
                if not y:
                    continue
                u,v = i//d+j//d, i%d+j%d
                z = x*y
                if u >= n:
                    u -= n
                    z = -z
                if l != 1:
                    v %= l
                    if v == l-1:
                        for w in range(d):
                            out[u*d+w] -= z
                        continue
                out[u*d+v] += z
        return tuple(x%q for x in out)

    def units(self, a):
        return inverse(self,a) is not None

    def rand(self, rr):
        return tuple(rr.randrange(self.q) for _ in self.one)

    def all(self):
        return list(product(range(self.q), repeat=self.n*self.d))

    def down(self, a):
        return a[::self.d]

    def up(self, a):
        return tuple(c for v in a for c in (v,)+(0,)*(self.d-1))


def egcd(a,b):
    if b==0:
        return a,1,0
    g,s,t=egcd(b,a%b)
    return g,t,s-a//b*t


def solve_unit_matrix(m, rhs, q):
    k=len(m)
    a=[list(r0)+[b] for r0,b in zip(m,rhs)]
    for j in range(k):
        for i in range(j+1,k):
            u,v=a[j][j],a[i][j]
            if not v:
                continue
            g,s,t=egcd(u,v)
            r0,r1=a[j],a[i]
            a[j]=[(s*x+t*y)%q for x,y in zip(r0,r1)]
            a[i]=[(-v//g*x+u//g*y)%q for x,y in zip(r0,r1)]
        u=a[j][j]
        if gcd(u,q)!=1:
            return None
        a[j]=[pow(u,-1,q)*x%q for x in a[j]]
        for i in range(k):
            if i!=j:
                z=a[i][j]
                a[i]=[(x-z*y)%q for x,y in zip(a[i],a[j])]
    return tuple(row[-1] for row in a)


def additive_mult(c,a):
    d=len(a); cols=[]
    for j in range(d):
        basis=tuple(int(j==i) for i in range(d))
        cols.append(c.mul(a,basis))
    return list(zip(*cols))


def inverse(c, a):
    q,n,l,d = c.q,c.n,c.l,c.d
    if n==1:
        return solve_unit_matrix(additive_mult(c,a),c.one,q)
    even=tuple(a[i*d+j] for i in range(0,n,2) for j in range(d))
    odd=tuple(a[i*d+j] for i in range(1,n,2) for j in range(d))
    t=C(q,n//2,l)
    yy=t.mul(odd,odd)
    yyy=t.neg(yy[-d:]+(0,)*(len(yy)-d))[:d]+yy[:-d]
    norm=t.add(t.mul(even,even),t.neg(yyy))
    back=inverse(t,norm)
    if back is None:
        return None
    lifted=tuple(z for i in range(n//2) for z in back[i*d:(i+1)*d]+(0,)*d)
    sigma=tuple(v if (i//d)%2==0 else -v%q for i,v in enumerate(a))
    return c.mul(lifted,sigma)


def det_int(a):
    # Fraction-free elimination, independent additive determinant test.
    a=[list(row) for row in a]
    sign, d, n = 1, 1, len(a)
    for k in range(n-1):
        if a[k][k]==0:
            j=next((j for j in range(k+1,n) if a[j][k]),None)
            if j is None:
                return 0
            a[k],a[j]=a[j],a[k]
            sign=-sign
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                x=a[i][j]*p-a[i][k]*a[k][j]
                assert x%d==0
                a[i][j]=x//d
            a[i][k]=0
        d=p
    return sign*a[-1][-1]


def mul(c, a, b):
    return [[dot(c,row,col) for col in zip(*b)] for row in a]


def dot(c, row, col):
    a=c.zero
    for x,y in zip(row,col):
        a=c.add(a,c.mul(x,y))
    return a


def matadd(c,a,b):
    return [[c.add(x,y) for x,y in zip(u,v)] for u,v in zip(a,b)]


def matneg(c,a):
    return [[c.neg(x) for x in row] for row in a]


def eye(c,k):
    return [[c.elt(int(i==j)) for j in range(k)] for i in range(k)]


def blockinv(c,a):
    k=len(a)
    if k==1:
        u=inverse(c,a[0][0])
        return [[u]] if u is not None else None
    m=k//2
    U=[r[:m] for r in a[:m]]
    V=[r[m:] for r in a[:m]]
    W=[r[:m] for r in a[m:]]
    D=[r[m:] for r in a[m:]]
    J=blockinv(c,U)
    if J is None:
        return None
    B=mul(c,J,V)
    E=mul(c,W,J)
    S=blockinv(c,matadd(c,D,matneg(c,mul(c,W,B))))
    if S is None:
        return None
    BS=mul(c,B,S)
    SE=mul(c,S,E)
    R=matadd(c,J,mul(c,BS,E))
    return [a+b for a,b in zip(R,matneg(c,BS))]+[a+b for a,b in zip(matneg(c,SE),S)]


def determinant(c,a):
    k=len(a); total=c.zero
    for p in permutations(range(k)):
        t=c.one
        for i,j in enumerate(p):
            t=c.mul(t,a[i][j])
        sign=sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))%2
        total=c.add(total,c.neg(t) if sign else t)
    return total


def check_unit():
    rr=Random(675834)
    count=none=0
    for q,n,l in ((2,4,3),(3,4,3),(4,4,3),(6,4,3),(8,2,5),(9,4,3),
                  (12,2,5),(10,2,7),(15,4,3),(18,2,5),(3,8,1),(16,8,1)):
        c=C(q,n,l)
        for _ in range(40):
            a=c.rand(rr)
            b=inverse(c,a)
            assert (b is not None)==(gcd(det_int(additive_mult(c,a)),q)==1)
            if b is None:
                none+=1
            else:
                assert c.mul(a,b)==c.one
            count+=1
    return count,none


def order(x,m):
    v=1
    for i in range(1,m+1):
        v=v*x%m
        if v==1:
            return i
    raise AssertionError("bad unit")


def pow2valuation(x):
    return (x&-x).bit_length()-1


def check_residue():
    orders=total=0
    for p in (2,3,5,7,11,13,17):
        for n in (1,2,4,8,16,32,64,128,256):
            if p==2:
                f,g0=1,1
            else:
                f=order(p,2*n)
                assert n%f==0
                g0=n//f
                a=pow2valuation(f)
                if a:
                    assert pow2valuation(p**(2**a)-1)==pow2valuation(p-1)+pow2valuation(p+1)+a-1
                assert (p**f-1)%(2*n)==0
            for l in (3,5,7,11,13,17,19):
                if p==l:
                    continue
                Q=p**f
                g=order(p,l)
                fg=order(Q,l)
                assert fg==g//gcd(g,f)
                assert (l-1)%fg==0
                assert (g0*(l-1)//fg)*(f*fg)<=n*(l-1)
                for j in range(1,9):
                    assert ((Q**j-1)%l==0)==(j%fg==0)
                    total+=1
                orders+=1
    return orders,total


def lift(c,a):
    return [[c.up(x) for x in row] for row in a]


def down(c,a):
    return [[c.down(x) for x in row] for row in a]


def check_uniform():
    # Split column but no unit coordinate over the original base.
    specs=[(6,1,1,[[2],[3]]),(6,1,3,[[2],[3]]),
           (2,1,3,[[1,0],[0,1],[1,1]]),(2,2,3,[[1],[0],[1]])]
    rows=fibers=0
    for q,n,l,small in specs:
        r,k=len(small),len(small[0])
        c=C(q,n,l); A=[[c.elt(x) for x in row] for row in small]
        space=c.all()
        cnt=Counter(tuple(mul(c,[t],A)[0]) for t in product(space,repeat=r))
        assert len(cnt)==len(space)**k and set(cnt.values())=={len(space)**(r-k)}
        rows+=len(space)**r
        fibers+=len(cnt)
    return rows,fibers


def check_schur_descent():
    rr=Random(192042)
    ma=passes=0
    for q,n,l in ((6,1,3),(4,2,3),(15,2,1),(4,4,3),(10,2,7),(9,4,3)):
        c0,c=C(q,n,1),C(q,n,l)
        for k in (1,2,3,4):
            r=k+1
            A0=eye(c0,k)+[[c0.rand(rr) for _ in range(k)]]
            for _ in range(12):
                i,j=rr.sample(range(r),2)
                z=c0.rand(rr)
                A0[i]=[c0.add(x,c0.mul(z,y)) for x,y in zip(A0[i],A0[j])]
            A=lift(c,A0)
            for _ in range(15):
                T=[[c.rand(rr) for j in range(r)] for i in range(k)]
                M=mul(c,T,A)
                J=blockinv(c,M)
                ok=all(c.units(determinant(c,[row[:j] for row in M[:j]]))
                       for j in range(1,k+1))
                assert (J is not None)==ok
                if ok:
                    assert mul(c,M,J)==eye(c,k)
                    L=mul(c,J,T)
                    assert mul(c,L,A)==eye(c,k)
                    assert mul(c0,down(c,L),A0)==eye(c0,k)
                    passes+=1
                ma+=1
    assert 0<passes<ma
    return ma,passes


if __name__=="__main__":
    print("scalar norm / integer additive determinant",check_unit())
    print("residue-size and extension order identities",check_residue())
    print("uniform projection rows / fibers",check_uniform())
    print("Schur attempts / exact descents",check_schur_descent())
