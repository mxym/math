#!/usr/bin/env python3
"""Exact controls for the Pauli-l1 / quantum-communication trade-off."""
from fractions import Fraction
from random import Random


def eye(n):
    return [[Fraction(int(i==j)) for j in range(n)] for i in range(n)]


def tr(A):
    return list(map(list,zip(*A)))


def mm(A,B):
    C=tr(B)
    return [[sum(x*y for x,y in zip(a,b)) for b in C] for a in A]


def ms(arrays):
    return [[sum(row) for row in zip(*pack)] for pack in zip(*arrays)]


def scaled_eye(n,v):
    return [[v*int(i==j) for j in range(n)] for i in range(n)]


def own(d,seed):
    if d<2:
        return eye(d)
    rng=Random(seed)
    P=eye(d)
    for _ in range(3):
        i,j=rng.sample(range(d),2)
        a=[Fraction(3,5),Fraction(4,5)]
        M=eye(d)
        M[i][i]=M[j][j]=a[0]
        M[i][j]=a[1]
        M[j][i]=-a[1]
        P=mm(M,P)
    assert mm(P,tr(P))==eye(d)
    return P


def pad(A,i):
    zero=[[0]*len(A[0]) for _ in A]
    return (*A,*zero) if i==0 else (*zero,*A)


def check_protocol(x,y,orders):
    """Track an exact entangled communication protocol two different ways."""
    P=[[0]*4 for _ in range(4)]
    P[0][0]=Fraction(3,5)
    P[3][3]=Fraction(4,5)
    source=P
    W=[(eye(4),eye(4))]
    a=b=4
    sent=[0,0];received=[0,0]
    for t in range(len(orders)+1):
        u,v=own(a,12*x+3*t+1),own(b,17*y+4*t+2)
        P=mm(mm(u,P),tr(v))
        W=[(mm(u,A),mm(v,B)) for A,B in W]
        if t==len(orders):
            break
        if orders[t]==0:
            a//=2
            P=[[P[i+j*a][k] for j in range(2) for k in range(b)] for i in range(a)]
            b*=2
            W=[(A[i*a:(i+1)*a],pad(B,i)) for A,B in W for i in range(2)]
            sent[0]+=1;received[1]+=1
        else:
            b//=2
            P=[[P[j][i+k*b] for i in range(b)] for k in range(2) for j in range(a)]
            a*=2
            W=[(pad(A,i),B[i*b:(i+1)*b]) for A,B in W for i in range(2)]
            sent[1]+=1;received[0]+=1
    assert P==ms([mm(mm(A,source),tr(B)) for A,B in W])
    assert sum(z*z for row in P for z in row)==1
    for j,d in enumerate((a,b)):
        lanes=[w[j] for w in W]
        assert ms([mm(A,tr(A)) for A in lanes])==scaled_eye(d,1<<sent[j])
        assert ms([mm(tr(A),A) for A in lanes])==scaled_eye(4,1<<received[j])
    return sum((-1)**((i^j)&1)*v*v for i,row in enumerate(P) for j,v in enumerate(row))


def correlation(m,orders):
    k=1<<m
    C=sum((-1)**((x&y).bit_count()&1)*check_protocol(x,y,orders)
          for x in range(k) for y in range(k))/(k*k)
    allowed=Fraction(1<<len(orders),1<<(m//2))
    assert abs(C)<=allowed
    return C


def bent(x,m):
    return (-1)**sum(((x>>j)&3)==3 for j in range(0,m,2))


def sharp(m,q):
    """Decode 2q communicated classical bits; local bent signs on remainder."""
    rank=m-2*q
    N=1<<m;r=(1<<rank)-1
    z=0
    for x in range(N):
        for y in range(N):
            target=(-1)**((x&y).bit_count()&1)
            val=(-1)**(((x>>rank)&(y>>rank)).bit_count()&1)*bent(x&r,rank)*bent(y&r,rank)
            z+=target*val
    assert Fraction(z,N*N)==Fraction(1<<q,1<<(m//2))


def bell():
    """Literal Bell decode: encoded x,z give output basis bits z,x."""
    for x in (0,1):
        for z in (0,1):
            v=[0]*4
            for t in (0,1):
                r=t^x;s=t^r  # CNOT first qubit into second.
                for p in (0,1):
                    v[2*p+s]+=(-1)**(t*z+p*r)
            assert v==[2*(-1)**(x*z)*int(i==2*z+x) for i in range(4)]


if __name__=='__main__':
    assert __debug__
    bell()
    for m,orders in ((2,()),(4,(0,)),(2,(0,1)),(2,(1,0,1))):
        print('exact test protocol',m,orders,'correlation',correlation(m,orders))
    for m in (2,4,6):
        for q in range(m//2+1):
            sharp(m,q)
    print('9 exact sharp correlations and 4 coherent dense-coding controls')
