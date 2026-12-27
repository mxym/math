#!/usr/bin/env python3
"""Exact signed-board test for one and two successive positive-edge reflections. No dependencies."""
from itertools import combinations,product
from collections import Counter
# Physical row bit masks of the canonical 25-site T boards, as in 4095b4ee.
AB={101:[8064,942472,1541664,15239682,18949248,30429444,129024,2067,32803,16397,8213,201,65633,1106,610,332,4180,6,6,10,36,24,40,40,48],160:[8064,942468,7505410,11610272,21055744,25989640,128000,32779,1043,8229,325,16409,65633,586,2130,228,4184,6,34,34,12,12,20,40,48],211:[135040,291200,3846160,29397664,13190404,20253704,125440,2059,8211,16457,32817,225,65550,326,594,1100,4208,5,34,20,36,36,24,24,40]}
def pop(s):
 while s:
  t=s&-s;s-=t;yield t.bit_length()-1
def colors(A,e):
 Y=[1 if i<7 else -1 for i in range(25)]
 R=[3*(e>>i&1)-(A[i]&e).bit_count()-Y[i] for i in range(25)]
 P=[i for i,v in enumerate(R)if v==1]
 assert set(R)<=set((-1,0,1)) and len(P)==7
 edges=[(1<<i)|(1<<j)for i,j in combinations(P,2)if A[i]>>j&1]
 assert len(edges)==2 and e in edges
 f=next(s for s in edges if s!=e)
 X=[Y[i]+3*((f>>i&1)-(e>>i&1))-(A[i]&f).bit_count()+(A[i]&e).bit_count()for i in range(25)]
 assert set(X)<=set((-1,0,1))
 result=[]
 for order,C in enumerate((R,X)):
  S=[i for i,t in enumerate(C)if t!=0]
  adj=[sum((A[i]>>j&1)<<k for k,j in enumerate(S))for i in S]
  col=[(Y[i]+(3*(e>>i&1)if order else 0),C[i]+(3*(f>>i&1)if order else 0))for i in S]
  result.append((adj,col,S))
 return f,result
def isos(U,V):
 g,c,s=U;f,b,t=V
 cls=sorted(set(c))
 sig=lambda row,colors:(tuple(sum(1 for j,v in enumerate(colors)if v==k and(row>>j&1))for k in cls))
 b=[v[::-1]for v in b];cc=[(k,sig(row,c))for k,row in zip(c,g)];bc=[(k,sig(row,b))for k,row in zip(b,f)]
 if Counter(cc)!=Counter(bc):return
 pos=[tuple(k for k,d in enumerate(bc)if d==e)for e in cc]
 o=sorted(range(len(c)),key=lambda i:len(pos[i]));tup=[]
 def rec(k,m):
  if k==len(o):
   yield tuple((s[a],t[u]) for a,u in zip(o,tup));return
  i=o[k]
  for j in pos[i]:
   if m>>j&1 or any((g[i]>>a&1)!=(f[j]>>u&1)for a,u in zip(o,tup)):continue
   tup.append(j);yield from rec(k+1,m|1<<j);tup.pop()
 yield from rec(0,0)

def merge(I,J,iso):
 A=AB[I[0]];B=AB[J[0]]
 ix={b:a for a,b in iso};off=25
 for j in range(25):
  if j not in ix:ix[j]=off;off+=1
 F=list(A)+[0]*(off-25)
 for j in range(25):
  for k in pop(B[j]):F[ix[j]]|=1<<ix[k]
 return F,ix

tables=[{},{}]
for k,A in AB.items():
 assert len(A)==25 and all((A[i]>>j&1)==(A[j]>>i&1)for i in range(25)for j in range(25))
 edges=list((i,j) for i,j in combinations(range(7),2)if A[i]>>j&1);assert len(edges)==2
 for p,q in edges:
  _,res=colors(A,(1<<p)|(1<<q))
  for o,C in enumerate(res):tables[o][k,p,q]=C
for o,table in enumerate(tables):
 counts=Counter();keepers=Counter()
 for (i,s),(j,t) in product(table.items(),repeat=2):
  assert len(s[2])==(9 if o else 13)
  for iso in isos(s,t):
   F,_=merge(i,j,iso)
   assert len(F)==(41 if o else 37)
   m=max((F[u]&F[v]).bit_count()+(F[u]>>v&1)for u,v in combinations(range(len(F)),2))
   counts[m]+=1
   if m<=2:keepers[i[0],j[0]]+=1
 if o:
  assert counts=={2:288,3:96} and keepers=={(101,101):72,(160,160):72,(101,160):72,(160,101):72}
 else:assert counts=={3:32} and not keepers
 print(('two steps' if o else 'one step'),dict(counts),dict(keepers))
print('PASS: no B-B edge, no B-X-B path through 211')
