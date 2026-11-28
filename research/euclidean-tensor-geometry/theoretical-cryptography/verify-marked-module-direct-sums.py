#!/usr/bin/env python3
"""Finite independent certification: congruences/HNF vs all small endomorphisms."""
from itertools import product
from math import gcd,lcm,prod
from random import Random
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

def xgcd(a,b):
    r,s=abs(a),abs(b)
    x,y,z,w=1,0,0,1
    while s:
        q=r//s
        r,s,x,z,y,w=s,r-q*s,z,x-q*z,w,y-q*w
    return r,x if a>=0 else -x,y if b>=0 else -y

def impose(B,row,mod):
    # Exact new basis after one homogeneous congruence.
    c=[int(z) for z in Matrix([row])*B]
    if all(x%mod==0 for x in c):return B
    for j in range(1,len(row)):
        a,b=c[0],c[j]
        if not b:continue
        g,u,v=xgcd(a,b)
        x,y=B[:,0],B[:,j]
        B[:,0],B[:,j]=u*x+v*y,(-b//g)*x+(a//g)*y
        c[0],c[j]=g,0
    B[:,0]=B[:,0]*(mod//gcd(mod,c[0]))
    return hnf(B)

def congruences(ms,Ts,marks,mask=None):
    n=len(ms);s=len(marks)
    w=n*n+(s if mask is None else 1)
    for i,j in product(range(n),repeat=2):
        row=[0]*w
        row[n*i+j]=ms[j]
        yield row,ms[i]
    for T in Ts:
        for i,j in product(range(n),repeat=2):
            row=[0]*w
            for a in range(n):
                row[n*i+a]+=T[n*a+j]
                row[n*a+j]-=T[n*i+a]
            yield row,ms[i]
    for j,a in enumerate(marks):
        for i in range(n):
            row=[0]*w
            for k in range(n):
                row[n*i+k]=a[k]
            if mask is None:
                row[n*n+j]=-a[i]
            else:
                row[-1]=-a[i]*mask[j]
            yield row,ms[i]

def solve(ms,Ts,marks,mask=None):
    B=eye(len(ms)**2+(len(marks) if mask is None else 1))
    for row,mod in congruences(ms,Ts,marks,mask):
        B=impose(B,row,mod)
    if mask is None:
        return hnf(B[len(ms)**2:,:])
    if B[-1,-1]!=1:return None
    n=len(ms)
    return tuple(int(B[i,-1])%ms[i//n] for i in range(n*n))

def roots_undirected(n,edges):
    blocks=[{i} for i in range(n)]
    for i,j in edges:
        a=next(x for x in blocks if i in x)
        b=next(x for x in blocks if j in x)
        if a is not b:
            a.update(b);blocks.remove(b)
    return sorted(tuple(sorted(s)) for s in blocks)

def matmul(E,T,ms):
    n=len(ms)
    return tuple(sum(E[i*n+k]*T[k*n+j] for k in range(n))%ms[i]
                 for i,j in product(range(n),repeat=2))

def vector(E,x,ms):
    n=len(ms)
    return tuple(sum(E[i*n+j]*x[j] for j in range(n))%ms[i] for i in range(n))

def add(a,b,ms):
    return tuple((x+y)%m for x,y,m in zip(a,b,ms))

def all_endo(ms):
    return list(product(*(range(0,m,m//gcd(m,q)) for m in ms for q in ms)))

def cyclic(a,ms):
    order=lcm(*(m//gcd(m,x) for m,x in zip(ms,a)))
    return {tuple(t*x%m for x,m in zip(a,ms)):t for t in range(order)}

def exhaustive(ms,Ts,marks,Es):
    signatures=set()
    cyc=[cyclic(a,ms) for a in marks]
    for E in Es:
        if any(matmul(E,T,ms)!=matmul(T,E,ms) for T in Ts):continue
        images=[vector(E,x,ms) for x in marks]
        if all(y in C for y,C in zip(images,cyc)):
            signatures.add(tuple(C[y] for y,C in zip(images,cyc)))
    return signatures

def simultaneous(ms,Ts,marks,blocks):
    D=set(product(*(range(m) for m in ms)))
    zero=(0,)*len(ms)
    p={x:x for x in D};rem=D
    out=[]
    n=len(ms)
    for B in blocks[:-1]:
        mask=tuple(int(i in B) for i in range(len(marks)))
        E=solve(ms,Ts,marks,mask)
        assert E is not None
        f={x:p[vector(E,x,ms)] for x in rem}
        F={x:x for x in rem}
        for i in range(prod(ms).bit_length()+1):
            F={x:f[y] for x,y in F.items()}
        img=set(F.values())
        ker={x for x in rem if F[x]==zero}
        assert len(img)*len(ker)==len(rem) and img&ker=={zero}
        p0={add(x,y,ms):y for x in img for y in ker}
        assert set(p0)==rem
        p={x:p0[y] for x,y in p.items()}
        out.append(img);rem=ker
    out.append(rem)
    current={zero}
    for B,A in zip(blocks,out):
        assert all(marks[i] in A for i in B)
        assert all(vector(T,x,ms) in A for x in A for T in Ts)
        nxt={add(x,y,ms) for x in current for y in A}
        assert len(nxt)==len(current)*len(A)
        current=nxt
    assert current==D

def check(ms,Ts,marks,Es,expect=None):
    s=len(marks);H=solve(ms,Ts,marks)
    sig=exhaustive(ms,Ts,marks,Es)
    brute=Matrix(sorted(sig)).T
    orders=[len(cyclic(a,ms)) for a in marks]
    B=hnf(brute.row_join(Matrix.diag(*orders)))
    assert B==H
    U=H.inv()
    blocks=roots_undirected(s,[(i,j) for i in range(s) for j in range(i+1,s) if H[i,j]])
    blocks2=roots_undirected(s,[(i,j) for i in range(s) for j in range(i+1,s)
                  if gcd(lcm(*ms),*(int(H[i,t]-H[j,t]) for t in range(s)))>1])
    assert blocks==blocks2
    if expect is not None:assert blocks==expect
    for mask in product((0,1),repeat=s):
        fits=all(len({mask[i] for i in B})==1 for B in blocks)
        assert (mask in sig)==fits
        assert all(x.q==1 for x in U*Matrix(mask))==fits
    simultaneous(ms,Ts,marks,blocks)
    return len(sig),2**s

def main():
    rng=Random(608515)
    total=[0,0,0]
    for ms in [(2,),(6,),(2,2),(3,3),(4,2),(9,3),(25,5),(2,2,2),(4,6),(6,10)]:
        Es=all_endo(ms)
        D=list(product(*(range(m) for m in ms)))[1:]
        for _ in range(4 if len(Es)>2000 else 12):
            s=rng.randint(1,min(4,len(D)))
            Ts=tuple(rng.choice(Es) for _ in range(rng.randint(0,2)))
            q,k=check(ms,Ts,rng.sample(D,s),Es)
            total[0]+=1;total[1]+=q;total[2]+=k
    for p in (2,3,5):
        ms=(p*p,p);Es=all_endo(ms)
        check(ms,(),[(0,1),(p,1)],Es,[(0,1)])
        check(ms,(),[(p,0),(0,1)],Es,[(0,),(1,)])
        ms=(p,p);Es=all_endo(ms)
        check(ms,((0,1,0,0),),[(1,0),(0,1)],Es,[(0,1)])
        check(ms,(),[(1,0),(0,1)],Es,[(0,),(1,)])
    print("PASS exhaustive-vs-HNF instances, scalar images, masks:", *total)
    print("PASS certified nonlifting/lifting controls:",12)

if __name__ == "__main__":
    main()
