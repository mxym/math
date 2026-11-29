#!/usr/bin/env python3
"""Exact tiny algebra tests for support pivots and deterministic division.

Enumeration is only a deliberately slow independent oracle for small synthetic
rings. The checker does not use cryptographic instances or generate observations.
"""
from functools import cache
from itertools import product
from random import Random


class IntegerLocal:
    def __init__(self,p,h):
        self.p,self.size=p,p**h
    def add(self,a,b): return (a+b)%self.size
    def mul(self,a,b): return a*b%self.size
    def neg(self,a): return (-a)%self.size
    def residue(self,a): return a%self.p


class TruncatedLocal:
    def __init__(self,p,h):
        self.p,self.h,self.size=p,h,p**h
    def digits(self,x): return [(x//self.p**i)%self.p for i in range(self.h)]
    def pack(self,v): return sum((a%self.p)*self.p**i for i,a in enumerate(v))
    def add(self,a,b): return self.pack([x+y for x,y in zip(self.digits(a),self.digits(b))])
    def neg(self,a): return self.pack([-x for x in self.digits(a)])
    def mul(self,a,b):
        x,y=self.digits(a),self.digits(b)
        return self.pack([sum(x[j]*y[i-j] for j in range(i+1)) for i in range(self.h)])
    def residue(self,a): return a%self.p


class SquareZero:
    p,size=2,8
    def add(self,a,b): return a^b
    def neg(self,a): return a
    def mul(self,a,b):
        return ((a&b)&1) ^ ((b&6) if a&1 else 0) ^ ((a&6) if b&1 else 0)
    def residue(self,a): return a&1


class Ring:
    def __init__(self,*factors):
        self.factors=factors
        self.E=tuple(product(*(range(f.size) for f in factors)))
        self.zero=tuple(0 for f in factors)
        self.one=tuple(1 for f in factors)
        self.N=len(self.E)
    @cache
    def add(self,a,b): return tuple(f.add(x,y) for f,x,y in zip(self.factors,a,b))
    @cache
    def neg(self,a): return tuple(f.neg(x) for f,x in zip(self.factors,a))
    def sub(self,a,b): return self.add(a,self.neg(b))
    @cache
    def mul(self,a,b): return tuple(f.mul(x,y) for f,x,y in zip(self.factors,a,b))
    @cache
    def ideal(self,a): return frozenset(self.mul(a,b) for b in self.E)
    @cache
    def gen(self,I): return next(a for a in self.E if self.ideal(a)==I)
    def sum(self,s):
        a=self.zero
        for x in s: a=self.add(x,a)
        return a
    def combine(self,C,D):
        return frozenset(self.add(c,d) for c in C for d in D)
    @cache
    def solve(self,a,b): return next(x for x in self.E if self.mul(a,x)==b)
    @cache
    def support(self,a):
        b=self.one
        for _ in range((self.N-1).bit_length()): b=self.mul(b,a)
        e=self.mul(b,self.solve(self.mul(b,b),b))
        assert self.mul(e,e)==e
        assert e==tuple(int(f.residue(x)!=0) for f,x in zip(self.factors,a))
        return e
    def quotient(self,a,b):
        C=frozenset(x for x in self.E if self.mul(b,x) in self.ideal(a))
        c0=self.gen(C)
        x=self.solve(self.mul(b,c0),a)
        e=self.support(x)
        c=self.mul(c0,self.add(self.mul(e,x),self.sub(self.one,e)))
        sols=tuple(z for z in self.E if self.mul(b,z)==a)
        assert c in sols and self.ideal(c)==C
        assert all(self.ideal(z)<=self.ideal(c) for z in sols)
        return c
    def identity(self,n):
        return [[self.one if i==j else self.zero for j in range(n)] for i in range(n)]
    def mm(self,A,B):
        return [[self.sum(self.mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
    def copy(self,A): return [row[:] for row in A]
    def pivot(self,A,k,h,U,V):
        """Single all-local support pivot; tracks actual left/right changes."""
        u,v=len(A),len(A[0])
        P=self.identity(u)
        Q=self.identity(v)
        rest=h
        for i,j in product(range(k,u),range(k,v)):
            m=self.mul(rest,self.support(A[i][j]))
            rest=self.sub(rest,m)
            if m==self.zero: continue
            if i!=k:
                for x,y in ((i,k),(k,i)):
                    P[x][x]=self.sub(P[x][x],m)
                    P[x][y]=self.add(P[x][y],m)
            if j!=k:
                for x,y in ((j,k),(k,j)):
                    Q[x][x]=self.sub(Q[x][x],m)
                    Q[x][y]=self.add(Q[x][y],m)
        e=self.sub(h,rest)
        A=self.mm(self.mm(P,A),Q)
        U,V=self.mm(P,U),self.mm(V,Q)
        unit=self.add(self.sub(self.one,e),self.mul(e,A[k][k]))
        R=self.identity(u); R[k][k]=self.solve(unit,self.one)
        A,U=self.mm(R,A),self.mm(R,U)
        R=self.identity(u)
        for i in range(k+1,u): R[i][k]=self.neg(self.mul(e,A[i][k]))
        A,U=self.mm(R,A),self.mm(R,U)
        R=self.identity(v)
        for j in range(k+1,v): R[k][j]=self.neg(self.mul(e,A[k][j]))
        A,V=self.mm(A,R),self.mm(V,R)
        return A,U,V,e


def residue_rank(A,p):
    A=[r[:] for r in A]; i=0
    for j in range(len(A[0])):
        k=next((k for k in range(i,len(A)) if A[k][j]%p),None)
        if k is None: continue
        A[k],A[i]=A[i],A[k]
        inv=pow(A[i][j],-1,p)
        A[i]=[(a*inv)%p for a in A[i]]
        for k in range(i+1,len(A)):
            a=A[k][j]
            A[k]=[(x-a*y)%p for x,y in zip(A[k],A[i])]
        i+=1
        if i==len(A): break
    return i


def check_arithmetic(A):
    for a,b in product(A.E,repeat=2):
        I=A.combine(A.ideal(a),A.ideal(b))
        g=A.gen(I)
        x,y=A.quotient(a,g),A.quotient(b,g)
        u,v=next((u,v) for u,v in product(A.E,repeat=2)
                 if A.add(A.mul(u,x),A.mul(v,y))==A.one)
        assert A.add(A.mul(a,u),A.mul(b,v))==g
        assert A.add(A.mul(a,A.neg(y)),A.mul(b,x))==A.zero
        assert A.add(A.mul(u,x),A.mul(v,y))==A.one
        if a in A.ideal(b):
            A.quotient(a,b)
        else:
            e=A.support(y)
            z=A.add(A.sub(A.one,e),A.mul(e,y))
            d=A.mul(A.mul(e,A.solve(z,A.one)),A.sub(x,A.one))
            r=A.sub(a,A.mul(d,b))
            assert A.ideal(b)<A.ideal(r)==I
        ann=frozenset(t for t in A.E if A.mul(a,t)==A.zero)
        assert A.ideal(A.gen(ann))==ann
    return A.N**2


def mat_tests(A,rng,do_smith,num=160):
    count=sm=ims=gens=0
    for idn in range(num):
        u,v=(rng.randrange(1,4),rng.randrange(1,4))
        P=[[rng.choice(A.E) for _ in range(v)]for _ in range(u)]
        if idn%7==0:
            P=[[A.zero]*v for _ in range(u)]
        q=min(u,v)
        R=A.copy(P); U=A.identity(u); V=A.identity(v)
        e=A.one; es=[]
        for k in range(q):
            R,U,V,e=A.pivot(R,k,e,U,V)
            es.append(e)
        assert R==A.mm(A.mm(U,P),V)
        for i,f in enumerate(A.factors):
            rank=residue_rank([[f.residue(a[i]) for a in row] for row in P],f.p)
            assert [[f.residue(a[i]) for a in row]for row in R]==[
                [int(j==k and j<rank) for j in range(v)]for k in range(u)]
            assert [x[i] for x in es]==[int(k<rank) for k in range(q)]
            assert residue_rank([[f.residue(a[i]) for a in row] for row in U],f.p)==u
            assert residue_rank([[f.residue(a[i]) for a in row] for row in V],f.p)==v
            count+=1

        if A.N**u<=900 and idn%4==0:
            # Verify the chosen suffix columns span the whole transformed
            # presentation together with the relations, using a tiny oracle.
            rstar=sum(e==A.one for e in es)
            I={tuple(A.zero for _ in range(u))}
            for col in list(zip(*R))+list(zip(*A.identity(u)))[rstar:]:
                orbit={tuple(A.mul(c,a) for a in col) for c in A.E}
                I={tuple(A.add(x,y) for x,y in zip(p,q)) for p in I for q in orbit}
            assert len(I)==A.N**u
            gens+=1

        if not do_smith: continue
        R=A.copy(P); U=A.identity(u); V=A.identity(v)
        for k in range(q):
            I=frozenset((A.zero,))
            for i,j in product(range(k,u),range(k,v)):
                I=A.combine(I,A.ideal(R[i][j]))
            g=A.gen(I)
            if g==A.zero:
                assert all(R[i][j]==A.zero for i,j in product(range(k,u),range(k,v)))
                break
            B=A.copy(R)
            for i,j in product(range(k,u),range(k,v)):
                B[i][j]=A.solve(g,R[i][j])
            # Apply transforms to the normalized trailing block, preserve the old pivots.
            B,L,W,e=A.pivot(B,k,A.one,A.identity(u),A.identity(v))
            assert A.mul(g,e)==g
            R=A.mm(A.mm(L,R),W)
            U,V=A.mm(L,U),A.mm(V,W)
            assert R[k][k]==g

        assert R==A.mm(A.mm(U,P),V)
        assert all(R[i][j]==A.zero for i,j in product(range(u),range(v)) if i!=j)
        assert all(A.ideal(R[k+1][k+1])<=A.ideal(R[k][k]) for k in range(q-1))
        for i,f in enumerate(A.factors):
            assert residue_rank([[f.residue(a[i]) for a in row] for row in U],f.p)==u
            assert residue_rank([[f.residue(a[i]) for a in row] for row in V],f.p)==v
        if A.N**v<=800 and idn%3==0:
            images={tuple(A.sum(A.mul(x,y)for x,y in zip(row,c)) for row in P)
                    for c in product(A.E,repeat=v)}
            expected=1
            for k in range(q): expected*=len(A.ideal(R[k][k]))
            assert expected==len(images)
            ims+=1
        sm+=1
    return count,sm,ims,gens


if __name__=="__main__":
    rings=[Ring(IntegerLocal(2,2),IntegerLocal(3,1)),
           Ring(IntegerLocal(2,1),IntegerLocal(3,1),IntegerLocal(5,1)),
           Ring(IntegerLocal(2,3),TruncatedLocal(3,2)),
           Ring(TruncatedLocal(2,3))]
    print("PASS all-pairs minimal division, extended gcd and annihilator:",sum(check_arithmetic(A)for A in rings),flush=True)
    rng=Random(6158461)
    results=[mat_tests(A,rng,True)for A in rings]+[mat_tests(Ring(SquareZero(),IntegerLocal(3,1)),rng,False)]
    print("PASS local residue ranks, ring Smith certificates, direct images and suffix generator witnesses:",*[sum(t)for t in zip(*results)],flush=True)
