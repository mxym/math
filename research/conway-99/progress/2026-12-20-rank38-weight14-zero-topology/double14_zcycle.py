"""All 17-node simple graphs with exactly t leaves and t trivalent vertices; remaining bivalent, t=0,1,2."""
from itertools import product
from collections import Counter
from pathlib import Path
def partitions(n,lo=3):
 if not n:yield ();return
 for x in range(lo,n+1):
  for a in partitions(n-x,x):yield (x,)+a
def match(x):
 if not x:yield ();return
 for j in sorted(set(x[1:])):
  q=list(x[1:]);q.remove(j)
  for l in match(tuple(q)):yield tuple(sorted(((x[0],j),)+l))
def forms(t):
 n=2*t;perms=[[tuple(range(n))],[(0,1)],[(0,1,2,3),(0,1,3,2),(1,0,2,3),(1,0,3,2)]][t]
 def act(q,P):return tuple(sorted((min(P[i],P[j]),max(P[i],P[j]),z)for i,j,z in q))
 for ed in sorted(set(match(tuple(v for v,d in enumerate([3]*t+[1]*t)for i in range(d))))):
  def rec(E,l,nleft):
   if not E:
    if any(act(l,p)<l for p in perms):return
    for p in partitions(nleft):yield l,p
    return
   i,j=E[0]
   lo=3 if i==j else 1
   if l and l[-1][:2]==(i,j):lo=max(lo,l[-1][2],2)
   for d in range(lo,nleft+2):
    yield from rec(E[1:],l+((i,j,d),),nleft-(d-1))
  yield from rec(ed,(),17-n)
def adj(t,L,C):
 ed=[];n=2*t
 for i,j,d in L:
  st=[i]+list(range(n,n+d-1))+[j];n+=d-1;ed.extend(zip(st,st[1:]))
 for q in C:
  st=list(range(n,n+q))+[n];ed.extend(zip(st,st[1:]));n+=q
 assert n==17 and len(ed)==17;g=[0]*n
 for i,j in ed:assert i!=j and not(g[i]>>j&1);g[i]|=1<<j;g[j]|=1<<i
 assert Counter(x.bit_count()for x in g)==Counter({k:v for k,v in ((1,t),(2,17-2*t),(3,t))if v});return g
def det(B):
 n=len(B);d=1;sign=1
 for k in range(n-1):
  if not B[k][k]:
   z=next((i for i in range(k+1,n)if B[i][k]),None)
   if z is None:return 0
   B[k],B[z]=B[z],B[k];sign=-sign
  x=B[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):B[i][j]=(B[i][j]*x-B[i][k]*B[k][j])//d
  d=x
 return sign*B[-1][-1]
def run():
 for t in range(3):
  C=Counter();example={};V=set()
  for l,c in forms(t):
   if (l,c)in V:continue
   V.add((l,c));a=adj(t,l,c)
   F=[[3*(i==j)-int(x>>j&1)for j in range(17)]+[1]for i,x in enumerate(a)]+[[1]*17+[20]]
   q=det(F);o=(q>0)-(q<0);C[o]+=1;example[o]=l,c,q
  print(t,len(V),dict(C),example,flush=True)
if __name__=='__main__':run()
