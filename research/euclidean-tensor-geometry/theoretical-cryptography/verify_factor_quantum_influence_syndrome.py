#!/usr/bin/env python3
"""Exact replay of odd-syndrome decoding and compressed digital Fourier amplitudes."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import chain, combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run without optimization.")
rng=Random(31109773)
def make_field(m,mod):
    q=1<<m
    def mul(a,b):
        r=0
        while b:
            if b&1:r^=a
            b>>=1
            a<<=1
            if a&q:a^=mod
        return r
    table=[[mul(a,b) for b in range(q)] for a in range(q)]
    inverses=[0]+[r.index(1) for r in table[1:]]
    return q,table,inverses

def powers(q,M,lim):
    t=[]
    for a in range(q):
        v=[1]
        while len(v)<=lim:v.append(M[a][v[-1]])
        t.append(v)
    return t

def bits_field(a,m,j):return (a>>(m*j))&((1<<m)-1)
def xor(A):
    r=0
    for a in A:r^=a
    return r
def syn(A,m,P,d):
    return sum(xor(P[a][j] for a in A)<<(m*(j//2)) for j in range(1,2*d,2))

def rowreduce(rows,n,M,I):
    A=list(map(list,rows));k=0
    for j in range(n):
        hit=next((i for i in range(k,len(A)) if A[i][j]),None)
        if hit is None:continue
        A[k],A[hit]=A[hit],A[k]
        A[k]=[M[I[A[k][j]]][x] for x in A[k]]
        for i in range(len(A)):
            if i!=k and A[i][j]:
                b=A[i][j]
                A[i]=[x^M[b][y] for x,y in zip(A[i],A[k])]
        k+=1
    return k,A

def trim(A):
    while A and A[-1]==0:A.pop()
    return A
def plus(A,B):return trim([(A[i] if i<len(A) else 0)^(B[i] if i<len(B) else 0) for i in range(max(len(A),len(B)))])
def div(A,B,M,I):
    A=list(A)
    q=[0]*max(0,1+len(A)-len(B))
    while A and len(A)>=len(B):
        b=M[A[-1]][I[B[-1]]]
        j=len(A)-len(B)
        q[j]=b
        for k,u in enumerate(B):A[k+j]^=M[b][u]
        trim(A)
    return trim(q),A
def sq(A,M):
    r=[0]*(2*len(A))
    for k,v in enumerate(A):r[2*k]=M[v][v]
    return trim(r)
def gcd(A,B,M,I):
    while B:A,B=B,div(A,B,M,I)[1]
    return [M[I[A[-1]]][v] for v in A] if A else []
def roots(A,m,M,I):
    roots_poly=[list(A)]
    for j in range(m):
        B=[0,1<<j]
        T=[]
        for _ in range(m):
            T=plus(T,B)
            B=div(sq(B,M),A,M,I)[1]
        new=[]
        for f in roots_poly:
            g=gcd(f,div(T,f,M,I)[1],M,I)
            h,r=div(f,g,M,I)
            assert not r
            if len(g)>1:new.append(g)
            if len(h)>1:new.append(h)
        roots_poly=new
    assert all(len(f)==2 and f[-1]==1 for f in roots_poly)
    return {f[0] for f in roots_poly}
def decode(v,m,M,I,d):
    if v==0:return set()
    p=[0]*(2*d+1)
    for k in range(1,2*d+1):
        p[k]=bits_field(v,m,k//2) if k%2 else M[p[k//2]][p[k//2]]
    H=[[p[i+j+1] for j in range(d)] for i in range(d)]
    s=rowreduce(H,d,M,I)[0]
    assert s
    U=[[p[i+j+1] for j in range(s)]+[p[i+s+1]] for i in range(s)]
    r,A=rowreduce(U,s,M,I)
    assert r==s
    return roots([v[-1] for v in A]+[1],m,M,I)

decode_count=0
for m,mod,d in ((2,7,2),(3,11,4),(4,19,4),(5,37,6)):
    q,M,I=make_field(m,mod);P=powers(q,M,2*d)
    allA=list(chain.from_iterable(combinations(range(1,min(q,13)),j) for j in range(d+1)))
    if len(allA)>1300:
        allA=rng.sample(allA,1000)
    svals=set()
    for A in allA:
        z=syn(A,m,P,d)
        assert z not in svals
        svals.add(z)
        assert set(A)==decode(z,m,M,I,d)
        decode_count+=1

def increment(S,key,a):
    S[key]+=a

def had(S,i):
    A=defaultdict(int)
    mask=1<<i
    for (x,z),c in S.items():
        increment(A,(x&~mask,z),c)
        increment(A,(x|mask,z),-c if x&mask else c)
    return {k:v for k,v in A.items() if v}

def run(A,G,m,N,fixed,Y,P=None,d=0):
    h=0
    for gate in G:
        op,*args=gate
        if op=='H':
            A=had(A,args[0]);h+=1
        elif op=='O':
            # Work address is bits 0..m-1; answer is bit m.
            if P is None:
                bbit=1<<m
                B={}
                for (x,z),v in A.items():
                    i=x&(bbit-1)
                    b=(Y>>(i-1))&1 if 1<=i<=N else 0
                    assert z==0
                    B[x^(b*bbit),0]=v
                A=B
            else:
                A=had(A,m);h+=1
                B={}
                for (x,z),v in A.items():
                    b=(x>>m)&1
                    i=x&((1<<m)-1)
                    if b and 1<=i<=N:
                        if i in fixed:v*=(-1)**fixed[i]
                        else:z^=syn((i,),m,P,d)
                    B[x,z]=v
                A=had(B,m);h+=1
        else:
            B={}
            i=args[-1]
            for (x,z),v in A.items():
                if op=='X':x^=1<<i
                if op=='CX' and (x>>args[0])&1:x^=1<<i
                if op=='Z' and (x>>i)&1:v=-v
                if op=='CZ' and (x>>args[0])&(x>>i)&1:v=-v
                B[x,z]=v
            A=B
    return A,h

physical_checks=0
nontrivial=0
potential_checks=0
prefix_checks=0
for it in range(48):
    m=3
    N=5+(it%3)
    T=1+(it%3)
    d=2*T
    q,M,I=make_field(m,11);P=powers(q,M,2*d)
    n=m+2
    C=[]
    calls_left=T
    for _ in range(16):
        if calls_left and rng.randrange(3)==0:
            C.append(('O',));calls_left-=1
        else:
            op=rng.choice(['X','H','H','CX','CZ'])
            C.append((op,*rng.sample(range(n),2 if op in ('CZ','CX') else 1)))
    C.extend([('O',)]*calls_left)
    if it%8==0: # Ensure genuine influence cases with a variable accessible in superposition.
        C=[('X',0),('H',1),('O',)]+[('O',),('O',)]*(T//2)
        t=sum(g[0]=='O' for g in C)
        if not t&1:C.append(('O',));t+=1
        d=2*t
        P=powers(q,M,2*d)
    out=m if it%8==0 else rng.randrange(n)
    fixed={i:rng.randrange(2) for i in range(1,N+1) if rng.randrange(5)==0}
    ids=[i for i in range(1,N+1) if i not in fixed]
    vals=[]
    for flags in product(range(2),repeat=len(ids)):
        x=sum(b<<(i-1) for i,b in zip(ids,flags))+sum(b<<(i-1) for i,b in fixed.items())
        S,h=run({(0,0):1},C,m,N,fixed,x)
        assert sum(v*v for v in S.values())==2**h
        vals.append(F(sum(v*v*(-1)**((x>>out)&1) for (x,z),v in S.items()),2**h))
    # product() enumerates coordinate 0 as the most significant table bit.
    spec={}
    for mask in range(len(vals)):
        coeff=sum((-1)**((mask&b).bit_count()&1)*v for b,v in enumerate(vals))/len(vals)
        if coeff:
            J=[i for j,i in enumerate(ids) if mask>>(len(ids)-1-j)&1]
            assert len(J)<=d
            spec[syn(J,m,P,d)]=coeff
    A,h=run({(0,0):1},C+[('Z',out)]+C[::-1],m,N,fixed,0,P,d)
    assert not h&1
    got={z:F(v,2**(h//2)) for (w,z),v in A.items() if w==0 and v}
    assert got==spec
    for s in got:
        assert set(decode(s,m,M,I,d))<=set(ids)
    coeffs={tuple(sorted(decode(s,m,M,I,d))):v*v/4 for s,v in got.items() if s}
    J=sum(len(S)*w for S,w in coeffs.items())
    for i in range(len(ids)):
        h0=[]
        h1=[]
        bit=1<<(len(ids)-1-i)
        for msk,v in enumerate(vals):
            (h1 if msk&bit else h0).append(v)
        def totinf(vs):
            r=0
            for z in range(1,len(vs)):
                coeff=sum((-1)**(z&j).bit_count()*a for j,a in enumerate(vs))/len(vs)
                r+=z.bit_count()*coeff*coeff/4
            return r
        assert J-(totinf(h0)+totinf(h1))/2==sum(w for S,w in coeffs.items() if ids[i] in S)
        potential_checks+=1
    for k in range(1,m+1):
        total=sum(w*len({i>>(m-k) for i in S})*4 for S,w in coeffs.items())
        assert total<=4*J<=d
        prefix_checks+=1
    if any(got.get(v,0) for v in got if v!=0):nontrivial+=1
    physical_checks+=1
assert nontrivial>=5

for den in range(1,60):
    for v in range(den+1):
        p=F(v,den)
        d0,d1=(1-p)**2/4,p**2/4
        if p<=F(1,3):assert d0>=F(1,9) and d1<=F(1,36)
        if p>=F(2,3):assert d1>=F(1,9) and d0<=F(1,36)
print(f"PASS: {decode_count} sparse odd-syndrome decodes, {physical_checks} exact symbolic query circuits, {nontrivial} nonconstant spectra, {potential_checks} exact potential identities and {prefix_checks} prefix bounds")
