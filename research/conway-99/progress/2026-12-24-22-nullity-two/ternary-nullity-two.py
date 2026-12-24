#!/usr/bin/env python3
"""Exact 22-site two-dimensional ternary cut-code census. Python 3 standard library."""
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction as F
from collections import Counter
from math import prod,comb,lcm
V=list(product(range(3),repeat=2))
def neg(a):return tuple((-t)%3 for t in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
lines=[v for v in V if v<neg(v)]
G=[(a,b)for a in V for b in V if (a[0]*b[1]-a[1]*b[0])%3]
def push(m,g):
 w=[0]*9
 for a,n in zip(V,m):w[V.index(tuple(dot(t,a)for t in g))]=n
 return tuple(w)
orbits={}
for signs in product((-1,0,1),repeat=4):
 m=[]
 for v in V:
  t=22
  for h,e in zip(lines,signs):
   a=dot(v,h)
   t+=(8 if a==0 else -4)if e==0 else ((-1,5,-4)if e==1 else(-1,-4,5))[a]
  if t%9 or t<0:break
  m.append(t//9)
 if len(m)!=9:continue
 m=tuple(m);assert sum(m)==22;key=min(push(m,g)for g in G)
 orbits.setdefault(key,set()).add(m)
assert [len(v)for _,v in sorted(orbits.items())]==[16,24,8,24,8,1]
def rref(A):
 M=[list(map(F,r))for r in A];pv=[];k=0
 for j in range(len(M[0])-1):
  i=next((h for h in range(k,len(M))if M[h][j]),None)
  if i is None:continue
  M[i],M[k]=M[k],M[i];u=M[k][j];M[k]=[x/u for x in M[k]]
  for h,r in enumerate(M):
   if h!=k and r[j]:
    v=r[j];M[h]=[x-v*y for x,y in zip(r,M[k])]
  pv.append(j);k+=1
  if k==len(M):break
 return M,pv
def count(m):
 def cap(t):return prod(comb(m[c],i)for c,i in Counter(t).items())
 allc=lambda k:combinations_with_replacement(range(9),k)
 pp=[z for z in allc(2)if cap(z)];tt=[z for z in allc(3)if cap(z)]
 bs=[b for b in allc(4)if cap(b)and all(sum(V[i][d]for i in b)%3==0 for d in (0,1))]
 P=[[sum(x==t for x in combinations(b,2))for b in bs]for t in pp];p=[2*cap(t)for t in pp]
 T=[[sum(x==t for x in combinations(b,3))for b in bs]for t in tt];t=[cap(z)for z in tt]
 H=[min([cap(b)]+[v//r[j]for v,r in zip(p+t,P+T)if r[j]])for j,b in enumerate(bs)]
 order=sorted(range(len(H)),key=lambda h:-H[h])
 M,pv=rref([[*(r[j]for j in order),v]for r,v in zip(P,p)])
 if any(not any(r[:-1])and r[-1]for r in M):return 0,0
 fr=[j for j in range(len(H))if j not in pv];H0=[H[order[j]]for j in fr]
 d=lcm(*(x.denominator for r in M for x in r))
 A=[[int(v*d)for v in r]for r in M[:len(pv)]];total=0
 for f in product(*(range(x+1)for x in H0)):
  s=[r[-1]-sum(r[j]*x for j,x in zip(fr,f))for r in A]
  if any(y%d for y in s):continue
  X=[0]*len(H)
  for j,y in zip(pv,s):X[order[j]]=y//d
  for j,y in zip(fr,f):X[order[j]]=y
  if any(not 0<=v<=h for v,h in zip(X,H)):continue
  if any(sum(a*b for a,b in zip(r,X))>v for r,v in zip(T,t)):continue
  assert sum(X)==77 and all(sum(a*b for a,b in zip(r,X))==v for r,v in zip(P,p))
  total+=1
 return prod(h+1 for h in H0),total
expected=[(64,0),(16,0),(216,25),(8,0),(16,0),(144,15)]
for (m,orb),ex in zip(sorted(orbits.items()),expected):
 val=count(m);print(m,'orbit',len(orb),'integer-box/valid',val);assert val==ex
print('PASS: four of six ternary column classes impossible; two classes, 25+15 necessary inventories.')
