#!/usr/bin/env python3
"""Finite synthetic forward checks; no theta implementation or unknown-input step."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import random

def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def prem(a,f,q):
    a=[x%q for x in a]
    d=len(f)-1
    assert f[-1]==1
    for i in range(len(a)-1,d-1,-1):
        t=a[i]
        for j in range(d): a[i-d+j]=(a[i-d+j]-t*f[j])%q
    return tuple((a+[0]*d)[:d])

def ppow_x(k,f,q):
    x=prem((0,1),f,q); u=prem((1,),f,q)
    while k:
        if k&1: u=prem(pmul(u,x),f,q)
        k//=2
        if k: x=prem(pmul(x,x),f,q)
    return u

def substitute(f,m):
    a=[0]*((len(f)-1)*m+1)
    for i,x in enumerate(f): a[i*m]=x
    return tuple(a)

def slot(res,p,e):
    b=0
    while b<e and all(x%p==0 for x in res):
        b+=1; res=tuple(x//p for x in res)
    return b,tuple(x%p for x in res)

def negamul(x,y,q):
    n=len(x); z=pmul(x,y)+[0]
    return tuple((z[i]-z[i+n])%q for i in range(n))

def binmul_xp(b):
    return sum((comb(b,j)%2)<<j for j in range(b+1))

def bdepth(x,n):
    if x==0: return n
    d=0
    while True:
        a=x
        while a.bit_length()>1: a^=3<<(a.bit_length()-2)
        if a: return d
        # Division by X+1, independently of the halving recurrence.
        a=x; quo=0
        while a:
            sh=a.bit_length()-2; quo^=1<<sh; a^=3<<sh
        d+=1; x=quo

def bitword(v,j,m,d):
    return sum(((v>>(j+m*i))&1)<<i for i in range(d))

def binary_sum(Ts,N,r,d):
    if r==N: return prod(T[0] for T in Ts)
    if N==1: return sum(Ts[0])
    h=N//2
    high=r>=h
    if d>1:
        s=d//2; L=1<<s
        nxt=[]
        for T in Ts:
            if high: nxt.append([T[c|(c<<s)] for c in range(L)])
            else: nxt.append([sum(T[u|((u^c)<<s)] for u in range(L)) for c in range(L)])
        return binary_sum(nxt,h,r-h if high else r,s)
    nxt=[]
    for A,B in zip(Ts[:h],Ts[h:]):
        if high: nxt.append([A[c]*B[c] for c in (0,1)])
        else: nxt.append([sum(A[u]*B[u^c] for u in (0,1)) for c in (0,1)])
    return binary_sum(nxt,h,r-h if high else r,1)

def random_binary_checks(rng):
    checks=0
    for n in (1,2,4,8,16):
        code_depth=[bdepth(x,n) for x in range(1<<n)]
        for d in (1,2,4,8):
            if d>n: continue
            m=n//d
            Ts=[[rng.randrange(1,10) for a in range(1<<d)] for j in range(m)]
            buckets=[0]*(n+1)
            for x,t in enumerate(code_depth):
                buckets[t]+=prod(T[bitword(x,j,m,d)] for j,T in enumerate(Ts))
            for r in range(n+1):
                assert binary_sum(Ts,n,r,d)==sum(buckets[r:])
                checks+=1
                if r<n:
                    s=binmul_xp(r)
                    U=[[T[b^bitword(s,j,m,d)] for b in range(1<<d)] for j,T in enumerate(Ts)]
                    assert binary_sum(U,n,r+1,d)==buckets[r]
                    checks+=1
    return checks

def lifted_factor_checks(rng):
    tests=0
    for p in (3,5):
        for e in (1,2,3):
            q=p**e
            if p==3:
                s=next(s for s in range(1,q,3) if (s*s+2)%q==0)
                factors=((q-1,s,1),(q-1,(-s)%q,1))
            else:
                s=next(s for s in range(2,q,5) if (s*s+1)%q==0)
                factors=((s,0,1),((-s)%q,0,1))
            assert tuple(x%q for x in pmul(*factors))==(1,0,0,0,1)
            for m in (1,2,4,8):
                n=4*m
                for f in factors:
                    big=substitute(f,m)
                    fdegree=len(big)-1
                    # Degree is a power of 2. Frobenius returns at degree
                    # fdegree and not at any proper prime divisor quotient.
                    assert ppow_x(p**fdegree,big,p)==prem((0,1),big,p)
                    assert ppow_x(p**(fdegree//2),big,p)!=prem((0,1),big,p)
                    # All roots of the two factors are primitive order 2n;
                    # therefore all irreducible degrees divide fdegree and
                    # are equal, so the Frobenius checks certify irreducible.
                    for j in range(20):
                        x=tuple(rng.randrange(q) for i in range(n))
                        if j%2==0: x=tuple(p*a%q for a in x)
                        R=prem(x,big,q)
                        parts=[prem(x[i::m],f,q) for i in range(m)]
                        assert R==tuple(parts[i][k] for k in range(len(f)-1) for i in range(m))
                        assert slot(R,p,e)[0]==min(slot(z,p,e)[0] for z in parts)
                        tests+=1
    return tests

class Checker:
    # A finite exact algebra oracle only for the tiny instances below.
    def __init__(self,q,n,d,odd):
        self.q,self.n,self.d=q,n,d
        self.m=n//d
        self.odd=odd
        a=0; j=q
        while j%2==0: j//=2; a+=1
        self.a=a
        self.top=(a*n,)+(tuple(e for p,e,f in odd)) if a else tuple(e for p,e,f in odd)
        self.cell=[]
        for x in product(range(q),repeat=d):
            signature=tuple(slot(prem(x,f,p**e),p,e) for p,e,f in self.odd)
            self.cell.append((x,signature))
        self.cache={}
        self.small=q**n<=2000
        if self.small:
            agrid=tuple(product(range(2**a),repeat=n))
            self.even_ideals=[]
            if a:
                two=2**a
                T=((two-2)%two,) if n==1 else (two-1,1)+(0,)*(n-2)
                z=(1,)+(0,)*(n-1)
                for b in range(a*n+1):
                    self.even_ideals.append(frozenset(negamul(z,x,two) for x in agrid))
                    z=negamul(z,T,two)
                assert [len(I) for I in self.even_ideals]==[2**(a*n-b) for b in range(a*n+1)]
            self.states=tuple(product(range(q),repeat=n))
            self.labels={x:self.direct_depth(x) for x in self.states}
    def direct_depth(self,x):
        out=[]
        if self.a:
            z=tuple(a%(2**self.a) for a in x)
            out.append(max(b for b,I in enumerate(self.even_ideals) if z in I))
        for p,e,f in self.odd:
            out.append(slot(prem(x,substitute(f,self.m),p**e),p,e)[0])
        return tuple(out)
    def weighted_count(self,weights,spec):
        cachekey=(weights,spec)
        if cachekey in self.cache: return self.cache[cachekey]
        oddspec=spec[bool(self.a):]
        variants=[]
        for (b,exact),(p,e,f) in zip(oddspec,self.odd):
            if exact and b<e:
                variants.append(tuple((j,w) for j in range(self.m)
                                      for w in product(range(p),repeat=len(f)-1)
                                      if any(w)))
            else: variants.append(((-1,None),))
        ev=None
        if self.a:
            b,exact=spec[0]
            if b==self.a*self.n:
                ev=(self.a,None,0,0)
            else:
                u,r=divmod(b,self.n)
                ev=(u,r+exact,binmul_xp(r) if exact else 0,1)
        result=0
        for choices in product(*variants):
            Ts=[]
            for j in range(self.m):
                T=[0]*(1<<self.d if ev and ev[3] else 1)
                for x,ss in self.cell:
                    valid=True
                    for (b,_),(u,v),(first,w) in zip(oddspec,ss,choices):
                        if first==j: valid &= (u,v)==(b,w)
                        else: valid &= u>=b+int(first>j)
                        if not valid: break
                    if not valid: continue
                    idx=0
                    if ev:
                        u,r,s,var=ev
                        if any(z%(1<<u) for z in x): continue
                        if var:
                            idx=sum(((z>>u)&1)<<i for i,z in enumerate(x))
                            idx^=bitword(s,j,self.m,self.d)
                    T[idx]+=prod(weights[j+i*self.m][z] for i,z in enumerate(x))
                Ts.append(T)
            if ev and ev[3]: result+=binary_sum(Ts,self.n,ev[1],self.d)
            else: result+=prod(T[0] for T in Ts)
        self.cache[cachekey]=result
        return result
    def expected_direct(self,weights,spec):
        return sum(prod(T[z] for T,z in zip(weights,x)) for x,s in self.labels.items()
                   if all((u==b if exact else u>=b)
                          for u,(b,exact) in zip(s,spec)))
    def depth_profile(self,weights):
        out=defaultdict(int)
        for x,b in self.labels.items(): out[b]+=prod(T[z] for T,z in zip(weights,x))
        return out
    def check_positive_minimum(self,weights):
        direct=defaultdict(int)
        for pts in product(*(self.depth_profile(W).items() for W in weights)):
            b=tuple(min(t[i] for t,w in pts) for i in range(len(self.top)))
            direct[b]+=prod(w for t,w in pts)
        cases=0
        for b in product(*(range(t+1) for t in self.top)):
            val=0
            for first in product(*(range(len(weights)) if z<t else (-1,)
                                    for z,t in zip(b,self.top))):
                per=[]
                for j,W in enumerate(weights):
                    spec=tuple((z+int(j<f),j==f) for z,f in zip(b,first))
                    per.append(self.weighted_count(W,spec))
                val+=prod(per)
            assert val==direct[b]
            cases+=1
        return cases
    def check_specs(self,rng):
        W=tuple(tuple(rng.randrange(1,10) for z in range(self.q)) for _ in range(self.n))
        cases=0
        for spec in product(*(((b,e) for b in range(t+1) for e in (False,True)
                                if not(e and b==t)) for t in self.top)):
            assert self.weighted_count(W,spec)==self.expected_direct(W,spec)
            cases+=1
        V=tuple(tuple(rng.randrange(1,6) for z in range(self.q)) for _ in range(self.n))
        return cases,self.check_positive_minimum((W,V))
    def check_mean(self,rng):
        W=tuple(tuple(rng.randrange(1,10) for z in range(self.q)) for _ in range(self.n))
        Y=[tuple(tuple(rng.randrange(1,10) for z in range(self.q))
                 for _ in range(self.n)) for _ in range(2)]
        direct=F(0); grid=len(self.states)
        for x in self.states:
            img=[negamul(x,z,self.q) for z in self.states]
            avg=[F(sum(prod(T[z] for T,z in zip(YY,y)) for y in img),grid) for YY in Y]
            direct+=prod(T[z] for T,z in zip(W,x))*prod(avg)
        computed=F(0)
        for b in product(*(range(t+1) for t in self.top)):
            exact=tuple((z,True) for z in b)
            ge=tuple((z,False) for z in b)
            counts=self.weighted_count(tuple((1,)*self.q for j in range(self.n)),ge)
            computed+=self.weighted_count(W,exact)*prod(F(self.weighted_count(YY,ge),counts) for YY in Y)
        assert direct==computed

def crt_mix(v,w):
    # unique a mod 6 with a mod 2=v and a mod 3=w
    return (3*v+4*w)%6

def large_cell_fixture(rng):
    q,n,d=6,8,4
    F0=(2,1,1); F1=(2,2,1)
    C=Checker(q,n,d,((3,1,F0),(3,1,F1)))
    W=tuple(tuple(rng.randrange(1,6) for _ in range(q)) for _ in range(n))
    for exact in (False, True):
        for r in (0,1,3,4,5,7,8):
            D=[u for u in product(range(3),repeat=d) if not any(prem(u,F1,3))]
            # Enumerate whole even words and separately permitted odd
            # completions; never use cell recursion or first-cell tags.
            tot=0
            for v in range(1<<n):
                u=bdepth(v,n)
                if (u!=r if exact else u<r): continue
                for a,b in product(D,repeat=2):
                    xodd=tuple(z for pair in zip(a,b) for z in pair)
                    if exact and not any(prem(xodd,substitute(F0,2),3)): continue
                    x=tuple(crt_mix((v>>i)&1,z) for i,z in enumerate(xodd))
                    tot+=prod(T[z] for T,z in zip(W,x))
            assert tot==C.weighted_count(W,((r,exact),(0,exact),(1,False)))
    return 14

def main():
    rng=random.Random(8857)
    lifts=lifted_factor_checks(rng)
    binary=random_binary_checks(rng)
    specs=profiles=0
    for q,n,d,odd in (
        (6,2,2,((3,1,(1,0,1)),)),
        (6,4,4,((3,1,(2,1,1)),(3,1,(2,2,1)))),
        (12,2,2,((3,1,(1,0,1)),)),
        (18,2,2,((3,2,(1,0,1)),)),
        (30,2,2,((3,1,(1,0,1)),(5,1,(2,1)),(5,1,(3,1))))):
        C=Checker(q,n,d,odd)
        j,k=C.check_specs(rng); specs+=j; profiles+=k
        if q==6 and n==2: C.check_mean(rng)
    mixed=large_cell_fixture(rng)
    print("PASS: lifted coefficients/valutations",lifts,"; joint binary/affine tables",binary)
    print("PASS: exact mixed-slot support weights",specs,"; positive minimum sectors",profiles,
          "; independent full public means",1,"; two-cell mixed completions",mixed)

if __name__=="__main__": main()
