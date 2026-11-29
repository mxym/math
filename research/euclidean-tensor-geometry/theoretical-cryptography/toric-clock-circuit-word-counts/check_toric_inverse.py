#!/usr/bin/env python3
"""Exact quotient interval slices and adaptive absolute-minor inversion."""
from collections import deque
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import gcd, isqrt, prod
from random import Random

def det(M):
    if not M: return 1
    n=len(M); A=[list(map(F,row)) for row in M]
    ret=F(1)
    for c in range(n):
        j=next((i for i in range(c,n) if A[i][c]),None)
        if j is None: return 0
        if j!=c: A[c],A[j]=A[j],A[c]; ret=-ret
        z=A[c][c]; ret*=z
        for i in range(c+1,n):
            q=A[i][c]/z
            for j in range(c+1,n): A[i][j]-=q*A[c][j]
    return ret
def relation(V):
    c=[int((-1)**i*det(V[:i]+V[i+1:])) for i in range(len(V))]
    assert reduce(gcd,c,0)==1
    assert all(sum(x*v[a] for x,v in zip(c,V))==0 for a in range(len(V[0])))
    return c
def mats(V): return [(S,int(abs(det([V[i] for i in S])))) for S in combinations(range(len(V)),len(V[0]))]
def base_sum(M,N): return sum(v*prod(N[i] for i in S) for S,v in M)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def slice_check(V,O,N,g,ph,D,alpha,mode):
    d=len(V[0]); k=len(V); w=relation(V)
    th=[dot(v,alpha) % D for v in V]
    gam=[(dot(x,alpha)+p) % D for x,p in zip(g,ph)]
    C=[sorted({(z-j*t)%D for j in range(o,o+n)}) for o,n,z,t in zip(O,N,gam,th)]
    assert list(map(len,C))==N
    C=[list(zip(cs,cs[1:]+[cs[0]+D])) for cs in C]
    cs=ww=0; maxwid=[max(b-a for a,b in rs) for rs in C]
    for box in product(*C):
        lo=sum(h*(a if h>=0 else b) for h,(a,b) in zip(w,box))
        hi=sum(h*(b if h>=0 else a) for h,(a,b) in zip(w,box))
        m=max(0,(hi-1)//D-lo//D)
        cs+=m; ww+=m>0
    # Numeric rational incidences must match the intended formal algebraic
    # incidences on every tested time tuple, not just on their total.
    taus=0; b=[sum(c*x[a] for c,x in zip(w,g)) for a in range(d)]
    sumphase=dot(w,ph)%D
    for jj in product(*(range(o,o+n) for o,n in zip(O,N))):
        y=[sum(c*j*v[a] for c,j,v in zip(w,jj,V))-b[a] for a in range(d)]
        formal=(sumphase==0 and not any(y))
        numerical=sum(c*(z-j*t) for c,z,j,t in zip(w,gam,jj,th))%D==0
        assert formal==numerical
        taus+=formal
    assert cs==base_sum(mats(V),N)-taus
    if mode!="aligned": assert taus==0
    elif min(N)>=14: assert taus>0
    if dot(tuple(map(abs,w)),maxwid)<=D:
        assert ww==cs
    return prod(N),cs,ww,taus
def two_speed(V,j0):
    d=len(V[0]); k=len(V); m=mats(V); w=relation(V)
    t=1+2**(k+1)*max(y for S,y in m)
    C=[i for i in range(k) if w[i]]
    def count(F):
        N=[t*t if i in F else t for i in range(k)]
        hits=max(0,min(N[i]-j0[i] for i in C)-max(-j0[i] for i in C))
        return base_sum(m,N)-hits*prod(N[i] for i in range(k) if not w[i])
    for mk in range(1<<k):
        R={i for i in range(k) if mk>>i&1}
        yes=any(y and set(S)<=R for S,y in m)
        assert (2*count(R)>t**(2*d))==yes
    for S,y in m:
        key=F(count(S),t**(2*d)); assert abs(key-y)<F(1,2)
    return 1<<k,len(m)
def path(A,u,z):
    todo=deque([(u,[u])]); done={u}
    while todo:
        x,p=todo.popleft()
        if x==z: return p
        for y in sorted(A[x]-done):
            done.add(y); todo.append((y,p+[y]))
    return None
def invert(M,d):
    k=len(M[0]); B=tuple(range(d)); C=list(range(d,k))
    cache={}
    def mag(S):
        S=tuple(sorted(S))
        if S not in cache: cache[S]=abs(det([[r[i] for i in S] for r in M]))
        return cache[S]
    pivot=mag(B); assert pivot>0
    q=[[F(0)]*k for _ in range(d)]
    for i in B:q[i][i]=F(1)
    weights={(i,j):mag((set(B)-{i})|{j})/pivot for i in B for j in C}
    edges={e for e,w in weights.items() if w}
    A=[set() for _ in range(k)]; pending=set()
    for i,j in sorted(edges):
        if path(A,i,j) is None:
            q[i][j]=weights[i,j]; A[i].add(j); A[j].add(i)
        else: pending.add((i,j))
    maxcy=0
    while pending:
        length,p,(i,j)=min((len(p),p,(i,j)) for i,j in pending for p in [path(A,i,j)])
        row=p[::2]; col=p[1::2]
        assert len(row)==len(col)
        assert [(a,b) for a in row for b in col if (a,b) in pending]==[(i,j)]
        want=mag((set(B)-set(row))|set(col))/pivot
        signs=[]
        for eps in (-1,1):
            q[i][j]=eps*weights[i,j]
            if abs(det([[q[a][b] for b in col] for a in row]))==want: signs.append(eps)
        assert len(signs)==1
        q[i][j]=signs[0]*weights[i,j]; pending.remove((i,j))
        A[i].add(j); A[j].add(i); maxcy=max(maxcy,length)
    used=len(cache)
    assert used<=1+d*len(C)+len(edges)
    nchecks=0
    for S in combinations(range(k),d):
        assert abs(det([[r[i] for i in S] for r in q]))==mag(S)/pivot
        nchecks+=1
    return used,nchecks,maxcy

def main():
    D=6*10**9; a=[isqrt(p*D*D)-isqrt(p)*D for p in (2,3,5)]
    vec=lambda d:[tuple(int(i==j) for j in range(d)) for i in range(d)]
    panels=grid=chambers=words=hits=ranktests=minorqueries=0
    rng=Random(231)
    for V in (vec(2)+[(1,1)],vec(2)+[(-2,0)],[(2,0),(0,3),(1,1)],
              vec(3)+[(1,1,0)],vec(3)+[(2,-1,3)]):
        d=len(V[0]); k=len(V)
        for kind in ("aligned","nonresonant"):
            j0=[rng.randrange(-2,3) for _ in V]
            g=[tuple(t*x for x in v) for t,v in zip(j0,V)]
            ph=[0]*k
            if kind=="nonresonant":
                h=relation(V); m=next(i for i,v in enumerate(h) if v!=0)
                ph[m]=D//(2*abs(h[m])) if D%(2*abs(h[m]))==0 else 1
            for length in (5,14):
                O=[-2+i%3 for i in range(k)]; N=[length+i%2 for i in range(k)]
                u,v,w,z=slice_check(V,O,N,g,ph,D,a[:d],kind)
                panels+=1; grid+=u; chambers+=v; words+=w; hits+=z
            if kind=="aligned":
                b,c=two_speed(V,j0); ranktests+=b; minorqueries+=c
    u,v,w,z=slice_check(vec(2)+[(2,3)],[0]*3,[7]*3,[(0,0),(0,0),(1,0)],[0]*3,D,a[:2],"insoluble")
    panels+=1; grid+=u; chambers+=v; words+=w; hits+=z
    print(f"quotient panels/boxes/chambers/words/dependent hits={panels}/{grid}/{chambers}/{words}/{hits}")
    print(f"two-speed rank/minor tests={ranktests}/{minorqueries}")
    cases=asks=minors=longest=0
    for d,k in [(2,5),(3,7),(4,8),(5,9)]:
        for run in range(15):
            M=[[int(i==j) if j<d else rng.randrange(-3,4) for j in range(k)] for i in range(d)]
            if run==0 and k>=2*d:
                for i in range(d):
                    for j in range(d,k): M[i][j]=(-1)**i if j-d in (i,(i+1)%d) else 0
            for i in range(d):
                j=(i+1)%d
                M[i]=[x+2*y for x,y in zip(M[i],M[j])]
            for j in range(k):
                if rng.randrange(2):
                    for row in M: row[j]*=-1
            u,v,w=invert(M,d); cases+=1; asks+=u; minors+=v; longest=max(longest,w)
    assert longest>=8
    print(f"minor inversion panels/oracle queries/verified minors/longest cycle={cases}/{asks}/{minors}/{longest}")
if __name__=="__main__":main()
