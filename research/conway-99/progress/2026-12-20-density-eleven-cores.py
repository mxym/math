"""Eleven-vertex, 22-edge induced cores in SRG(99,14,1,2), rooted enumeration."""
from collections import defaultdict,Counter
from itertools import combinations,combinations_with_replacement,permutations
from pathlib import Path
import sys
r=Path(__file__).resolve().parent
P=list(combinations(range(6),2));E=list(combinations(range(4),2));SH=[[a for a in range(16) if a.bit_count()<=2]][0]
def ed(A,i,j):A[i]|=1<<j;A[j]|=1<<i
def bb(row):
 while row:
  b=row&-row;yield b.bit_length()-1;row-=b
def good(A):
 return all((A[i]&A[j]).bit_count()<=2-(A[i]>>j&1) for i in range(len(A))for j in range(i))
def gen():
 G=defaultdict(list)
 for x in range(1<<15):
  a=[0]*6
  for j in bb(x):ed(a,*P[j])
  G[tuple(z.bit_count()for z in a)].append(a)
 for m in range(3):
  mEdges=[(0,1),(2,3)][:m];degR=tuple(3-int(i<2*m)for i in range(4));sym=[s for s in permutations(range(4))if {tuple(sorted((s[a],s[b])))for a,b in mEdges}==set(mEdges)];degL=[0]*4
  def enum(z,aa):
   if len(aa)==6:
    if tuple(degL)!=degR:return
    if any(tuple(sorted(sum(1<<s[j]for j in bb(a))for a in aa))<aa for s in sym):return
    if any(sum(((a>>i)&(a>>j)&1)for a in aa)>1-int((i,j)in mEdges)for i,j in E):return # already share root
    for ar in G[tuple(4-a.bit_count()for a in aa)]:
     A=[30]+[1]*4+[0]*6
     for i,j in mEdges:ed(A,i+1,j+1)
     for i,a in enumerate(aa):
      for j in bb(a):ed(A,i+5,j+1)
      A[i+5]|=ar[i]<<5
     if not good(A):continue
     yield A
    return
   for k in range(z,len(SH)):
    a=SH[k]
    for j in bb(a):degL[j]+=1
    if all(degL[j]<=degR[j]<=degL[j]+5-len(aa)for j in range(4)): yield from enum(k,aa+(a,))
    for j in bb(a):degL[j]-=1
  yield from enum(0,())
def canon(A):
 # Vertex refinement (ranked full color-neighborhood signatures), followed by first-class individualizations; leaves return adjacency code.
 def rec(C):
  while 1:
   sig=[(C[v],*sorted(C[i]for i in bb(m)))for v,m in enumerate(A)];key={s:j for j,s in enumerate(sorted(set(sig)))};N=[key[s]for s in sig]
   if len(set(C))==len(set(N)):break
   C=N
  if len(set(N))==len(A):
   t=[N.index(i) for i in range(len(A))];return tuple(sum(1<<N[y]for y in bb(A[x]))for x in t)
  D=Counter(N);_,c=min((sz,c) for c,sz in D.items()if sz>1);f=max(N)+1
  return min(rec(N[:v]+[f]+N[v+1:])for v in range(len(A))if N[v]==c)
 return rec([0]*len(A))
def shell(A):
 # 22 coclique vertices labeled by (pair, index).
 d=[(i,j)for i in range(11)for j in range(i)for k in range(2-int(A[i]>>j&1)-(A[i]&A[j]).bit_count())];assert len(d)==22
 B=list(A)+[0]*22
 for t,(i,j)in enumerate(d):ed(B,i,t+11);ed(B,j,t+11)
 return B
if __name__=='__main__':
 Q=list(gen());G=sorted({canon(a)for a in Q});print(len(Q),len(G),flush=True)
 with open(r/'hoffman-eleven-33.in','w')as f:
  for A in G:print(33,*shell(A),file=f)
 with open(r/'hoffman-eleven-11.in','w')as f:
  for A in G:print(11,*A,file=f)

