"""Check the complete ordinary C8 blind-tetrad table and the rank-free short-shell arithmetic."""
from collections import Counter
from itertools import combinations,product
R=(53,77,83,106,154,166,169,212)
A=[m<<8 for m in R]+[sum(((m>>j)&1)<<i for i,m in enumerate(R))for j in range(8)]
g=lambda i,j: A[i]>>j&1
def main():
 tab=Counter()
 for p,q in combinations(range(8),2):
  for a,b in combinations(range(8,16),2):
   sq=(p,q,a,b)
   if not all(g(i,j)for i in sq[:2]for j in sq[2:]):continue
   mask=sum(1<<i for i in sq);wing=(A[p]|A[q]|A[a]|A[b])&~mask
   bl=65535&~(mask|wing);B=[[j for j in s if bl>>j&1]for s in (range(8),range(8,16))]
   assert all(len(x)==2 for x in B)and wing.bit_count()==8
   seen=[]
   for x,y in B:
    w=A[x]&A[y];assert w.bit_count()==2 and not w&mask and w&wing
    seen.append((w&wing).bit_count())
   tab[sum(g(i,j)for i in B[0]for j in B[1]),*seen]+=1
 assert tab=={(2,2,2):12,(3,1,1):8}
 # Nonzero unit 016: 8 vertices on each shore, and eight external highs.
 high=2*28-8*6;assert high==8
 # Opposite-pair count: no overlap multiplicity one after angle 3 exclusion.
 allowed=[]
 for v in range(11):
  m=20-4*v
  if m>=14 or m==0:allowed.append((v,m))
 assert allowed==[(0,20),(1,16),(5,0)]
 V=list(combinations(range(5),2))
 ds=Counter()
 for es in combinations(V,5):
  d=tuple(sum(i in e for e in es)for i in range(5))
  if d==(2,)*5:ds[d]+=1
 assert ds=={(2,)*5:12}
 print('PASS square count',tab,'8 external high points; 3 short-shell totals; 12 labelled opposition pentagons.')
if __name__=='__main__':main()
