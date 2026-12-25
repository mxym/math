"""Exact named-vertex conditional necessary columns; standard library only."""
from stations import *
def model(board):
 k,r,p,N=board;C,B=columns(k,r,p,N);n=len(N);S=[bits(j-1 for j in c if 1<=j<=n)for c in C];assert len(S)==len(set(S))
 D=[tuple(2-int(bool(s&1<<j))-pc(b&s)for j,b in enumerate(N))for s in S]
 Z=[bits(j for j,x in enumerate(d)if x==0)for d in D]
 assert all(min(y)>=0 for y in D)
 return C,B,S,D,Z
def pin(model,ids,J):
 C,B,S,D,Z=model;n=len(D[J]);t=len(B);s=S[J]
 b=B.copy()
 for j in C[J]:b[j]-=1
 b += [14-pc(s)]+list(D[J])
 out=[]
 for i in ids:
  x=S[i];v=pc(s&x)
  if v<=2:out.append(C[i])
  if v<=1 and not(x&Z[J]) and not(s&Z[i]):
   out.append(C[i]+[t]+[t+1+l for l in inds(x)])
 return out,b
