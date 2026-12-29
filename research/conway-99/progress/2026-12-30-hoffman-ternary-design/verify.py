from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import comb
import tempfile,subprocess,json,sys,gzip
P=Path(__file__).resolve().parent

def designs():
 colors=[(0,0,4),(0,3,1),(1,1,2),(2,2,0),(3,0,1)]
 expected={(6,6):(7,8,48,6,8),(9,9):(-1,12,18,36,12),(0,15):(7,70,0,0,0),(3,12):(3,40,24,12,-2),(6,9):(1,18,36,18,4)}
 from fractions import Fraction as F
 for (a,b),xs in expected.items():
  rows=[(1, p,m,comb(p,2),p*m,comb(m,2))for p,m,z in colors]
  R=[[F(x)for x in [*(r[i]for r in rows),rhs]] for i,rhs in enumerate((77,14*a,14*b,a*(a-1),2*a*b,b*(b-1)))]
  for k in range(5):
   j=next(j for j in range(k,len(R))if R[j][k]);R[k],R[j]=R[j],R[k];t=R[k][k];R[k]=[v/t for v in R[k]]
   for j in range(len(R)):
    if j!=k:
     t=R[j][k];R[j]=[u-t*v for u,v in zip(R[j],R[k])]
  assert [x[-1]for x in R]==[*xs,0]
 # coefficient of X^3 Y^4, recording powers of omega as exponents mod 3. Sum the opposite words.
 def coeff(a,b):
  D=Counter({(0,0,0):1})
  for z in [1]*a+[2]*b+[0]*(22-a-b):
   Q=D.copy()
   for (p,m,r),v in D.items():
    if p<3:Q[p+1,m,(r+z)%3]+=v
    if m<4:Q[p,m+1,(r-z)%3]+=v
   D=Q
  return 2*D[3,4,0]-D[3,4,1]-D[3,4,2]
 assert [coeff(*k)for k in expected]==[-1860,-1320,30135,-1347,1866]
 assert (comb(22,3)*comb(19,4)+40*3)%81==27
 print('PASS five block profiles; surviving type contributions all 3 mod 81; dimension-4 rejected')
def enumerator():
 with tempfile.TemporaryDirectory()as tmp:
  x=Path(tmp)/'enum';subprocess.run(['c++','-std=c++17','-O3',str(P/'enumerate.cpp'),'-o',str(x)],check=True)
  s=subprocess.check_output([str(x)]);assert s== (P/'orbits.txt').read_bytes()
def check(i,labels):
 pts=[(s%3,s//3%3,s//9)for s,k in enumerate(labels)for _ in range(k)]
 assert len(pts)==22
 blocks=[s for s in combinations(range(22),4)if all(sum(pts[x][j] for x in s)%3==0 for j in range(3))]
 pairs=list(combinations(range(22),2));freq=Counter(t for s in blocks for t in combinations(s,3));trip=sorted(x for x,y in freq.items()if y>=2)
 # design + explicit (only) structural assumption: three shared C vertices impossible for distinct exterior sites.
 occ=[(tuple(pairs.index(p)for p in combinations(s,2)),tuple(trip.index(t)for t in combinations(s,3)if t in trip))for s in blocks]
 tree=json.loads(gzip.decompress(__import__('base64').b64decode((P/'trees.gz.b64').read_bytes())))[i];it=iter(tree);chosen={};nl=ns=0;gmin=10**100
 def dfs():
  nonlocal ns,nl,gmin
  s=next(it)
  if s[0]=='B':
   j=s[1];assert 0<=j<len(blocks) and j not in chosen
   for b in [0,1]:chosen[j]=b;dfs()
   del chosen[j];ns+=1
  else:
   assert s[0]=='L'
   _,aa,bb,g=s;a=dict(aa);b=dict(bb)
   assert len(a)==len(aa) and len(b)==len(bb) and all(0<=j<len(pairs) and isinstance(w,int)for j,w in aa)and all(0<=j<len(trip) and w>0 for j,w in bb)
   cap=0
   for j,(ij,ts)in enumerate(occ):
    v=sum(a.get(j,0)for j in ij)-sum(b.get(j,0)for j in ts);cap+=v*chosen[j]if j in chosen else max(0,v)
   assert 2*sum(a.values())-sum(b.values())-cap==g>0
   nl+=1;gmin=min(gmin,g)
 dfs();assert next(it,None)is None
 print('PASS orbit',i,'blocks',len(blocks),'branches',ns,'strict leaves',nl,'minimum gap',gmin,flush=True)
if __name__=='__main__':
 designs();enumerator()
 rr=[list(map(int,s.split()[3:]))for s in (P/'orbits.txt').read_text().splitlines() if s.startswith('rep')]
 assert len(rr)==8
 for i,r in enumerate(rr):check(i,r)
