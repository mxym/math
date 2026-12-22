#!/usr/bin/env python3
"""Exact Farkas replay: blind fixed positive in a six-double 569 triple."""
from itertools import product,combinations,combinations_with_replacement
from math import comb
import base64, gzip, hashlib, json
from collections import Counter
N=25
D=[[4*i+j for j in range(4)] for i in range(3)]
R=[12,13,14]; t=15; p=16; S=[17,18,19]; T=20; X=21; Y=22; Z=23; zz=24
P=(X,Y,zz)
sizes=[1]*17+[6]*3+[6,8,4,45,1]
A=[set() for a in range(17)]
for i in range(3):
 for q in (0,2):A[D[i][q]].add(R[i]);A[R[i]].add(D[i][q])
 for q in (0,1):A[D[i][q]].add(p);A[p].add(D[i][q])
Sc=[(0,2,3),(1,2,3),(0,1),(0,3),(1,2),(1,3)]
cols=[]
def adds(root,L,tag=(),pc=None):
 if pc is None:
  assert sum(L.values())==14,(root,L,tag)
  cols.append((root,[L.get(i,0) for i in range(N)],tag));return
 for i in range(min(pc,8-(root==X))+1):
  for j in range(min(pc-i,4-(root==Y))+1):
   q=pc-i-j
   if not 0<=q<=1-(root==zz):continue
   B=L.copy();B[X]=i;B[Y]=j;B[zz]=q
   adds(root,B,tag)
for i in range(3):
 for d in D[i]:
  nR=int(R[i] in A[d]);nP=int(p in A[d]);n=nP+nR; pov=2+n
  adds(d,Counter({**{v:1 for v in A[d]},S[i]:4-nR,Z:10-nP-pov}),pc=pov)
 r=R[i]
 adds(r,Counter({**{d:1 for d in A[r]},**{S[j]:2 for j in range(3) if j!=i},
                 X:1,Y:2,zz:1,Z:4}))
 for k,K in enumerate(Sc):
  other=[j for j in range(3) if j!=i]; dS=4-len(K)
  for qs in product(*(range(2) for j in other)):
   rs=[R[j] for j,q in zip(other,qs) if q];n=len(rs)
   dP=len(K)+n-2
   L=Counter({**{D[i][j]:1 for j in K},**{r:1 for r in rs},
      **{S[j]:dS-q for j,q in zip(other,qs)},Z:8-n})
   adds(S[i],L,('S',i,k),pc=dP)
adds(t,Counter({X:2,Y:4,Z:8}))
adds(p,Counter({**{j:1 for j in A[p]},X:8}))
for ix in (0,1,2):adds(T,Counter({X:ix,Y:2-ix,Z:12}))
adds(T,Counter({X:1,zz:1,Z:12}))
adds(T,Counter({Y:1,zz:1,Z:12}))
for h in (1,2,3):
 opts=[]
 for i in range(3):
  if h==1:opts.append([set((d,)) for d in D[i]])
  if h==2:opts.append([set()]+[set((d,)) for d in D[i]])
  if h==3:opts.append([set()])
 for ds in product(*opts):
  aa=[h+len(x) for x in ds]
  ns=[4+h-sum(aa[j] for j in range(3) if j!=i) for i in range(3)]
  for rr in product(*(range(min(1,c)+1) for c in ns)):
   Rset={R[i] for i in range(3) if rr[i]};sR=len(Rset)
   for root in (X,Y,Z,zz):
    pp=int(root==X)
    qqs=(0,1) if root in (X,Z) else ((1,) if root==Y else (0,))
    for tt in qqs:
     if tt and root in (X,Z) and sR:continue
     if root==zz and sR!=3:continue
     aaset=set().union(*ds)|Rset|({t} if tt else set())|({p} if pp else set())
     if any(len(A[i]&aaset)>2-(i in aaset) for i in range(17)):continue
     dP=h+tt+sum(len(x) for x in ds)+sR+pp-(2 if root==Z else 6)
     if dP<0 or (root!=Z and dP>1):continue
     dZ=14-(h-tt)-len(aaset)-sum(ns)+sR-dP
     if dZ<0:continue
     adds(root,Counter({**{v:1 for v in aaset},**{S[i]:ns[i]-rr[i] for i in range(3)},T:h-tt,Z:dZ}),('Z',h),pc=dP)
rhs={('N',i):sizes[i] for i in range(N)}
rhs.update({('Smark',i,k):1 for i in range(3) for k in range(6)})
rhs.update({('h',i):o for i,o in [(1,20),(2,36),(3,2)]})
rhs['Pedge']=2
for a,b in combinations(range(N),2):rhs['bal',a,b]=0
for a,b in combinations_with_replacement(range(N),2):rhs['pair',a,b]=4*sizes[a]*sizes[b] if a!=b else sizes[a]*(sizes[a]-1)*2
ids={k:i for i,k in enumerate(rhs)}

def inequality_keys(root,a):
 f=[i for i in list(range(17))+[zz] if a[i]]
 yield from (('tri',v) for v in combinations(f,3))
 if root in P and sum(a[q]for q in P)==1:
  yield from (('end',v) for v in combinations(f,2))
tc={}
for root,a,tag in cols:
 for k in inequality_keys(root,a):tc.setdefault(k,len(tc))
blob=gzip.decompress(base64.b64decode('H4sIAAAAAAACA92YCZKjMAxFL0SqrF06S9fc/xrznWoIASYLIb1MSDUO2LKWJ9nuj1Ll4USNy4pLfPig1j/kw9Q4Vf+kXhpH9bnROGrUv560ttE43Wx948CnX76v9Ww3aU6NHpdazCYas3fGZtroi+18NqSP2qeaLa7s+wrFM9nN63DB6dlcNl9ZKru0HxW2l1rCaV+bThuPbqXTT0mi/Wa+KzmOxf9/gH4nzM+Gdo3ruyHdr/5++I7A6ydD9Sos79rHvH3LdOiG7QgHqlSyvjXWyMCWvOlbp2oVgwS6CLRgbVHYWweVkMdl8DNjdnXdG6Dklnat4EZ3axSBI4NIIfPuou/qYoLcDTwL/Ud4HO+yZZcuJHbTGmnEJDUvlvgbXEPgMCPQzaRlul96JGR2JXCII3wxjZMG3Fhi5FdlbR5tDFLOO3Z5MkH4HbuY4S4Y71KRClU5zJtP95OXFumQ1kytO8KCE3GVZIFTBpjcqmRwonR0SEkz5qGacfXyqmKcOMJVU8FSsRnFSZ2pQUUY3ss0UTDumE2vGkxlCftKJStmTi3D+TgMFbigUwwBheH52XTcZwFP6uja+Nq3HOfjtSLeKWhIJGKB+boBnXCJ0gy9HhVqZ/haGRwwMHwV8IKyBQyAOMZJvU8lBVCJB25WwbTB0RkBRBDU9E5zw+BgQmigv3ZwYRfen6LcRXukRbrBYICduQfPSsH3wEZq3sPsDdbpC3kzxWHMm9vnyEVKjBmwSo13psSk8pgSF7gX1C9pH+FeUf8S7ZSVVXZpYJ+gDq8IVzRMtx5jkKvOGyyPlE9QZ7jAzL0oj4XuszCM2TXCVhlwwDzEcB1UWFEKQfBlu+A6s/9YTG+fvBYALkvxBOJBAK7r5ydiS7SW9XNC7BW0lqXvYvaKm43aNxK0C5yRgxUgKzDmMV0gsgMMbsxKNd1vcwGLui/ZEYQZs3AnpQRUrAYWTrAfGtUgMClsa7qNaZZCp9l2THN6Qvkd4t0zz/+DTRXv6b3RwJkuqotJAoCBsGA9ln4uvKgEqZ/L9e5dsjaIqD5fAf/55ghBB3O9kGHtrL7QTY15bUdhohyoAAgoVMF62yHLBM1bQnaMfXzIptEoHnB2rw3Ip+DtToidFMo2VWBPTd3bOGh739O74DovAcgvbDEC964LI87YWxBhzai5Zf26+nHveqjzb5D4ndeTCm50nz3iQG7l8TqCaOwPfqoHv1C7Nzn4N7rCDHsNevbVb792m8YtGSvqfaHfjtgdEx/zwJ8/fwHAkcBfcR4AAA=='))
assert hashlib.sha256(blob).hexdigest()=='22712aa99009400dff445637e9692326fc77e4096b82fc3c9a5a01abdead219c'
nc,price,dual=json.loads(blob)
assert nc==len(cols)==9442 and len(rhs)==672 and len(tc)==741
assert len(dual)==len(rhs)+len(tc) and all(isinstance(x,int) for x in dual)
de=dict(zip(rhs,dual[:len(rhs)]));di=dict(zip(tc,dual[len(rhs):]))
assert min(di.values())>=0
actual=sum(de[k]*b for k,b in rhs.items())+sum(di.values())
assert actual==price==-1029592936
minimum=None
pairs=list(combinations_with_replacement(range(N),2))
for root,a,tag in cols:
 q=de['N',root]
 if tag and tag[0]=='S':q+=de['Smark',tag[1],tag[2]]
 if tag and tag[0]=='Z':q+=de['h',tag[1]]
 if root in P:q+=de['Pedge']*sum(a[i]for i in P)
 for d,val in enumerate(a):
  if d<root:q-=de['bal',d,root]*val
  if d>root:q+=de['bal',root,d]*val
 for m,n in pairs:
  q+=de['pair',m,n]*(2*a[m]*a[n]+(2*a[n] if root==m else 0) if m!=n else
      a[m]*(a[m]-1)+(a[m] if root==m else 0))
 q+=sum(di[k] for k in inequality_keys(root,a))
 assert q>=0
 minimum=q if minimum is None else min(minimum,q)
assert minimum==0
print(f'PASS: {nc} original columns; {len(rhs)} equalities, {len(tc)} inequalities; RHS={actual}, min={minimum}')
