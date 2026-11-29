#!/usr/bin/env python3
"""Exact finite-field tests of the trace-crossing identity and Witt defect."""
from random import Random
from itertools import combinations, product

rng=Random(77952519)

def tables(e):
    q=1<<e
    f={1:3,2:7,3:11}[e]
    def mul(a,b):
        t=0
        while b:
            if b&1:t^=a
            a<<=1
            if a&q:a^=f
            b>>=1
        return t
    m=[[mul(a,b) for b in range(q)] for a in range(q)]
    inv=[0]+[m[a].index(1) for a in range(1,q)]
    root=[0]*q
    for a in range(q):root[m[a][a]]=a
    return q,m,inv,root

def addmul(a,b,c,m):
    return [x^m[c][y] for x,y in zip(a,b)]

def null_edges(P,L,E,e):
    q,m,inv,root=tables(e)
    d=len(P[0])
    n=d*(len(P)+len(L))
    pivot={}
    kernel=[]
    for t,(i,j) in enumerate(E):
        a=[0]*n
        a[d*i:d*(i+1)]=L[j]
        a[d*(len(P)+j):d*(len(P)+j+1)]=P[i]
        b=[0]*len(E)
        b[t]=1
        for z in range(n):
            if not a[z]:continue
            if z in pivot:
                u,v=pivot[z]
                a,b=addmul(a,u,a[z],m),addmul(b,v,a[z],m)
            else:
                h=inv[a[z]]
                pivot[z]=([m[h][x] for x in a],[m[h][x] for x in b])
                break
        else:
            kernel.append(b)
    return kernel

def xor(A):
    a=0
    for v in A:a^=v
    return a

def check(P,L,E,s,e):
    q,m,inv,root=tables(e)
    d=len(P[0])
    np,nl=len(P),len(L)
    D=[[xor(m[a][b] for a,b in zip(p,l)) for l in L] for p in P]
    V=[[0]*d for _ in P];W=[[0]*d for _ in L]
    delta=0
    for k,(i,j) in enumerate(E):
        assert D[i][j]==0
        V[i]=addmul(V[i],L[j],s[k],m)
        W[j]=addmul(W[j],P[i],s[k],m)
        xa=[m[a][b] for a,b in zip(P[i],L[j])]
        # Addition of Teichmueller components in length-two Witt coordinates.
        first=second=0
        for x in xa:
            second^=m[first][x]
            first^=x
        assert not first
        delta^=m[s[k]][root[second]]
    assert all(not any(x) for x in V+W)
    known=m[delta][delta]
    for mode in range(3):
        order1=list(range(np))
        order2=list(range(nl))
        if mode:
            rng.shuffle(order1);rng.shuffle(order2)
        c=0
        for k,(i,j) in enumerate(E):
            if not s[k]:continue
            for h in range(k):
                a,b=E[h]
                if not s[h] or a==i or b==j:continue
                if (order1[i]<order1[a])==(order2[j]<order2[b]):continue
                c^=m[m[s[k]][s[h]]][m[D[i][b]][D[a][j]]]
        assert c==known
    return delta

def rand_vec(d,q):
    v=[0]*d
    while not any(v):v=rng.choices(range(q),k=d)
    return v

def random_panels():
    obstructions=checks=panels=0
    for e,d in product((1,2,3),(2,3,4,5)):
        q,m,inv,root=tables(e)
        for t in range(12):
            N=d+5
            if t%2:
                def rv():
                    b=rand_vec(d,2);a=rng.randrange(1,q)
                    return [m[a][x] for x in b]
            else:
                def rv():return rand_vec(d,q)
            P,L=[rv() for _ in range(N)],[rv() for _ in range(N)]
            plant=d>=3 and t%4==0
            if plant:
                aa=[rng.randrange(1,q) for _ in range(7)]
                bb=[rng.randrange(1,q) for _ in range(7)]
                base=[[(a>>j)&1 for j in range(3)]+[0]*(d-3) for a in range(1,8)]
                P[:7]=[[m[a][x] for x in v] for a,v in zip(aa,base)]
                L[:7]=[[m[b][x] for x in v] for b,v in zip(bb,base)]
            E=[(i,j) for i in range(N) for j in range(N)
                if not xor(m[a][b] for a,b in zip(P[i],L[j])) and ((plant and i<7 and j<7) or rng.randrange(5))]
            basis=null_edges(P,L,E,e)
            for mode in range(3):
                s=[0]*len(E)
                if plant and mode==0:
                    s=[inv[m[aa[i]][bb[j]]] if i<7 and j<7 else 0 for i,j in E]
                else:
                    for v in basis:s=addmul(s,v,rng.randrange(q),m)
                obstructions+=bool(check(P,L,E,s,e))
                checks+=1
            panels+=1
    return panels,checks,obstructions

def examples():
    P=[[(a>>j)&1 for j in range(3)] for a in range(1,8)]
    E=[(i,j) for i in range(7) for j in range(7)
        if xor(a*b for a,b in zip(P[i],P[j]))==0]
    assert len(E)==21 and check(P,P,E,[1]*len(E),1)==1
    e=3
    q,m,inv,root=tables(e)
    u=[1]
    for _ in range(6):u.append(m[2][u[-1]])
    P=[[1,u[i],u[3*i%7]] for i in range(7)]*2
    stars=[[i,7+i,7+(i+1)%7] for i in range(7)]+[[7+i,(i+1)%7,(i+3)%7] for i in range(7)]
    L=[]
    for S in stars:
        choices=[v for v in product(range(q),repeat=3) if any(v)
                 and all(not xor(m[a][b] for a,b in zip(v,P[i])) for i in S)]
        assert len(choices)==q-1
        L.append(choices[0])
    E=[(i,j) for j,S in enumerate(stars) for i in S]
    basis=null_edges(P,L,E,e)
    defects=[check(P,L,E,s,e) for s in basis]
    assert any(defects)
    return 21,len(E),len(basis),xor(defects)

if __name__=="__main__":
    print("random panels / balanced stresses / nonzero arithmetic obstructions:",*random_panels())
    print("binary Fano edges / GF(8) edges / stress dimension / nonzero aggregate:",*examples())
    print("PASS exact weighted inversion and Witt defect")
