#!/usr/bin/env python3
"""Exact end-to-end integer syndromes on interlaced ramp/triangle sources."""
from random import Random
from math import gcd

rng=Random(99321)

def ev(p,b):
    a=0
    for x in reversed(p):a=a*b+x
    return a

def dense_positive_product(p,q):
    cap=min(len(p),len(q))*max(p)*max(q)
    size=max(1,(cap.bit_length()+7)//8)
    a=int.from_bytes(b"".join(x.to_bytes(size,"little") for x in p),"little")
    b=int.from_bytes(b"".join(x.to_bytes(size,"little") for x in q),"little")
    data=(a*b).to_bytes(size*(len(p)+len(q)-1),"little")
    return [int.from_bytes(data[i:i+size],"little") for i in range(0,len(data),size)]

def source(m,t,k,full):
    q=2*t+1
    A=[0]*(m*q)
    for r in range(m):
        ramp=full or r==0
        if ramp:
            y=[2+2*k*max(0,l-t) for l in range(q)]
        else:
            y=[2+k*min(l,2*t-l)+k*(1<=l<=t) for l in range(q)]
        if r==0:y[1]+=1
        for i in range(2,q-2,2):
            bit=rng.randrange(2)
            y[i]+=bit
            y[i+1]-=bit
        assert sum(y)==2*q+k*t*(t+1)+(r==0)
        A[r::m]=y
    return A

def filtered(C,m):
    W=C+[0]*(2*m)
    for i,u in enumerate(C):
        W[i+m]-=2*u
        W[i+2*m]+=u
    return W

def balanced(p,b):
    a=[]
    while p:
        d=(p+b//2)%b-b//2
        p=(p-d)//b
        a.append(d)
    return a

n=tot=rawlarge=zero=0
for m in range(1,8):
    for rep in range(2):
        t=128*m+rep;k=4;q=2*t+1
        b=1+2*q+k*t*(t+1)
        p=source(m,t,k,False)
        g=source(m,t,k,True)
        P=dense_positive_product(p,g)
        N=ev(p,b)*ev(g,b)
        assert gcd(N,b**m-1)==1
        W=filtered(P,m)
        R=balanced((b**m-1)**2*N,b)
        W+=[0]*max(0,len(R)-len(W))
        # From ground-truth W reconstruct true carries, independently.
        C=[]
        d=0
        for i,w in enumerate(W):
            rho=(w+d+b//2)%b-b//2
            d=(w+d-rho)//b
            assert rho==(R[i] if i<len(R) else 0)
            C.append(d)
        assert d==0 and len(R)<=len(W)
        assert {i for i,c in enumerate(C) if c}==set(range(2*q*m,2*q*m+m))
        rawlarge+=sum(2*c>b for c in P)
        # Compute the syndrome D=(R-NGamma)/(X-b) only from N,b,m.
        R0=R+[0]*(max(len(R),2*m+1)-len(R))
        R0[0]-=N
        R0[m]+=2*N
        R0[2*m]-=N
        u=0
        z0=[0]*m
        z1=[0]*m
        for i in range(len(R0)-1,0,-1):
            u=R0[i]+b*u
            q0,r0=divmod(i-1,m)
            z0[r0]+=u
            z1[r0]+=q0*u
        assert R0[0]+b*u==0
        got=[0]*len(W)
        for r,(e,f) in enumerate(zip(z0,z1)):
            assert e and f%e==0
            j=r+m*(f//e)
            assert 0<=j<len(W)
            got[j]=e
        assert got==C
        RR=R+[0]*(len(W)-len(R))
        for j,c in enumerate(got):
            RR[j]+=b*c
            if j+1<len(RR):RR[j+1]-=c
        assert RR==W
        # Monic quotient reconstruction in Z[X] from the recovered W.
        Q=[0]*(len(W)-2*m)
        for i in range(len(W)-1,2*m-1,-1):
            u=RR[i]
            Q[i-2*m]=u
            RR[i]=0
            RR[i-m]+=2*u
            RR[i-2*m]-=u
        while Q and not Q[-1]:Q.pop()
        assert not any(RR) and Q==P and ev(Q,b)==N
        n+=1;tot+=m;zero+=len(W)-m
print(f"Interlaced source panels={n}; exactly recovered nonzero carries={tot}; zero carry cells={zero}; overflowing original raw columns={rawlarge}")
