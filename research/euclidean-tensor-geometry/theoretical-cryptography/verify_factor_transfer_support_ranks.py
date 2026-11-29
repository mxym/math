#!/usr/bin/env python3
"""Small exact tensor-feature and streamed-observation comparisons."""
from collections import Counter
from math import prod
from random import Random
import verify_factor_transparent_fault_frames as V
import verify_factor_transfer_mask_sampler as T

if not __debug__: raise RuntimeError("Run without -O")
def dot(a,b):return (a&b).bit_count()&1
def rows(f,x):return sum(dot(a,x)<<i for i,a in enumerate(f))
def from_rows(R,n): return tuple(rows(R,1<<j) for j in range(n))
def pull(M,f):return sum(dot(t,f)<<i for i,t in enumerate(M))

def full(S,x,lam):
    C=Counter({(x,0):1})
    shift=0
    for L in S:
        B=Counter()
        for (s,a),c in C.items():
            for M,R in L:
                B[V.bv(M,s),a|(rows(R,s)<<shift)]+=c
        C=B
        shift+=len(L[0][1])
    B=Counter()
    for (s,a),c in C.items():
        if not rows(lam,s):B[a]+=c
    return B

def independent_restrictions(F,B):
    H=[];rows1=[]
    for f in F:
        v=rows(B,f)
        if V.coor(V.pivots(H),v) is None:
            H.append(v);rows1.append(f)
    return rows1

def visible(S,n,x,lam):
    U=[[x] if x else []]
    for L in S:
        B=V.basis([V.bv(M,u) for M,R in L for u in U[-1]])
        U.append(B)
    W=[list(lam)]
    for L in reversed(S):
        W.append(V.basis([f for M,R in L for f in R]+[
                  pull(M,f) for M,R in L for f in W[-1]]))
    W.reverse()
    Q=[independent_restrictions(A,B) for A,B in zip(W,U)]
    left=[V.pivots([rows(A,v) for v in B]) for A,B in zip(Q,U)]
    def rep(i,x):
        c=V.coor(left[i],x)
        assert c is not None
        return V.bv(U[i],c)
    def count(mask,pat):
        C=Counter({rows(Q[0],x):1})
        shift=0
        for i,L in enumerate(S):
            D=Counter()
            k=len(L[0][1])
            for j,c in C.items():
                s=rep(i,j)
                for M,R in L:
                    z=rows(R,s)<<shift
                    if (z^pat)&mask&(((1<<k)-1)<<shift):continue
                    t=rows(Q[i+1],V.bv(M,s))
                    D[t]+=c
            shift+=k
            C=D
        return sum(c for j,c in C.items() if not rows(lam,rep(len(S),j)))
    return max(map(len,Q)),count

def trie(S,n,x,lam):
    b,count=visible(S,n,x,lam)
    h=sum(len(L[0][1]) for L in S)
    A=[0] if count(0,0) else []
    for i in range(h):
        A=[a|z for a in A for z in (0,1<<i) if count((2<<i)-1,a|z)]
    return b,Counter({a:count((1<<h)-1,a) for a in A})

def features(n,b):
    return [m for m in range(1<<n) if m.bit_count()<=b]
def values(ms,x):
    return sum((m&x==m)<<i for i,m in enumerate(ms))

def tested_lift(S,n,x,L,A):
    maps=[[M for M,R in B] for B in S]
    U=[x] if x else []
    for B in maps:U=V.basis([V.bv(M,s) for M in B for s in U])
    L=independent_restrictions(L,U)
    k=len(L)
    A=independent_restrictions(A,U)
    a=len(A)
    cache={}
    def prepare(b):
        d=k+b
        if d in cache:return cache[d]
        ms=features(n,d)
        tab={}
        for B in maps:
            for M in B:
                if M in tab:continue
                L2=[]
                for m in ms:
                    f=V.anf([((V.bv(M,v)&m)==m) for v in range(1<<n)],n)
                    assert set(f)<=set(ms)
                    L2.append(sum((m in f)<<j for j,m in enumerate(ms)))
                tab[M]=from_rows(L2,len(ms))
        q=(ms,tab);cache[d]=q
        return q
    def witness(q,fs,b):
        ms,tab=prepare(b)
        F=V.anf([not rows(L,s) and dot(q,values(fs,rows(A,s))) for s in range(1<<n)],n)
        assert set(F)<=set(ms)
        f=sum((m in F)<<i for i,m in enumerate(ms))
        def possible(s,r):
            B=[values(ms,s)]
            for C in maps[r:]:
                B=V.basis([V.bv(tab[M],v) for M in C for v in B])
            return any(dot(v,f) for v in B)
        if not possible(x,0):return None
        v=x
        for i,B in enumerate(maps):
            v=next(V.bv(M,v) for M in B if possible(V.bv(M,v),i+1))
        assert rows(L,v)==0 and dot(q,values(fs,rows(A,v)))
        return rows(A,v)
    def span(b):
        C=[];F=features(a,b)
        while True:
            found=None
            for q in V.kernel([values(F,v) for v in C],len(F)):
                u=witness(q,F,b)
                if u is not None:
                    found=u;break
            if found is None:return C
            assert found not in C
            C.append(found)
    return A,k,span

def synthetic():
    rng=Random(212411)
    tested=0
    for t in range(100):
        n=rng.randrange(1,5);x=rng.randrange(1<<n)
        S=[];m=0
        for j in range(rng.randrange(1,5)):
            k=rng.randrange(0,3)
            B=[]
            for _ in range(rng.randrange(1,4)):
                B.append((tuple(rng.randrange(1<<n) for i in range(n)),
                          tuple(rng.randrange(1<<n) for i in range(k))))
            S.append(B);m+=k
        L=[rng.randrange(1<<n) for _ in range(rng.randrange(0,n+1))]
        A=full(S,x,L)
        b,B=trie(S,n,x,L)
        assert A==B and b<=n
        if t<65:
            F=[rng.randrange(1<<n) for _ in range(rng.randrange(1,5))]
            A1,k,span=tested_lift(S,n,x,L,F)
            X={x}
            for W in S:X={V.bv(M,x) for M,R in W for x in X}
            expected={rows(A1,u) for u in X if not rows(L,u)}
            assert set(span(len(expected).bit_length()))==expected
            if expected:
                C=span(1)
                assert C
                D=[c^C[0] for c in C]
                assert {t^C[0] for t in V.subspace(V.basis(D))}=={
                    t^C[0] for t in V.subspace(V.basis([w^C[0] for w in expected]))}
            else:assert not span(1)
            tested+=1
    S=[[( (1,), (0,) ),( (0,), (1,) )]]*26
    b,B=trie(S,1,1,[])
    assert b==1 and len(B)==27 and set(B)=={0}|set(1<<j for j in range(26))
    return tested

def transfer_stream(n,M,h,o):
    L=[];tags=[]
    d0=(1<<n)-1
    for g in reversed(M):
        op,*A=g
        if op in ("B","T"):
            I=[i for i,t in A[0]]
            ts=[t for i,t in A[0]]
            tags.extend(ts)
            B=[]
            for r in range(8 if op=="B" else 1):
                def back(x):
                    p=x&d0;q=x>>n
                    v=p;w=q
                    for i in I:
                        v=(v&~(1<<i))|((q>>i&1)<<i)
                        w=(w&~(1<<i))|((p>>i&1)<<i)
                    if op=="B":
                        i,j,k=I
                        a,b,c=[r>>s&1 for s in range(3)]
                        v^=(c*(p>>j&1)^b*(p>>k&1))<<i
                        v^=(c*(p>>i&1)^a*(p>>k&1))<<j
                        v^=(b*(p>>i&1)^a*(p>>j&1))<<k
                    return v|(w<<n)
                B.append((tuple(back(1<<i) for i in range(2*n)),tuple(1<<(n+i) for i in I)))
            L.append(B)
        elif op=="C":
            i,j=A
            def back(x):return x^((x>>j&1)<<i)^((x>>(n+i)&1)<<(n+j))
            L.append([(tuple(back(1<<i) for i in range(2*n)),())])
        elif op=="D" and len(A)==2:
            i,j=A
            def back(x):return x^((x>>(n+i)&1)<<j)^((x>>(n+j)&1)<<i)
            L.append([(tuple(back(1<<i) for i in range(2*n)),())])
    L.append([(V.eye(2*n),tuple(1<<(n+i) for i in range(n)))])
    tags.extend(range(n))
    assert sorted(tags)==list(range(h))
    return L,tags

def transfer_cases():
    sizes=[]
    for n,S,o in [(1,[("H",0),("H",0)],0),(2,[("C",0,1),("D",0,1)],1),
                 (3,[("H",i) for i in range(3)]+[("D",0,1,2),("H",1)],1),
                 (3,[("H",i) for i in range(3)]+[("D",0,1,2),("D",0,1,2),("H",0)],0)]:
        _,M,h=T.compile_plan(n,S)
        L,tags=transfer_stream(n,M,h,o)
        b,A=trie(L,2*n,1<<o,[1<<i for i in range(n)])
        A=Counter({sum((s>>i&1)<<j for i,j in enumerate(tags)):v for s,v in A.items()})
        B,K=T.hist(n,M,h,o)
        assert A==B and prod(len(S) for S in L)==K
        sizes.append((b,len(A)))
    return sizes

if __name__=="__main__":
    print("PASS 100 exact streamed DP tables,",synthetic(),"tensor-witness tables;",
          "width-one 27 labels; transfer visible widths and supports",transfer_cases())
