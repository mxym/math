from deck import *
from itertools import product
def cap(M,F,S,V,D,g,a,w):
 N=len(M); core=range(N); P=M[0];Q=M[1]
 R=mask(i for i in range(2,N)if 2-bool(P>>i&1)-cnt(P&M[i])==1)
 def good(X):
  if cnt(X&P)!=1 or cnt(X&Q)!=1 or cnt(X)>14:return False
  for i in core:
   if cnt(X&M[i])+int(X>>i&1)>2:return False
  ll=[j for j in core if X>>j&1]
  for i,j in combinations(ll,2):
   if cnt(M[i]&M[j])+int(M[i]>>j&1)>=2:return False
  f=lambda v:sum(v[i]for i in ll)
  # (+)p,(-)n known exclusions on green root/g fibers set external station neutral g=a=0.
  if f(V) or f(S[1]) or f(S[2]) or f(w):return False
  return all(f(ff)==0 and sum(v[i]!=0 for i in ll)<=4 for ff in F for v in [ff])
 A=[i for i in core if R>>i&1];t=0
 for bits in range((1<<len(A))//2 or 1):
  X=3|sum(1<<i for j,i in enumerate(A)if bits>>j&1)
  if good(X) and good((R^(X&~3))|3):t+=1
 return t
