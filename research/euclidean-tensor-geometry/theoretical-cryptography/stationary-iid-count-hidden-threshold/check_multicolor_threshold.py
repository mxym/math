#!/usr/bin/env python3
"""Exact multicolor realizations and a check of the single-class signed square."""
from fractions import Fraction as F
from collections import defaultdict
from math import factorial,lcm
import random

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def rm(r,A):
    return [dot(r,c) for c in zip(*A)]
def mm(A,B):
    return [rm(r,B) for r in A]

def pos_model(sizes,masses):
    q=len(sizes);d=sum(sizes);p=masses
    ds=[(1,0),(0,1),(-1,-1)]+[(0,0)]*(q-3)
    es=[(-b,a) for a,b in ds]
    f=tuple(F(a,p[2]) for a in ds[2])
    labels=[];pi=[];U=[];W=[];i=0
    for n in sizes:
        for j in range(n):
            labels.append(i)
            pi.append(p[i]/n)
            h=int(j==0)-int(j==n-1) if i<2 else 0
            u=tuple(F(a,p[i]) for a in ds[i])
            U.append([a+h*(b-a) for a,b in zip(u,f)])
            W.append([F(a,n)+F(h,2)*a for a in es[i]])
        i+=1
    W=[list(r) for r in zip(*W)]
    assert rm(pi,U)==[0,0] and [sum(r) for r in W]==[0,0]
    for i in range(q):
        cols=[j for j in range(d) if labels[j]==i]
        assert rm([pi[j] for j in cols],[U[j] for j in cols])==list(ds[i])
        assert [sum(W[r][j] for j in cols) for r in range(2)]==list(es[i])
        assert mm([[r[j] for j in cols] for r in W],[U[j] for j in cols])==[
            [a*b for b in f] for a in es[i]
        ]
    T=mm(U,W); t=min(pi)/(2*max(1,*(abs(x) for r in T for x in r)))
    P=[[p+t*b for p,b in zip(pi,r)] for r in T]
    assert all(min(r)>0 and sum(r)==1 for r in P) and rm(pi,P)==pi
    return pi,[[[x*int(labels[j]==i) for j,x in enumerate(r)] for r in P]
               for i in range(q)],-t

def edge_model(d,p):
    # Use two mean-zero columns and their explicit duals in stationary coordinates.
    q=len(p); pi=[F(1,d)]*d
    ds=[(1,0),(0,1),(-1,-1)]+[(0,0)]*(q-3)
    es=[(-b,a) for a,b in ds]
    X=[[int(j==i)-int(j==d-1) for j in range(d)] for i in range(2)]
    Y=[[F(int(j==i))-F(1,d) for j in range(d)] for i in range(2)]
    assert mm(Y,[list(c) for c in zip(*X)])==[[1,0],[0,1]]
    eps=min(p)/(20*d)
    B=[]
    for i in range(q):
        a,b=rm(ds[i],Y),rm(es[i],X)
        B.append([[p[i]/d+eps*(a[v]+F(b[u],d)) for v in range(d)] for u in range(d)])
    assert all(x>0 for A in B for r in A for x in r)
    assert all(sum(B[i][u][v] for i in range(q))==F(1,d)
               for u in range(d) for v in range(d))
    return pi,B,-eps**2

def verify_model(model,p,stop):
    pi,B,defect=model
    d=len(pi);q=len(p)
    D=lcm(*(x.denominator for A in B for r in A for x in r))
    S=lcm(*(x.denominator for x in pi))
    B=[[[int(x*D) for x in r] for r in A] for A in B]
    pi=[int(x*S) for x in pi]
    assert F(sum(rm(rm(pi,B[0]),B[1])),S*D**2)==p[0]*p[1]+defect
    assert F(sum(rm(rm(pi,B[1]),B[0])),S*D**2)==p[0]*p[1]-defect
    seq={(0,)*q:pi};checks=0
    for n in range(1,stop+1):
        nxt=defaultdict(lambda:[0]*d)
        for lab,row in seq.items():
            for i,A in enumerate(B):
                k=lab[:i]+(lab[i]+1,)+lab[i+1:]
                nxt[k]=[x+y for x,y in zip(nxt[k],rm(row,A))]
        for k,row in nxt.items():
            val=F(factorial(n))
            for i,h in enumerate(k):
                val=val*p[i]**h/factorial(h)
            assert F(sum(row),S*D**n)==val
            checks+=1
        seq=nxt
    return checks

def signed_square(rng):
    checks=panels=0
    for q in range(3,8):
        for _ in range(35):
            p=[rng.randrange(1,10) for j in range(q)]; S=[[0]*q for j in range(q)]
            for _ in range(5):
                a,b,c=rng.sample(range(q),3);tag=rng.randrange(-4,5)
                for u,v in ((a,b),(b,c),(c,a)):
                    S[u][v]+=tag;S[v][u]-=tag
            K=[[F(x,a) for x in r] for r,a in zip(S,p)]
            assert all(sum(r)==0 for r in K)
            for special in range(q):
                nonzero=False
                for j in range(q):
                    if j==special: continue
                    z=[int(i!=special)+int(i==j) for i in range(q)]
                    Y=[dot(r,z) for r in K]
                    lhs=dot(rm([a*b for a,b in zip(p,z)],K),[a*b for a,b in zip(z,Y)])
                    rhs=-sum(w*x*y*y for w,x,y in zip(p,z,Y))
                    assert lhs==rhs
                    nonzero|=rhs!=0
                    checks+=1
                if any(x for r in K for x in r):
                    assert nonzero
            panels+=1
    print("Weighted skew panels / exact outside signed-square evaluations:",panels,checks)

if __name__=="__main__":
    rng=random.Random(1191); sm=se=0; cp=ce=0
    for q in range(3,7):
        for j in range(6):
            M=[rng.randrange(1,8) for i in range(q)]
            p=[F(x,sum(M)) for x in M]
            sizes=(rng.randrange(2,5),rng.randrange(2,5))+tuple(
                rng.randrange(1,4) for i in range(q-2)
            )
            cp+=verify_model(pos_model(sizes,p),p,6);sm+=1
            ce+=verify_model(edge_model(3+j%3,p),p,6);se+=1
    print("Multicolor state / edge models / exact state count coefficients / edge coefficients:",
          sm,se,cp,ce)
    signed_square(rng)
