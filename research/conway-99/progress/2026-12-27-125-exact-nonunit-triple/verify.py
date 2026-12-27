#!/usr/bin/env python3
"""Zhang, Yongxian. Exact nonunit debit for 125 negative paths and capped edges."""
import base64, gzip, itertools as it, json, math, sys, tarfile
from fractions import Fraction as F
from collections import Counter
from pathlib import Path

ROWS = [53,77,83,106,154,166,169,212]
def mother():
    deck=[sum(1<<(8+j)for j in range(8)if r>>j&1)for r in ROWS]+[sum(1<<i for i,r in enumerate(ROWS)if r>>j&1)for j in range(8)]
    defs=[[p for p in it.combinations(range(off,off+8),2) if (deck[p[0]]&deck[p[1]]).bit_count()==1]for off in (0,8)]
    assert [len(v)for v in defs]==[8,8]
    assert all(sorted((deck[i]&deck[j]).bit_count()for j in range(i//8*8,i//8*8+8)if j!=i)==[1,1,2,2,2,2,2]for i in range(16))
    allow={}
    for a,b in it.product(*defs):
        ss=a+b;m=sum(1<<u for u in ss); d={u:(deck[u]&m).bit_count()for u in ss}
        if max(d.values())<=1:allow[a,b]=(ss,d)
    out=Counter()
    for perm in it.permutations(defs[1]):
        p=list(zip(defs[0],perm))
        if any(x not in allow for x in p):continue
        b=[allow[x]for x in p]
        pairs=Counter((u,v)for ss,_ in b for u in ss[:2] for v in ss[2:])
        if any(w>2-((deck[u]>>v)&1)for(u,v),w in pairs.items()):continue
        hv=[0]*16;jv=[0]*16
        for ss,d in b:
            for i,v in enumerate(ss):
                hv[v]+=1-d[v];jv[v]+=d[ss[i^1]]
        # The independently derived single-anchor pair quota bounds hv[v] by one.
        if max(hv)>1:continue
        assert sum(hv)+sum(jv)==32 and sum(hv)%2==0 and min(jv)>=0
        out[sum(hv)]+=1
    assert out=={0:52,2:184,4:336,6:344,8:486,10:248,12:136,14:32,16:2}
    print('PASS all 40320 high pairings, 1820 necessary boards:',sorted(out.items()))
def solve(A,b):
    n=len(b);m=[[F(x)for x in row]+[F(v)]for row,v in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n)if m[j][i]);m[p],m[i]=m[i],m[p]
        m[i]=[v/m[i][i]for v in m[i]]
        for j in range(n):
            if j!=i:
                a=m[j][i];m[j]=[x-a*y for x,y in zip(m[j],m[i])]
    return [r[-1]for r in m]
def canon(edges,cols):
    nd=range(3);adj=[[int((min(i,j),max(i,j)) in edges)for j in nd]for i in nd]
    pp=[p for p in it.permutations(nd)if all(adj[i][j]==adj[p[i]][p[j]]for i in nd for j in nd)]
    B=[[1,1,1,-9]]+[[3*(i==j)-adj[i][j]for j in nd]+[1]for i in nd];out=[]
    for p,eps in it.product(pp,[-1,1]):
        a=eps; k=[eps*cols[p[i]]for i in nd];*x,h=[-math.floor(t)for t in solve(B,[a,*k])]
        aq=a+sum(x);n=25+23*sum(t*t for t in x)+2*sum(t*(7*v+2*a)for t,v in zip(x,k))+2*sum(x[i]*x[j]*(2-7*adj[i][j])for i,j in it.combinations(nd,2))-22*aq*h+99*h*h
        out.append([aq-9*h,n,*[k[i]+3*x[i]-sum(adj[i][j]*x[j]for j in nd)+h for i in nd]])
    return min(out)
def slotsbook(path):
    import hashlib
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz') as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    P={(0,1),(1,2)};T=P|{(0,2)}
    for idx,t,edges,cols in [(3095,'T2',P,[-1,-1,-1]),(3719,'T3',T,[-1,-1,1]),(4029,'T3',T,[-1,1,1])]:
        ref=[t,'W',canon(edges,cols)];assert raw[idx]==ref and [t,'C',ref[-1]]not in raw
    print('PASS raw ordinary atom labels 3095/3719/4029; pair-ordered factors 8316/693/693')
if __name__=='__main__':
    mother()
    root=Path(__file__).resolve().parents[1]
    slotsbook(Path(sys.argv[1])if len(sys.argv)>1 else root/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz')
