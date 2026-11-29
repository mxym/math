#!/usr/bin/env python3
"""Tiny exact rank comparisons for supplied synthetic observation matrices."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

import sympy as sp

rng=Random(5790281)
z=sp.Symbol("z")


def rankq(A,q):
    M=[list(x) for x in A]
    r=0
    for c in range(len(M[0])):
        j=next((i for i in range(r,len(M)) if M[i][c]%q),None)
        if j is None: continue
        M[j],M[r]=M[r],M[j]
        v=pow(M[r][c]%q,-1,q)
        for i in range(r+1,len(M)):
            a=M[i][c]*v%q
            for d in range(c,len(M[0])):
                M[i][d]=(M[i][d]-a*M[r][d])%q
        r+=1
        if r==len(M): break
    return r


class Dynamic:
    def __init__(self,q,n,g=None,can_split=True):
        self.q=q
        self.g=self.P(z**n+1) if g is None else g
        self.can_split=can_split
        self.splits=0
    def P(self,a):
        return sp.Poly(a,z,modulus=self.q)
    def rank(self,cols,r):
        if not cols: return 0
        M=[[v[i].rem(self.g) for v in cols] for i in range(r)]
        k=0
        for c in range(len(cols)):
            j=next((i for i in range(k,r) if not M[i][c].is_zero),None)
            if j is None: continue
            a=M[j][c]
            h=sp.gcd(a,self.g)
            if h.degree()>0:
                assert self.can_split and h.degree()<self.g.degree()
                self.splits+=1
                self.g=self.g.exquo(h)
                M=[[v.rem(self.g) for v in row] for row in M]
                a=M[j][c]
            inv=sp.invert(a,self.g)
            M[j],M[k]=M[k],M[j]
            for i in range(k+1,r):
                if not M[i][c].is_zero:
                    rat=(M[i][c]*inv).rem(self.g)
                    for d in range(c,len(cols)):
                        M[i][d]=(M[i][d]-rat*M[k][d]).rem(self.g)
            k+=1
            if k==r: break
        return k


def orbit_info(q,n,J):
    unseen=set(range(1,2*n,2))
    result=F(1)
    exps=0
    while unseen:
        a=min(unseen); o=[a]; b=(a*q)%(2*n)
        while b!=a:
            o.append(b); b=(b*q)%(2*n)
        unseen-=set(o)
        f=len(o)
        sel=[i for i,j in enumerate(o) if j in J]
        if not sel: continue
        gaps=[(sel[(i+1)%len(sel)]-sel[i])%f or f for i in range(len(sel))]
        u=max(range(len(gaps)),key=lambda i:gaps[i])
        D=gaps[u]
        start=sel[(u+1)%len(sel)]
        K=[(u-start)%f for u in sel]
        d=sum(q**i for i in K)
        Q=q**f
        assert F(d,Q)<=F(Q-1,Q*(q-1)) and F(d,Q)<=F(q,q-1)*F(1,q**D)
        assert D*len(K)>=f
        result*=1-F(d,Q)
        exps+=1
    return result,exps


def observed(q,n,B):
    ell=len(B); r=len(B[0]); vlist=list(product(range(q),repeat=n))
    pool=[]
    # Assemble supplied coefficient-basis multiplication columns for small rows.
    for i in range(ell):
        matrices=[]
        for v in vlist:
            C=[tuple(v[(k-j)%n]*(1 if k>=j else -1) for k in range(n))
               for j in range(n)]
            matrices.append([[sum(a*b for a,b in zip(row,col))%q for col in C]
                             for row in B[i]])
        pool.append(matrices)
    actual=0
    nums={}
    for P in product(*pool):
        A=[[sum(a[i][j] for a in P)%q for j in range(n)] for i in range(r)]
        k=rankq(A,q)
        nums[k]=nums.get(k,0)+1
        actual=max(k,actual)
    return actual,nums


def case(q,n,B):
    ell=len(B); r=len(B[0])
    d=Dynamic(q,n)
    odd=list(range(1,2*n,2))
    def vec(j,row):
        return d.P(sum(a*z**((-j*i)%(2*n)) for i,a in enumerate(row)))
    v={j:[[vec(j,row) for row in B[i]] for i in range(ell)] for j in odd}
    Q=[]
    vs=0; sel=()
    for k in range(1,min(n,r)+1):
        for J in combinations(odd,k):
            for a in product(range(ell),repeat=k):
                cols=[v[j][i] for j,i in zip(J,a)]
                a0=d.rank(cols,r)
                Q.append((cols,a0))
                if a0==k:
                    vs=k;sel=J
    # Previous decisions remain valid on all factors of the final retained branch.
    for g,_ in sp.factor_list(d.g)[1]:
        fixed=Dynamic(q,n,g=g,can_split=False)
        assert all(fixed.rank(c,r)==v for c,v in Q)
    reduced=Dynamic(q,n,g=d.g)
    cut=min(n-len(T)+reduced.rank([v[j][i] for j in T for i in range(ell)],r)
            for k in range(n+1) for T in combinations(odd,k))
    assert cut==vs
    top,nums=observed(q,n,B)
    assert vs==top
    prob,m=orbit_info(q,n,sel)
    assert F(nums[top],sum(nums.values()))>=prob
    return d.splits+reduced.splits,len(Q),sum(nums.values()),m


def exponent_checks():
    m=0
    for q,f,ell in [(3,2,2),(3,5,2),(5,3,3),(7,5,3)]:
        for k in range(f+1):
            for J in combinations(range(f),k):
                de=set()
                for S in product(range(ell),repeat=k):
                    d=tuple(sum(q**j for j,i in zip(J,S) if i==a)
                            for a in range(ell))
                    assert d not in de and sum(d)<q**f
                    de.add(d);m+=1
    return m


if __name__=="__main__":
    cases=[(5,2,[[[1,2],[0,0]],[[0,0],[1,2]]])]
    for q,n,N in [(3,2,12),(5,2,12),(7,2,8),(3,4,5)]:
        for i in range(N):
            r=rng.randint(1,n+1)
            B=[[[rng.randrange(q) for _ in range(n)] for _ in range(r)]
               for _ in range(2)]
            cases.append((q,n,B))
    v=[case(*c) for c in cases]
    print("PASS gcd branches / rank queries / public design ranks / orbits =",
          *(sum(t) for t in zip(*v)),"; Frobenius exponent patterns =",exponent_checks())
