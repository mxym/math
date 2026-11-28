#!/usr/bin/env python3
"""Generated checks for shortest-shell tensor-coordinate reconstruction."""
from collections import Counter,deque
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from random import Random

def factor(n):
    ans={}
    p=2
    while p*p<=n:
        while n%p==0:n//=p;ans[p]=ans.get(p,0)+1
        p+=1
    if n>1:ans[n]=ans.get(n,0)+1
    return ans

def phi(n):
    for p in factor(n):n=n//p*(p-1)
    return n

def ram(n,k):
    g=gcd(n,k)
    u=n//g;fs=factor(u)
    if any(e>1 for e in fs.values()):return 0
    return (-1)**len(fs)*phi(n)//phi(u)

def spectrum(al):
    Z=Counter(int(1/abs(x)) for x in al if x)
    assert all(Z[k]%k==0 for k in Z)
    S={k:c//k for k,c in Z.items()}
    out=[]
    while len(S)>1:
        p=min(k for k in S if k>1);out.append(p+1)
        rem={}
        for k in sorted(S):
            v=S[k]-(rem.get(k//p,0) if k%p==0 else 0)
            assert v>=0
            if v:rem[k]=v
        S=rem
    assert S=={1:1}
    return out,sum(Z.values())

def components(adj):
    rem=set(range(len(adj)));pieces=[]
    while rem:
        S={min(rem)};Q=list(S)
        for i in Q:
            for j in adj[i]-S:S.add(j);Q.append(j)
        pieces.append(sorted(S));rem-=S
    return pieces

def distances(adj,start,S):
    D={start:0};Q=deque([start])
    while Q:
        i=Q.popleft()
        for j in adj[i]-set(D):
            assert j in S
            D[j]=D[i]+1;Q.append(j)
    assert set(D)==S
    return D

def recover(G,d):
    n=len(G);z=F(1,2*d)
    absM=[[abs(x) for x in r] for r in G]
    raw=[{j for j in range(n) if j!=i and absM[i][j]>z}for i in range(n)]
    bl=components(raw)
    direct=[set() for i in range(n)]
    ans=[]
    for items in bl:
        S=set(items)
        for i in items:
            for j in items:
                if j<=i:continue
                if all(4*absM[i][k]*absM[k][j]<3*absM[i][j] for k in S-{i,j}):
                    direct[i].add(j);direct[j].add(i)
        iscomplete=all(len(direct[i])==len(S)-1 for i in S)
        if len(S)==1:
            ans.append(([],{items[0]:()},set()))
            continue
        if iscomplete: # Prime alphabet is odd; missing-one may leave an even clique.
            q=len(S)+(len(S)%2==0)
            labels={a:(i,) for i,a in enumerate(items)}
            ans.append(([q],labels,set(product(range(q)))-set(labels.values())))
            continue
        v=max(items,key=lambda i:len(direct[i]))
        adj0=direct[v]
        axes0=components([{items.index(j)for j in direct[i]&adj0} if i in adj0 else set()
                         for i in items])
        axes=[[items[i]for i in axs]for axs in axes0 if items[axs[0]] in adj0]
        axes.sort(key=len)
        p=[len(A)+1 for A in axes]
        d0=distances(direct,v,S)
        E=[[distances(direct,j,S)for j in A] for A in axes]
        lab={}
        for i in S:
            label=[]
            for Y in E:
                lower=[j+1 for j,D in enumerate(Y) if D[i]==d0[i]-1]
                assert len(lower)<=1
                label.append(lower[0] if lower else 0)
            lab[i]=tuple(label)
        assert len(set(lab.values()))==len(lab)
        missing=set(product(*(range(si)for si in p)))-set(lab.values())
        assert len(missing)<=1
        ans.append((p,lab,missing))
    return ans

def check_frame(m,rng,deletion):
    rank=phi(m);alph=sorted(p for p in factor(m) if p%2)
    n=m//2 if m%2==0 else m
    G0=[[F(ram(m,i-j),rank)for j in range(n)]for i in range(n)]
    b=n//prod(alph)
    for i in range(n):
        p,u=spectrum(G0[i]);assert p==alph and n//u==b
    if deletion:
        assert alph
        blocks=components([{j for j in range(n) if i!=j and G0[i][j]}
                           for i in range(n)])
        bad={rng.choice(s)for s in blocks}
    else:bad=set()
    perm=list(set(range(n))-bad);rng.shuffle(perm)
    eps=F(1,100*rank)
    signs=[rng.choice((-1,1))for i in perm]
    G=[[G0[x][y]*signs[i]*signs[j] for j,y in enumerate(perm)]for i,x in enumerate(perm)]
    noisy=[r[:] for r in G]
    for i in range(len(G)):
        for j in range(i,len(G)):
            noisy[i][j]=noisy[j][i]=G[i][j]+eps*rng.randint(-2,2)/2
    ans=recover(noisy,rank);assert len(ans)==b
    for p,labels,missing in ans:
        assert p==alph
        if p:assert len(missing)==int(deletion)
        i0=min(labels)
        pos={}
        def entry(i,j):
            return prod(F(-1,p0-1) for p0,x,y in zip(p,labels[i],labels[j]) if x!=y)
        for i in labels:
            pos[i]=1 if (noisy[i][i0]>0)==(entry(i,i0)>0) else -1
        assert all(G[i][j]==pos[i]*pos[j]*entry(i,j) for i in labels for j in labels)
    return len(perm),len(ans)

def main():
    rng=Random(20261128);cnt=0;v=b=0
    for m in (1,2,8,9,10,15,18,21,35,45,60,90,105):
        for delete in range(2 if any(p%2 for p in factor(m)) else 1):
            x,y=check_frame(m,rng,delete)
            cnt+=1;v+=x;b+=y
    # p_i-1=2,6,12 has a real subset-product collision since 2*6=12.
    m=273
    r=[F(ram(m,j),phi(m))for j in range(m)]
    assert r.count(F(1,12))+r.count(F(-1,12))==24
    assert spectrum(r)==([3,7,13],273)
    print("PASS reconstructed frames / points / orthogonal blocks:",cnt,v,b)
    print("PASS exact one-row spectrum with multiplicative collision:",m)

if __name__=="__main__":
    main()
