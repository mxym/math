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
# Role tuple = p,q,t,own-positive-opposite,own-negative-opposite.
def role():
 s=set()
 for p,q,x in permutations(P,3):
  for t,y in permutations(N,2):
   if edge(y,p)or edge(y,q)or edge(t,x)or not edge(x,y):continue
   if not(edge(p,t)or edge(q,t)):continue
   s.add(mark((p,q,t,x,y)))
 return sorted(s)
def tables():
 G=role();L=set()
 for a,b in product(G,repeat=2):
  if [edge(a[0],a[2]),edge(a[1],a[2])]!=[edge(b[0],b[2]),edge(b[1],b[2])]:continue
  c0=(R[a[0]]&R[a[1]]).bit_count();c1=(R[b[0]]&R[b[1]]).bit_count()
  if c0+c1-edge(a[0],a[2])*edge(a[1],a[2])!=2:continue
  # Both source exchange and interchanging the two equal-agreement positives are honest identifications.
  swap=lambda r:mark((r[1],r[0],*r[2:]))
  L.add(min(tuple(sorted((a,b))),tuple(sorted((swap(a),swap(b))))))
 return sorted(L)
def board(a,b):
 # Put the second source's p,q,t,X,Y on the first source's p,q,t,Y,X.
 F=list(range(16));G=[None]*16
 for x,y in zip(b,(*a[:3],a[4],a[3])):G[x]=y
 ix=iter(range(16,27));G=[next(ix)if v is None else v for v in G]
 B=[0]*27
 for S in (F,G):
  for u in P:
   for v in N:
    if edge(u,v):i,j=S[u],S[v];B[i]|=1<<j;B[j]|=1<<i
 return F,G,B
def ccok(B):
 return all((r&s).bit_count()<=2-(r>>j&1)for i,r in enumerate(B)for j,s in enumerate(B[:i]))
def output():
 L=tables();res=[]
 for a,b in L:
  F,G,B=board(a,b)
  if ccok(B):res.append([*a,*b,*F,*G,*B])
 print('aut',len(D),'one',len(role()),'paired',len(L),'partial common-neighbor valid',len(res),'t-degree',Counter(edge(v[0],v[2])+edge(v[1],v[2]) for v in res))
 return res
if __name__=='__main__':Path('prefix.txt').write_text(''.join(' '.join(map(str,l))+'\n'for l in output()))
