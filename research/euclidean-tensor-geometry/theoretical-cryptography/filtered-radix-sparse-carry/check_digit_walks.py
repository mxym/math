#!/usr/bin/env python3
"""Independent family, buffer, and content bounds; no polynomial factoring."""
from math import isqrt,gcd
from random import Random
from functools import reduce

rng=Random(407131)
def nxtprime(n):
    while n<2 or any(n%k==0 for k in range(2,isqrt(n)+1)):n+=1
    return n

def collect(b,d,base,pick):
    c=base
    arr=[c]
    for i in range(1,d):
        c+=pick[i]
        arr.append(c)
    if gcd(sum(arr),b-1)!=1:
        for s in range(1,base+1):
            if gcd(sum(arr)+d*s,b-1)==1:
                arr=[x+s for x in arr]
                break
        else:raise AssertionError("start search")
    assert all(0<x<b for x in arr)
    assert gcd(sum(arr),b-1)==1
    return arr

def mul(a,b):
    w=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):w[i+j]+=u*v
    return w

def ev(a,b):
    x=0
    for v in reversed(a):x=x*b+v
    return x

def canonical(m,b):
    z=[]
    while m:
        u=(m+b//2)%b-b//2
        m=(m-u)//b
        z.append(u)
    return z

moderate=wide=widecontent=0
for d in (12,16,24,32,40):
    for large in (False,True):
        if large and d not in (16,32):continue
        if large:
            b=1<<(2*d)
            L=1<<(d//2)
            J=set(range(2,d//2+1))
        else:
            b=nxtprime(8192*d*d)+1
            L=isqrt(d)
            J=set(range(1,d))
        a=b//(128*L)
        for _ in range(12):
            p={j:rng.randrange(-L,L+1) if j in J else 0 for j in range(1,d)}
            q={j:rng.randrange(-L,L+1) if j in J else 0 for j in range(1,d)}
            F,G=collect(b,d,a,p),collect(b,d,2*a,q)
            U=[F[0]]+[p[j] for j in range(1,d)]+[-F[-1]]
            V=[G[0]]+[q[j] for j in range(1,d)]+[-G[-1]]
            S=[F[0]]+[0]*(d-1)+[-F[-1]]
            T=[G[0]]+[0]*(d-1)+[-G[-1]]
            C=mul(F,G)
            W=mul(U,V)
            R=mul(S,T)
            H=[x-y for x,y in zip(W,R)]
            N=ev(F,b)*ev(G,b)
            assert all(2*x>b for x in C) and gcd(N,b-1)==1
            assert W==mul(C,[1,-2,1])
            assert max(map(abs,H))*2<b and 2*(d*L*L+L*(sum(map(abs,S))+sum(map(abs,T))))<b
            assert canonical(N*(b-1)**2-ev(R,b),b)==H[:max((i+1 for i,c in enumerate(H) if c), default=0)]
            if large:
                assert all(abs(W[i])*2<b*b for i in (0,d,2*d))
                assert all(W[i]==0 for i in (1,d+1))
                assert 2*d+1>=len(W)
                wide+=1
                c=reduce(gcd,C)
                assert c==reduce(gcd,F)*reduce(gcd,G)<N
                widecontent+=1
            else:moderate+=1
print(f"Dense-carry digit walks: moderate={moderate}; buffered large base={wide}; exact content products={widecontent}")
