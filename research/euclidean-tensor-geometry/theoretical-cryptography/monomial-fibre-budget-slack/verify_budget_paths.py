"""Finite checks of the sharp one-block lower obstruction and transfer order."""
from collections import deque
from fractions import Fraction as F
from heapq import heappush,heappop
from itertools import product
from math import gcd
from random import Random

def bottleneck(u,v,a,b,reverse):
    heap=[(0,0,0)]
    done={}
    ds=((1,0),(0,1),(-1,0),(0,-1)) if reverse else ((1,0),(0,1))
    while heap:
        t,x,y=heappop(heap)
        if (x,y) in done:continue
        done[x,y]=t
        if (x,y)==(v,u):return t
        for dx,dy in ds:
            X,Y=x+dx,y+dy
            if 0<=X<=v and 0<=Y<=u and (X,Y) not in done:
                q=u*X-v*Y;c=max(a*q,-b*q)
                heappush(heap,(max(c,t),X,Y))
    assert False

def sharp_panels():
    cases=res=0
    for u,v in product(range(2,13),repeat=2):
        if gcd(u,v)!=1:continue
        m=u+v
        assert len({u*h%m for h in range(m)})==m
        res+=m
        for a,b in ((1,1),(2,3),(2,11),(8,3)):
            unrestricted=bottleneck(u,v,a,b,True)
            conformal=bottleneck(u,v,a,b,False)
            z=F(1,a)+F(1,b)
            assert F(m-1)/z<=unrestricted<=conformal<=2*max(u,v)/z
            cases+=1
    assert (cases,res)==EXPECTED_G,(cases,res)
    print("sharp grid panels / modular states:",cases,res)

def random_scalar():
    R=Random(19007);steps=0
    for _ in range(400):
        M=R.randrange(1,20);w=R.randrange(1,30)
        a,b=R.randrange(1,10),R.randrange(1,10)
        moves=[R.choice((-1,1))*R.randrange(1,w+1) for n in range(M)]
        end=sum(moves)
        h=F(2*w)/(F(1,a)+F(1,b))
        lo=min(0,end)-h/b;hi=max(0,end)+h/a
        q=0
        while moves:
            j=next((j for j,v in enumerate(moves) if lo<=q+v<=hi),None)
            assert j is not None
            q+=moves.pop(j)
            steps+=1
        assert q==end
    assert steps==EXPECTED_S,steps
    print("asymmetric scalar tube checks / moves:",400,steps)

def random_transfers():
    R=Random(19011);moves_done=peak=0
    for _ in range(300):
        k=R.randrange(2,8);M=R.randrange(1,30);W=R.randrange(1,11)
        edges=[]
        for __ in range(M):
            i=R.randrange(k);j=R.randrange(k-1)
            if j>=i:j+=1
            edges.append((i,j,R.randrange(1,W+1)))
        initial=[sum(w for i,j,w in edges if i==h) for h in range(k)]
        final=[sum(w for i,j,w in edges if j==h) for h in range(k)]
        B=[max(a,b) for a,b in zip(initial,final)];x=initial[:]
        while edges:
            r=next((r for r,(i,j,w) in enumerate(edges) if x[j]<=B[j]),None)
            assert r is not None
            i,j,w=edges.pop(r);x[i]-=w;x[j]+=w
            assert min(x)>=0 and all(a<=b+W for a,b in zip(x,B))
            peak+=int(any(a>b for a,b in zip(x,B)))
            moves_done+=1
        assert x==final
    assert (moves_done,peak)==EXPECTED_T,(moves_done,peak)
    print("signed transfer stage panels / moves / positive slack steps:",300,moves_done,peak)

EXPECTED_G=(272,946)
EXPECTED_S=4000
EXPECTED_T=(4284,2421)
def relaxed_rounding():
    R=Random(19013); max_ones=cases=zero=0
    for _ in range(350):
        s=R.randrange(1,14)
        w=[F(R.randrange(1,30),R.randrange(1,15)) for j in range(s)]
        lo=[R.randrange(-2,5) for j in range(s)]
        hi=[v+R.randrange(8) for v in lo]
        lower=sum(a*b for a,b in zip(w,lo));upper=sum(a*b for a,b in zip(w,hi))
        Q=lower+(upper-lower)*F(R.randrange(0,31),30)
        cap=Q-lower;n=[F(i) for i in lo]
        for j in range(s):
            found=min(cap,w[j]*(hi[j]-lo[j]))
            cap-=found;n[j]+=found/w[j]
        assert cap==0 and sum(a*b for a,b in zip(w,n))==Q
        fractional=[j for j in range(s) if n[j].denominator!=1]
        assert len(fractional)<=1
        max_ones+=len(fractional)
        if not fractional:
            zero+=1
            continue
        j=fractional[0];a,b=R.randrange(1,20),R.randrange(1,20)
        f=n[j]-n[j].numerator//n[j].denominator
        assert min(b*f*w[j],a*(1-f)*w[j])<=F(a*b,a+b)*max(w)
        assert lo[j]<=n[j]-f<=n[j]+1-f<=hi[j]
        cases+=1
    sharp=0
    for a,b in product(range(1,10),repeat=2):
        t=F(a,a+b)
        assert b*t==a*(1-t)==F(a*b,a+b)
        sharp+=1
    assert (cases,zero,max_ones,sharp)==EXPECTED_R,(cases,zero,max_ones,sharp)
    print("convex hull rounding / active fractional / already integral / exact sharp:",
          350,cases,zero,sharp)

EXPECTED_R=(321,29,321,81)
if __name__=="__main__":
    sharp_panels()
    random_scalar()
    random_transfers()
    relaxed_rounding()
