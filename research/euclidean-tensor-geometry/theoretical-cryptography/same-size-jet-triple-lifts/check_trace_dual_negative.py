#!/usr/bin/env python3
"""Exact De Clercq p=3 site replay and same-size trace-dual jet certificate."""
from itertools import product
from collections import defaultdict

P = 3
G = ((1, 0, 2, 1, 2), (1, 1, 2, 2, 0), (0, 2, 2, 2, 1))
TOP = ((3, 6, 3), (4, 4, 4), (5, 5, 2))
LOW = ((2, 0, 2), (2, 3, -1), (3, 1, 0), (1, 2, 1), (0, 4, 0))
E = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

def le(a,b):
    return all(x <= y for x,y in zip(a,b))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def accum(a,k,z,mod=P):
    z += a.get(k,0)
    if mod:
        z %= mod
    if z:
        a[k]=z
    elif k in a:
        del a[k]

def add_scaled(a,b,z,mod=P):
    for k,v in b.items():
        accum(a,k,z*v,mod)

def eliminate(row, basis):
    path={}
    while row:
        i=max(row)
        if i not in basis:
            return row,path
        b, w=basis[i]
        q=row[i]
        add_scaled(row,b,-q)
        add_scaled(path,w,q)
    return row,path

def mats():
    ranges=[range(min(s[j] for s in LOW),max(s[j] for s in TOP)+1) for j in range(3)]
    bs={}
    weights=[]
    for w in product(*ranges):
        I=[i for i,v in enumerate(TOP) if le(w,v)]
        J=[j for j,v in enumerate(LOW) if le(v,w)]
        piv={}
        for j in J:
            row,_=eliminate({i:G[i][j] for i in I if G[i][j]},piv)
            if row:
                k=max(row)
                z=pow(row[k],-1,P)
                piv[k]=({a:z*v%P for a,v in row.items()},{len(weights):1})
                weights.append(w)
        if piv:
            bs[w]=(I,piv)
    out=[{} for _ in range(3)]
    for w,(_,piv) in bs.items():
        for i in range(3):
            u=add(w,E[i])
            if u not in bs:
                continue
            I, target=bs[u]
            for row,idx in piv.values():
                j=next(iter(idx))
                rest,path=eliminate({a:row[a] for a in I if a in row},target)
                assert not rest
                for k,v in path.items():
                    out[i][k,j]=v
    return weights,out

def adjacency(M):
    row,col=defaultdict(dict),defaultdict(dict)
    for (i,j),v in M.items():
        row[i][j]=v
        col[j][i]=v
    return row,col

def mul(A,B,mod=P):
    b,_=adjacency(B)
    out={}
    for (i,j),a in A.items():
        for k,z in b[j].items():
            accum(out,(i,k),a*z,mod)
    return out

def comm(A,B,mod=P):
    out=mul(A,B,mod)
    add_scaled(out,mul(B,A,mod),-1,mod)
    return out

def pair(A,B,mod=P):
    return sum(a*B.get((j,i),0) for (i,j),a in A.items())%mod

def rows(M,S,pairs):
    by_w=defaultdict(list)
    for i,w in enumerate(S):
        by_w[w].append(i)
    lookup={}
    nvars=0
    for i,X in enumerate(M):
        for b,w in enumerate(S):
            for a in by_w[add(w,E[i])]:
                lookup[i,a,b]=nvars
                nvars+=1
    rs,cs=zip(*(adjacency(X) for X in M))
    out=[]
    for i,j in pairs:
        D=comm(M[i],M[j],0)
        assert all(v%P==0 for v in D.values())
        for b,w in enumerate(S):
            for a in by_w[add(w,add(E[i],E[j]))]:
                lhs={}
                for k,q in cs[j][b].items():
                    accum(lhs,lookup[i,a,k],q)
                for k,q in rs[j][a].items():
                    accum(lhs,lookup[i,k,b],-q)
                for k,q in rs[i][a].items():
                    accum(lhs,lookup[j,k,b],q)
                for k,q in cs[i][b].items():
                    accum(lhs,lookup[j,a,k],-q)
                out.append(((i,j,a,b),lhs,(-D.get((a,b),0)//P)%P))
    return lookup,out

def solve(rows):
    piv={}
    for i,(_,a,b) in enumerate(rows):
        aa, path=eliminate(a.copy(),piv)
        bb=(b-sum(v*rows[j][2] for j,v in path.items()))%P
        add_scaled(path,{i:1},-1)
        if not aa:
            if bb:
                return None,{j:-v%P for j,v in path.items()},bb
            continue
        m=max(aa)
        z=pow(aa[m],-1,P)
        piv[m]=({j:z*v%P for j,v in aa.items()},{j:-z*v%P for j,v in path.items()})
    x={}
    for m,(a,path) in sorted(piv.items()):
        x[m]=(sum(v*rows[j][2] for j,v in path.items())-sum(v*x.get(j,0) for j,v in a.items() if j!=m))%P
    assert all(sum(v*x.get(j,0) for j,v in a.items())%P==b for _,a,b in rows)
    return x,None,0

def check():
    S,M=mats()
    assert len(S)==190
    A,B,C=M
    lookup,R=rows(M,S,((0,1),(1,2),(2,0)))
    x,cert,bad=solve(R)
    assert x is None and cert and bad
    Equation={}
    rhs=0
    Test={(0,1):{},(1,2):{},(2,0):{}}
    for i,v in cert.items():
        (u,w,a,b),lin,y=R[i]
        add_scaled(Equation,lin,v)
        rhs=(rhs+v*y)%P
        accum(Test[u,w],(b,a),v)
    assert Equation=={} and rhs==bad
    W,U,V=(Test[0,1],Test[1,2],Test[2,0])
    for X,Y,X1,Y1 in ((A,B,U,V),(B,C,V,W),(C,A,W,U)):
        check=comm(X1,Y)
        add_scaled(check,comm(X,Y1),1)
        assert not check
    L,R0=rows((A,B),S,((0,1),))
    x,test,bad0=solve(R0)
    assert x is not None and test is None and bad0==0
    AA,BB=A.copy(),B.copy()
    for (i,a,b),j in L.items():
        accum((AA,BB)[i],(a,b),P*x.get(j,0),P*P)
    assert not comm(AA,BB,P*P)
    D=comm(U,BB,0)
    add_scaled(D,comm(AA,V,0),1,0)
    assert all(v%P==0 for v in D.values())
    delta=pair(C,{k:v//P for k,v in D.items()})
    assert delta and delta==(-rhs)%P
    print("placed size / correction columns / equations / obstruction terms:",len(S),len(lookup),len(R),len(cert))
    print("same-size nonliftable first jet / tester delta:",len(S),delta)
    print("PASS exact trace-dual negative fixture")

if __name__=="__main__":
    check()
