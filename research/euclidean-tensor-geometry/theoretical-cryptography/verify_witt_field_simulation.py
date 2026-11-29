#!/usr/bin/env python3
"""Checks Witt traces by arithmetic in unramified truncated polynomial rings."""
from itertools import product
from math import comb
from random import Random

from verify_field_quotient_exact_simulation import Field

if not __debug__:
    raise RuntimeError("Run without -O")


class Lift:
    def __init__(self,K,h):
        self.K=K
        self.h=h
        self.p=K.p
        self.mod=K.p**h
        self.a=K.a
        self.zero=(0,)*K.a
        self.one=(1,)+(0,)*(K.a-1)
        self.teich=[self.power(self.digits(x),K.q**h) for x in range(K.q)]
        assert all(self.power(x,K.q)==x for x in self.teich)
        assert len(set(self.teich))==K.q

    def digits(self,x):
        return tuple(x//self.p**j%self.p for j in range(self.a))

    def residue(self,x):
        return sum(t%self.p*self.p**j for j,t in enumerate(x))

    def add(self,x,y):
        return tuple((a+b)%self.mod for a,b in zip(x,y))

    def scale(self,c,x):
        return tuple(c*a%self.mod for a in x)

    def sub(self,x,y):
        return self.add(x,self.scale(-1,y))

    def mul(self,x,y):
        z=[0]*(2*self.a-1)
        for i,a in enumerate(x):
            for j,b in enumerate(y):
                z[i+j]=(z[i+j]+a*b)%self.mod
        for i in range(len(z)-1,self.a-1,-1):
            for j,a in enumerate(self.K.lower):
                k=i-self.a+j
                z[k]=(z[k]-a*z[i])%self.mod
        return tuple(z[:self.a])

    def power(self,x,n):
        z=self.one
        while n:
            if n&1:
                z=self.mul(z,x)
            x=self.mul(x,x)
            n//=2
        return z

    def frob(self,x):
        y=self.zero
        for j in range(self.h):
            digit=self.residue(x)
            lift=self.teich[digit]
            y=self.add(y,self.scale(self.p**j,self.teich[self.K.pow(digit,self.p)]))
            x=self.sub(x,lift)
            assert all(t%self.p==0 for t in x)
            x=tuple(t//self.p for t in x)
        return y

    def trace(self,x):
        z=self.zero
        y=x
        for _ in range(self.a):
            z=self.add(z,y)
            y=self.frob(y)
        assert x==y and z[1:]==self.zero[1:]
        return z[0]

    def witt_coordinates(self,c):
        y=self.zero
        for j,x in enumerate(c):
            root=self.K.pow(x,self.p**((-j)%self.a))
            y=self.add(y,self.scale(self.p**j,self.teich[root]))
        return y

    def all(self):
        return product(range(self.mod),repeat=self.a)


def red(x,p,h):
    b=p**(h-1)
    return tuple(x[i]-x[i%b+(p-1)*b] for i in range((p-1)*b))


def carry(K,a,b):
    p=K.p
    return K.neg[K.sums(K.prod((comb(p,i)//p%p,K.pow(a,i),K.pow(b,p-i)))
                        for i in range(1,p))]


def test(K,L,rng):
    p=K.p
    h=L.h
    order=L.mod
    base=p**(h-1)
    d={}
    t={}
    for z in L.all():
        t[z]=L.trace(z)
        u=L.sub(L.frob(z),z)
        d[u]=d.get(u,0)+1
    assert set(t.values())==set(range(order))
    assert set(d)=={z for z,v in t.items() if v==0}
    assert set(d.values())=={order}
    eta=next(z for z,v in t.items() if v==1)
    assert len(d)==K.q**h//order

    if h==2:
        for a,b,c,e in (tuple(rng.randrange(K.q) for _ in range(4)) for j in range(80)):
            lhs=L.add(L.witt_coordinates((a,b)),L.witt_coordinates((c,e)))
            rhs=L.witt_coordinates((K.add[a][c],K.sums((b,e,carry(K,a,c)))))
            assert lhs==rhs

    def phase(u):
        co=[K.add[K.pow(u,j+1)][(j+1)%p] for j in range(h)]
        return L.witt_coordinates(co)
    out=[0]*order
    for u in range(K.q):
        out[t[phase(u)]]+=1
    art=[sum(d.get(L.sub(phase(u),L.scale(j,eta)),0) for u in range(K.q))
         for j in range(order)]
    assert [order*v for v in out]==art

    # Fixed-depth ordinary-character embedding in the last Witt coordinate.
    for v in range(K.q):
        hi=L.witt_coordinates((0,)*(h-1)+(v,))
        assert t[hi]==base*K.trace[v]

    # Mixed active Witt phase and independent quadratic fiber (v,w).
    n1=[0]*order
    n2=[0]*order
    for u in range(K.q):
        c=K.add[K.eta][1] or K.eta
        a=K.add[u][1]
        b=K.add[K.eta][u]
        for v,w in K.words(2):
            z=K.sums((K.prod((c,v,w)),K.mul[a][v],K.mul[b][w]))
            n1[(t[phase(u)]+base*K.trace[z])%order]+=1
        q=K.neg[K.prod((a,b,K.inv[c]))]
        n2[(t[phase(u)]+base*K.trace[q])%order]+=K.q
    assert red(n1,p,h)==red(n2,p,h)

    k=3
    s=0
    for case in range(4):
        cs=[rng.randrange(p) for _ in range(k)]
        coeffs=[tuple(rng.randrange(K.q) for _ in range(3)) for j in range(k)]
        n1=[0]*order
        n2=[0]*order
        for u,v in K.words(2):
            Ls=[K.sums((K.mul[a][u],K.mul[b][v],c)) for a,b,c in coeffs]
            g=(t[phase(u)]+base*K.trace[K.mul[u][v]])%order
            dif=[(K.trace[w]-c)%p for w,c in zip(Ls,cs)]
            if not any(dif):
                n1[g]+=p**k
            for xi in product(range(p),repeat=k):
                j=(g+base*sum(a*b for a,b in zip(xi,dif)))%order
                n2[j]+=1
                s+=1
        assert red(n1,p,h)==red(n2,p,h)
    return len(t),order,s


def main():
    fields=[(Field(2,(1,1)),2),(Field(2,(1,1)),3),(Field(2,(1,1,0)),3),
            (Field(3,(1,)),2),(Field(3,(1,0)),2),(Field(3,(1,0)),3)]
    rng=Random(909)
    allw=traces=char=0
    for K,n in fields:
        a,b,c=test(K,Lift(K,n),rng)
        allw+=a
        traces+=b
        char+=c
    print("PASS ring_elements=%d Witt_residue_counts=%d digit_character_terms=%d carry_cases=240"
          %(allw,traces,char))


if __name__=="__main__":
    main()
