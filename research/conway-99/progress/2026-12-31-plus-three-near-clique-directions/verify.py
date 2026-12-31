"""Integer checks for near-Hoffman black directions (no inputs, graph search, or LP)."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb
from collections import Counter
def check_shore():
 # connected induced minimum-degree-three seven-graph: root d=4 and its neighbors' matching
 A=[set()for _ in range(7)]
 for i,j in ((0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(5,1),(5,3),(6,2),(6,4),(5,6)):A[i].add(j);A[j].add(i)
 B=[(i,j)for i,j in combinations(range(7),2)if 2-(i in A[j])-len(A[i]&A[j])]
 assert len(B)==7 and max(2-(i in A[j])-len(A[i]&A[j])for i,j in combinations(range(7),2))==1
 assert all(sum((i,j)in B for i,j in combinations(q,2))<3 for q in combinations(range(7),3))
 return len(B)
def check_D():
 for same,e in product((0,1),repeat=2):
  pv=[k for k in range(-14,15,2) if k%4==(2 if same else 0) and abs(k-(4*e-Q(8,11)))<=Q(14,11)]
  assert pv==[4*e-2*same]
 H=[]
 for h in (16,20,24,28):
  ys=[]
  for s in range(h+1):
   v=h-s;a=Q(7*h-96-2*s,8);b=Q(7*h-96-2*v,8)
   if (s and not(0<=a<=v and a.denominator==1))or(v and not(0<=b<=s and b.denominator==1)):continue
   if s*a==v*b:ys.append((s,int(a)))
  assert ys==[(h//2,(3*h-48)//4)]
  q=7-h//4;lo=10*q*comb(h//2-q,2);hi=2*comb(h,2)-(h//2)*ys[0][1]
  assert h==28 or lo>hi;H.append((h,q,*ys[0],lo,hi))
 return H
def check_A():
 n=25
 assert all(Q(k*(n-k),n)>Q(42,11)for k in range(5,n//2+1))
 assert 9<=Q(7*(n-2),n-8)<10 and 0<Q(16,n)-Q(2,11)<Q(1,2)
 # If the vertex supports of the 25 rows have cardinalities w_j, list
 # all multisets surviving capacities for each pairwise intersection.
 def pop(i,last,counts):
  if i==n:
   w=list(counts);wmax=max(w)
   if sum(w)<7*n:return
   if sum(a==7 for a in w)*7>99:return
   for j,a in enumerate(w):
    cij=[(a+b-14)//2 for l,b in enumerate(w)if l!=j]
    if min(cij)<0 or sum(cij)>3*a:return
   yield tuple(sorted(Counter(w).items()));return
  for a in range(last,10,2):
   if counts and counts[0]+a<14:continue
   yield from pop(i+1,a,counts+[a])
 ws=set(pop(0,0,[]))|set(pop(0,1,[]));assert ws=={((6,1),(8,24)),((8,25),)}
 # Number k=4 sites incident at a size-8 row, from other size-8 rows' demand one each.
 for n8 in (24,25):
  n4=n8-1-16;assert n4>=7 and (n4+1)//2>=4
 return ws
def dp():
 types=[(r,comb(r+1,2))for r in range(1,24)]+[(r,r*(r-1))for r in range(4,14)]+[(6,36),(7,63)]
 best=[0]
 for n in range(1,55):best.append(max(best[n-r]+c for r,c in types if r<=n))
 assert best[54]==627 and max(Q(2*c,r)for r,c in types)==24
 return best[54]
print('seven-shore opposite-pair budget',check_shore())
print('D14 rows',check_D());print('A24 remaining size multisets before clique',sorted(check_A()));print('all root directions maximum',dp())
assert 7*24*Q(6,11)<92
