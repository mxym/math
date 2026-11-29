#!/usr/bin/env python3
"""Positive deterministic binary observations: exact counts and first ordered defect."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm

def ident(d):
    return [[int(i==j) for j in range(d)] for i in range(d)]

def inv(A):
    d=len(A); R=[list(map(F,x+y)) for x,y in zip(A,ident(d))]
    for i in range(d):
        k=next(k for k in range(i,d) if R[k][i]);R[i],R[k]=R[k],R[i]
        a=R[i][i];R[i]=[x/a for x in R[i]]
        for j in range(d):
            if j!=i:
                a=R[j][i];R[j]=[x-a*y for x,y in zip(R[j],R[i])]
    return [x[d:] for x in R]

def mm(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]

def basis_cases(d0,d1,p,split):
    d=d0+d1
    label=[0]*d0+[1]*d1; pi=[(1-p)/d0]*d0+[p/d1]*d1
    unit=ident(d); vectors=[[1]*d,[b-p for b in label]]
    H=[[],[]]
    for b in (0,1):
        J=[i for i in range(d) if label[i]==b]
        for i in J[:-1]:
            H[b].append(len(vectors))
            vectors.append([a-c for a,c in zip(unit[i],unit[J[-1]])])
    G=[list(c) for c in zip(*vectors)];Gi=inv(G)
    assert Gi[0]==pi
    Z=[[0]*d for i in range(d)]
    if split:
        x,x2=H[1][:2]; y,y2=H[0][:2]
        tail=H[0][2:]+H[1][2:]
        A=[1,x,y]+tail+[1]; B=[1,y2,x2]+tail+[1]
        for k,(i,j) in enumerate(zip(A,A[1:])):
            Z[i][j]=1
        for k,(i,j) in enumerate(zip(B,B[1:])):
            Z[i][j]=-1 if i==x2 else 1
        word=tuple([1,1,0]+[int(i in H[1]) for i in tail]+[1])
    else:
        orbit=list(range(1,d))+[1]
        for i,j in zip(orbit,orbit[1:]):
            Z[i][j]=1
        word=None
    Z=mm(mm(G,Z),Gi)
    eps=min(pi)/(2*max(1,max(abs(x) for row in Z for x in row)))
    P=[[pi[j]+eps*Z[i][j] for j in range(d)] for i in range(d)]
    assert all(min(r)>0 and sum(r)==1 for r in P) and mm([pi],P)==[pi]
    D=lcm(*(x.denominator for row in P for x in row))
    M=[[int(x*D) for x in row] for row in P]
    S=lcm(*(x.denominator for x in pi));Q=[int(x*S) for x in pi]
    return (M,D,Q,S,label,eps,word)

def update(V,M,bits,c):
    return tuple(int(v==c)*x for x,v in zip(mm([V],M)[0],bits))

def check_count(T,n_max,p,n_good):
    M,D,V,S,b,eps,w=T
    states=[V]; good=bad=0
    for n in range(1,n_max+1):
        new=[[0]*len(V) for _ in range(n+1)]
        for k,r in enumerate(states):
            moved=mm([r],M)[0]
            for i,t in enumerate(b):
                new[k+t][i]+=moved[i]
        states=new
        ans=[F(sum(row),S*D**n) for row in states]
        ide=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
        if n<=n_good:
            assert ans==ide
            good+=len(ans)
        else:
            assert ans!=ide
            bad+=1
    return good,bad

def check_words(T,p):
    M,D,V,S,b,eps,w=T
    L=[(V,0)]; examples=0
    for n in range(1,len(w)):
        L=[(update(v,M,b,i),k+i) for v,k in L for i in (0,1)]
        for v,k in L:
            assert F(sum(v),S*D**n)==p**k*(1-p)**(n-k)
            examples+=1
    row=V
    for s in w:
        row=update(row,M,b,s)
    s=sum(w)
    diff=F(sum(row),S*D**len(w))-p**s*(1-p)**(len(w)-s)
    assert diff==p*(1-p)*eps**(len(w)-1)>0
    return examples

if __name__=="__main__":
    states=coeff=word=0
    for d0,d1 in product(range(3,6),repeat=2):
        for p in (F(1,2),F(2,5),F(1,3)):
            m=basis_cases(d0,d1,p,True)
            c=d0+d1+4
            good,bad=check_count(m,c,p,c)
            assert not bad and len(m[-1])==d0+d1-2
            coeff+=good;word+=check_words(m,p);states+=1
    print("State-label splits and biases / exact count coefficients / shorter ordered words:",
          states,coeff,word)
    panels=coeff=bad=0
    for d0,d1 in product(range(1,6),repeat=2):
        p=F(3,7);d=d0+d1
        m=basis_cases(d0,d1,p,False)
        x,y=check_count(m,d,p,d-1)
        coeff+=x;bad+=y;panels+=1
    print("Sharp count horizons / matching prefix coefficients / first failures:",panels,coeff,bad)
