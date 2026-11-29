#!/usr/bin/env python3
"""A non-pattern normal quotient, nonsplit flags, and adaptive component widths."""
from itertools import product
from collections import Counter

def add(U,V,q):
    return tuple(tuple((x+y)%q for x,y in zip(a,b)) for a,b in zip(U,V))

def neg(U,q):return tuple(tuple(-x%q for x in a) for a in U)

def mm(U,V,q):
    return tuple(tuple(sum(a*b for a,b in zip(u,v))%q for v in zip(*V)) for u in U)

def comm(U,V,q):return add(mm(U,V,q),neg(mm(V,U,q),q),q)

def quot(U,q):
    return tuple(z for r in (0,2) for c in (0,2)
                 for z in (U[r][c+1],U[r+1][c],(U[r+1][c+1]-U[r][c])%q))

def lift(z):
    X=[[0]*4 for i in range(4)]
    j=0
    for r in (0,2):
        for c in (0,2):
            X[r][c+1],X[r+1][c],X[r+1][c+1]=z[j:j+3];j+=3
    return tuple(map(tuple,X))

def rank(M,q):
    M=list(map(list,M))
    k=0
    for j in range(len(M[0])):
        i=next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is None: continue
        M[i],M[k]=M[k],M[i]
        c=pow(M[k][j],-1,q)
        for i in range(k+1,len(M)):
            v=M[i][j]*c
            M[i]=[(x-v*y)%q for x,y in zip(M[i],M[k])]
        k+=1
    return k

def tensor_test():
    X0=((0,0,1,0),(0,0,0,1),(0,0,0,0),(0,0,0,0))
    u=list(lift(tuple(int(i==j) for i in range(12))) for j in range(12))
    hist=None
    for q in (2,3,5,7):
        B=tuple(quot(comm(U,X0,q),q) for U in u)
        D=tuple(quot(add(mm(U,X0,q),mm(X0,U,q),q),q) for U in u)
        assert rank(B,q)==rank(D,q)==6
        for z in B: assert quot(add(mm(lift(z),X0,q),mm(X0,lift(z),q),q),q)==(0,)*12
        if q==2:
            bits=[sum(a<<j for j,a in enumerate(z)) for z in B]
            hist=Counter({0:1})
            for c in bits:
                hist2=hist.copy()
                for z,num in hist.items():hist2[z^c]+=num
                hist=hist2
    assert len(hist)==64 and set(hist.values())=={64}
    k=0;fixed=0;totalcosets=0
    for z in product((0,1),repeat=16):
        H=tuple(tuple(z[4*i+j] for j in range(4)) for i in range(4))
        # This is the exact deformation test since 4 is zero.
        T=add(mm(H,X0,2),mm(X0,H,2),2)
        if any(a for row in T for a in row):continue
        k+=1
        b=sum(a<<j for j,a in enumerate(quot(H,2)))
        assert hist[b]==64
        fixed+=b==0
        totalcosets+=hist[b]
    assert (k,fixed,totalcosets)==(256,4,16384)
    print("Non-pattern tensor slice (four residue fields), raw Z/4 lifts / P lifts / stable cosets:",k,fixed,totalcosets)

def nonsplit():
    panels=[]
    for q,L in ((2,2),(2,3),(3,2)):
        Q=q**L;choices=[range(x,Q,q) for x in (1,0,0,0)]
        E=[T for a,b,c,d in product(*choices) if mm((T:=((a,b),(c,d))),T,Q)==T]
        choices=[range(x,Q,q) for x in (0,1,0,0)]
        X=[((a,b),(c,d)) for a,b,c,d in product(*choices)]
        count=up=0
        for e in E:
            for x in X:
                if mm(e,x,Q)!=x or mm(x,e,Q)!=((0,0),(0,0)):continue
                count+=1
                up+=e[1][0]==x[1][0]==0
                def on_line(T,s):return (T[1][0]+T[1][1]*s-s*(T[0][0]+T[0][1]*s))%Q==0
                assert sum(on_line(e,s) and on_line(x,s) for s in range(0,Q,q))==1
        assert count==up*(Q//q)
        panels.append((q,L,count,up))
    print("Nonsplit residue A2 arrow / upper-rank flag charts:",panels)

def width():
    n=4; ar=tuple((i,j) for i in range(n) for j in range(n) if i!=j)
    supports=[]
    for k in range(1,n+1):
        for col in product(range(k),repeat=n):
            if len(set(col))<k:continue
            support=sum((col[i]<=col[j])<<t for t,(i,j) in enumerate(ar))
            width=max(col.count(j) for j in range(k))
            supports.append((support,width))
    nc=0
    for bits in range(1<<len(ar)):
        reach=[[i==j for j in range(n)] for i in range(n)]
        for t,(i,j) in enumerate(ar):reach[i][j]=bool(bits>>t&1)
        for k in range(n):
            for i in range(n):
                for j in range(n):reach[i][j]|=reach[i][k]&reach[k][j]
        scc=max(sum(reach[i][j] and reach[j][i] for j in range(n)) for i in range(n))
        assert scc==min(k for m,k in supports if bits&m==bits)
        nc+=scc>1
    print("First-order adaptive support masks / with genuine cycles:",1<<len(ar),nc)

if __name__=="__main__":
    tensor_test()
    nonsplit()
    width()
