#!/usr/bin/env python3
"""Exact synthetic fixtures for the cyclotomic prime-step projector.

Only generated ideals and prescribed metrics.  The phase representatives are
constructed from supplied examples.  No general normed-ideal solver or
Gaussian sampler is implemented or tested here.
"""
import sympy as S
from functools import lru_cache

X=S.Symbol("x")


class Ring:
    def __init__(self,m):
        self.m=m
        f=S.Poly(S.cyclotomic_poly(m,X),X)
        self.d=f.degree()
        self.reduction=tuple(f.nth(i) for i in range(self.d))
        d=self.d
        self.e=S.eye(d)
        self.one=self.e[:,0]
        self.zero=S.zeros(d,1)
        z=self.reduce([0,1]+[0]*max(0,d-2))
        self.powers=[self.one]
        for j in range(1,m):
            self.powers.append(self.mul(self.powers[-1],z))
        assert self.mul(self.powers[-1],z)==self.one

    def reduce(self,c):
        for i in range(len(c)-1,self.d-1,-1):
            a=c[i]
            if a:
                for j,b in enumerate(self.reduction):
                    c[i-self.d+j]-=a*b
        return S.Matrix(c[:self.d]+[0]*max(0,self.d-len(c)))

    def mul(self,a,b):
        c=[0]*(2*self.d-1)
        for i,x in enumerate(a):
            if not x: continue
            for j,y in enumerate(b):
                if y: c[i+j]+=x*y
        return self.reduce(c)

    def matrix(self,a):
        return S.Matrix.hstack(*(self.mul(a,self.e[:,j])
                                 for j in range(self.d)))

    def pow(self,k):
        return self.powers[k%self.m]

    def gal(self,k):
        assert S.gcd(k,self.m)==1
        return S.Matrix.hstack(*(self.pow(k*j) for j in range(self.d)))

    def conj(self,a):
        return self.gal(-1)*a

    def inv(self,a):
        return self.matrix(a).inv()*self.one

    @lru_cache(None)
    def trpower(self,k):
        return sum(self.matrix(self.pow(k)).diagonal())

    def gram(self,w):
        return S.Matrix(self.d,self.d,lambda i,j:
            sum(x*self.trpower((i-j+k)%self.m) for k,x in enumerate(w)
                if x))

    def relbasis(self,p,a):
        return S.Matrix.hstack(*(self.mul(a,self.pow(i+p*j))
                                 for i in range(p)
                                 for j in range(self.d//p)))


def integral(B):
    return all(x.q==1 for x in B)


def projector(U,p):
    ident=S.eye(U.rows)
    T=ident
    E=ident
    for k in range(1,p):
        T=T*U
        E=E+T
    assert T*U==ident
    return E/p


def supported(M,p):
    return M%(p*p)==0


def positive_fixtures():
    total=orth=weights=0
    for m in (4,8,9,12,16,18,20,24,25,27,36,45,72):
        K=Ring(m)
        d=K.d
        for p in S.factorint(m):
            if not supported(m,p): continue
            Gal=K.gal(1+m//p)
            assert Gal*K.pow(m//p)==K.pow(m//p)
            assert Gal**p==K.e
            for a in (K.one, 2*K.one+K.pow(1)):
                aa=K.mul(a,K.conj(a))
                v=3*K.one+K.pow(p)+K.pow(-p)
                assert Gal*v==v
                w=K.mul(v,K.inv(aa))
                B=K.matrix(a)
                u=K.mul(a,K.inv(Gal*a))
                assert K.mul(u,K.conj(u))==K.mul(Gal*w,K.inv(w))
                U=K.matrix(u)*Gal
                assert integral(B.inv()*U*B)
                G=K.gram(w)
                assert U.T*G*U==G
                assert U*K.matrix(K.pow(1))==K.matrix(K.pow(1+m//p))*U
                E=projector(U,p)
                H=K.relbasis(p,a)
                r=d//p
                assert integral(B.inv()*H) and abs((B.inv()*H).det())==1
                expected=S.diag(*([1]*r+[0]*(d-r)))
                assert H.inv()*E*H==expected
                P=[]
                for j in range(p):
                    T=K.matrix(K.pow(j))
                    P.append(T*E*T.inv())
                    assert integral(B.inv()*P[-1]*B)
                    assert P[-1].T*G==G*P[-1]
                    assert P[-1].rank()==r
                    for i in range(j):
                        assert P[i]*P[j]==S.zeros(d,d)
                        orth+=1
                assert sum(P,S.zeros(d,d))==K.e
                # For a new metric, do not compute any Gaussian; compare the
                # integral subspaces directly by their rational trace form.
                for unit in (K.one,
                             3*K.one+K.pow(1)+K.pow(-1),
                             3*K.one+K.pow(p)+K.pow(-p)):
                    G2=K.gram(K.mul(w,unit))
                    C=H.T*G2*H
                    crosszero=all(C[i,j]==0 for i in range(d) for j in range(d)
                                  if i//r!=j//r)
                    assert crosszero==(Gal*unit==unit)
                    weights+=1
                total+=1
    return total,orth,weights


def dyadic_negative():
    K=Ring(8)
    gamma=K.gal(5)
    a=K.one-K.pow(1)
    B=K.matrix(a)
    assert abs(B.det())==2
    assert all(sum(B[:,j])%2==0 for j in range(K.d))
    assert integral(B.inv()*gamma*B)
    goodorders=0
    for k in range(8):
        U=K.matrix(K.pow(k))*gamma
        assert U.T*K.gram(K.one)*U==K.gram(K.one)
        if U**2!=K.e:
            continue
        E=projector(U,2)
        assert not integral(B.inv()*E*B)
        goodorders+=1
    assert goodorders>0

    b=2*K.one+K.pow(1)
    u=K.mul(b,K.inv(K.conj(b)))
    U=K.matrix(u)
    assert K.mul(u,K.conj(u))==K.one
    assert U.T*K.gram(K.one)*U==K.gram(K.one)==4*K.e
    assert not integral(U.inv()*gamma*U)
    return goodorders


def degree_checks():
    cases=0
    for m in range(2,141):
        rad=S.prod(S.factorint(m))
        for r in S.divisors(m):
            degree=S.totient(m)//S.totient(m//r)
            assert (degree==r)==((m//r)%rad==0)
            cases+=1
    return cases


if __name__=="__main__":
    print("PASS prime-step exact projectors / pairs / common forms",
          positive_fixtures(), flush=True)
    print("PASS nonintegral phases / conductor degree tests",
          dyadic_negative(), degree_checks(), flush=True)
