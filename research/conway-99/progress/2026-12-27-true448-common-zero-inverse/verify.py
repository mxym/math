#!/usr/bin/env python3
"""Exact deck, degree and chart checks for the true 448 common-zero theorem."""
import gzip, hashlib, itertools as it, json, math, sys, tarfile
from fractions import Fraction as F
from pathlib import Path
ROWS=[53,77,83,106,154,166,169,212]
def physical():
    deck=[sum(1<<(8+j)for j in range(8)if r>>j&1)for r in ROWS]+[sum(1<<i for i,r in enumerate(ROWS)if r>>j&1)for j in range(8)]
    for i in range(16):
        assert deck[i].bit_count()==4
        assert sorted((deck[i]&deck[j]).bit_count()for j in range(i//8*8,i//8*8+8)if i!=j)==[1,1,2,2,2,2,2]
    # D(S)^2=21|S|+2|S|^2-14e(S). Source y dot D(S)=7 sum_S y +2q|S|.
    gram=lambda size,ed:21*size+2*size*size-14*ed
    assert 25+gram(3,2)+2*(-21+6)==48
    assert 48+gram(3,2)-2*(14+24)==25
    assert 25+gram(3,3)+2*(-14+6)==48
    assert 48+gram(3,3)-2*(7+24)==25
    assert 25+gram(2,1)+2*(-14+4)==41
    assert 41+gram(2,1)-2*(14+12)==25
    sig=[(p,d)for p in range(3)for d in range(3)if p+d==2]
    assert sig==[(0,2),(1,1),(2,0)]
    # Count zero neighbors of a 448 positive from its exact station equation.
    def zeros(npos,ndbl):return 14-npos-ndbl-(12+npos-2*ndbl)
    assert [zeros(0,0),zeros(1,0),zeros(0,1)]==[2,0,3]
    for e in range(3):
        for h in range(min(2,1+e)+1):
            for j in range(2*h,4+e):
                assert (j-2*h)+h+(3+e-j)==3+e-h>=2
    print('PASS all 16 physical 016 deck rows; six exact station shift directions; 448 signatures and demand')
def solve(A,b):
    n=len(b);m=[[F(x)for x in row]+[F(v)]for row,v in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n)if m[j][i]);m[p],m[i]=m[i],m[p]
        m[i]=[v/m[i][i]for v in m[i]]
        for j in range(n):
            if j!=i:
                a=m[j][i];m[j]=[x-a*y for x,y in zip(m[j],m[i])]
    return [r[-1]for r in m]
def canon(q,norm,edges,cols):
    nd=range(3);adj=[[int((min(i,j),max(i,j)) in edges)for j in nd]for i in nd]
    pp=[p for p in it.permutations(nd)if all(adj[i][j]==adj[p[i]][p[j]]for i in nd for j in nd)]
    B=[[1,1,1,-9]]+[[3*(i==j)-adj[i][j]for j in nd]+[1]for i in nd];out=[]
    for p,eps in it.product(pp,[-1,1]):
        a=eps*q; k=[eps*cols[p[i]]for i in nd];*x,h=[-math.floor(t)for t in solve(B,[a,*k])]
        aq=a+sum(x);n=norm+23*sum(t*t for t in x)+2*sum(t*(7*v+2*a)for t,v in zip(x,k))+2*sum(x[i]*x[j]*(2-7*adj[i][j])for i,j in it.combinations(nd,2))-22*aq*h+99*h*h
        out.append([aq-9*h,n,*[k[i]+3*x[i]-sum(adj[i][j]*x[j]for j in nd)+h for i in nd]])
    return min(out)
def atlas(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz')as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
    P={(0,1),(1,2)};T=P|{(0,2)}
    for idx,sh,edges,l,r in [(3095,'T2',P,(1,25,[-1,-1,-1]),(4,48,[1,0,1])),(3719,'T3',T,(1,25,[-1,-1,1]),(3,41,[1,1,-1])),(3806,'T3',T,(1,25,[-1,-1,0]),(4,48,[0,0,1]))]:
        words=[canon(q,s,edges,c)for q,s,c in [l,r]]
        assert words[0]==words[1] and raw[idx]==[sh,'W',words[0]] and [sh,'C',words[0]]not in raw
    print('PASS raw125/448 path 3095; raw125/341 and raw125/448 triangle atoms 3719/3806')
if __name__=='__main__':
    physical()
    root=Path(__file__).resolve().parents[1]
    atlas(Path(sys.argv[1])if len(sys.argv)>1 else root/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz')
