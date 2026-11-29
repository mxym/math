#!/usr/bin/env python3
"""Independent forest/cycle counts and exact finite-field product encoding."""
from itertools import product
from math import prod
from random import Random


class Field:
    def __init__(self,p,d=1,f=0):
        self.p,self.d,self.q,self.f=p,d,p**d,f
    def add(self,a,b):
        return a^b if self.p==2 else (a+b)%self.p
    def neg(self,a):
        return a if self.p==2 else -a%self.p
    def mul(self,a,b):
        if self.d==1:
            return a*b%self.p
        r=0
        while b:
            if b&1:r^=a
            b>>=1;a<<=1
            if a>=self.q:a^=self.f
        return r
    def power(self,a,n):
        r=1
        while n:
            if n&1:r=self.mul(r,a)
            a=self.mul(a,a);n>>=1
        return r
    def inv(self,a):
        assert a
        return self.power(a,self.q-2)


def zero(F,row,x,y):
    return not any(F.add(F.mul(a,x),F.mul(b,y)) for a,b in row)


def mass(F,blocks,ps,cs):
    forbidden_all = False
    forbidden_ratios = set()
    for R in blocks:
        if not any(a or b for a,b in R):
            forbidden_all=True
            break
        if not ps or not cs:
            if zero(F,R,ps,cs):
                return 0
            continue
        row = next(((a,b) for a,b in R if b),None)
        if row:
            a,b=row
            ratio = F.mul(F.neg(a),F.inv(b))
            if ratio and zero(F,R,1,ratio):
                forbidden_ratios.add(ratio)
    if forbidden_all:return 0
    return (F.q-1-len(forbidden_ratios)) if cs else 1


def forest(F, tree, uni):
    counts={}
    for v in reversed(range(len(tree))):
        C0 = int(not uni[v])
        C1 = int(all(any(a for a in R) for R in uni[v]))
        for w,Rs in tree[v]:
            D0,D1=counts[w]
            C0*=mass(F,Rs,0,0)*D0+mass(F,Rs,0,1)*D1
            C1*=mass(F,Rs,1,0)*D0+mass(F,Rs,1,1)*D1
        counts[v]=(C0,C1)
    return counts[0][0]+(F.q-1)*counts[0][1]


def forest_checks():
    rng=Random(936497);panels=assignments=0
    for F in (Field(2),Field(3),Field(5),Field(2,2,7),Field(2,3,11)):
        for it in range(18):
            n=2+it%4
            tree=[[] for _ in range(n)]
            uni=[[tuple(rng.randrange(F.q) for _ in range(1+it%2))
                  for j in range(rng.randrange(2))] for v in range(n)]
            for v in range(1,n):
                u=rng.randrange(v)
                R=[[(rng.randrange(F.q),rng.randrange(F.q))
                     for z in range(1+rng.randrange(2))]
                    for j in range(1+rng.randrange(3))]
                tree[u].append((v,R))
            empirical=0
            for X in product(range(F.q),repeat=n):
                if not all(all(any(F.mul(a,X[v]) for a in R) for R in uni[v])
                           for v in range(n)):
                    continue
                if all(all(all(not zero(F,R,X[u],X[v]) for R in Rs) for v,Rs in tree[u])
                       for u in range(n)):
                    empirical+=1
            assert empirical==forest(F,tree,uni)
            panels+=1;assignments+=F.q**n
    return panels,assignments


def prodF(F, ys):
    z=1
    for x in ys:z=F.mul(z,x)
    return z


def cycle_checks():
    rng=Random(836759); panels=tally=hard=0
    for F in (Field(3),Field(5),Field(7),Field(2,2,7),Field(2,3,11)):
        g=F.q-1
        for it in range(12):
            n=3+it%3
            S=[set(rng.sample(range(1,F.q),rng.randrange(1,min(g,2)+1))) for _ in range(n)]
            bad=sum(prodF(F,p)==1 for p in product(*S))
            empirical = sum(all(all(y[(i+1)%n] != F.mul(a,y[i]) for a in S[i])
                                for i in range(n))
                            for y in product(range(1,F.q),repeat=n))
            sign=(-1)**n
            assert empirical==prod(g-len(a) for a in S)-sign*prod(map(len,S))+sign*g*bad
            assert empirical%g==0
            hard+=bad;panels+=1;tally+=g**n
    return panels,tally,hard


def poly_mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
    return r


def poly_rem(a,b):
    while a.bit_length()>=b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a


def irreducible(f):
    n=f.bit_length()-1
    for d in range(1,n//2+1):
        for c in range((1<<d),(1<<(d+1))):
            if not poly_rem(f,c):return False
    return True


class Tower:
    def __init__(self,D):
        self.t={}
        for n in (1<<j for j in range(D.bit_length()-1)):
            a=1<<(n-1)  # relative trace takes the upper half each time
            self.t[2*n]=a
        self.D=D
    def mul(self,a,b,n):
        if n==1:return a&b
        e=n//2;m=(1<<e)-1
        x,y=a&m,a>>e;z,w=b&m,b>>e
        h=self.mul(y,w,e)
        r=self.mul(x,z,e)^self.mul(h,self.t[n],e)
        s=self.mul(x,w,e)^self.mul(y,z,e)^h
        return (s<<e)|r
    def trace(self,a,e):
        z=0
        for _ in range(e):
            z^=a
            a=self.mul(a,a,e)
        assert z in (0,1)
        return z
    def evaluate(self,a):
        x=1<<(self.D//2);r=0
        for i in reversed(range(a.bit_length())):
            r=self.mul(r,x,self.D)^(a>>i&1)
        return r
    def minimal_polynomial(self):
        t=1<<(self.D//2);x=1;B={}
        for i in range(self.D+1):
            v,w=x,1<<i
            while v:
                a=v.bit_length()-1
                if a not in B:break
                z,y=B[a];v^=z;w^=y
            if not v:
                assert i==self.D
                return w
            B[a]=(v,w)
            x=self.mul(x,t,self.D)
        raise AssertionError


def truth_product():
    rng=Random(192942)
    polys=[f for f in range(4,22) if irreducible(f)]
    assert len(polys)>=4
    tower=Tower(128)
    F=Field(2,128,tower.minimal_polynomial())
    assert not tower.evaluate(F.f)
    panels=checks=total=0
    for it in range(18):
        m=2+it%3
        C=[tuple(a*rng.choice((-1,1)) for a in rng.sample(range(1,6),2+it%2))
           for _ in range(m)]
        G=polys[:m];target=1
        for g in G:target=poly_mul(target,poly_mul(poly_mul(g,g),poly_mul(g,g)))
        A=[]
        active=sorted({abs(a) for c in C for a in c})
        for a in active:
            one=two=1
            for j,c in enumerate(C):
                if a in c:one=poly_mul(one,G[j])
                if -a in c:two=poly_mul(two,G[j])
            assert one!=two
            A.append((one,two))
        for g in G:
            A.extend(((1,g),(1,poly_mul(g,g))))
        RG=A[:]  # canonical power-basis representatives, below the modulus degree
        inv=F.inv(target)
        assert tower.mul(tower.evaluate(target),tower.evaluate(inv),F.d)==1
        assert all(len(set(s))==2 for s in RG)
        hits=0
        for selector in product((0,1),repeat=len(A)):
            v=1
            for i,a in enumerate(selector):v=poly_mul(v,A[i][a])
            assert v.bit_length()<=F.d
            ok = F.mul(prodF(F,(RG[i][a] for i,a in enumerate(selector))),inv)==1
            assert ok==(v==target)
            checks+=1;hits+=ok
        brute=sum(all(any(bool(b[active.index(abs(l))])==(l>0) for l in c) for c in C)
                  for b in product((0,1),repeat=len(active)))
        assert hits==brute
        panels+=1;total+=hits
    return panels,checks,total,F.d


if __name__=="__main__":
    print("Tree support panels / direct residue assignments:",*forest_checks())
    print("Simple cycle panels / direct nonzero colorings / forbidden products:",*cycle_checks())
    print("Truth-product panels / exact product tests / satisfying assignments / field degree:",*truth_product())
