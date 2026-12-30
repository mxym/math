from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
import sys,hashlib,json,base64,gzip,subprocess,os,tempfile
P=Path(__file__).resolve().parent
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def props(g,marks,n):
 H=[[22 if i==j else -5 if g>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1 else 4 for j in range(n)]for i in range(n)]
 S=[r[:]for r in H];inds=[];ix=list(range(n))
 for t in range(n):
  if any(S[i][i]<0 for i in range(t,n)):return None
  k=next((i for i in range(t,n)if S[i][i]),None)
  if k is None:
   if any(S[i][j] for i in range(t,n)for j in range(t,n)):return None
   break
  S[k],S[t]=S[t],S[k];ix[k],ix[t]=ix[t],ix[k]
  for r in S:r[t],r[k]=r[k],r[t]
  inds.append(ix[t]);pr=S[t][t]
  for i in range(t+1,n):
   for j in range(t+1,n):S[i][j]-=F(S[i][t]*S[t][j],pr)
 # The independent basis below is the lexicographically first set of independent principal columns, as H is PSD.
 I=sorted(inds);r=len(I);A=[[F(H[i][j])for j in I]+[F(i==j)for j in I]for i in I]
 for i in range(r):
  p=A[i][i];assert p>0;A[i]=[t/p for t in A[i]]
  for k in range(r):
   if k!=i:z=A[k][i];A[k]=[t-z*u for t,u in zip(A[k],A[i])]
 Q=[row[r:]for row in A];D=lcm(*(t.denominator for row in Q for t in row));Q=[[int(t*D)for t in row]for row in Q];B=[];U=[];Y=[];V=[];E=[]
 for b in marks:
  y=[9*(b>>i&1)-2 for i in range(n)];w=[y[i]for i in I];v=[dot(row,w)for row in Q];e=dot(w,v)
  if any(dot([row[i]for i in I],v)!=a*D for row,a in zip(H,y))or e>28*D:continue
  B.append(b);U.append(99 if e<=D else min(99,27*D//(e-D)));Y.append(w);V.append(v);E.append(e)
 return H,B,U,Y,V,E,D
