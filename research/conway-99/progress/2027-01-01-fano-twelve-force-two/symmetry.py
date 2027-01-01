from itertools import combinations
from collections import Counter
from pathlib import Path
def graph(code):
 n=12;G=[[0]*n for _ in range(n)]
 for i in range(n):
  for j in range(i):G[i][j]=G[j][i]=ord(code[i*(i-1)//2+j])-67
 return G
def orbits(G):
 n=len(G);R=list(range(n));sg=lambda x:1 if x>0 else -1
 keys=[tuple(sorted((abs(G[i][j]),tuple(sorted(G[i][j]*G[j][k]*G[k][i]for k in R if k not in(i,j))))for j in R if j!=i))for i in R]
 aut=[]
 def go(Q,e):
  i=len(Q)
  if i==n:aut.append((Q,e));return
  for j in R:
   if j in Q or keys[i]!=keys[j]:continue
   v=1 if not i else sg(G[0][i]*G[Q[0]][j])
   if all(G[i][k]==v*e[k]*G[j][l]for k,l in enumerate(Q)):go(Q+[j],e+[v])
 go([],[])
 rows=[]
 for i in R:
  B=[j for j in R if abs(G[i][j])==1];m=(1<<len(B))-1;tab=list(range(m+1))
  for Q,e in aut:
   if Q[i]!=i:continue
   bm=[1<<B.index(Q[v]) for v in B];flip=sum(b for b,v in zip(bm,B) if e[v]<0)
   # c_i= F dot s_i; reorientation of F rows only; support unchanged.
   seq=[flip]
   for b in bm:seq.extend([b^v for v in seq])
   for k,a in enumerate(seq):tab[k]=min(tab[k],a,m^a)
  chosen=[k for k,v in enumerate(tab) if k==v];rows.append(chosen)
 return rows,len(aut)
