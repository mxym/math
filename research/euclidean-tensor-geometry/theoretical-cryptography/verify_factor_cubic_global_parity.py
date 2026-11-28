#!/usr/bin/env python3
"""Exact small checks for globally deterministic cubic-depth-two parities."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

def dot(a,b):
    return (a&b).bit_count()&1

def lin(B,x):
    z=0
    for i,w in enumerate(B):
        if x>>i&1: z^=w
    return z

def basis(A):
    out=[]; D={}
    for v in A:
        a=v
        while a:
            i=a.bit_length()-1
            if i not in D:
                D[i]=a; out.append(v); break
            a^=D[i]
    return out

def span(A):
    return {lin(A,x) for x in range(1<<len(A))}

def sym(a,b,n):
    m=(1<<n)-1
    return dot(a&m,b>>n)^dot(a>>n,b&m)

def sym_frames():
    for e in range(1,16):
        for f in range(1,16):
            if not sym(e,f,2): continue
            comp=[x for x in range(1,16) if not (sym(x,e,2) or sym(x,f,2))]
            for a in comp:
                for b in comp:
                    if sym(a,b,2): yield (e,a,f,b)

def check_square(B):
    assert len(basis(B))==len(B)
    t=[lin(B,x)^(1<<i) for i,x in enumerate(B)]
    assert len(basis(t))!=1

def symplectic_replay():
    c=0
    for B in sym_frames():
        check_square(B); c+=1
    assert c==720
    rng=Random(6844)
    d=0
    for n in (3,4,5):
        for k in range(100):
            V=list(range(1,1<<(2*n)))
            A=[]; F=[]
            for i in range(n):
                a=rng.choice(V)
                b=rng.choice([x for x in V if sym(a,x,n)])
                A.append(a); F.append(b)
                V=[x for x in V if not (sym(a,x,n) or sym(b,x,n))]
            check_square(A+F); d+=1
    return c,d

def mat(A,B):
    rows=list(zip(*B))
    return [[sum(x*y for x,y in zip(a,b)) for b in rows] for a in A]

def trans(A):
    return list(map(list,zip(*A)))

def circ(n,gates):
    d=1<<n
    A=[[int(i==j) for j in range(d)] for i in range(d)]
    h=0
    for item in gates:
        t,i,*rest=item
        b=1<<i
        if t=="h":
            for x in range(d):
                if x&b: continue
                u,v=A[x],A[x^b]
                A[x]=[a+b for a,b in zip(u,v)]
                A[x^b]=[a-b for a,b in zip(u,v)]
            h+=1
        elif t=="z":
            for x in range(d):
                if x&b: A[x]=[-a for a in A[x]]
        elif t=="x":
            A=[A[x^b] for x in range(d)]
        elif t=="c":
            j=rest[0]
            A=[A[x^((1<<j) if x&b else 0)] for x in range(d)]
        else:
            raise ValueError(t)
    return A,1<<h

def rand_circ(n,rng):
    A=[]
    for t in range(rng.randrange(1,3*n+3)):
        k=rng.choice(["h","h","z","x","c"])
        i,j=rng.sample(range(n),2)
        A.append((k,i,j) if k=="c" else (k,i))
    return A

def rand_phase(n,r):
    J=[x for x in range(1,1<<n) if x.bit_count()<=3 and r.randrange(3)==0]
    return [sum((x&t)==t for t in J)&1 for x in range(1<<n)]

def pauli(n,u,v):
    d=1<<n
    w=(u&v).bit_count()
    assert w%2==0
    return [[((-1)**(w//2+dot(v,j))) if i==j^u else 0
             for j in range(d)] for i in range(d)]

def phase_conj(A,f):
    return [[x*((-1)**(f[i]^f[j])) for j,x in enumerate(row)]
            for i,row in enumerate(A)]

def degree(v):
    a=v[:]
    for j in range(len(a).bit_length()-1):
        t=1<<j
        for x in range(len(a)):
            if x&t: a[x]^=a[x^t]
    return max((x.bit_count() for x,w in enumerate(a) if w),default=0)

def verify_exact(C0,B,W,f,D,g):
    n=len(g).bit_length()-1; dim=1<<n
    rank0=None; count=0; dense=0
    for x in range(dim):
        S=[y for y in range(dim) if C0[y][x]]
        y=S[0]
        L={w^y for w in S}
        bv=basis(L)
        assert span(bv)==L
        ell=len(bv)
        assert rank0 is None or rank0==ell
        rank0=ell
        row=[w for w in range(dim) if B[y][w]]
        assert row and set(row)<=set(S)
        if len(row)>1: dense+=1
        w0=row[0]
        LV={w^w0 for w in row}; bs=basis(LV)
        assert span(bs)==LV
        # Row restriction: exact third additive difference including repeats.
        for a,b,c in product(bs,repeat=3):
            s=0
            for i in range(8):
                d=lin((a,b,c),i)
                s+=(-1)**(3-i.bit_count())*4*f[w0^d]
            assert s%8==0
            count+=1
        for s in L:
            for w in row:
                assert (W[y^s][w^s]*C0[y][x]*C0[w^s][x]
                        ==W[y][w]*C0[y^s][x]*C0[w][x])
        answer=Q(sum(W[y][j]*C0[j][x] for j in row),D*C0[y][x])
        assert answer==g[x]
    assert degree([int(x<0) for x in g])<=n-rank0+2
    return count,dense

def one(n,C0g,C1g,f,h,u,v):
    C0,c0=circ(n,C0g); C1,c1=circ(n,C1g)
    B=mat(mat(trans(C1),phase_conj(pauli(n,u,v),h)),C1)
    W=phase_conj(B,f)
    A=mat(mat(trans(C0),W),C0)
    dim=1<<n
    g=[Q(A[x][x],c0*c1) for x in range(dim)]
    s=0; comm=0
    for z in range(dim):
        CP=[[a*((-1)**dot(z,j)) for j,a in enumerate(row)] for row in C0]
        P=mat(CP,trans(C0))
        WP=mat(W,P)
        tau=Q(sum(WP[i][j]*WP[j][i] for i in range(dim) for j in range(dim)),
              dim*(c0*c1)**2)
        if WP==trans(WP):
            assert tau==1
            comm+=1
        else: assert tau<=Q(1,2)
        s+=tau
    mean=sum(j*j for j in g)/dim
    assert mean==s/dim
    deterministic=all(abs(j)==1 for j in g)
    assert deterministic==(comm==dim)
    if not deterministic:
        assert mean<=Q(3,4)
        assert min(abs(j) for j in g)<Q(7,8)
        return 0,0,0,mean
    if n>4:
        # The explicit large dense example has gadget sparsity, but no need to
        # repeat all translation checks for each input of the largest copy.
        return 1,0,0,mean
    p,q=verify_exact(C0,B,W,f,c1,g)
    return 1,p,q,mean

def circuit_replay():
    rng=Random(5754)
    c=a=b=p=0
    means=[]
    for n in (2,3,4):
        dim=1<<n
        for i in range(54):
            u,v=rng.randrange(dim),rng.randrange(dim)
            while (u&v).bit_count()%2: v=rng.randrange(dim)
            d,x,y,z=one(n,rand_circ(n,rng),rand_circ(n,rng),
                        rand_phase(n,rng),rand_phase(n,rng),u,v)
            a+=d; b+=x; p+=y; c+=1
            if not d: means.append(z)
    # X on the flag, conditionally CZ on two other wires, then Hadamard
    # conjugate those wires. This is dense on its two supporting dimensions
    # and globally diagonal in the chosen input stabilizer basis.
    for n in (3,4):
        dim=1<<n
        C1=[("h",1),("h",2)]
        C0=[("h",0),("h",1),("h",2)]
        f=[0]*dim
        h=[int(j&7==7) for j in range(dim)]
        d,x,y,z=one(n,C0,C1,f,h,1,0)
        assert d==1 and x>0 and y>0
        a+=d; b+=x; p+=y; c+=1
    assert a>0 and a<c and p>0
    return c,a,b,p,max(means)

if __name__=="__main__":
    c=symplectic_replay()
    d=circuit_replay()
    assert Q(7,8)**2>Q(3,4)
    print("PASS global parity: symplectic exhaustive/random:",c,
          "circuits/exact/third restrictions/dense rows/max nonexact mean:",d)
