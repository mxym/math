"""Extend each ten-payment motherboard by *arbitrary* actual Fano lines. No external packages."""
from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
CHARTS=[
 '000000000010001010010110000000101001101000100',
 '000000000010001010010110000000101001000110010',
 '000000000010001010010110000000101001100100101',
 '000000000010001010010001010000011000111100000',
 '000000000000001100000010000000100000000100000',
]
def inv(A,m=None):
 n=len(A);E=[[F(v) if m is None else v%m for v in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  t=next((j for j in range(i,n) if E[j][i]),None)
  if t is None:return None
  E[i],E[t]=E[t],E[i]
  if m is None:E[i]=[x/E[i][i] for x in E[i]]
  else:
   k=pow(E[i][i],-1,m);E[i]=[x*k%m for x in E[i]]
  for j in range(n):
   if j!=i:
    a=E[j][i];r=[x-a*y for x,y in zip(E[j],E[i])];E[j]=r if m is None else [x%m for x in r]
 return [row[n:] for row in E]
def mv(M,v):return [sum(a*b for a,b in zip(row,v)) for row in M]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def extend(st):
 A=[[0]*10 for _ in range(10)]
 for (i,j),a in zip(((i,j)for i in range(10) for j in range(i)),st,strict=True):A[i][j]=A[j][i]=int(a)
 G=[[0 if i==j else 2+2*A[i][j] for j in range(10)] for i in range(10)]
 K=[[35 if i==j else -1-9*A[i][j] for j in range(10)] for i in range(10)]
 # Distinct actual Fano lines have absolute product 2 or 4. Residues of the ten reference
 # lines are oriented by their common paying Y, so each off-diagonal is actually positive.
 B=idx=None
 for ii in combinations(range(10),6):
  X=inv([[G[i][j] for j in ii] for i in ii],7)
  if X is not None:idx=ii;B=X;break
 assert B is not None
 # This principal six-minor reconstructs the complete base GF(7) Gram.
 proj=[[G[i][j] for j in idx] for i in range(10)]
 for i in range(10):
  assert all((x-y)%7==0 for x,y in zip(mv(proj,mv(B,proj[i])),G[i]))
 Ki=inv(K);assert Ki is not None
 allowed={2,3,4,5};acts=[];counts=Counter()
 for w in product(sorted(allowed),repeat=6):
  co=mv(B,w);yp=[x%7 for x in mv(proj,co)]
  if yp[0] not in (2,4) or not set(yp)<=allowed or dot(w,co)%7:continue
  counts['isotropic']+=1
  cov=[-10 if k in (3,4) else -1 for k in yp]
  iv=mv(Ki,cov);r=35-dot(cov,iv)
  if r<0:continue
  acts.append((w,co,cov,iv,r));counts['one']+=1
 for (w,a,v,iv,r),(u,b,t,it,s) in combinations(acts,2):
  edge=dot(w,b)%7
  if edge not in allowed:continue
  counts['two-mod']+=1
  eta=(-10 if edge in (3,4) else -1)-dot(v,it)
  if eta*eta<=r*s:counts['two']+=1
 return counts
if __name__=='__main__':
 for idx,st in enumerate(CHARTS):
  c=extend(st);print(idx+1,dict(c))
  assert c['one']==[0,0,0,5,160][idx] and not c['two']
 print('PASS: each of all five ten-ticket mothers admits at most one further physical Fano line, whether or not it pays that native Y.')
