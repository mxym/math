#!/usr/bin/env python3
"""Exact signed row-class contraction, and certified sparse truncation."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt
from random import Random
from verify_factor_aligned_cubic_inventory import solve, span

if not __debug__:
    raise RuntimeError("Run without -O.")

def par(x):
    return x.bit_count()&1

def sign(x):
    return 1-2*(x&1)

def bits(a):
    while a:
        d=a&-a
        yield d
        a^=d

def apply(cols,x):
    v=0
    for b in bits(x):
        v^=cols[b.bit_length()-1]
    return v

def echelon(vs):
    out={}
    for a in vs:
        while a:
            b=a.bit_length()-1
            if b in out:
                a^=out[b]
            else:
                out[b]=a
                break
    return list(out.values())

def quotient(E,W):
    d={}
    def insert(v,tag):
        while v:
            j=v.bit_length()-1
            if j in d:
                u,t=d[j]
                v,tag=v^u,tag^t
            else:
                d[j]=v,tag
                return True
        return False
    for v in W:
        assert insert(v,0)
    comp=[]
    for v in E:
        if insert(v,1<<len(comp)):
            comp.append(v)
    def key(v):
        tag=0
        while v:
            j=v.bit_length()-1
            assert j in d
            u,t=d[j]
            v,tag=v^u,tag^t
        return tag
    return comp,key

def ceil_sqrt(a):
    s=isqrt(a)
    return s+(s*s<a)

def norm_upper(D):
    return ceil_sqrt(sum(x*x for x in D.values()))

class Node:
    def __init__(self,n,p,S,A,B):
        full=(1<<n)-1
        self.S=S
        self.T=T=full^S
        synonyms=tuple(sum((1<<i) for i,a in enumerate(A) if a>>j&1) for j in range(p))
        only=[(b,0) for b in bits(T)]
        A_on_T=[A[b.bit_length()-1] for b in bits(T)]
        annihilate=solve(p,((a,0) for a in A_on_T))[1]
        E=solve(n,only+[(sum((1<<i) for i,a in enumerate(A) if par(a&v)),0)
                        for v in annihilate])[1]
        KT=solve(n,[(b,0) for b in bits(S)]+[(a,0) for a in synonyms])[1]
        W=solve(n,only+[(a,0) for a in synonyms]+[(apply(B,v),0) for v in KT])[1]
        self.comp,self.key=quotient(E,W)
        self.k=len(self.comp)
        self.feas=lambda x:not any(par(apply(A,x)&v) for v in annihilate)
        self.rep=lambda k:apply(self.comp,k)
        self.B=B
        self.A=A
        self.ext=[]
        for u in self.comp:
            s=apply(A,u)
            z,_=solve(n,[(b,0) for b in bits(S)]+[(r,(s>>j)&1) for j,r in enumerate(synonyms)])
            self.ext.append(z)
        self.i=len(echelon(apply(A,u) for u in self.comp))
        self.r=self.k-self.i
    def gauge(self,x,key):
        return par(apply(self.B, x^self.rep(key))&apply(self.ext,key))

def merged_map(U,V,W):
    def parent(a,b):
        x,y=U.rep(a),V.rep(b)
        r=x^y
        if not W.feas(r):
            return None
        k=W.key(r)
        return k,sign(par(apply(U.B,x)&y)^W.gauge(r,k))
    # Feasible child-key pairs are the kernel of a linear map to quotient
    # syndrome space; find its dimension without listing its members.
    S=[x for x in U.comp+V.comp]
    m=len(S)
    crossing=[U.A[b.bit_length()-1] for b in bits(W.T)]
    p=max([0]+[x.bit_length() for x in U.A])
    orth=solve(p,((a,0) for a in crossing))[1]
    rel=solve(m,((sum(par(apply(U.A,s)&l)<<i for i,s in enumerate(S)),0)
                 for l in orth))[1]
    imgs=[]
    for rv in rel:
        k,_=parent(rv&((1<<U.k)-1),rv>>U.k)
        imgs.append(k)
    assert len(echelon(imgs))==W.k
    maxrows=1<<(len(rel)-W.k)
    return parent,maxrows

def combine(M,T1,T2):
    out=defaultdict(int)
    for a,u in T1.items():
        for b,v in T2.items():
            s=M(a,b)
            if s is not None:
                k,z=s
                out[k]+=z*u*v
    return {a:v for a,v in out.items() if v}

def tree(n,p,blocks,A,B,local,cap=0):
    q=[]
    maxk=0
    for j,S in enumerate(blocks):
        l=Node(n,p,S,A,B)
        tab=defaultdict(int)
        for x in span(list(bits(S))):
            if l.feas(x):
                k=l.key(x)
                tab[k]+=sign(local(j,x)^l.gauge(x,k))
        maxk=max(maxk,l.k)
        q.append((l,dict(tab),0))
    while len(q)>1:
        nxt=[]
        for j in range(0,len(q),2):
            if j+1==len(q):
                nxt.append(q[j]);continue
            U,V=q[j],q[j+1]
            W=Node(n,p,U[0].S|V[0].S,A,B)
            M,fib=merged_map(U[0],V[0],W)
            T1,T2=U[1],V[1]
            tab=combine(M,T1,T2)
            if cap and len(tab)>cap:
                keep=set(sorted(tab,key=lambda x:(-abs(tab[x]),x))[:cap])
                err=norm_upper({a:b for a,b in tab.items() if a not in keep})
                tab={a:b for a,b in tab.items() if a in keep}
            else:
                err=0
            e1,e2=U[2],V[2]
            err+=ceil_sqrt(fib)*(e1*norm_upper(T2)+e2*norm_upper(T1)+e1*e2)
            maxk=max(maxk,W.k)
            nxt.append((W,tab,err))
        q=nxt
    root,tab,err=q[0]
    assert root.k==0 and root.T==0
    return tab.get(0,0),err,maxk

def cross(A,B,S,T):
    together={x for x in span(list(bits(S))) if apply(A,x) in
              set(apply(A,y) for y in span(list(bits(T))))}
    rows={}
    for x in together:
        rows[x]=tuple(0 if apply(A,x)!=apply(A,y) else sign(par(apply(B,x)&y))
                      for y in span(list(bits(T))))
    return rows

def real_rank(M):
    p={}
    for row in M:
        v=list(map(Fraction,row))
        for i in range(len(v)):
            x=v[i]
            if not x:
                continue
            if i in p:
                v=[a-x*b for a,b in zip(v,p[i])]
            else:
                p[i]=[a/x for a in v]
                break
    return len(p)

def random_test():
    rng=Random(333)
    cuts=cuts_delta=approximations=0
    for _ in range(140):
        n=rng.randrange(4,13)
        p=rng.randrange(5)
        A=[rng.randrange(1<<p) for j in range(n)]
        B=[0]*n
        E=[]
        for j,k in combinations(range(n),2):
            if rng.randrange(2):
                B[j]^=1<<k
                B[k]^=1<<j
                E.append((1<<j)|(1<<k))
        blocks=[sum(1<<j for j in range(i,min(i+3,n))) for i in range(0,n,3)]
        tr=[u for u in blocks if u.bit_count()==3]
        linear=rng.randrange(1<<n)
        local=lambda j,x:par(x&linear)^(blocks[j] in tr and x==blocks[j])^(sum(x&t==t for t in E)&1)
        ans=sum(sign(par(x&linear) ^ (sum(x&t==t for t in E+tr)&1))
                for x in range(1<<n) if not apply(A,x))
        val,err,maximum=tree(n,p,blocks,A,B,local)
        assert val==ans and err==0
        for cap in (1,3):
            v,e,_=tree(n,p,blocks,A,B,local,cap)
            assert abs(v-ans)<=e
            approximations+=e>0
        if n<=8:
            S=blocks[0]
            T=((1<<n)-1)^S
            d=Node(n,p,S,A,B)
            rows=cross(A,B,S,T)
            assert real_rank(rows.values())==1<<d.k
            cuts+=1
            rank_B=len(echelon(apply(B,x)&T for x in bits(S)))
            cuts_delta+=d.k<d.i+rank_B
    return cuts,cuts_delta,approximations

def dense_test():
    r=64
    n=3*r
    full=(1<<n)-1
    blocks=[7<<(3*j) for j in range(r)]
    A=[1]*n
    B=[full^(1<<j) for j in range(n)]
    v,err,k=tree(n,1,blocks,A,B,lambda j,x:(x==blocks[j])^((x.bit_count()*(x.bit_count()-1)//2)&1))
    mod=[1,0,0,0]
    for _ in range(r):
        mod=[sum(a*mod[(i-j)%4] for j,a in enumerate([1,3,3,-1])) for i in range(4)]
    # even total weight: all-pairs quadratic phase is + for 0 mod 4, - for 2.
    assert v==mod[0]-mod[2] and err==0 and k==1
    return n,k

def main():
    cuts,improved,errors=random_test()
    n,k=dense_test()
    print("PASS 140 exact signed trees;",cuts,"direct real cut ranks;",improved,
          "strict reductions;",errors,"nonzero truncation certificates; dense",n,
          "bits, effective width",k)

if __name__=="__main__":
    main()
