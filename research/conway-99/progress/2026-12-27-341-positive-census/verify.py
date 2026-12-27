#!/usr/bin/env python3
"""All-rank small-shell arithmetic, all 1,820 necessary 016 extensions, and original rank-38 chart flags. No optimizer."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import gzip, hashlib, json, math, sys, tarfile

def solve(A,b):
    M=[[F(x) for x in row]+[F(y)] for row,y in zip(A,b)]; n=len(b)
    for i in range(n):
        j=next(k for k in range(i,n) if M[k][i]);M[i],M[j]=M[j],M[i]
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(n):
            if j!=i:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [r[-1] for r in M]

def canonical(q,n,edges,V):
    N=range(len(V))
    adj=[[int((min(i,j),max(i,j)) in edges) for j in N] for i in N]
    T=[[1]*len(V)+[-9]]+[[3*(i==j)-adj[i][j] for j in N]+[1] for i in N]; out=[]
    for per in permutations(N):
        if any(adj[i][j]!=adj[per[i]][per[j]] for i in N for j in N):continue
        for sign in (-1,1):
            a=sign*q; v=[sign*V[per[i]] for i in N]; *x,h=[-math.floor(k) for k in solve(T,[a]+v)]
            qq=a+sum(x); nn=n+23*sum(t*t for t in x)+2*sum(x[i]*(7*v[i]+2*a) for i in N)
            nn+=2*sum(x[i]*x[j]*(2-7*adj[i][j]) for i,j in combinations(N,2))-22*qq*h+99*h*h
            out.append([qq-9*h,nn]+[v[i]+3*x[i]-sum(adj[i][j]*x[j] for j in N)+h for i in N])
    return min(out)

def physical():
    assert 48+36-2*(7*2+2*4*2)==24
    assert 24+23+2*(-14+4)==27<33 and 24+23-2*(7+4)==25
    assert 41+23-2*(14+6)==24 and 41+23+2*(-21+6)==34<44
    assert 41+36-2*(14+12)==25 and 41+53-2*(21+18)==16
    edges=list(combinations(range(4),2));boards=Counter()
    for m in range(1<<6):
        A=[[0]*4 for _ in range(4)]
        for k,(i,j) in enumerate(edges):A[i][j]=A[j][i]=m>>k&1
        if max(map(sum,A))>2:continue
        if any(A[i][j] and (any(A[i][k] and A[j][k] for k in range(4)) or sum(bool(A[i][k] or A[j][k]) for k in range(4) if k not in (i,j))>1) for i,j in edges):continue
        boards[(m.bit_count(),tuple(sorted(map(sum,A))))]+=1
    assert boards=={(0,(0,0,0,0)):1,(1,(0,0,1,1)):6,(2,(1,1,1,1)):3,(2,(0,1,1,2)):12}
    R=[53,77,83,106,154,166,169,212]
    B=[v<<8 for v in R]+[sum(1<<i for i in range(8) if R[i]>>j&1) for j in range(8)]
    ds=[[p for p in combinations(range(j,j+8),2) if (B[p[0]]&B[p[1]]).bit_count()==1] for j in (0,8)]
    assert [len(x) for x in ds]==[8,8]
    for N in [range(8),range(8,16)]:
        assert all((B[i]&B[j]).bit_count() in (1,2) for i,j in combinations(N,2))
        assert not any(all((B[i]&B[j]).bit_count()==1 for i,j in combinations(S,2)) for S in combinations(N,3))
    allowed={}
    for a,b in product(*ds):
        S=a+b;m=sum(1<<i for i in S);deg={i:(m&B[i]).bit_count() for i in S}
        if max(deg.values())<=1:allowed[a,b]=S,deg
    hist=Counter()
    for p in permutations(ds[1]):
        parts=list(zip(ds[0],p))
        if any(t not in allowed for t in parts):continue
        g=[allowed[t] for t in parts]; d=Counter((i,j) for S,_ in g for i in S[:2] for j in S[2:])
        if any(c>2-(B[i]>>j&1) for (i,j),c in d.items()):continue
        h=[0]*16
        for S,deg in g:
            for i in S:h[i]+=1-deg[i]
        if max(h)>1:continue   # published nonunit-125 single-anchor path quota
        Hbad=sum(h); Ptrue=0
        for S,deg in g:
            e=sum(deg.values())//2
            assert e in (1,2)
            Ptrue+=2*(e==2)
        assert Ptrue+Hbad==16
        hist[Hbad]+=1
    assert hist=={0:52,2:184,4:336,6:344,8:486,10:248,12:136,14:32,16:2}
    print('PASS four positive graphs and all 1820/40320 physical extension relaxations:',sorted(hist.items()))

def atlas(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz') as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
    E={(0,1)};P={(0,1),(1,2)};T=P|{(0,2)}
    def row(s,q,n,v,c=1):
        edges={0:set(),1:E,'T2':P,'T3':T}[s]; w=canonical(q,n,edges,v)
        assert [s,'W',w] in raw
        i=raw.index([s,'W',w]);z=Counter({i:344*c})
        if [s,'C',w] in raw:z[raw.index([s,'C',w])]-=343*c
        return z
    def clean(x):return dict(sorted((k,v) for k,v in x.items() if v))
    val=(-2,-1,0,1);G=Counter();db=Counter()
    for a,b in product(val,repeat=2):
        G.update(row(0,3,41,(a,b)))
        if a==-2:db.update(row(0,3,41,(a,b),-99))
    Gt=G.copy();Gt.update(db);Gt.update(row(0,3,41,(-2,-2),4158))
    EV=row(1,3,41,(1,1),693);EV.update(row('T2',3,41,(-2,1,1),-16632));EV.update(row('T3',3,41,(-2,1,1),-693))
    assert clean(Gt)=={188:344,189:688,190:344,260:-33368,261:-33368,295:688,296:688,334:1396640,363:-33368,383:344}
    assert clean(EV)=={553:238392,3095:-5721408,3806:-238392}
    assert clean(row('T2',3,41,(1,1,1),8316))=={2848:2860704}
    assert clean(row('T2',4,48,(1,-1,1),8316))=={3094:2860704} and clean(row('T2',4,48,(1,0,1),8316))=={3095:2860704}
    print('PASS original atlas; genuine 341',clean(Gt),'positive edges',clean(EV),'positive P3s',{2848:2860704})
if __name__=='__main__':
    physical();atlas(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz')
