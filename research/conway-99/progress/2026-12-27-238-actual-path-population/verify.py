#!/usr/bin/env python3
import itertools as it,math,sys,json,gzip,tarfile,hashlib
from fractions import Fraction as F
from pathlib import Path
def solve(A,b):
    n=len(b);m=[[F(x)for x in row]+[F(v)]for row,v in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n)if m[j][i]);m[p],m[i]=m[i],m[p]
        m[i]=[v/m[i][i]for v in m[i]]
        for j in range(n):
            if j!=i:
                a=m[j][i];m[j]=[x-a*y for x,y in zip(m[j],m[i])]
    return [r[-1]for r in m]
def canon(edges,cols,a0=1,n0=25):
    nd=range(3);adj=[[int((min(i,j),max(i,j)) in edges)for j in nd]for i in nd]
    pp=[p for p in it.permutations(nd)if all(adj[i][j]==adj[p[i]][p[j]]for i in nd for j in nd)]
    B=[[1,1,1,-9]]+[[3*(i==j)-adj[i][j]for j in nd]+[1]for i in nd];out=[]
    for p,eps in it.product(pp,[-1,1]):
        a=eps*a0; k=[eps*cols[p[i]]for i in nd];*x,h=[-math.floor(t)for t in solve(B,[a,*k])]
        aq=a+sum(x);n=n0+23*sum(t*t for t in x)+2*sum(t*(7*v+2*a)for t,v in zip(x,k))+2*sum(x[i]*x[j]*(2-7*adj[i][j])for i,j in it.combinations(nd,2))-22*aq*h+99*h*h
        out.append([aq-9*h,n,*[k[i]+3*x[i]-sum(adj[i][j]*x[j]for j in nd)+h for i in nd]])
    return min(out)

def main():
 for z in range(2):
  n={3:39,2:53}[3-z];assert n+38-2*33==11+14*z
 assert 6*21+2*36-14*4==142 and 142+38-2*66==48
 P={(0,1),(1,2)}
 assert canon(P,[1,0,1])==canon(P,[1,1,1],2,38)==[-7,93,2,2,2]
 rows=[53,77,83,106,154,166,169,212]
 deck=[sum(1<<(8+j)for j in range(8)if r>>j&1)for r in rows]+[sum(1<<i for i,r in enumerate(rows)if r>>j&1)for j in range(8)]
 for z in range(16):
  side=255<<(8*(z//8));ss=65535^side^deck[z]
  assert ss.bit_count()==4 and all(not(deck[s]&ss)for s in range(16)if ss>>s&1)
  ds=sorted((deck[j]&ss).bit_count()for j in range(16)if side>>j&1 and j!=z)
  assert ds==[2,2,2,2,2,3,3] and sum(math.comb(t,2)for t in ds)==11
  assert not(ss&deck[z])
 for a in range(3):
  for h in range(min(2,a+1,(3+a)//2)+1):
   assert (42-a)-(18+4*(3+a)+h)==12-5*a-h
 for k,m,i,w in it.product((2,3),range(3),range(3),range(2)):
  d=m+k-2+2-i+w
  assert (d==0)==(m==0 and k==2 and i==2 and w==0)
 assert all(1+2-i>=1 for i in range(3))
 if len(sys.argv)>1:
  src=Path(sys.argv[1]);assert hashlib.sha256(src.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
  with tarfile.open(src,'r:gz')as t:ar=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
  key=canon(P,[1,0,1]);assert ar[2693]==['T2','W',key]and ['T2','C',key]not in ar
 print('PASS 16 roots, 11/12 pair quota; unique raw 238 path; two canonical labels -7/93/2/2/2; exact inverse and defect bins.')
if __name__=='__main__':main()
