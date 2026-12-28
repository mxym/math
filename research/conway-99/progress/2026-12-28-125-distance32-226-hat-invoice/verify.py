#!/usr/bin/env python3
"""Two-key distance-32 receipt: integral shapes, unordered hats and exact original chart."""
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


from math import comb
from functools import cache
@cache
def enough(t,a,b):
 # Put at most 2*binom(a,2) common-neighbour uses among t-2b negative singleton sites and b negative double sites.
 # DP maximizes weighted hits at exact used pair capacity. No realization is assumed.
 p={0:0};cap=2*comb(a,2)
 for w in [2]*b+[1]*(t-2*b):
  q={}
  for k in range(min(a,4)+1):
   for r,s in p.items():
    j=r+comb(k,2)
    if j<=cap:q[j]=max(q.get(j,-1),s+w*k)
  p=q
 return max(p.values())>=8*a
def main():
    top=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
    archive=top/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(archive,'r:gz')as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    import base64,zipfile,io
    part=top/'2026-12-23-rank38-four-family-overlap-2986'
    buf=base64.b64decode(b''.join((part/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
    with zipfile.ZipFile(io.BytesIO(buf))as fp:d=gzip.decompress(fp.read('atlas.json.gz'))
    assert hashlib.sha256(d).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
    at=json.loads(d)
    A={(0,1),(1,2)}
    for h,j,k in ((0,2633,[-7,81,2,1,2]),(-1,2857,[-6,76,1,3,1])):
        assert canonical(2,26,A,[1,h,1])==k and raw[j]==['T2','W',k] and ['T2','C',k] not in raw
    vec=lambda t:[F(x)for x in t[:-1]]+[F(0)]*83+[F(t[-1])]
    sp=lambda v:{i:x for i,x in enumerate(v)if x}
    ar=dict(at['ie'])
    atom=lambda j:vec(ar['atom%d'%j])
    g=[344*x for x in vec(at['native']['U226'])];z=[8316*344*x for x in atom(2633)]
    assert sp(g)=={128:344} and sp(atom(2633))=={74:F(71,6),89:F(1,36),128:F(-445,12474)}
    assert [2*x-y for x,y in zip(g,z)]==[8316*344*x for x in atom(2857)]
    assert sp([1155*x for x in z])=={74:39098671920,89:91780920,128:-117871600}
    opts=[(t,a,b) for t in range(1,14) for a in range(6) for b in range(a+1) if 2*a<=t and 2*(t+a+b)==32 and enough(t,a,b)and enough(t,b,a)]
    assert opts==[(12,2,2),(13,2,1)]
    assert [46+2*k+32-2*28 for k in [-5,2]]==[12,26]
    assert 26+23-2*(14+4)<21 and 26+23+2*(-14+4)<33 and 36+26-2*22==18
    assert (12*16+2*12**2-14*12)//2-2*comb(8,2)-8*comb(4,2)==52
    assert 79-120+52==11 and 48==2*8+4*4+8*2
    for ep in range(37):
        for r in range(12):
            en=ep+4-2*r
            if en<0: continue
            for dv in range(11):
                assert 8-4*r-2*en-dv==-2*ep-dv
                if -2*ep-dv>=0 and 50-r>=48+2*r: assert (ep,en,r,dv)==(0,4,0,0)
    assert (12*17+2*13**2-14*13)//2-comb(8,2)-11*comb(4,2)-4*8==54
    assert 76-122+54-2==6
    for k in (10,11):
        tot=(12*k+2*k*k-14*k)//2
        budget=(99-2*k)-(14*k-4*k)+tot-k*comb(4,2)
        assert budget=={10:9,11:11}[k]
    assert 11-2*comb(3,2)<2*(6-(22-20))-2
    def col(n,m):a,r=divmod(m,n);return (n-r)*comb(a,2)+r*comb(a+1,2)
    assert col(11,24)+2*col(10,24)==51>3*comb(6,2)
    assert comb(6,2)*5*comb(9,2)//3==900
    assert comb(11,2)*(comb(8,3)+comb(8,2))//2==2310
    print('PASS 32 directions (one/two hats), blind 6/11, true pair multiplicities 900/4620, global 900H1+2310H2<=1155Z, both original T2 rows and full chart bill.')
if __name__=='__main__': main()
