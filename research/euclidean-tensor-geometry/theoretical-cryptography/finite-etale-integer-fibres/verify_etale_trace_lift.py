#!/usr/bin/env python3
"""Hensel arrows, trace adjoints, exact integers and modular label collisions."""
from itertools import permutations
from math import prod

def convolution(a,b,M=None):
    z=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):z[i+j]+=u*v
    return z if M is None else [a%M for a in z]
class Ring:
    def __init__(self,p,K,f):
        self.p=p;self.K=K;self.M=p**K;self.f=f;self.d=len(f)-1
        self.basis=[tuple(int(i==j) for i in range(self.d)) for j in range(self.d)]
    def scalar(self,x):return (x%self.M,)+(0,)*(self.d-1)
    def add(self,a,b):return tuple((u+v)%self.M for u,v in zip(a,b))
    def scale(self,x,a):return tuple(x*u%self.M for u in a)
    def mul(self,a,b):
        z=convolution(a,b,self.M)
        for k in range(len(z)-1,self.d-1,-1):
            h=z[k]
            for j in range(self.d):z[k-self.d+j]=(z[k-self.d+j]-h*self.f[j])%self.M
        return tuple(z[:self.d])
    def eval(self,f,t):
        a=self.scalar(0)
        for x in reversed(f): a=self.add(self.mul(a,t),self.scalar(x))
        return a
    def mat(self,a):return tuple(zip(*(self.mul(a,b) for b in self.basis)))
    def trace(self,a):return sum(self.mul(a,b)[i] for i,b in enumerate(self.basis))%self.M
    def inv(self,a):return solve(self.mat(a),self.basis[0],self.p,self.M)
    def hensel(self,f,r):
        df=[i*f[i] for i in range(1,len(f))];v=r
        assert all(h%self.p==0 for h in self.eval(f,v))
        pp=1
        for i in range(1,self.K):
            pp*=self.p
            h=self.eval(f,v);assert all(x%pp==0 for x in h)
            w=self.mul(self.inv(self.eval(df,v)),tuple(x//pp for x in h))
            v=self.add(v,tuple(-pp*(x%self.p) for x in w))
        assert not any(self.eval(f,v))
        assert all((a-b)%self.p==0 for a,b in zip(v,r))
        return v

def solve(A,b,p,M):
    a=[list(s)+[x] for s,x in zip(A,b)];d=len(a)
    for j in range(d):
        i=next(i for i in range(j,d) if a[i][j]%p)
        a[i],a[j]=a[j],a[i];iv=pow(a[j][j],-1,M)
        a[j]=[x*iv%M for x in a[j]]
        for i in range(d):
            if i!=j:
                a[i]=[(x-a[i][j]*y)%M for x,y in zip(a[i],a[j])]
    return tuple(r[-1] for r in a)

def det_char(A,M):
    d=len(A);out=[0]*(d+1)
    for sigma in permutations(range(d)):
        s=(-1)**sum(sigma[i]>sigma[j] for i in range(d) for j in range(i+1,d))
        z=[s]
        for i,j in enumerate(sigma):
            z=convolution(z,[-A[i][j],1] if i==j else [-A[i][j]],M)
        for i,x in enumerate(z):out[i]=(out[i]+x)%M
    return out

def fixture(p,counts):
    no=max(map(abs,counts));K=1
    while p**K<=2*(1+2*no)**4:K+=1
    g=[1,1,1] if p==2 else [next(i for i in range(1,p)
                                   if all((a*a+i)%p for a in range(p))),0,1]
    f=convolution(convolution([0,1],[-1,1]),g)
    f[0]+=2*p;f[1]+=7*p
    A=Ring(p,K,f)
    dest=[Ring(p,K,[0,1]),Ring(p,K,[-1,1]),Ring(p,K,g)]
    roots=[E.hensel(f,r) for E,r in zip(dest,[(0,),(1,),(0,1)])]
    gram=[[A.trace(A.mul(x,y)) for y in A.basis] for x in A.basis]
    rhs=[sum(c*E.trace(E.eval(x,r)) for c,E,r in zip(counts,dest,roots))%A.M
         for x in A.basis]
    a=solve(gram,rhs,p,A.M)
    assert all(E.eval(a,r)==E.scalar(c) for c,E,r in zip(counts,dest,roots))
    h=det_char(A.mat(a),A.M)
    D=[1]
    for c in counts+[counts[-1]]:D=convolution(D,[-c,1])
    assert [x if x<=A.M//2 else x-A.M for x in h]==D
    max_val=0
    for c in set(counts):
        other=set(counts)-{c}
        d=prod(c-k for k in other);r=0
        while d%p==0:d//=p;r+=1
        q=A.basis[0]
        for k in other:q=A.mul(q,A.add(a,A.scalar(-k)))
        assert all(x%p**r==0 for x in q)
        indicator=tuple(((x//p**r)*pow(d,-1,p))%p for x in q)
        for E,z,k in zip(dest,roots,counts):
            assert tuple(x%p for x in E.eval(indicator,z))==tuple(
                x%p for x in E.scalar(int(k==c)))
        s=A.mul(indicator,indicator)
        assert all((x-y)%p==0 for x,y in zip(s,indicator))
        max_val=max(max_val,r)
    return max_val

if __name__=="__main__":
    vals=[]
    for p in (2,3,5,7):
        for c in ([p**6,p**6+p**3,p**6+2*p**3],[-p**4,p**4,0],
                  [p,p,p**5],[0,0,0]):
            vals.append(fixture(p,c))
    print(len(vals),"nonsplit étale diagrams; maximum exact nonunit valuation",
          max(vals),"; Hensel maps, trace counts, integer histogram and label indicators PASS")
