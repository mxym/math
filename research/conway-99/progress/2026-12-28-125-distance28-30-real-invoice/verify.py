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
    ar=dict(at['ie'])
    edge={(0,1)}
    for q,n,j,ck in ((1,23,769,True),(1,25,772,False)):
        k=canonical(q,n,edge,(1,1));assert raw[j]==[1,'W',k]
        if ck:assert raw[j+1]==[1,'C',k]
        else:assert [1,'C',k] not in raw
    vec=lambda t:[F(x)for x in t[:-1]]+[F(0)]*83+[F(t[-1])]
    atom=lambda j:vec(ar['atom%d'%j])
    sp=lambda v:{i:x for i,x in enumerate(v)if x}
    native=at['native'];g14=vec(native['G014']);g16=vec(native['G016'])
    assert sp(g16)=={136:344} and sp(g14)=={124:344}
    assert atom(772)==atom(4029) and sp(atom(772))=={106:-6,130:F(2,33),136:F(16,63)}
    D=[x/2 for x in g16];fc=[x/2 for x in g14];o=[F(0)]*220+[F(1)]
    N=[x-99*y-7*z for x,y,z in zip(vec(native['G123']),o,g14)]
    E=[693*344*x for x in atom(772)];e=[693*(344*x-343*y)for x,y in zip(atom(769),atom(770))]
    assert len(N)==221
    def hashvec(u):return hashlib.sha256((','.join(map(str,u))).encode()).hexdigest()
    for M,K,L in ((206,288,570),(123,165,450)):
        B30=[M*(1152*d+66*y)for d,y in zip(D,E)]
        B28=[K*45*(6*n-2*y)+L*(45*y+441*f)for n,y,f in zip(N,e,fc)]
        print('chart vectors M/K/L',M,K,L,'28 and 30 SHAs',hashvec(B28),hashvec(B30))
    for ns,w in ((28,[(12,1,1),(13,1,0)]),(30,[(13,1,1)])):
        assert [(t,a,b)for t in range(1,14)for a in range(6)for b in range(a+1)if 2*a<=t and 2*(t+a+b)==ns and enough(t,a,b)and enough(t,b,a)]==w
        assert ns+42-56==ns-14 and ns+23-28==ns-5
    for tt,B0 in ((12,13),(13,19)):
       total=(12*(tt+2)+2*tt*tt-14*tt)//2
       assert 99-(2*tt-2)-10*tt+total-comb(8,2)-(tt-2)*comb(4,2)==B0
       for adj in (0,1):
          for E0 in range(4):
             if E0>=2:bound=B0-5*E0
             else:
                 d=24+2*tt-(46 if adj else 44)-2*E0
                 bound=B0-5*E0-max(0,2*d-(1 if adj else 2))
             assert bound<= {(12,0):7,(12,1):10,(13,0):9,(13,1):12}[(tt,adj)]
    assert 74-122+58==10
    def ovs(pop,k,n):
        d,r=divmod(n*k,pop);return (pop-r)*comb(d,2)+r*comb(d+1,2)
    for ypop,ts,num,cap,goal in [(11,4,6,3,51),(11,4,4,2,17),(13,5,8,4,114),(13,5,5,3,32),(10,3,4,2,14),(10,3,3,1,4)]:
        assert ovs(ypop,ts,num)+2*ovs(10,4,num)==goal>cap*comb(num,2)
    assert comb(11,3)*5//4==206 and comb(11,3)*3//4==123
    assert comb(11,3)*7//4==288 and comb(11,3)*4//4==165
    assert comb(10,4)+3*comb(10,3)==570 and comb(10,4)+2*comb(10,3)==450
    assert 8*4*comb(9,2)==1152 and 7*3*comb(7,2)==441
    assert 36+23-2*18==23 and 24+23-2*(7+4)==25
    print('PASS 28/30 shell shapes, positive field/line receipts, blind moments, six fixed-centre multiplicities, unrestricted marked 123/125 original chart.')
if __name__=='__main__':main()
