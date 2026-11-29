#!/usr/bin/env python3
"""Exact checks of grouped Pauli branching and the reverse scratch constraints."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def par(x):
    return x.bit_count()%2


def label(q):
    return q[0],q[1]


def sym(p,q):
    return par((p[0]&q[1])^(p[1]&q[0]))


def left(axis,q,sgn=0):
    x,z,k=axis
    y,w,l=q
    return x^y,z^w,(k+l+1+2*sgn+2*par(z&y))%4


def cmp(axes,q,r):
    choices=activity=0
    for i,(P,t) in enumerate(zip(axes,r)):
        if sym(P,q):
            activity^=1<<i
            if t&1:
                q=left(P,q)
                choices^=1<<i
            if t&2:
                q=q[0],q[1],(q[2]+2)%4
    return q,choices,activity


def sign(q):
    return 0 if q[0] else 1 if q[2]==0 else -1 if q[2]==2 else None


def scaled(t,w):
    if t%2:
        return 0,w*(1<<(t//2))
    return w*(1<<(t//2)),0


def gauss_data(axes,q0,c,sgn):
    d=len(axes)
    data=set()
    vals=[]
    for a in range(1<<d):
        if a&~c:
            continue
        x,z,k=q0
        for j,p in enumerate(axes):
            if sym(p,(x,z))!=(c>>j&1):
                break
            if a>>j&1:
                x^=p[0]
                z^=p[1]
        else:
            if x:
                continue
            k+=sum(axes[j][2]+1+2*sgn[j]+2*par(axes[j][1]&q0[0])
                   for j in range(d) if a>>j&1)
            k+=2*sum(par(axes[j][1]&axes[i][0]) for j in range(d) for i in range(j)
                      if a>>j&1 and a>>i&1)
            assert k%2==0
            vals.append(1-2*((k%4)//2))
            data.add(a)
    return data,scaled(d-c.bit_count(),sum(vals))


def direct(axes,q0,sgn):
    m=len(axes)
    A=[0,0]
    def step(j,Q,active):
        if j==m:
            s=sign(Q)
            u,v=scaled(m-active,s)
            A[0]+=u
            A[1]+=v
            return
        p=axes[j]
        if sym(p,Q):
            step(j+1,Q,active+1)
            step(j+1,left(p,Q,sgn[j]),active+1)
        else:
            step(j+1,Q,active)
    step(0,q0,0)
    return tuple(A)


rng=Random(20261129)
slices=0
for instance in range(240):
    n=rng.randrange(1,4)
    def pauli():
        x,z=rng.choice([(x,z) for x,z in product(range(1<<n),repeat=2) if x or z])
        return x,z,((x&z).bit_count()+2*rng.randrange(2))%4
    q0=pauli()
    m=rng.randrange(1,8)
    axes=[pauli() for _ in range(m)]
    sig=[rng.randrange(2) for _ in range(m)]
    groups={}
    for r in product(range(2),repeat=m):
        q,a,c=cmp(axes,q0,r)
        if not q[0]:
            groups.setdefault(c,set()).add(a)
    val=[0,0]
    for c,choices in groups.items():
        test,coef=gauss_data(axes,q0,c,sig)
        assert test==choices
        val=[x+y for x,y in zip(val,coef)]
        slices+=1
    assert tuple(val)==direct(axes,q0,sig)
    if m<=3:
        R=list(product(range(4),repeat=m))
        table={}
        for r in R:
            q,a,c=cmp(axes,q0,r)
            table[r]=sign(q),c
            for u in (0,(1<<m)-1,rng.randrange(1<<m)):
                r2=tuple((t+2*(u>>i&1))%4 for i,t in enumerate(r))
                Q,A,C=cmp(axes,q0,r2)
                assert A==a and C==c and sign(Q)==sign(q)*(-1)**par(c&u)
        for l in R:
            p=sum((v%2)<<i for i,v in enumerate(l))
            for c in groups:
                re=im=0
                for r in R:
                    s,q=table[r]
                    if q==c:
                        x,y=((1,0),(0,-1),(-1,0),(0,1))[sum(h*k for h,k in zip(r,l))%4]
                        re+=s*x
                        im+=s*y
                if c!=p:
                    assert (re,im)==(0,0)


def make(b,G,L):
    n=len(G)
    p=[(1<<i,G[i],0) for i in range(n)]
    q0=0,b,0
    follow=[]
    for i in range(n):
        w=sum((row>>i&1)<<j for j,row in enumerate(L))
        follow.append((p[i][0]^(w<<n),p[i][1],0))
    return q0,p+follow[::-1]


def legal(a,b,G,L):
    c=sum(((b>>i&1)^par(row&a))<<i for i,row in enumerate(G))
    return a&~c==0 and not any(par(l&a) for l in L)


for rep in range(100):
    n=rng.randrange(1,6)
    b=rng.randrange(1,1<<n)
    G=[rng.randrange(1<<i) for i in range(n)]
    L=[rng.randrange(1<<n) for _ in range(rng.randrange(0,4))]
    q0,p=make(b,G,L)
    found=set()
    for r in product((0,1),repeat=2*n):
        q,a,c=cmp(p,q0,r)
        if q[0]==0:
            early=a&((1<<n)-1)
            late=sum((a>>(2*n-1-j)&1)<<j for j in range(n))
            assert early==late
            found.add(early)
    assert found=={a for a in range(1<<n) if legal(a,b,G,L)}


def encode(k,clauses):
    # Bit zero is the switch, original variables start at one.
    j=k+1
    implications=[]
    for clause in clauses:
        l=[(1<<i)^neg for i,neg in clause]
        a,d=1^l[0],1^l[1]
        y=1<<j
        j+=1
        implications.extend(((y,a),(y,d),(a,1^d^y),(y,l[2])))
    implications +=[(1<<i,1) for i in range(1,j)]
    implications.append((0,1))
    b=(1<<j)-1
    G=[0]*j+[c for a,c in implications]
    L=[(1<<(j+i))^a for i,(a,c) in enumerate(implications)]
    return j,b,G,L,implications


for rep in range(100):
    k=rng.randrange(1,5)
    cs=[[(rng.randrange(1,k+1),rng.randrange(2)) for _ in range(3)]
        for _ in range(rng.randrange(1,6))]
    j,b,G,L,I=encode(k,cs)
    n=len(G)
    q0,p=make(b,G,L)
    valid=set()
    for u in range(1<<j):
        a=u
        for i,(A,B) in enumerate(I):
            a|=par(A&u)<<(j+i)
        r=tuple(a>>i&1 for i in range(n))
        q,a2,c=cmp(p,q0,r+r[::-1])
        assert (not q[0])==legal(a,b,G,L)
        if not q[0]:
            valid.add(u)
            assert (c>>(n-1)&1)==u%2
    found=any(u&1 for u in valid)
    want=any(all(any((x>>i&1)^neg for i,neg in C) for C in cs)
             for x in range(0,1<<(k+1),2))
    assert 0 in valid and found==want
    assert all(u==0 or u&1 for u in valid)
print("240 direct Pauli runs;",slices,"affine slices; 100 scratch and 100 switched tests PASS")
