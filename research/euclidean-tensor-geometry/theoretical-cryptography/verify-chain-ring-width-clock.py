#!/usr/bin/env python3
"""Finite, exact checks for chain-ring image kernels and early clock accounting."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import prod

def typelist(e,maxr):
    return [a[::-1] for r in range(maxr+1)
            for a in combinations_with_replacement(range(1,e+1),r)]

def profiles(a,e):
    return tuple(sum(x>=j for x in a) for j in range(1,e+1))

def sur(q,a,b):
    allowed=[sum(i>=j for i in a)-t for t,j in enumerate(b)]
    if any(k<=0 for k in allowed): return 0
    z=q**sum(min(i,j) for i in a for j in b)*prod(1-F(1,q**k) for k in allowed)
    assert F(z).denominator==1
    return int(z)

@lru_cache(None)
def transition(q,a,b,m):
    if len(b)>m or not sur(q,a,b): return F(0)
    return (F(q**(m*sum(b)),q**(m*sum(a)))*F(sur(q,a,b),sur(q,b,b))
            *prod(1-F(1,q**(m-j)) for j in range(len(b))))

class Ring:
    def __init__(self,p,e,split):
        self.p,self.e,self.N,self.split=p,e,p**e,split
        self.pi=p if e>1 else 0
        self.elems=tuple(range(self.N))
        self.digs=tuple(tuple((i//p**j)%p for j in range(e)) for i in self.elems)
        self.plus=tuple(tuple(self._add(i,j) for j in self.elems) for i in self.elems)
        self.times=tuple(tuple(self._mul(i,j) for j in self.elems) for i in self.elems)
        self.pows=tuple(p**j if j<e else 0 for j in range(e+1))
    def _add(self,i,j):
        if not self.split: return (i+j)%self.N
        return sum(((a+b)%self.p)*self.p**k for k,(a,b) in enumerate(zip(self.digs[i],self.digs[j])))
    def _mul(self,i,j):
        if not self.split: return (i*j)%self.N
        x,y=self.digs[i],self.digs[j]
        return sum((sum(x[h]*y[k-h] for h in range(k+1))%self.p)*self.p**k for k in range(self.e))
    def add(self,x,y): return tuple(self.plus[i][j] for i,j in zip(x,y))
    def scale(self,t,x): return tuple(self.times[t][i] for i in x)
    def subgroup(self,gens,d):
        K={(0,)*d}
        for x in gens:
            S={self.scale(t,x) for t in self.elems}
            K={self.add(y,z) for y in K for z in S}
        return frozenset(K)
    def logq(self,n):
        k=0
        while n>1:
            assert n%self.p==0
            n//=self.p;k+=1
        return k
    def type(self,K):
        sizes=[self.logq(len({self.scale(t,x) for x in K})) for t in self.pows]
        s=[a-b for a,b in zip(sizes,sizes[1:])]+[0]
        return tuple(j for j in range(self.e,0,-1) for _ in range(s[j-1]-s[j]))

def toy_types():
    matrix_rows=maps=lines=local=0
    for p,e in ((2,1),(3,1),(2,2),(2,3),(3,2)):
        for split in (False,True):
            if e==1 and split:continue
            R=Ring(p,e,split)
            types=typelist(e,3)
            for a in types:
                for m in (1,2,3):
                    if p**(m*sum(a))>4096: continue
                    opts=[tuple(product(range(0,R.N,p**(e-l)),repeat=m)) for l in a]
                    count=Counter(R.type(R.subgroup(ys,m)) for ys in product(*opts))
                    total=p**(m*sum(a))
                    assert sum(count.values())==total
                    for b in types: assert F(count[b],total)==transition(p,a,b,m)
                    maps+=total
                    matrix_rows+=1
                if p**sum(a)>81:continue
                H=frozenset(product(*(range(0,R.N,p**(e-l)) for l in a)))
                zero=(0,)*len(a)
                socle=[x for x in H if x!=zero and R.scale(R.pi,x)==zero]
                ls={R.subgroup([x],len(a)) for x in socle}
                hprof=profiles(a,e)
                n1=Counter()
                for L in ls:
                    # |pi^j(H/L)| = |pi^j H + L| / |L|.
                    sizes=[R.logq(len({R.add(R.scale(t,x),y) for x in H for y in L})//p)
                           for t in R.pows]
                    s=tuple(x-y for x,y in zip(sizes,sizes[1:]))
                    diff=[u-v for u,v in zip(hprof,s)]
                    assert sum(diff)==1 and min(diff)>=0
                    n1[diff.index(1)]+=1
                    lines+=1
                for j in range(e):
                    assert n1[j]==(p**hprof[j]-p**(hprof[j+1] if j+1<e else 0))//(p-1)
                for m in (2,4,8):
                    d=F(1,p**m)
                    summ=0
                    for b in types:
                        s=profiles(b,e)
                        diff=[u-v for u,v in zip(hprof,s)]
                        if b==a: z=1-d*len(ls)
                        elif sum(diff)==1 and min(diff)>=0: z=d*n1[diff.index(1)]
                        else: z=0
                        summ+=abs(z-transition(p,a,b,m))
                    assert summ/2<=(len(ls)+1)*p**(2*sum(a))*d*d
                    local+=1
    return matrix_rows,maps,lines,local

def commute_actual():
    n=0
    for p,e,split,a in ((2,2,False,(2,1)),(2,2,True,(2,1)),(3,2,False,(2,)),(3,2,True,(2,))):
        R=Ring(p,e,split)
        H=frozenset(product(*(range(0,R.N,p**(e-l)) for l in a)))
        @lru_cache(None)
        def generated(K,m):
            S=Counter(R.subgroup(ys,len(a)) for ys in product(K,repeat=m))
            denom=len(K)**m
            return {L:F(x,denom) for L,x in S.items()}
        def nested(m,k):
            out=Counter()
            for K,u in generated(H,m).items():
                for L,v in generated(K,k).items():out[L]+=u*v
            return out
        for m,k in ((1,2),(1,3),(2,3)):
            x,y=nested(m,k),nested(k,m)
            assert x==y and sum(x.values())==1
            n+=len(x)
    return n

def clock_sanity():
    cases=paths=0
    for q,e,r0 in ((2,1,5),(2,2,4),(3,2,3),(2,3,4)):
        types=typelist(e,r0)
        a=(e,)*r0
        prob={(x,m):{y:transition(q,x,y,m) for y in types if transition(q,x,y,m)}
              for x in types for m in (1,2,3,4)}
        for ws in product((1,2,3,4),repeat=4):
            deltas=[F(1,q**m) for m in ws]
            # Check the decreasing-bottleneck charge on every reachable width history.
            live={(a,10,F(0))}
            for m,d in zip(ws,deltas):
                new=set()
                for x,last,used in live:
                    ml,ul=(m,used+d) if m<len(x) else (last,used)
                    if m<len(x):assert m<last
                    assert ul<=max(deltas)/(1-F(1,q))
                    for y in prob[x,m]:
                        assert len(y)<=len(x) and len(y)<=m
                        new.add((y,ml,ul));paths+=1
                live=new
            for B in (0,1,min(5,e*r0)):
                h={a:F(1)}
                z=F(0)
                for m,d in zip(ws,deltas):
                    nxt=Counter()
                    for x,w in h.items():
                        if sum(x)<=B:continue
                        z+=w*d
                        for y,v in prob[x,m].items():nxt[y]+=w*v
                    h=nxt
                # Rational (slightly weaker) grouped geometric bound from the proof.
                bound=(q+1)*e*F(1,q**(B//e))/(1-F(1,q))+max(deltas)/(1-F(1,q))
                assert z<=bound
                cases+=1
    return cases,paths

def coarse_clock_counterexample():
    def survive(m,remaining):
        types=typelist(1,m)
        w={(1,)*m:F(1)}
        for _ in range(remaining):
            w={y:sum(v*transition(2,x,y,m) for x,v in w.items()) for y in types}
        return 1-w[()]
    assert 2*F(1,2)==4*F(1,4)==1
    assert survive(1,1)==F(1,2)
    assert survive(2,3)==F(621,1024)

if __name__=="__main__":
    coarse_clock_counterexample()
    print("PASS: direct ring rows/maps, quotient lines, local rows:", *toy_types(),flush=True)
    print("PASS: exchanged actual subgroup probabilities:",commute_actual(),flush=True)
    print("PASS: heterogeneous clock cases and reachable transitions:",*clock_sanity(),flush=True)
