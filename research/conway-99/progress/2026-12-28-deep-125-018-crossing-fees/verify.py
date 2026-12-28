"""Integer check of the two-field square ledger and the contact prices."""
from itertools import product,permutations
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys
P=range(99); S=range(4); E=(8,9)
L=[list(range(11+10*r,21+10*r)) for r in S]
B=[list(range(51+4*r,55+4*r)) for r in range(2)]
A={r:{(r-1)%4,(r+1)%4,4+r,4+(r-1)%4}|set(L[r]) for r in S}
A.update({8+i:{9-i,10}|set(B[i])|{L[r][2*i+j] for r in S for j in range(2)} for i in (0,1)})
assert all(len(z)==14 for z in A.values())
d={i:[3*(i==j)-int(j in A[i]) for j in P] for i in A}
D=lambda s:[sum(d[i][j]for i in s)for j in P]
de,ds=map(D,(E,S));M=[x-y for x,y in zip(ds,de)]
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
assert dot(M,M)==64
def mother(sec,choice,blind):
 p={0,3} if sec else {0,1};n=set(S)-p
 cp,cn=(7,5) if sec else (4,6)
 Y=p|set(E)|{cn}|{L[r][choice[r]]for r in n}
 Z=n|{10,cp}|{i for r in p for i in L[r][:4]}|{L[r][choice[r]] for r in p}|set(blind[0]+blind[1])
 assert len(Y)==7 and len(Z)==18 and not Y&Z
 return [int(i in Y)-int(i in Z)for i in P]
hist=Counter()
for b,l,r in product(range(16),range(3),range(3)):
 a=mother(0,[4]*4,[z[:2]for z in B])
 c=mother(1,[4+((b>>i)&1) for i in S],[z[:t]+z[2:4-t] for z,t in zip(B,(l,r))])
 f=[a[i]-c[i]-d[1][i]+d[3][i] for i in P]
 g=[a[i]+c[i]-de[i]-d[0][i]+d[2][i] for i in P]
 if dot(f,f)!=18 or dot(g,g)!=18:continue
 def shorecheck(edges):return all(z[i]*z[j]!=1 for z in (f,g)for i,j in edges)
 if not shorecheck([(i,j) for i in A for j in A[i]]):continue
 W=(a,c,[de[i]-a[i]for i in P],[de[i]-c[i]for i in P])
 for perm in permutations(B[1]):
  es=list(zip(B[0],perm))
  if not shorecheck(es) or any(sum(z[i]==z[j]==-1 for i,j in es)!=1 for z in W):continue
  hist[l,r]+=1
  assert not any(f[i] and g[i] for i in P)
  assert all((M[i]-abs(f[i])-abs(g[i]))%2==0 for i in P)
  for z in (f,g):
   U=[i for i in P if z[i]];X=[i for i in S if z[i]]
   assert len(X)==2 and z[X[0]]*z[X[1]]==-1
   assert Counter(M[i]for i in U)=={1:6,-1:12}
   assert not any(z[i]for i in list(E)+list(range(4,8))+[10])
   assert all(sum(z[j]==t for j in A[i])==2 for i in S if not z[i] for t in (-1,1))
   assert all(any(z[i] and j in A[i]for i in S) for j in range(4,8))
   H={j for j in U if j not in S and all(j not in A[i]for i in S)}
   assert H<=set(B[0]+B[1]) and Counter(z[i]for i in H)=={-1:2,1:2}
  h=lambda z,i:sum(z[j]==1 for j in A[i])
  assert [h(f,i)+h(g,i)for i in E]==[2,2]
  assert sorted(h(f,i)for i in E)==([1,1] if l==r else [0,2])
  assert M[:11]==[1,1,1,1,-2,-2,-2,-2,-2,-2,2]
assert hist=={(0,2):16,(1,1):2,(2,0):16},hist
assert F(23*18+4*comb(18,2)-14*36,4)-99==F(63,2)
assert 2*comb(9,2)-9*comb(4,2)==18 and 36*4//2==72
for k in range(19):
 q=lambda a,b:16+63-7*(a+b)+2*a*b*(63-7*k)
 assert [q(1,1),q(-1,-1),q(1,-1)]==[191-14*k,219-14*k,14*k-47]
 nt=q(1,-1)+50-2*32
 assert nt==14*k-61
 if nt>=21 and q(1,1)>=21:assert 6<=k<=12
 if k==7:assert nt+23-2*(7*3+2)==14
 if k==6:assert nt==23
 if k==12:assert q(1,1)==23
assert comb(4,2)//2==3 and comb(7,2)*20==420
cs=[]
for e in range(4):
 z=2*comb(17,2)-(1+e)-(6-2*e)*comb(6,2)-2*e*comb(7,2)
 assert z==181-13*e
 cs.append((1+e)*(z//4));assert cs[-1]<=45+39*e
assert cs==[45,84,114,140]
assert 2*comb(16,2)-3-comb(10,2)-3*comb(6,2)==147
assert 3*(147//4)*14==1512 and 3*2079==6237 and 72*172==12384
print("PASS",dict(hist),"exact field norm and endpoint prices",cs)
if len(sys.argv)>1 or (Path(__file__).resolve().parents[1]/'2026-12-23-rank38-four-family-overlap-2986').is_dir():
 import base64,gzip,json,hashlib,zipfile,io
 base=(Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parents[1])/'2026-12-23-rank38-four-family-overlap-2986'
 blob=base64.b64decode(b''.join((base/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 raw=gzip.decompress(zipfile.ZipFile(io.BytesIO(blob)).read('atlas.json.gz'))
 assert hashlib.sha256(raw).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
 at=json.loads(raw);ar=dict(at['ie']);nat=at['native']
 def vec(w):return list(map(F,w[:-1]))+[F(0)]*83+[F(w[-1])]
 def sp(w):return {i:z for i,z in enumerate(w)if z}
 f,n,N,a,b=map(vec,(nat['G014'],nat['G018'],nat['G123'],ar['atom769'],ar['atom770']))
 assert sp(f)=={124:344}and sp(n)=={135:344}
 es=[693*(344*x-343*y)for x,y in zip(a,b)]
 ns=[z-99*(i==220)-7*w for i,(z,w)in enumerate(zip(N,f))]
 rows=[[36*z for z in n],[3*z for z in es],[210*z for z in f],[45*t+39*e+756*z+6237*(i==220)for i,(t,e,z)in enumerate(zip(ns,es,f))]]
 assert sp(rows[0])=={135:12384}and sp(rows[2])=={124:72240}and all(len(w)==221 for w in rows)
 print('221 row SHAs; high fee omits literal 3*prisms:',[hashlib.sha256(','.join(map(str,w)).encode()).hexdigest()for w in rows])
