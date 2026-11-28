#!/usr/bin/env python3
"""Exact lower-term actions and Walsh-dual Arf checks in four-variable slices."""
from itertools import product

PAIRS=((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
def dot(a,b): return (a&b).bit_count()&1
def qa(a,x):
    return sum(((a>>k)&1)*((x>>i)&1)*((x>>j)&1) for k,(i,j) in enumerate(PAIRS))&1
def pol(a,x,y): return qa(a,x)^qa(a,y)^qa(a,x^y)
def matvec(a,x): return sum(pol(a,x,1<<i)<<i for i in range(4))
def star(a): return sum((a>>i&1)<<(5-i) for i in range(6))
def eval_t(t,v):
    x=t&15
    for j in range(3):
        if v>>j&1: x^=(t>>(4*(j+1)))&15
    return x
def encode_t(vals):
    x=vals[0]
    z=x
    for j in range(3): z|=(vals[1<<j]^x)<<(4*(j+1))
    assert [eval_t(z,v) for v in range(8)]==list(vals)
    return z
def b_encode(Bs):
    return sum((sum(dot(Bs[v],eval_t(1<<i,v)) for v in range(8))&1)<<i
               for i in range(16))
def b_decode(B):
    Bs=[0]*8
    Bs[0]=B&15
    for j in range(3):
        x=B>>(4*(j+1))&15
        Bs[1<<j]=x
        Bs[0]^=x
    assert b_encode(Bs)==B
    return Bs
def form(A):
    rows=[]
    for i in range(16):
        rows.append(sum((sum(pol(A[v],eval_t(1<<i,v),eval_t(1<<j,v))
                             for v in range(8))&1)<<j for j in range(16)))
    qs=bytearray(65536)
    for x in range(1,65536):
        bit=x&-x
        r=x^bit
        qs[x]=qs[r]^dot(r,rows[bit.bit_length()-1])
    R=[x for x in range(1<<16) if all(not dot(x,r) for r in rows)]
    return rows,qs,R

def action_orbits(rows):
    N=1<<17
    p=list(range(N))
    def root(x):
        while p[x]!=x:
            p[x]=p[p[x]]
            x=p[x]
        return x
    remain=N
    for i,r in enumerate(rows):
        bit=1<<i
        for b in range(1<<16):
            c=b^r^((1<<16) if bit&b else 0)
            for e in (0,1<<16):
                x,y=root(b^e),root(c^e)
                if x!=y:
                    p[x]=y
                    remain-=1
    return remain
def dual(A,B,C):
    BB,CC=[],[]
    for a,b,c in zip(A,B,C):
        sums=[sum((-1)**(qa(a,x)^dot(z^b,x)^c) for x in range(16)) for z in range(16)]
        assert all(abs(y)==4 for y in sums)
        W=[int(y<0) for y in sums]
        dc=W[0]
        db=sum((W[1<<j]^dc)<<j for j in range(4))
        assert W==[qa(star(a),x)^dot(db,x)^dc for x in range(16)]
        BB.append(db)
        CC.append(dc)
    return BB,CC
def gauss(Q,B):
    return sum(1-2*(q^dot(B,t)) for t,q in enumerate(Q))

As=[
    (28,15,33,28,60,28,28,28),
    (27,27,43,27,63,37,28,35),
    (19,43,46,33,43,15,41,50),
    (15,53,26,57,63,13,58,22),
    (13,49,26,29,23,60,43,60),
]
nchecks=0
for A,rank in zip(As,(8,10,12,14,16)):
    rows,Q,R=form(A)
    assert len(R)==1<<(16-rank)
    n=action_orbits(rows)
    assert n==len(R)+1
    AA=tuple(star(a) for a in A)
    rr,QQ,RR=form(AA)
    assert len(RR)==len(R)
    image={}
    for t in R:
        ats=[matvec(a,eval_t(t,v)) for v,a in enumerate(A)]
        t2=encode_t(ats)
        assert t2 in RR
        image[t]=t2
    assert set(image.values())==set(RR)
    B=next(b for b in range(1<<16) if all(Q[t]==dot(b,t) for t in R))
    for test_B in (B,B^1,B^4096,B^0x5391):
        cs=[0,0,1,0,1,1,0,0]
        DD,EE=dual(A,b_decode(test_B),cs)
        D=b_encode(DD)
        for t,u in image.items():
            assert (Q[t]^dot(test_B,t))==(QQ[u]^dot(D,u))
            nchecks+=1
        if test_B==B:
            gg,hh=gauss(Q,B),gauss(QQ,D)
            assert abs(gg)==abs(hh)==1<<(16-rank//2)
            assert ((sum(cs)&1)^int(gg<0))==((sum(EE)&1)^int(hh<0))
    print('rank, radical size, lower-term orbits:',rank,len(R),n)
print('dual radical covectors and five exceptional Arf-bit checks:',nchecks)
