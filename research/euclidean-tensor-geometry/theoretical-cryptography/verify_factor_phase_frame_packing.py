#!/usr/bin/env python3
"""Exact tests for the bounded-independence phase ensemble and clean workspace."""
from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from verify_factor_clifford_frame_blocks import field,trace
from verify_factor_cubic_frames import ga,gp,gs,gn,sm,sign

if not __debug__:
    raise RuntimeError("Run without -O.")

def power(M,a,e):
    w=1
    while e:
        if e&1:w=M(w,a)
        a=M(a,a);e>>=1
    return w

def fval(M,n,A,x):
    v=0
    for a in reversed(A):
        v=M(v,x)^a
    return trace(n,M,v)

def moments():
    n=2;Fq=field(n);m=2;d=1<<n
    scores=[(F(1,4),F(1,5)),(F(-1,3),F(1,6)),(F(1,5),F(1,6)),(F(1,7),F(-1,4))]
    S=sum(gn(a) for a in scores)
    assert S<=1
    nums={};mom=F(0)
    for C in product(range(d),repeat=2*m):
        mask=tuple(fval(Fq,n,C,x) for x in range(d))
        nums[mask]=nums.get(mask,0)+1
        mom+=gn(sm(gs(v,sign(a)) for v,a in zip(scores,mask)))**m
    assert len(nums)==1<<d and len(set(nums.values()))==1
    mom/=d**(2*m)
    assert mom<=3*S**m
    print("PASS exact GF(4) 4-wise binary signs and complex fourth-moment pairing")

    rng=Random(3681);n=4;M=field(n);ts=rng.sample(range(1<<n),5)
    for xx in combinations(ts,4):
        rows=[sum(fval(M,n,[1<<i if j==k else 0 for j in range(4)],x)<<(k*n+i)
                  for k in range(4) for i in range(n)) for x in xx]
        out=[0]*16
        for z in range(1<<16):
            u=sum(((R&z).bit_count()&1)<<i for i,R in enumerate(rows));out[u]+=1
        assert out==[4096]*16
    print("PASS five GF(16) four-position slices over all 65,536 seeds")

def gate_for_multiplication(M,n,a,b,target):
    return [(i+a,j+b,k+target) for i in range(n) for j in range(n)
            for k in range(n) if (M(1<<i,1<<j)>>k)&1]

def reversible_term(n,e):
    # Coordinates 0..n-1 retain x. Use separate input-factor and
    # intermediate registers in the reversible calculation.
    M=field(n);g=[]
    x=0;next_id=n
    def alloc():
        nonlocal next_id
        a=next_id;next_id+=n;return a
    if e==0:
        y=alloc();g.append((y,));return g,y,next_id
    R=[]
    for k in range(e.bit_length()):
        if not (e>>k)&1:continue
        Fk=alloc()
        for j in range(n):
            z=power(M,1<<j,1<<k)
            for i in range(n):
                if z>>i&1:g.append((x+j,Fk+i))
        R.append(Fk)
    y=R[0]
    for b in R[1:]:
        t=alloc();g+=gate_for_multiplication(M,n,y,b,t);y=t
    assert next_id<=n*(1+2*e.bit_length())
    return g,y,next_id

def run(v,g):
    for G in g:
        ctr=G[:-1]
        if all((v>>c)&1 for c in ctr):v^=1<<G[-1]
    return v

def clean():
    rng=Random(368)
    checks=0
    for n in (4,8):
        M=field(n);A=[rng.randrange(1<<n) for _ in range(14)]
        q=[]
        for j,a in enumerate(A):
            g,y,N=reversible_term(n,j)
            L=sum(trace(n,M,M(a,1<<i))<<i for i in range(n))
            q.append((g,y,L,N))
        for x in range(1<<n):
            sign_x=0
            for j,(g,y,L,N) in enumerate(q):
                z=run(x,g)
                assert (z>>y)&((1<<n)-1)==power(M,x,j)
                sign_x^=((z>>y)&L).bit_count()&1
                assert run(z,reversed(g))==x
                checks+=1
            assert sign_x==fval(M,n,A,x)
    print("PASS",checks,"rationally exact reversible phase operations with a clean scratchpad")

def profile():
    n=1024; A=2; b=3; d=4; L=12; m=n**L;N=n**A
    assert 2*m<2**n
    # A deliberately conservative exponent bound on the stated cover.
    e=8*N*N+N**d+N*20+2*N*N**b*(n+100)+100
    assert e<n**10
    assert 2*e<m
    # t=2^(-n/2) n^((L+3)/2)=2^(-437), close to the flat magnitude.
    ex=(-n+(L+3)*(n.bit_length()-1))//2
    assert ex==-437
    print("PASS numerical cover profile: clean amplitude threshold 2^-437")

if __name__=="__main__":
    moments();clean();profile()
