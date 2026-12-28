from itertools import permutations,product
from collections import Counter
from pathlib import Path
import json
R=(53,77,83,106,154,166,169,212);P=range(8);N=range(8,16)
# Fixed signed ordinary 016; any independent automorphism preserves its deficient-positive-pair cycle.
def edge(a,b):
 if a>b:a,b=b,a
 return int(a<8<=b and R[a]>>(b-8)&1)
def perms():
 ne={i:[j for j in P if i!=j and (R[i]&R[j]).bit_count()==1]for i in P};C=[0,ne[0][0]]
 while len(C)<8:C.append(next(j for j in ne[C[-1]]if j!=C[-2]))
 assert C[0]in ne[C[-1]];col={tuple(edge(x,y)for x in P):y for y in N};ret=[]
 for s in range(8):
  for t in (-1,1):
   perm=[None]*16
   for i,x in enumerate(C):perm[x]=C[(s+t*i)%8]
   for y in N:
    h=[0]*8
    for x in P:h[perm[x]]=edge(x,y)
    perm[y]=col.get(tuple(h))
   if None not in perm:ret.append(perm)
 return ret
D=perms();assert len(D)>0
def mark(a):return min(tuple(h[x]for x in a)for h in D)
# Roles f=(p,q,t,x) with x positive, g has x negative. p,q positive, t negative in both.
def roles(plus):
 s=set()
 for p,q in permutations(P,2):
  for t in N:
   if not(edge(p,t)or edge(q,t)):continue
   for x in (P if plus else N):
    if x in(p,q,t)or edge(p,x)or edge(q,x)or edge(t,x):continue
    s.add(mark((p,q,t,x)))
 return sorted(s)
def tables():
 L=set();swap=lambda r:mark((r[1],r[0],r[2],r[3]))
 for a,b in product(roles(True),roles(False)):
  if [edge(a[0],a[2]),edge(a[1],a[2])]!=[edge(b[0],b[2]),edge(b[1],b[2])]:continue
  k=(R[a[0]]&R[a[1]]).bit_count()+(R[b[0]]&R[b[1]]).bit_count()
  if k-edge(a[0],a[2])*edge(a[1],a[2])!=2:continue
  L.add(min((a,b),(swap(a),swap(b))))
 return sorted(L)
def board(a,b):
 F=list(range(16));G=[None]*16
 for y,x in zip(b,a):G[y]=x
 ix=iter(range(16,28));G=[next(ix)if v is None else v for v in G];B=[0]*28
 for S in (F,G):
  for u in P:
   for v in N:
    if edge(u,v):i,j=S[u],S[v];B[i]|=1<<j;B[j]|=1<<i
 return F,G,B
def ccok(B):return all((r&s).bit_count()<=2-(r>>j&1)for i,r in enumerate(B)for j,s in enumerate(B[:i]))
def output():
 L=tables();rows=[]
 for a,b in L:
  F,G,B=board(a,b)
  if ccok(B):rows.append([*a,*b,*F,*G,*B])
 print('signed-core-aut',len(D),'single F/G',len(roles(True)),len(roles(False)),'glued',len(L),'valid',len(rows),'t-degree',Counter(edge(v[0],v[2])+edge(v[1],v[2]) for v in rows))
 return rows
if __name__=='__main__':Path('prefix.txt').write_text(''.join(' '.join(map(str,l))+'\n'for l in output()))
