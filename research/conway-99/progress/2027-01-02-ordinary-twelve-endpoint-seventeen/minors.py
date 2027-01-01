from pathlib import Path
from itertools import combinations
from collections import Counter
import sys
def matches(B):
 ban=[0]*12
 for b in B:
  for i in range(12):
   if b>>i&1:ban[i]|=b
 def rec(R):
  if not R:yield ((12,13),);return
  i=(R&-R).bit_length()-1;u=R^(1<<i);v=u&~ban[i]
  while v:
   j=(v&-v).bit_length()-1;v^=1<<j
   for m in rec(u^(1<<j)):yield ((i,j),)+m
 yield from rec(4095)
def prepare(K):
 a=[r.copy() for r in K];order=list(range(len(a)));N=len(a);prev=1;steps=[]
 for k in range(N):
  if any(a[i][i]<0 for i in range(k,N)):return None
  best=min((i for i in range(k,N) if a[i][i]>0),key=lambda i:a[i][i],default=-1)
  if best==-1:
   if any(a[i][j] for i in range(k,N)for j in range(k,i)):return None
   break
  if best!=k:
   a[best],a[k]=a[k],a[best];order[best],order[k]=order[k],order[best]
   for row in a:row[k],row[best]=row[best],row[k]
  diag=a[k][k];off=[(order[i],a[i][k])for i in range(k+1,N)]
  steps.append((order[k],prev,diag,off))
  for i in range(k+1,N):
   for j in range(k+1,i+1):
    z=a[i][j]*diag-a[i][k]*a[j][k]
    a[i][j]=a[j][i]=z//prev
  prev=diag
 return steps
def decode(l):
 h,*u=l.split();t=len(u)//2;ex=list(map(int,u[:t]));d,f=Z[int(h)]
 S=[b|8192 for b in base[d]]+ex;n=len(S);G=[[16 if i==j else 0 for j in range(n)]for i in range(n)]
 lex=lambda c:-1 if c=='6' else int(c)
 g=iter(map(lex,f));q=iter(map(lex,u[-1]))
 for i in range(n):
  for j in range(i):G[i][j]=G[j][i]=next(g)if i<12 else lex(u[t+i-12][j]) if j<12 else next(q)
 return S,G
