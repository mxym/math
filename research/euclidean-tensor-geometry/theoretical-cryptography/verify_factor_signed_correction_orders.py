#!/usr/bin/env python3
"""Reproduce signed correction orders and certified residuals."""
from collections import defaultdict
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import span
from verify_factor_signed_cut_compression import (
    Node, apply, bits, ceil_sqrt, combine, merged_map, norm_upper, par, sign,
)

if not __debug__:
    raise RuntimeError("Run without -O.")

def add(*tables):
    z=defaultdict(int)
    for table in tables:
        for k,v in table.items():
            z[k]+=v
    return {k:v for k,v in z.items() if v}

def clip(A,cap):
    if not cap or len(A)<=cap:
        return A,{}
    keep=set(sorted(A,key=lambda k:(-abs(A[k]),k))[:cap])
    return {k:v for k,v in A.items() if k in keep},{k:v for k,v in A.items() if k not in keep}

def eval_tree(n,p,blocks,A,B,local,base_cap,degree,coefficient_cap=0):
    q=[]
    produced=0
    for i,S in enumerate(blocks):
        L=Node(n,p,S,A,B)
        tab=defaultdict(int)
        for x in span(list(bits(S))):
            if L.feas(x):
                k=L.key(x)
                q_inside=sum((B[j]&x&~((1<<(j+1))-1)).bit_count() for j in range(n) if x>>j&1)
                tab[k]+=sign(local(i,x)^L.gauge(x,k)^q_inside)
        small,D=clip({x:v for x,v in tab.items() if v},base_cap)
        Amaj=[0,norm_upper(D)]
        W=[small]
        er=[0]
        for j in range(1,degree+1):
            w,d=clip(D if j==1 else {},coefficient_cap)
            W.append(w)
            er.append(norm_upper(d))
        q.append((L,W,er,Amaj,norm_upper(D)))
    while len(q)>1:
        nxt=[]
        for i in range(0,len(q),2):
            if i+1==len(q):
                nxt.append(q[i]);continue
            U,V=q[i:i+2]
            L=Node(n,p,U[0].S|V[0].S,A,B)
            M,fib=merged_map(U[0],V[0],L)
            k=ceil_sqrt(fib)
            w=M
            A1,A2=U[3],V[3]
            norm1,norm2=norm_upper(U[1][0]),norm_upper(V[1][0])
            raw=combine(M,U[1][0],V[1][0])
            small,D=clip(raw,base_cap)
            Amaj=[0]*(len(A1)+len(A2)-1)
            Amaj[1]=norm_upper(D)
            for a,v in enumerate(A1):
                Amaj[a]+=k*v*norm2
            for b,v in enumerate(A2):
                Amaj[b]+=k*v*norm1
            for a,u in enumerate(A1):
                for b,v in enumerate(A2):
                    Amaj[a+b]+=k*u*v
            old=norm_upper(D)+k*(U[4]*norm2+V[4]*norm1+U[4]*V[4])
            E=[0]
            W=[small]
            for j in range(1,degree+1):
                table=add(D if j==1 else {},*(combine(M,U[1][h],V[1][j-h])
                                                  for h in range(j+1)))
                small,discard=clip(table,coefficient_cap)
                err=norm_upper(discard)
                for h in range(j+1):
                    e1,e2=U[2][h],V[2][j-h]
                    err+=k*(e1*norm_upper(V[1][j-h])+e2*norm_upper(U[1][h])+e1*e2)
                W.append(small)
                E.append(err)
                produced+=len(table)
                if j<len(Amaj):
                    Amaj[j]=min(Amaj[j],norm_upper(small)+err)
            nxt.append((L,W,E,Amaj,old))
        q=nxt
    L,W,E,Amaj,old=q[0]
    assert L.k==0
    return [row.get(0,0) for row in W],sum(Amaj[degree+1:])+sum(E),old,produced

def direct(n,blocks,A,B,local):
    Q=[b|(1<<i) for i,r in enumerate(B) for b in bits(r) if b>1<<i]
    return sum(sign(sum(local(j,x&S) for j,S in enumerate(blocks))+
                    sum((x&t)==t for t in Q))
                   for x in range(1<<n) if apply(A,x)==0)

def regress():
    n=2
    p=0
    A=[0,0]
    B=[2,1]
    blocks=[1,2]
    local=lambda j,x:x if not j else 0
    coeff,err,old,cost=eval_tree(n,p,blocks,A,B,local,1,2)
    assert coeff==[1,0,1] and err==0 and old>0
    assert sum(coeff)==direct(n,blocks,A,B,local)
    # Retain the full right child when testing just the left dropped row.
    # Width-one H word, left error direction is orthogonal to full right.
    # The exact one-hole extension follows by replacing the local input
    # tables explicitly, independent of the automatic top-k schedule.
    U=Node(n,p,1,A,B)
    V=Node(n,p,2,A,B)
    W=Node(n,p,3,A,B)
    M,_=merged_map(U,V,W)
    assert combine(M,{0:1},{0:1,1:1})=={0:2}
    assert combine(M,{1:-1},{0:1,1:1})=={}

def random_cases():
    rng=Random(335)
    improved=nonzero=0
    check=0
    for _ in range(100):
        n=rng.randrange(4,14)
        p=rng.randrange(5)
        A=[rng.randrange(1<<p) for i in range(n)]
        B=[0]*n
        for u,v in combinations(range(n),2):
            if rng.randrange(2):
                B[u]^=1<<v
                B[v]^=1<<u
        blocks=[sum(1<<j for j in range(i,min(n,i+3))) for i in range(0,n,3)]
        local_tables=[{x:rng.randrange(2) for x in span(list(bits(S)))} for S in blocks]
        local=lambda j,x:local_tables[j][x]
        cap=rng.randrange(1,4)
        ans=direct(n,blocks,A,B,local)
        for order in (0,1,2,len(blocks)):
            coeff,err,old,cost=eval_tree(n,p,blocks,A,B,local,cap,order)
            assert abs(sum(coeff)-ans)<=err
            assert abs(coeff[0]-ans)<=old
            improved+=err<old
            nonzero+=bool(sum(abs(v) for v in coeff[1:]))
            if order==len(blocks):
                assert sum(coeff)==ans and err==0
            check+=1
            if order:
                coeff2,e2,_,_=eval_tree(n,p,blocks,A,B,local,cap,order,coefficient_cap=2)
                assert abs(sum(coeff2)-ans)<=e2
                check+=1
    return check,improved,nonzero

def main():
    regress()
    c,i,n=random_cases()
    print("PASS",c,"certificates;",i,"strictly decreased bounds;",n,
          "nonzero signed corrections; one-hole and two-hole regressions")
if __name__=="__main__":
    main()
