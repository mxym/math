from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter
import json
R=(53,77,83,106,154,166,169,212);V=tuple(range(16))
def ed(i,j):
 if i>j:i,j=j,i
 return i<8<=j and R[i]>>(j-8)&1
sq=sorted({(a,b,c,d)for a,b in combinations(range(8),2)for c,d in combinations(range(8,16),2)if all(ed(i,j)for i,j in product((a,b),(c,d)))})
P=tuple(range(8));N=tuple(range(8,16));S=tuple(map(frozenset,sq))
def dihedral():
 A={i:[j for j in P if j!=i and (R[i]&R[j]).bit_count()==1]for i in P};v=[0,A[0][0]]
 while len(v)<8:v.append(next(j for j in A[v[-1]]if j!=v[-2]))
 co={tuple(ed(i,j)for i in P):j for j in N};D=[]
 for l in P:
  for t in (-1,1):
   p=[0]*16
   for i,u in enumerate(v):p[u]=v[(l+t*i)%8]
   for j in N:
    col=[0]*8
    for i in P:col[p[i]]=ed(i,j)
    if tuple(col)not in co:break
    p[j]=co[tuple(col)]
   else:D.append(p)
 return D
D=dihedral();assert set(t[0]for t in D)==set(P)
def norm(q):
 C,x,y=q;return min((tuple(sorted(h[i]for i in C[:2]))+tuple(sorted(h[i]for i in C[2:])),h[x],h[y])for h in D)
def cases():return sorted({norm((a,x,y))for a in sq for x in P for y in N if x not in a and y not in a and all(not ed(u,v)for u in(x,y)for v in a)})
@lru_cache(None)
def cap(q):
 if not q:return 0
 return max(cap(q[1:]),1+cap(tuple(t for t in q[1:]if not(t&q[0]))))
def typefam(C,x,y):
 A=frozenset(C);return {I:tuple(sum(1<<l for l in q-A)for q in S if q-A and x not in q and y not in q and sum((j in q)<<k for k,j in enumerate(C))==I)for I in range(16)}
def price():
 F=cases();print('mark classes',len(F));m=Counter();score=Counter()
 for c,x,y in F:
  for d,u,v in F:
   if ed(x,y)!=ed(u,v):continue
   for pi in permutations(d[:2]):
    for pj in permutations(d[2:]):
     a,b=typefam(c,x,y),typefam(pi+pj,u,v)
     n=2+sum(min(len(a[k])*cap(b[k]),len(b[k])*cap(a[k]))for k in range(15));m[ed(x,y),n]+=1;score[ed(x,y)]=max(score[ed(x,y)],n)
 print('red raw-cap',m,'max',score)
if __name__=='__main__':price()
