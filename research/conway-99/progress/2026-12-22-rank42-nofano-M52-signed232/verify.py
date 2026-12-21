"""Verify the rational image and the entire eight-field inventory."""
from fractions import Fraction as Q
from pathlib import Path
from math import lcm
import json,sys
P=Path(__file__).resolve().parent
J=json.loads((Path(sys.argv[1])if len(sys.argv)>1 else P/'matrix.json').read_text())
B=json.loads((P/'matrix.json').read_text())
assert all(J[k]==B[k]for k in ('V','W','R'))
V=[tuple(x) for x in J['V']];W=[tuple(x)for x in J['W']]
assert len(V)==len(set(V))==len(W)==len(set(W))==8
A=[list(map(Q,r))for r in J['R']]
assert len(A)==14 and all(len(r)==8 and sum(r)==0 for r in A)
R=[r+[Q(i==j)for j in range(14)]for i,r in enumerate(A)]
r=0
for j in range(8):
 p=next((i for i in range(r,14)if R[i][j]),None)
 if p is None:continue
 R[p],R[r]=R[r],R[p]; v=R[r][j];R[r]=[x/v for x in R[r]]
 for i in range(14):
  if i!=r:
   v=R[i][j];R[i]=[a-v*b for a,b in zip(R[i],R[r])]
 r+=1
assert r==6
L=[]
for row in R[r:]:
 assert not any(row[:8])
 w=row[8:];d=lcm(*(x.denominator for x in w));L.append([int(x*d)for x in w])
def comp(n,k):
 if k==1:yield (n,);return
 for x in range(n+1):
  for u in comp(n-x,k-1):yield (x,*u)
seen=0;sol=[]
for t in range(5):
 for Y in comp(t,8):
  for U in comp(8-2*t,8):
   seen+=1
   X=[a+b for a,b in zip(U,Y)]
   d=[a-X[0]for a in X[1:]]+[b-Y[0]for b in Y[1:]]
   if all(sum(a*b for a,b in zip(row,d))==0 for row in L):
    sol.append((X,Y))
assert seen==36693 and sol==[([1]*8,(0,)*8)]
print('PASS: 14x8 rank six; 36,693 exact inventories; unique all-varying-residue genuine 232 stock.')
