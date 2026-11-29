#!/usr/bin/env python3
"""Verify exact Pauli phases and block-center reduction of Gaussian readouts."""
from fractions import Fraction as Q
from itertools import combinations,product
from random import Random
from verify_factor_gaussian_covariance_tree_reconstruction import pf
from verify_factor_gaussian_covariance_expansion import cov_state,contrasts
from verify_factor_laminar_stabilizer_completion import (
    kernel,lin,basis,lookup,coord,
)

if not __debug__:
    raise RuntimeError("run without -O")


def pop(x): return x.bit_count()
def dot(x,y): return pop(x&y)&1
def anti(s,t): return ((pop(s)*pop(t))^pop(s&t))&1


def mul(U,V):
    s,u=U;t,v=V
    c=sum(pop(t&((1<<i)-1)) for i in range(s.bit_length()) if s>>i&1)
    return s^t,(u+v+2*c)%4


def act(B,u):
    p=(0,0)
    for i,b in enumerate(B):
        if u>>i&1:
            p=mul(p,b)
    return p


def moment(G,P):
    S,e=P
    if pop(S)&1:
        return Q(0)
    a=[i for i in range(S.bit_length()) if S>>i&1]
    ft=pf([[(G[i][j],Q(0)) for j in a] for i in a])
    assert ft[1]==0 and (e-len(a)//2)%2==0
    return (-1)**(((e-len(a)//2)%4)//2)*ft[0]


def exact(G,B):
    r=len(B)
    f=[moment(G,act(B,u)) for u in range(1<<r)]
    ans=[sum((-1)**dot(u,b)*v for u,v in enumerate(f))/(1<<r) for b in range(1<<r)]
    assert min(ans)>=0 and sum(ans)==1
    return ans


def center(G,B,part):
    r=len(B)
    feature=[]
    for P in part:
        idx=[i for i in range(P.bit_length()) if P>>i&1]
        for a in idx[1:]:
            feature.append(sum((((s>>idx[0])^(s>>a))&1)<<j for j,(s,e) in enumerate(B)))
    K=kernel(feature,r)
    B0=list(K)
    U=[]
    for j in range(r):
        if coord(lookup(B0),1<<j) is None:
            U.append(1<<j); B0.append(1<<j)
    # P(z) on blockwise whole masks is a character times local total parities.
    P=[(x,pop(x)//2%4) for x in part]
    rows=[]; phase0=[]
    for z in K:
        s,e=act(B,z)
        mask=sum((s&C==C)<<j for j,C in enumerate(part))
        v,a=act(P,mask)
        assert v==s and (a-e)%2==0
        rows.append(mask);phase0.append(((a-e)%4)//2)
    ans=[Q(0)]*(1<<r)
    skipped=0; neg=0
    for t in range(1<<len(U)):
        w=lin(U,t)
        s,e=act(B,w)
        if any(pop(s&C)&1 for C in part):
            skipped+=1
            continue
        J=[(s&C,pop(s&C)//2%4) for C in part]
        v,a=act(J,(1<<len(J))-1)
        assert v==s and (a-e)%2==0
        sg=(-1)**(((a-e)%4)//2)
        neg+=int(sg==-1)
        f=[]
        for c,q in zip(P,J):
            p0,p1,p2=moment(G,c),moment(G,q),moment(G,mul(c,q))
            f.append({(u,v):(1+(-1)**u*p0+(-1)**v*p1+(-1)**(u^v)*p2)/4
                      for u,v in product(range(2),repeat=2)})
            assert min(f[-1].values())>=0
        for rr in product(*(tuple(d) for d in f)):
            y=sum(v[0]<<j for j,v in enumerate(rr))
            sign=sum(v[1] for v in rr)&1
            val=Q(sg*(-1)**sign,1<<len(U))
            for d,key in zip(f,rr):
                val*=d[key]
            for b in range(len(ans)):
                if all(dot(row,y)==(dot(z,b)^ph)
                       for row,z,ph in zip(rows,K,phase0)):
                    ans[b]+=(-1)**dot(w,b)*val
    return ans,len(K),skipped,neg


def sample_G(rng,shapes,seq):
    d=sum(shapes)
    G=[[Q(0)]*d for _ in range(d)]
    P=[]; off=0
    for z in shapes:
        J=seq[off:off+z]
        P.append(sum(1<<i for i in J))
        C=cov_state(rng,z//2,rng.choice((Q(1),Q(4,5),Q(0))))
        for i,j in product(range(z),repeat=2):
            G[J[i]][J[j]]=C[i][j]
        off+=z
    return G,P


def main():
    rng=Random(344124)
    cases=roots=kcnt=skip=neg=0
    for rep in range(45):
        shape=rng.choice(((4,4),(2,4),(2,2,4)))
        d=sum(shape)
        seq=list(range(d));rng.shuffle(seq)
        G,P=sample_G(rng,shape,seq)
        S=[]
        if rep%3==0:
            S.append((1<<d)-1)
        if rep%3==1:
            S.append(P[0])
        for _ in range(60):
            if len(S)>=d//2:break
            x=rng.randrange(1,1<<d)
            if coord(lookup(S),x) is None and not any(anti(x,y) for y in S):
                S.append(x)
        B=[(s,(pop(s)*(pop(s)-1)//2+2*rng.randrange(2))%4) for s in S]
        assert all(mul(u,v)==mul(v,u) for u,v in combinations(B,2))
        a=exact(G,B)
        b,k,l,m=center(G,B,P)
        assert a==b
        kcnt+=bool(k);skip+=l;neg+=m;roots+=len(a);cases+=1
        labels=[sum(((s>>i)&1)<<j for j,s in enumerate(S)) for i in range(d)]
        contrasts(labels,[[i for i in range(d) if C>>i&1] for C in P])
    assert kcnt>0 and skip>0 and neg>0
    print("PASS Pauli groups=%d, probabilities=%d, nontrivial centers=%d, odd cosets=%d, negative phases=%d"
          %(cases,roots,kcnt,skip,neg))


if __name__=="__main__":
    main()
