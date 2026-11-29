#!/usr/bin/env python3
"""Placed graded modules, exact rank-preserving covers, and sector cancellation."""
from itertools import combinations, product
from random import Random

rng=Random(29081128)

def le(a,b):
    return all(x<=y for x,y in zip(a,b))

def null(A,n):
    B={}
    ker=[]
    for u,w in enumerate(A):
        c=1<<u
        while w:
            j=w.bit_length()-1
            if j not in B:
                B[j]=(w,c)
                break
            v,t=B[j];w^=v;c^=t
        else:
            ker.append(c)
    return len(B),ker

def setbits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x^=y

def insert(piv,row,v):
    while row:
        i=row.bit_length()-1
        if i not in piv:
            piv[i]=(row,v)
            return
        a,b=piv[i];row^=a;v^=b
    if v:
        raise ArithmeticError("inconsistent correction equations")

def rank_split_4(G,target):
    if not G or not G[0]:
        assert target==0
        return
    G=[r.copy() for r in G]
    n,m=len(G),len(G[0])
    for k in range(target):
        i,j=next((i,j) for i in range(k,n) for j in range(k,m) if G[i][j]&1)
        G[i],G[k]=G[k],G[i]
        for z in range(n):G[z][j],G[z][k]=G[z][k],G[z][j]
        u=G[k][k]
        for z in range(k+1,n):
            v=G[z][k]*u%4
            G[z]=[(a-v*b)%4 for a,b in zip(G[z],G[k])]
    assert all(G[i][j]==0 for i in range(target,n) for j in range(target,m))

def test(S,T,G,ordered=False):
    n,m=len(T),len(S)
    vmap={(i,j):i*m+j for i in range(n) for j in range(m) if le(S[j],T[i])}
    assert all(not G[i][j] or (i,j) in vmap for i in range(n) for j in range(m))
    all_blocks=set()
    grades=total_rank=0
    for w in product(*(range(min(s[k] for s in S),max(t[k] for t in T)+1) for k in range(len(S[0])))):
        I=tuple(i for i,t in enumerate(T) if le(w,t))
        J=tuple(j for j,s in enumerate(S) if le(s,w))
        if ordered:
            assert J==tuple(range(len(J)))
        if I and J:
            grades+=1
            all_blocks.add((I,J))
            total_rank+=null([sum(G[i][j]<<j for j in J) for i in I],m)[0]
    piv={};tested=[];defects=0;checks=0
    for I,J in sorted(all_blocks):
        R,KL=null([sum(G[i][j]<<j for j in J) for i in I],m)
        _,KR=null([sum(G[i][j]<<i for i in I) for j in J],n)
        tested.append((I,J,R))
        for l in KL:
            si=[I[i] for i in setbits(l)]
            for r in KR:
                sj=[J[j] for j in setbits(r)]
                cov=0;D=0
                for i in si:
                    for j in sj:
                        cov^=1<<vmap[i,j]
                        D+=G[i][j]
                assert not D%2
                rhs=D//2&1
                insert(piv,cov,rhs)
                defects+=rhs
                checks+=1
    x=0
    for i,(a,b) in sorted(piv.items()):
        bit=b^((x&a).bit_count()&1)
        x|=bit<<i
    Q=[[G[i][j]+2*(x>>vmap[i,j]&1) if (i,j) in vmap else 0
        for j in range(m)] for i in range(n)]
    for I,J,R in tested:
        rank_split_4([[Q[i][j] for j in J] for i in I],R)
    return grades,len(tested),checks,defects,total_rank

def ray_geometry():
    comparable=total=0
    for d in product(range(-5,6),repeat=3):
        Q=3*sum(w*w for w in d)-sum(d)**2
        if Q<=3:
            total+=1
            assert min(d)>=0 or max(d)<=0
            comparable+=1
    for d in ((0,0,1),(0,1,0),(1,0,0)):
        assert 3*sum(w*w for w in d)-sum(d)**2==2
    return total,comparable


def arbitrary_births():
    M=[0]*4
    incomparable=defectcases=0
    for t in range(660):
        n,m=rng.randrange(2,7),rng.randrange(2,8)
        S=[tuple(rng.randrange(-3,3) for _ in range(3)) for i in range(m)]
        T=[tuple(rng.randrange(-2,6) for _ in range(3)) for i in range(n)]
        if not t%3:
            maxs=[max(s[j] for s in S) for j in range(3)]
            T[0]=tuple(a+rng.randrange(1,5) for a in maxs)
        incomparable+=any(not le(a,b) and not le(b,a) for a,b in combinations(S,2))
        G=[[rng.getrandbits(1)*le(s,u) for s in S] for u in T]
        D=test(S,T,G)[:4]
        defectcases+=bool(D[-1])
        M=[a+b for a,b in zip(M,D)]
    assert incomparable>=500 and defectcases
    print("unrestricted-birth cases / with incomparable births / with a naive defect:",
          660,incomparable,defectcases)
    print("active grades / unique blocks / linear equations / naive defects:",*M)

def gf4(x,y):
    z=(x if y&1 else 0)^((x<<1) if y&2 else 0)
    return z^7 if z&4 else z

def weighted_sectors():
    # For each ordered unit, build nontrivial strand weights with zero total
    # at its shared covector. Then use independently chosen bundle parities.
    rng2=Random(381291)
    ncases=npairs=three=nonzero=0
    for t in range(1200):
        S=[tuple(rng2.randrange(-3,4) for _ in range(3))
           for _ in range(rng2.randrange(2,8))]
        strands={}
        for i,j in permutations_local(len(S)):
            sectors=[a for a in range(3) if S[i][a]<S[j][a]]
            L=[(a,rng2.randrange(4)) for a in sectors
               for _ in range(rng2.randrange(2,5))]
            if L:
                total=0
                for a,x in L:total^=x
                a,x=L[-1];L[-1]=(a,x^total)
                strands[i,j]=L
        for i,j in combinations(range(len(S)),2):
            P=strands.get((i,j),[])
            Q=strands.get((j,i),[])
            if not P or not Q:continue
            A={a for a,x in P};B={a for a,x in Q}
            assert not A&B and min(len(A),len(B))==1
            three+=(len(A|B)==3)
            par={(a,b):rng2.randrange(2) for a in A for b in B}
            acc=0
            for a,x in P:
                for b,y in Q:
                    term=gf4(x,y)*par[a,b]
                    nonzero+=bool(term)
                    acc^=term
            assert acc==0
            npairs+=1
        ncases+=1
    assert three and nonzero
    print("GF(4) sector samples / opposite pairs / all three sectors / nonzero pair terms:",
          ncases,npairs,three,nonzero)

def permutations_local(n):
    for i in range(n):
        for j in range(n):
            if i!=j:yield i,j

def fano4():
    S=((5,6,5,4),(6,4,6,4),(6,7,4,3),(7,5,4,4))
    T=((7,7,7,5),(8,7,6,5),(8,7,7,4))
    G=((0,1,1,1),(1,0,1,1),(1,1,0,1))
    try:
        test(S,T,G)
    except ArithmeticError as e:
        assert str(e)=="inconsistent correction equations"
    else:
        raise AssertionError("known four-direction obstruction unexpectedly lifted")
    # Separate direct determinant check of the seven published blocks.
    rank_sum=0
    for w in product(*(range(min(s[k] for s in S),max(t[k] for t in T)+1)
                       for k in range(4))):
        I=[i for i,t in enumerate(T) if le(w,t)]
        J=[j for j,s in enumerate(S) if le(s,w)]
        R,_=null([sum(G[i][j]<<j for j in J) for i in I],len(S))
        rank_sum+=R
    assert rank_sum==123
    count=0
    for choice in range(1<<12):
        H=[[G[i][j]+2*(choice>>(4*i+j)&1) for j in range(4)] for i in range(3)]
        if any(H[i][i] for i in range(3)):continue
        if any((H[a][j]*H[b][3]-H[b][j]*H[a][3])%4
               for a,b,j in ((1,2,0),(0,2,1),(0,1,2))):continue
        a,b,c=H[0][:3];d,e,f=H[1][:3];g,h,i=H[2][:3]
        if (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%4==0:count+=1
    assert count==0
    return rank_sum,count

if __name__=="__main__":
    M=[0]*4
    many=cases=defectcases=0
    for t in range(440):
        n,m=rng.randrange(2,7),rng.randrange(2,8)
        S=[tuple(rng.randrange(-2,0) for _ in range(3))]
        for i in range(1,m):
            S.append(tuple(v+rng.randrange(2) for v in S[-1]))
        many+=len(set(S))>1
        if t%3:
            T=[tuple(rng.randrange(0,6) for _ in range(3)) for i in range(n)]
        else:
            T=[tuple(rng.randrange(1,5)+S[-1][j] for j in range(3)) for i in range(n)]
        G=[[rng.getrandbits(1)*le(s,u) for s in S] for u in T]
        D=test(S,T,G,True)[:4]
        defectcases+=bool(D[-1])
        M=[a+b for a,b in zip(M,D)]
        cases+=1
    assert defectcases and many
    print("placed cases / with multiple births / with a naive defect:",cases,many,defectcases)
    print("active grades / unique blocks / linear equations / naive defects:",*M)
    print("projected short-difference sites / comparable:",*ray_geometry())
    arbitrary_births()
    weighted_sectors()
    print("known four-axis negative control (rank sum / lifts):",*fano4())
    print("PASS exact three-axis rank lifts and weighted sectors")
