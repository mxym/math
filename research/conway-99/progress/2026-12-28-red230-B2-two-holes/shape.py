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


def roles(first,e,red=2):
 s=set()
 for p,q in permutations(P,2):
  for t,u in permutations(N,2):
   if [edge(p,t),edge(q,u),edge(p,u),edge(q,t)]!=[1,1,0,0]:continue
   X=[i for i in P if i not in(p,q)and not(edge(i,t)or edge(i,u))]
   Y=[j for j in N if j not in(t,u)and not(edge(j,p)or edge(j,q))]
   if len(X)!=len(Y)or len(X)!=1:continue
   x,y=X[0],Y[0]
   if edge(x,y)!=e:continue
   s.add(mark((p,q,t,u,x,y)if first else(p,q,t,u,y,x)))
 return sorted(s)
def tables(e):
 flip=lambda v:mark((v[1],v[0],v[3],v[2],v[4],v[5]))
 return sorted({min((a,b),(flip(a),flip(b)))for a,b in product(roles(True,e),roles(False,e))})
def board(a,b):
 F=list(range(16));G=[None]*16
 for y,x in zip(b,a):G[y]=x
 ix=iter(range(16,26));G=[next(ix)if v is None else v for v in G];B=[0]*26
 for S in(F,G):
  for u in P:
   for v in N:
    if edge(u,v):i,j=S[u],S[v];B[i]|=1<<j;B[j]|=1<<i
 return F,G,B
def output():
 rows=[]
 for e in(0,1):
  L=tables(e);n=0
  for a,b in L:
   F,G,B=board(a,b)
   if all((x&y).bit_count()<=2-(x>>j&1)for i,x in enumerate(B)for j,y in enumerate(B[:i])):rows.append([*a,*b,*F,*G,*B]);n+=1
  print(e,'single',len(roles(True,e)),len(roles(False,e)),'classes',len(L),'valid',n)
 return rows
if __name__=='__main__':Path('prefix.txt').write_text(''.join(' '.join(map(str,l))+'\n'for l in output()))
