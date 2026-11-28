#!/usr/bin/env python3
"""Exact rational checks for branch-selective Pauli damping."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")
R = Random(82478)

def n2(v):
    return sum(x*x for x in v)

def random_gate(n,q):
    # Each block's columns and rows are in independent permutations.
    inp=list(range(n));out=list(range(n))
    R.shuffle(inp);R.shuffle(out)
    gate={}
    while inp:
        s=R.randint(1,min(len(inp),4))
        C,inp=inp[:s],inp[s:];D,out=out[:s],out[s:]
        k=(s-1).bit_length()
        if R.randrange(3)==0:k+=1
        A=[[F(x==y) for x in range(s)] for y in range(s)]
        for u in range(s-1):
            v=u+1
            x,y=R.choice([(F(3,5),F(4,5)),(F(8,17),F(-15,17))])
            A[u],A[v]=([x*a+y*b for a,b in zip(A[u],A[v])],
                       [-y*a+x*b for a,b in zip(A[u],A[v])])
        scalar=q**k*R.choice([F(2,3),F(1),F(-1),F(-1,2)])
        for j,c in enumerate(C):
            gate[c]=(k,tuple((d,A[i][j]*scalar) for i,d in enumerate(D)))
        # Exact orthogonality of each unscaled local block.
        for i,j in product(range(s),repeat=2):
            assert sum(A[i][h]*A[j][h] for h in range(s))==(i==j)
    return gate

def direct(v,gates):
    for G in gates:
        w=[F(0)]*len(v)
        for j,x in enumerate(v):
            for y,a in G[j][1]:
                w[y]+=x*a
        v=w
    return v

def registered(v,gates):
    work={(j,0):x for j,x in enumerate(v) if x}
    for G in gates:
        nxt=defaultdict(F)
        for (j,c),x in work.items():
            k,row=G[j]
            for y,a in row:
                nxt[y,c+k]+=x*a
        work=nxt
    return work

def paths(v,gates,L):
    frontier=[(j,0,x) for j,x in enumerate(v) if x]
    cap=len(frontier)*2**L
    for G in gates:
        nxt=[]
        for j,c,x in frontier:
            k,outs=G[j]
            if c+k<=L:
                for y,a in outs:
                    nxt.append((y,c+k,x*a))
        assert sum(2**(L-c) for _,c,_ in nxt)<=cap
        frontier=nxt
    ans=defaultdict(F)
    for j,c,x in frontier:
        ans[j,c]+=x
    return ans,len(frontier)

ct=0
capped=0
maxhist=0
for h in range(150):
    n=R.randint(4,9)
    q=R.choice([F(1,2),F(2,5),F(3,4),F(5,6)])
    v=[F(R.randint(-5,5),7) if R.randrange(2) else F(0) for j in range(n)]
    w2=n2(v)
    nz=sum(x!=0 for x in v)
    G=[random_gate(n,q) for _ in range(R.randint(2,9))]
    exact=direct(v,G)
    reg=registered(v,G)
    assert exact==[sum(x for (j,_),x in reg.items() if j==i) for i in range(n)]
    assert sum((x/q**d)**2 for (j,d),x in reg.items())<=w2
    r=[F(R.randint(-7,7),7) for j in range(n)]
    for l in range(6):
        trunc,c=paths(v,G,l)
        maxhist=max(maxhist,c)
        assert {k:x for k,x in trunc.items() if x}=={k:x for k,x in reg.items() if x and k[1]<=l}
        delta=[y-sum(x for (j,d),x in trunc.items() if j==i) for i,y in enumerate(exact)]
        assert n2(delta)<=w2*q**(2*l+2)/(1-q*q)
        if 2*q*q<1:
            a2=2*q*q
            assert sum(x*y for x,y in zip(delta,r))**2 <= w2*nz*a2**(l+1)/(1-a2)
        capped+=1
    ct+=1

# Independent Pauli products: output label and power of i of A*B.
A2=((0,0,0,0),(0,0,1,3),(0,3,0,1),(0,1,3,0))
def pp(a,b):
    return tuple(x^y for x,y in zip(a,b)),sum(A2[x][y] for x,y in zip(a,b))%4

def dephase(d,p,t):
    return t if pp(d,p)[1]%2 else F(1)
def rotate(a,p,c,s):
    j,e=pp(a,p)
    return {p:F(1)} if not e%2 else {p:c,j:s*(-1 if e==1 else 1)}

def physical_gate(labs,a,d,t,c,s,mode):
    dd={}
    for i,p in enumerate(labs):
        mm=rotate(a,p,c,s)
        out=[]
        for b,v in mm.items():
            if mode in ('aligned','two','one'):
                v*=dephase(d,b,t)
            if mode=='two':
                v*=dephase(d,p,t)
            out.append((labs.index(b),v))
        dd[i]=(int(len(mm)>1),tuple(out))
    return dd

def xx(G,i,j):
    return sum(v*dict(G[j][1]).get(k,0) for k,v in G[i][1])

nphy=0
pairtests=0
for n in range(1,4):
    labs=list(product(range(4),repeat=n))
    for _ in range(24):
        a=R.choice(labs[1:])
        d=R.choice([x for x in labs if pp(a,x)[1]%2])
        t=R.choice([F(0),F(1,2),F(-2,3),F(3,5),F(9,10)])
        c,s=R.choice([(F(3,5),F(4,5)),(F(12,13),F(5,13)),(F(-7,25),F(24,25))])
        aligned=physical_gate(labs,a,a,t,c,s,'aligned')
        both=physical_gate(labs,a,d,t,c,s,'two')
        once=physical_gate(labs,a,d,t,c,s,'one')
        for i,p in enumerate(labs):
            u,e=pp(a,p)
            if not e%2:
                assert aligned[i]==(0,((i,1),))
                assert both[i][0]==0
                continue
            j=labs.index(u)
            if j<i:continue
            assert xx(aligned,i,i)==xx(aligned,j,j)==t*t and xx(aligned,i,j)==0
            assert dephase(d,p,t)!=dephase(d,u,t) or t==1
            h,k,b=xx(both,i,i),xx(both,j,j),xx(both,i,j)
            assert h+k==(1+t**4)*c*c + 2*t*t*s*s
            assert h*k-b*b==t**4
            L=1-(1-t*t)**2*s*s
            assert L-h>=0 and L-k>=0 and (L-h)*(L-k)>=b*b
            # One-sided noise leaves a singular value of one.
            h,k,b=xx(once,i,i),xx(once,j,j),xx(once,i,j)
            assert (1-h)*(1-k)-b*b==0
            pairtests+=1
        nphy+=1

print("PASS",ct,"direct/registered rational circuits;",capped,
      "capped comparisons (max histories",maxhist,");",
      nphy,"Pauli gate triples;",pairtests,"dephasing block comparisons")
