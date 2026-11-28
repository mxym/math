#!/usr/bin/env python3
"""Exact checks of the short/long Pauli loop decomposition."""
from fractions import Fraction as Q
from random import Random
import verify_factor_pauli_return_walks as C

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z,O=C.Z,C.ONE

def basis(E):
    P={};B=[]
    for i,e in enumerate(E):
        v=C.countmask(e);s=1<<i
        while v:
            k=v.bit_length()
            if k not in P:P[k]=v,s;break
            u,t=P[k];v^=u;s^=t
        if not v:B.append(s)
    return B

def even(E):
    A=[0]
    for b in basis(E):A.extend([a^b for a in A])
    return A

def union_v(E,S):
    r=0
    for i in S:r|=C.countmask(E[i])
    return r

def xphase(E,S,T):
    p=0
    for i in S:
        for j in T:
            a,b=sorted((i,j))
            p^=(E[a][2]&C.countmask(E[b])).bit_count()%2
    return p

def is_short_local(E,b):
    for S in even(E):
        I=C.indices(len(E),S)
        if not 1<=len(I)<=b or len(C.components(E,I))!=1:continue
        w=union_v(E,I)
        remain=[j for j,g in enumerate(E) if not w&C.countmask(g)]
        for marg in basis([E[j] for j in remain]):
            T=[remain[i] for i in C.indices(len(remain),marg)]
            if xphase(E,I,T):return False,I,T
    return True,None,None

def polys(E,b,k):
    allp=[Z]*(k+1);short=[Z]*(k+1)
    for s in even(E):
        n=s.bit_count()
        if n>k:continue
        S=C.indices(len(E),s)
        val=C.term(E,S)
        allp[n]=C.add(allp[n],val)
        if all(len(a)<=b for a in C.components(E,S)):
            short[n]=C.add(short[n],val)
    return allp,short

def qseries(v,w):
    assert w[0]==O
    out=[]
    for j,x in enumerate(v):
        for i in range(j):x=C.add(x,C.scale(C.mul(out[i],w[j-i]),-1))
        out.append(x)
    return out

def ratio_by_long(E,b,k):
    A,B=polys(E,b,k)
    ref=qseries(A,B)
    out=[Z]*(k+1)
    for s in even(E):
        z=s.bit_count()
        if z>k:continue
        S=C.indices(len(E),s)
        if any(len(a)<=b for a in C.components(E,S)):continue
        vv=union_v(E,S)
        E1=[e for e in E if not C.countmask(e)&vv]
        q=qseries(polys(E1,b,k)[1],B)
        a=C.term(E,S)
        for j in range(k-z+1):out[z+j]=C.add(out[z+j],C.mul(a,q[j]))
    assert out==ref
    return ref,A,B

def tail(E,b,R,alpha,n):
    R0=(R+1)/2
    assert C.certificate(E,R,alpha)[0]
    acc=Q(0);count=0
    for s in even(E):
        x=s.bit_count()
        if x<=b: continue
        S=C.indices(len(E),s)
        if len(C.components(E,S))!=1:continue
        vv=union_v(E,S)
        q=(1-alpha)**(-vv.bit_count())
        for i in S:q*=R0*abs(E[i][4])
        acc+=q;count+=1
    lim=n*alpha/(1-alpha)*(R0/R)**(b+1)
    assert acc<=lim
    return lim,count

def main():
    rng=Random(91844);R=Q(3,2);alpha=Q(1,8)
    trials=0;longs=0
    for j in range(64):
        n=4+j%4
        E0=[(a,b) for a in range(n) for b in range(a+1,n) if rng.randrange(3)==0][:10]
        E=C.ordered_gates(E0,rng)
        b=1+j%5
        assert is_short_local(E,b)[0]
        ratio_by_long(E,b,min(len(E),8))
        lim,cnt=tail(E,b,R,alpha,n);longs+=cnt
        trials+=1
    # Two long even components have a nonzero crossed phase. A triangle
    # shares one vertex with the first long cycle, so its exclusion from
    # the short residual has to be retained, not simply factored out.
    t=Q(1,20);g=12;R=Q(3);alpha=Q(1,10);n=2*g+2
    short_edges=[(0,2*g),(2*g,2*g+1),(2*g+1,0)]
    ring1=[(i,(i+1)%g) for i in range(g)]
    ring2=[(g+i,g+(i+1)%g) for i in range(g)]
    E=[(*ring2[0],0,0,t),(*ring1[0],1<<g,0,t)]
    E += [(a,b,0,0,t) for a,b in ring1[1:]+ring2[1:]+short_edges]
    # Positive local bridge weight; no even subset can select it.
    E.append((1,g+1,0,0,t))
    b=(n+len(E)).bit_length()
    while n*alpha/(1-alpha)*((R+1)/(2*R))**(b+1)>Q(1,8):b+=1
    assert 3<=b<g and is_short_local(E,b)[0]
    ok,S,T=is_short_local(E,g)
    assert not ok and C.term(E,sorted(S+T))!=C.mul(C.term(E,S),C.term(E,T))
    p,v,z=ratio_by_long(E,b,len(E))
    assert z[3]!=Z and v[2*g]!=Z
    assert tail(E,b,R,alpha,n)[0]<=Q(1,8)
    # Show coupled vs uncoupled exact Taylor coefficients are different,
    # even though both pass all short tests and have the same walk matrix.
    F=E[:];F[1]=(*F[1][:2],0,*F[1][3:])
    q,_,_=ratio_by_long(F,b,len(F))
    assert p[2*g]!=q[2*g] and p[:2*g]==q[:2*g]
    print("PASS",{"random_quotients":trials,"long_components":longs,
                  "nonfactorable_cycles":2,"strict_cutoff":b,"mixed_short_and_long":True})

if __name__=="__main__":
    main()
