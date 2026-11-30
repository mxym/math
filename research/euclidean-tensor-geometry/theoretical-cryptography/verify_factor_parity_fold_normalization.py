#!/usr/bin/env python3
"""Exact calibration for the normalization obstruction to parity-block folding."""
from random import Random
from verify_factor_central_pauli_readout import bdot, span, xor_all

if not __debug__:
    raise RuntimeError("Run without -O.")

def unpack(w,n,m):
    return [(w>>(n*j))&((1<<n)-1) for j in range(m)]

def pack(x,n):
    return sum(w<<(n*j) for j,w in enumerate(x))

def inv(z,n,m):
    t=0; out=[]
    for w in unpack(z,n,m):
        t^=w
        out.append(t)
    return pack(out,n)

def h(v,n):
    D=list(v)
    for j in range(n):
        s=1<<j
        for a in range(0,len(D),2*s):
            for b in range(a,a+s):
                x,y=D[b],D[b+s]
                D[b],D[b+s]=x+y,x-y
    return D

def raw(n,G):
    v=[1]*(1<<n)
    for i,F in enumerate(G):
        v=[x*y for x,y in zip(v,F)]
        if i+1<len(G): v=h(v,n)
    return sum(v)

def one_wire():
    trials=0
    for n,m in ((1,1),(1,3),(1,7),(2,3)):
        N=n*m
        G=[[1-2*bdot(w,x) for x in range(1<<n)] for w in range(1<<n)]
        for a in range(1<<N):
            ap=unpack(a,n,m)
            r=inv(a,n,m)
            for b in range(1<<N):
                p=unpack(b,n,m)
                q=raw(n,[G[t] for c,d in zip(ap,p) for t in (c,d)])
                assert q==(1-2*bdot(r,b))*(1<<N)
                trials+=1
    print('PASS exact gate motion for',trials,'explicit linear-phase circuits')

def general_fold():
    r=Random(356)
    for _ in range(40):
        n=2;m=2
        d=1<<(n*m)
        G=[[r.choice([-1,1]) for _ in range(1<<n)] for _ in range(2*m)]
        def F(x,j):
            y=1
            for i,v in enumerate(unpack(x,n,m)):
                y*=G[2*i+j][v]
            return y
        A=[F(x,0) for x in range(d)]
        B=[F(inv(z,n,m),1) for z in range(d)]
        assert raw(n,G)==sum(s*t for s,t in zip(h(A,n*m),B))
    print('PASS forty general phase-table raw splittings (before physical normalization)')

def cross_pair(n,m,A):
    z=set(A)
    B=[i for i in range(2*m) if i not in z]
    def coupled(a,b):
        u,v=sorted((a,b))
        return u%2==0 and v%2==1
    rows=[]
    for i,a in enumerate(A):
        for j in range(n):
            q=0
            for s,b in enumerate(B):
                if coupled(a,b):
                    q|=1<<(n*s+j)
            rows.append(q)
    return rows,B

def rank_check():
    r=Random(35667)
    for n,m in ((1,4),(2,3),(3,4)):
        for t in range(31):
            if t%3==0:
                A=list(range(2*t%m+1))
            elif t%3==1:
                A=list(range(0,2*m,2))
            else:
                A=sorted(r.sample(range(2*m),r.randrange(1,2*m)))
            P,B=cross_pair(n,m,A)
            dim=len(span(P))
            if t%3==0:
                assert dim==n
            if t%3==1:
                assert dim==n*m
            # Test exact uniform duplicate row-label fibers without a large matrix.
            if n*len(A)<=12:
                labels={}
                for j in range(1<<(n*len(A))):
                    y=xor_all(P[i] for i in range(len(P)) if j>>i&1)
                    labels[y]=labels.get(y,0)+1
                assert len(labels)==1<<dim
                assert set(labels.values())=={1<<(n*len(A)-dim)}
                points=list(labels)
                if len(points)<=32 and n*len(B)<=8:
                    # Replay the integer row Gram on every column for short examples.
                    D=1<<(n*len(B))
                    for u in points:
                        for v in points:
                            assert sum(1-2*bdot(u^v,x) for x in range(D))==(D if u==v else 0)


    print('PASS parity-cut rank mn vs chronological rank n for finite families')

def sharp_encoding():
    # The optimally normalized value on the rank-r sign matrix after sending c
    # prefix bits is (-1)^dot / sqrt(2^(r-c)).  Verify the overlap numerator.
    for r in range(1,8):
        for c in range(r+1):
            p=(1<<c)-1
            for x in range(1<<r):
                for y in range(1<<r):
                    left=x>>c
                    prefix=bdot(x&p,y&p)
                    W=[1-2*(prefix^bdot(z,y>>c)) for z in range(1<<(r-c))]
                    assert sum(t for j,t in enumerate(W) if j==left)==1-2*bdot(x,y)
    print('PASS exact sign via proposed coordinate-split sharp encoding')

if __name__=='__main__':
    one_wire()
    general_fold()
    rank_check()
    sharp_encoding()
