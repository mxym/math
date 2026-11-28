"""Sparse positive products, literal cosets, and exact negative-root checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def drop(p):
    while p and p[-1]==0:p.pop()
    return p

def div(p,q):
    p=p.copy();q=drop(q.copy());assert q
    rem=[F(0)]*max(0,len(p)-len(q)+1);drop(p)
    while len(p)>=len(q):
        n=len(p)-len(q);z=p[-1]/q[-1];rem[n]=z
        for j,v in enumerate(q):p[n+j]-=z*v
        drop(p)
    return drop(rem),p

def pgcd(p,q):
    while q:p,q=q,div(p,q)[1]
    return [x/p[0] for x in p] if p and p[0] else [x/p[-1] for x in p] if p else []

def mul(p,q):
    s=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):s[i+j]+=a*b
    return s

def deriv(q):return [q[j]*j for j in range(1,len(q))]
def sgn(x):return (x>0)-(x<0)
def variation(v):
    v=[x for x in v if x];return sum(a!=b for a,b in zip(v,v[1:]))

def negative(p):
    if len(p)<=1:return True
    squarefree,r=div(p,pgcd(p,deriv(p)))
    assert not r
    st=[squarefree,deriv(squarefree)]
    while len(st[-1])>1:
        r=div(st[-2],st[-1])[1]
        if not r:break
        st.append([-v for v in r])
    return (variation([sgn(q[-1])*(-1)**(len(q)-1) for q in st])-
            variation([sgn(q[0]) for q in st])==len(squarefree)-1)

def add(x,v):return tuple(a+b for a,b in zip(x,v))
def scale(x,k):return tuple(a*k for a in x)
def sparse_mul(P,v,G):
    out=defaultdict(F)
    for x,c in P.items():
        for j,b in enumerate(G):
            if b:out[add(x,scale(v,j))]+=c*b
    return {x:v for x,v in out.items() if v}

def pg_norm_trim(P):
    h=0;D=1
    for c in P.values():D=D*c.denominator//gcd(D,c.denominator)
    for c in P.values():h=gcd(h,int(D*c))
    return sum(int(D*c)//h for c in P.values())

def decoder(P,L):
    N0=len(P);h0=pg_norm_trim(P);zero=tuple(0 for _ in L)
    lin=lambda v:sum(a*b for a,b in zip(v,L))
    ans={};cand=maxdegree=0
    while len(P)>1:
        width=max(map(lin,P));done=False;N=len(P)
        for v in sorted((v for v in P if lin(v)*(N-1)>=width),key=lin,reverse=True):
            assert lin(v)>0
            i=next(j for j,a in enumerate(v) if a);slices=defaultdict(dict)
            for x,w in P.items():
                q=x[i]//v[i];b=add(x,scale(v,-q));slices[b][q]=w
            tabs=[];G=None
            for b,h in slices.items():
                lo=min(h);hi=max(h);f=[h.get(j,F(0)) for j in range(lo,hi+1)]
                assert len(f)<=N;maxdegree=max(maxdegree,len(f)-1)
                tabs.append((add(b,scale(v,lo)),f))
                G=f if G is None else pgcd(G,f)
                if len(G)==1:break
            cand+=1
            if len(G)==1:continue
            G=[x/G[0] for x in G]
            if not negative(G):return None,cand,maxdegree
            rest={}
            for b,p in tabs:
                q,r=div(p,G);assert not r
                if any(y<0 for y in q):return None,cand,maxdegree
                rest.update({add(b,scale(v,j)):x for j,x in enumerate(q) if x})
            assert len(rest)<N and rest.get(zero)==1 and set(rest)<=set(P)
            assert pg_norm_trim(rest)<=h0 and sparse_mul(rest,v,G)==P
            ans[v]=G;P=rest;done=True;break
        if not done:return None,cand,maxdegree
    assert P=={zero:1}
    return ans,cand,maxdegree

def main():
    assert negative(list(map(F,[1,3,1]))) and not negative(list(map(F,[1,1,1])))
    assert negative(list(map(F,[1,2,1]))) and not negative(list(map(F,[1,0,-1])))
    rng=Random(8513);N=C=D=0
    choices=[list(map(F,[1,1])),list(map(F,[1,3,1])),list(map(F,[1,5,2])),
             [F(1),F(3,4)],[F(1),F(7,3)],[F(1),F(3,2),F(1,4)]]
    for rep in range(80):
        dim=1+rep%3;vec={}
        for _ in range(3+rep%4):
            v=tuple(rng.randrange(-2,5) for _ in range(dim))
            if not any(v):v=(1,)+(0,)*(dim-1)
            if rep%6==0:
                v=tuple(x*(10**52+31) for x in v)
            if next(x for x in reversed(v) if x)<0:v=scale(v,-1)
            vec[v]=mul(vec.get(v,[F(1)]),rng.choice(choices))
        L=tuple((10**60)**i for i in range(dim))
        P={tuple(0 for _ in range(dim)):F(1)}
        for v,B in vec.items():P=sparse_mul(P,v,B)
        ret,c,d=decoder(P,L)
        assert ret==vec,(P,ret,vec)
        N+=len(P);C+=c;D=max(D,d)
    P={(i,):F(1) for i in range(3)};assert decoder(P,(1,))[0] is None
    # An eligible spurious shorter binomial has a nonnegative quotient.
    B=[F(1),F(6,5)];M=sparse_mul(sparse_mul({(0,):F(1)},(1,),mul(B,B)),(3,),[F(1),F(1)])
    shorts,r=div([M.get((i,),F(0)) for i in range(6)],[F(1),F(1)])
    assert all(x>=0 for x in shorts) and not r
    assert decoder(M,(1,))[0]=={(1,):mul(B,B),(3,):[1,1]}
    print("weighted panels / listed terms / tested exponents / max dense degree / rejections:",
          80,N,C,D,1)
main()
