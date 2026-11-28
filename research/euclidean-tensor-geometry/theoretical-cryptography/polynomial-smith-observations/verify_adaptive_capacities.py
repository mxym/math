#!/usr/bin/env python3
"""Independent finite decision trees and residue similarity orbits."""
from collections import defaultdict
from functools import lru_cache
from itertools import product

@lru_cache(None)
def shapes(k):
    # Unordered partitions into positive summands, by direct recursion.
    def gen(x,cap):
        if x==0:
            yield ()
        else:
            for t in range(min(cap,x),0,-1):
                for rest in gen(x-t,t):
                    yield (t,)+rest
    return tuple(gen(k,k))

def test_pool():
    cases, decisions=0,0
    for e in range(2,12):
        for S in range(1,10):
            for degcap in (0,1,2,3,7):
                allowed={}
                for L in range(1,13):
                    viable=[]
                    for ss in shapes(L):
                        # Try each baseline and assignment of the default block.
                        # If the default is absent, use zero instead.
                        if any(L-b<=min(degcap,a//S) and len(ss)-(b>0)<=e-a
                               for a in range(e) for b in (0,)+ss):
                            viable.append(ss)
                        cases+=1
                    allowed[L]=viable
                old=[0]+[1]*12
                c=1
                for j in range(1,8):
                    new=[0]+[max(sum(old[s] for s in ss) for ss in allowed[L])
                              for L in range(1,13)]
                    c+=min(degcap,e*c//(S*c+1))
                    for L in range(1,13):
                        assert new[L]==min(L,c)
                        decisions+=1
                    old=new
    return cases,decisions

def all_prefix(q,d,L):
    suffixes=tuple(product(range(q),repeat=d))
    universe=tuple((label,w) for label in range(L) for w in suffixes)
    partitions=[]
    for label,w in universe:
        masks=defaultdict(int)
        for i,(lab,x) in enumerate(universe):
            hit=-1 if lab!=label else next((j for j in range(d) if w[j]!=x[j]),d)
            masks[hit]|=1<<i
        partitions.append(tuple(masks.values()))
    full=(1<<len(universe))-1
    @lru_cache(None)
    def max_leaves(mask,j):
        if not mask or j==0 or mask.bit_count()==1:
            return int(bool(mask))
        return max(sum(max_leaves(mask & cell,j-1) for cell in part)
                   for part in partitions)
    shape=[1]
    for _ in range(d):
        nxt=[0]*(len(shape)+q-1)
        for i,a in enumerate(shape):
            for k in range(q):
                nxt[i+k]+=a
        shape=nxt
    first=None
    count=0
    for j in range(L+d*(q-1)+2):
        want=int(L>j)+sum(sum(shape[:j-i+1]) for i in range(min(L,j)))
        have=max_leaves(full,j)
        assert have==want
        if have==len(universe) and first is None:
            first=j
        count+=1
    assert first==L-1+d*(q-1)
    return len(universe),count,max_leaves.cache_info().currsize

def zero(n):
    return (0,)*n

def ident(n):
    return tuple(1<<i for i in range(n))

def xorall(xs):
    s=0
    for x in xs:
        s^=x
    return s

def rows_matrix(n):
    return product(range(1<<n),repeat=n)

def mul(A,B):
    n=len(A)
    return tuple(xorall(B[k] for k in range(n) if row>>k&1) for row in A)

def add(A,B):
    return tuple(a^b for a,b in zip(A,B))

def rank(A):
    n=len(A)
    span={0}
    for row in A:
        if row not in span:
            span|={x^row for x in span}
    return len(span).bit_length()-1

def eval_poly(A,f):
    n=len(A)
    out=zero(n)
    I=ident(n)
    for bit in range(f.bit_length()-1,-1,-1):
        out=mul(out,A)
        if f>>bit&1:
            out=add(out,I)
    return out

def similarity(n,ps):
    mats=set(rows_matrix(n))
    gl=[A for A in mats if rank(A)==n]
    inverses={}
    for A in gl:
        if A not in inverses:
            B=next(X for X in gl if mul(A,X)==ident(n))
            inverses[A]=B
            inverses[B]=A
    classes=0
    signatures=set()
    while mats:
        A=min(mats)
        orbit={mul(mul(G,A),inverses[G]) for G in gl}
        mats-=orbit
        def sig(X):
            out=[]
            for f in ps:
                a=eval_poly(X,f)
                B=ident(n)
                for j in range(n//(f.bit_length()-1)):
                    B=mul(B,a)
                    out.append(rank(B))
            return tuple(out)
        s=sig(A)
        assert s not in signatures
        assert all(sig(X)==s for X in orbit)
        signatures.add(s)
        classes+=1
    return classes,len(gl),1<<(n*n)

def main():
    print("partitions considered / exact pool capacities:",*test_pool())
    types=((2,0,6),(2,4,3),(3,3,3),(4,2,3),(5,2,2),(3,1,4))
    vals=[all_prefix(*p) for p in types]
    print("prefix tuple sizes / tested budgets / memoized trees:",
          *map(sum,zip(*vals)))
    s2=similarity(2,(2,3))
    s3=similarity(3,(2,3,7,11,13))
    assert (s2[0],s3[0])==(6,14)
    print("direct similarity classes / GL size / total matrices:",s2,s3)
    print("PASS decision-tree replay")

if __name__=="__main__":
    main()
