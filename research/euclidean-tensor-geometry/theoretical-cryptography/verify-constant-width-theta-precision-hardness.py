#!/usr/bin/env python3
"""Generated finite checks of the known-form shell reduction and precision margin."""
from collections import Counter
from itertools import product
from random import Random
from fractions import Fraction
from decimal import Decimal, localcontext

def make(bs,T):
    n=len(bs);H=2*n+1;K=H+1
    z=("z",);rows=[(n+1,{z:1})];main=[];side=[];p=[]
    x=[("x",i) for i in range(n)]
    s=[("s",i) for i in range(n)]
    for i,b in enumerate(bs):
        dig=[int(t) for t in bin(b)[2:]]
        u=[("u",i,j) for j in range(len(dig))]
        rows.append((1,{x[i]:2,z:-1}))
        local=[]
        for j,bit in enumerate(dig):
            v={u[j]:1,x[i]:-bit}
            if j:v[u[j-1]]=-2
            rows.append((K,v))
            bcur={u[j],x[i]}
            if j:bcur.add(u[j-1])
            local.append(bcur)
            p.append(bcur | {z} | ({s[i-1]} if i else set()))
        local[-1].add(z)
        side.append(local)
        rows.append((K,{s[i]:1,u[-1]:-1,**({s[i-1]:-1} if i else {})}))
        bcur={z,s[i],u[-1]}|({s[i-1]} if i else set())
        main.append(bcur)
        p.append(bcur)
    dig=[int(t) for t in bin(T)[2:]]
    R=[("r",j) for j in range(len(dig))]
    ta=[]
    for j,bit in enumerate(dig):
        v={R[j]:1,z:-bit}
        if j:v[R[j-1]]=-2
        rows.append((K,v));ta.append(set(v))
        p.append(set(v)|{s[-1]})
    rows.append((K,{s[-1]:1,R[-1]:-1}))
    last={z,s[-1],R[-1]};p.append(last)
    bags=main+[last];edges=[(i,i+1) for i in range(n)]
    for i,local in enumerate(side+[ta]):
        loc=len(bags)
        bags.extend(local)
        edges.extend((j,j+1) for j in range(loc,loc+len(local)-1))
        edges.append((i,loc+len(local)-1))
    return H,rows,x,s,R,bags,edges,p

def validate_bags(rows,bags,edges,w):
    assert max(map(len,bags))<=w+1
    assert len(edges)==len(bags)-1
    assert all(any({q for q,v in R.items() if v}<=B for B in bags)
               for a,R in rows)
    for v in set.union(*bags):
        mark={i for i,B in enumerate(bags) if v in B}
        S={min(mark)}
        while True:
            SS=S|{j for i,j in edges if i in S and j in mark}|{
                i for i,j in edges if j in S and i in mark}
            if S==SS:break
            S=SS
        assert S==mark

def lift(bs,T,a,z):
    out={("z",):z};s=0
    for i,b in enumerate(bs):
        out["x",i]=a[i];u=0
        for j,bit in enumerate(bin(b)[2:]):
            u=2*u+int(bit)*a[i];out["u",i,j]=u
        s+=u;out["s",i]=s
    u=0
    for j,bit in enumerate(bin(T)[2:]):
        u=2*u+int(bit)*z;out["r",j]=u
    return out

def read_shell(bs,T,ret_count=False):
    H,rows,x,s,R,bags,edges,p=make(bs,T)
    validate_bags(rows,bags,edges,3)
    validate_bags(rows,p,[(i,i+1) for i in range(len(p)-1)],4)
    assert max(abs(v) for _,R in rows for v in R.values())<=2
    actual=Counter()
    for z in (-1,0,1):
        ranges=[(-1,0) if z==-1 else (0,1) if z==1 else tuple(
            j for j in range(-H,H+1) if 4*j*j<=H)]*len(bs)
        for a in product(*ranges):
            cost=(len(bs)+1)*z*z+sum((2*f-z)**2 for f in a)
            if cost>H:continue
            b=lift(bs,T,a,z)
            q=sum(c*sum(a*b[k] for k,a in row.items())**2 for c,row in rows)
            agree=sum(w*f for w,f in zip(bs,a))==T*z
            assert (q==cost)==agree and (q<=H)==agree
            if agree:actual[q]+=1
    wanted=sum(sum(x*w for x,w in zip(e,bs))==T for e in product((0,1),repeat=len(bs)))
    assert actual[H]==2*wanted and actual[0]==1
    return H,sum(actual.values()),len(rows),actual

def precision_check(Q,kmax,terms,numerical):
    r=Q;C=(2*kmax+3)**r
    A=8+r*(1+(2*kmax+2).bit_length())
    u=Fraction(2**r,2**A)
    assert C*u/(1-u)<Fraction(1,128)
    if not numerical:return
    P=2*A*kmax+12
    # A numerical smoke test, not part of any proof: prepend lower shells and
    # inject a fake unseen higher shell at the maximum allowed coefficient.
    with localcontext() as ctx:
        ctx.prec=P+Q*(2*kmax+3).bit_length()+40
        gap=Decimal(-A).exp()
        ff=sum(Decimal(terms[k])*gap**k for k in range(kmax+1))
        ff+=Decimal(C*2**r)*gap**(kmax+1)
        ff+=Decimal(2)**(-P)
        for k in range(kmax+1):
            x=int((ff/gap**k+Decimal(".5")).to_integral_value(rounding="ROUND_FLOOR"))
            assert x==terms[k]
            ff-=x*gap**k

def main():
    rng=Random(550385);s=nodes=tot=0
    for _ in range(160):
        n=rng.randrange(1,7)
        bs=[rng.randrange(1,25) for _ in range(n)]
        T=rng.randrange(0,sum(bs)+2)
        H,L,J,terms=read_shell(bs,T)
        precision_check(J,H,terms,tot<8)
        s+=L;nodes+=J;tot+=1
    H,L,J,terms=read_shell([1<<77,1<<84,7],(1<<77)+7)
    assert terms[H]==2
    print("PASS checked subset instances / low-energy vectors / local rows:",tot,s,nodes)
    print("PASS 85-bit weights compiled using only constant-size local coefficients")

if __name__=="__main__":
    main()
