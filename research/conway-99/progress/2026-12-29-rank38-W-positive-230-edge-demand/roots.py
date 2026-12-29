from itertools import combinations,product
from math import comb,ceil
from functools import lru_cache
from collections import Counter
import runpy
from pathlib import Path
finite=type("Ledger",(),runpy.run_path(str(Path(__file__).resolve().with_name("finite.py"))))
def boards():
 B=[]
 for r,M in finite.covers():
  if not any(r==s and finite.iso(M,Y)for s,Y in B):B.append((r,M))
 return B
def occ(r,M):
 t=len(M);I=[S for k in range(1,t+1)for S in combinations(range(t),k)if all(M[i][j]*M[j][l]*M[l][i]<0 for i,j,l in combinations(S,3))]
 def rec(a):
  if len(a)==t:yield tuple(a);return
  for w in range(1,8):
   aa=a+[w]
   if any(sum(aa[i]for i in S)>7 for S in I if S[-1]==len(a)):break
   yield from rec(aa)
 for a in rec([]):yield a,I
def f(k):return max(0,(22*(k%2)+6*k*(k-1)-22*k+15)//16)
def minB(a,I):
 h=len(a)
 pool=[(i,j,comb(a[i],2) if i==j else a[i]*a[j])for i in range(h)for j in range(i,h)]
 T=[(set(S),f(sum(a[i] for i in S))) for S in I if sum(a[i]for i in S)>=5];lb=0
 for L in [[z for z in T if z[1]>=q]for q in (1,2,3,8)]+[[z]for z in T]:
  R=sum(b for S,b in L);ct=Counter()
  for i,j,cap in pool:ct[sum(i in S and j in S for S,b in L)]+=cap
  R0=R;lo=0
  for w,c in sorted(ct.items(),reverse=True):
   if not w or not R:break
   use=min(c,(R+w-1)//w);lo+=use;R=max(0,R-use*w)
  assert R==0
  lb=max(lo,lb)
 return lb
def ledger():
 z={e:{}for e in (1,2)};rows=[]
 for r,M in boards():
  for a,I in occ(r,M):
   n=sum(a);D=sum(comb(t,2)for t in a)if r>=4 else 0
   b0=minB(a,I)
   # Since every directed negative subfamily has signed c Gram diagonal22 and off-diag -6 or +2 for bad.
   for e,cap in [(1,10),(2,8)]:
    b0e=max(b0,max(0,n-cap))
    for b in range(b0e,min(42,comb(n,2))+1):
     g=comb(n,2)-max(b,D)
     z[e][b]=max(z[e].get(b,-1),g)
     rows.append((e,n,b,D,g))
 return z,rows
if __name__=='__main__':
 z,rows=ledger()
 for e,t in z.items():
  print('e',e, sorted(t.items())[:23]);tr=[]
  for b,g in sorted(t.items()):
   while len(tr)>=2:
    x,y=tr[-2];xx,yy=tr[-1]
    if (yy-y)*(b-xx)>(g-yy)*(xx-x):break
    tr.pop()
   tr.append((b,g))
  print('upper',tr)
 for k in [0,1,2,3,4,5,6,7]:
  print('slopes',k,[max(g-k*b for e,n,b,d,g in rows if e==ee)for ee in (1,2)])
