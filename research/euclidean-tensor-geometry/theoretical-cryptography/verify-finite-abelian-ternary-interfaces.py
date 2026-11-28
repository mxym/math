#!/usr/bin/env python3
"""Small exact checks of the ternary abelian interface normal form."""
from collections import Counter
from itertools import product
from math import lcm,isqrt,prod
from random import Random

def add(a,b,ms):
    return tuple((x+y)%m for x,y,m in zip(a,b,ms))

def neg(a,ms):
    return tuple(-x%m for x,m in zip(a,ms))

def sub(a,b,ms):
    return add(a,neg(b,ms),ms)

def plus(A,B,ms):
    return {add(a,b,ms) for a in A for b in B}

def subgroup(ms,gens):
    H={(0,)*len(ms)}
    for g in gens:
        prev=set(H);h=g
        while h not in prev:
            H|={add(h,x,ms) for x in prev}
            h=add(h,g,ms)
    return H

def quotient_reps(A,B,plusfun):
    U=set(A); reps=[]
    while U:
        v=min(U);reps.append(v)
        U.difference_update(plusfun(v,b) for b in B)
    return reps

def normal(ms,L,R,O):
    z=(0,)*len(ms)
    B1=L & plus(R,O,ms);B2=R & plus(L,O,ms);B0=O & plus(L,R,ms)
    X=B1&B2;Y=B1&B0;Z=B2&B0;I=X&Y&Z
    def triple(a,b,c):
        return add(a,b,ms),sub(c,a,ms),add(b,c,ms)
    p={triple(a,b,c) for a,b,c in product(X,Y,Z)}
    real={(x,y,add(x,y,ms)) for x,y in product(B1,B2) if add(x,y,ms) in B0}
    assert len(p)*len(I)==len(X)*len(Y)*len(Z)
    op=lambda a,b:add(a,b,ms)
    abc=[quotient_reps(S,I,op) for S in (X,Y,Z)]
    ts=quotient_reps(real,p,lambda a,b:tuple(op(c,d) for c,d in zip(a,b)))
    A,B,C=abc
    image1=set();image2=set();image0=set();check=set()
    for x,y,w in ts:
        p1={(a,b,u):add(x,add(add(a,b,ms),u,ms),ms)
            for a,b,u in product(A,B,I)}
        p2={(a,c,v):add(y,add(sub(c,a,ms),v,ms),ms)
            for a,c,v in product(A,C,I)}
        p0={(b,c,u):add(w,add(add(b,c,ms),u,ms),ms)
            for b,c,u in product(B,C,I)}
        for seen,P in [(image1,p1),(image2,p2),(image0,p0)]:
            assert not seen.intersection(P.values())
            assert len(set(P.values()))==len(P)
            seen.update(P.values())
        for a,b,c,u,v in product(A,B,C,I,I):
            t=p1[a,b,u],p2[a,c,v],p0[b,c,op(u,v)]
            assert t not in check
            check.add(t)
    assert check==real and (image1,image2,image0)==(B1,B2,B0)
    width=max(map(len,(B1,B2,B0)))
    assert len(ts)*len(I)*max(len(A)*len(B),len(A)*len(C),len(B)*len(C))==width
    return B1,B2,B0,I,A,B,C,ts,real

def fft_chars_mod(ms,I):
    exp=lcm(*ms);zz=1
    while True:
        q=zz*exp+1
        if q>2 and all(q%d for d in range(2,isqrt(q)+1)):break
        zz+=1
    for w in range(2,q):
        x=pow(w,(q-1)//exp,q)
        if len({pow(x,j,q) for j in range(exp)})==exp:break
    else:raise AssertionError("no root")
    I=tuple(sorted(I))
    w=tuple(exp//m for m in ms)
    cs={tuple(pow(x,sum(k*u*v for k,u,v in zip(w,a,t))%exp,q) for t in I)
        for a in product(*(range(m) for m in ms))}
    assert len(cs)==len(I)
    return q,I,cs

def fft_block_check(ms,nd,rng):
    B1,B2,B0,I,A,B,C,ts,real=nd
    f={x:rng.randrange(-20,21) for x in B1};g={x:rng.randrange(-20,21) for x in B2}
    brute=Counter()
    for x,y,z in real:brute[z]+=f[x]*g[y]
    q,I,chars=fft_chars_mod(ms,I)
    calc={}
    for x,y,w in ts:
        vals={key:0 for key in product(B,C,I)}
        for char in chars:
            fhat={(a,b):sum(f[add(x,add(add(a,b,ms),u,ms),ms)]*c for u,c in zip(I,char))%q
                  for a,b in product(A,B)}
            ghat={(a,c):sum(g[add(y,add(sub(c,a,ms),u,ms),ms)]*h for u,h in zip(I,char))%q
                  for a,c in product(A,C)}
            mm={(b,c):sum(fhat[a,b]*ghat[a,c] for a in A)%q for b,c in product(B,C)}
            for b,c in mm:
                for u,h in zip(I,char):
                    vals[b,c,u]=(vals[b,c,u]+mm[b,c]*pow(h,-1,q))%q
        for (b,c,u),v in vals.items():
            calc[add(w,add(add(b,c,ms),u,ms),ms)]=v*pow(len(I),-1,q)%q
    assert set(calc)==B0 and all(calc[z]==brute[z]%q for z in B0)
    return len(real)

def point_dp_check(ms,tables,target,rng):
    n=len(tables);zz=(0,)*len(ms)
    anchors=[min(w) for w in tables]
    hist=[{sub(k,a,ms):v for k,v in w.items()} for a,w in zip(anchors,tables)]
    for a in anchors:target=sub(target,a,ms)
    local=[subgroup(ms,w) for w in hist]
    def gather(S):
        H={zz}
        for i in S:H=plus(H,local[i],ms)
        return H
    def feasible(S):
        H=gather(S);J=gather(set(range(n))-S)
        return {x for x in H if sub(target,x,ms) in J}
    calls=0
    def dp(S):
        nonlocal calls
        calls+=1
        allowed=feasible(S)
        if len(S)==1:
            i=next(iter(S))
            return {x:hist[i].get(x,0) for x in allowed}
        S=sorted(S);rng.shuffle(S);j=rng.randrange(1,len(S))
        u,v=dp(set(S[:j])),dp(set(S[j:]))
        D={a:0 for a in allowed}
        for x,y in product(u,v):
            a=add(x,y,ms)
            if a in D:D[a]+=u[x]*v[y]
        return D
    brute=0
    for t in product(*(tuple(w) for w in hist)):
        z=zz;v=1
        for i,x in enumerate(t):z=add(z,x,ms);v*=hist[i][x]
        if z==target:brute+=v
    assert dp(set(range(n))).get(target,0)==brute
    return calls

def main():
    rng=Random(3706644);count=rels=0
    for ms in [(2,2),(3,3),(2,4),(4,6),(8,2),(3,9),(6,10)]:
        G=list(product(*(range(m) for m in ms)))
        cases=[]
        if ms==(2,2):cases.append([[(1,0)],[(0,1)],[(1,1)]])
        if ms==(4,6):cases.append([[(1,0)],[(1,0),(0,3)],[(2,0),(0,3)]])
        for _ in range(25):
            cases.append([rng.sample(G,rng.randrange(0,3)) for _ in range(3)])
        for gs in cases:
            nd=normal(ms,*(subgroup(ms,sub) for sub in gs))
            rels+=fft_block_check(ms,nd,rng);count+=1
    calls=0
    for _ in range(144):
        ms=rng.choice([(2,3),(2,4),(3,4),(6,5)])
        G=list(product(*(range(m) for m in ms)))
        tables=[{x:rng.randrange(1,9) for x in rng.sample(G,rng.randrange(1,5))}
                for j in range(rng.randrange(2,7))]
        calls+=point_dp_check(ms,tables,rng.choice(G),rng)
    # Pure square MM instance: J12, J10, J20 are independent and I,T trivial.
    ms=(3,3,3)
    e=[(1,0,0),(0,1,0),(0,0,1)]
    nd=normal(ms,subgroup(ms,e[:2]),subgroup(ms,e[::2]),subgroup(ms,e[1:]))
    assert tuple(map(len,nd[3:]))==(1,3,3,3,1,27)
    print("PASS local normal forms / relation terms:",count,rels)
    print("PASS forward synthetic DP cases / checked nodes:",144,calls)
    print("PASS embedded 3-by-3 square multiplication shell")

if __name__=="__main__":
    main()
