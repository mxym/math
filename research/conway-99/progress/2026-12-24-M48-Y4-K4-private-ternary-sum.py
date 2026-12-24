"""Verify the forced nine-seat form and the cost of four old ternary checks."""
from itertools import combinations, product
from collections import Counter
from functools import reduce
# Columns are neighborhoods in four majority labels 0,1,2,3 and one minority 4.
# Enumerating (label-preserving) multisets of nine allowable columns.
cols=[a for a in range(32)if a.bit_count()<=4 and ((a&15).bit_count()-(a>>4))%3==0]
# The degree-four minority and 4*4 majority incidences force four negative
# pairs, four positive triples, one empty column.
neg=[a for a in cols if a&16];tri=[a for a in cols if a and not a&16]
assert len(neg)==len(tri)==4 and cols==sorted([0]+neg+tri)
from itertools import combinations_with_replacement as cwr
sol=[]
for A in cwr(tri,4):
 for B in cwr(neg,4):
  U=(*A,*B,0)
  if any(sum(v>>i&1 for v in U)!=4 for i in range(5)):continue
  if any(sum(v>>i&v>>j&1 for v in U)>2 for i,j in combinations(range(5),2)):continue
  sol.append(U)
assert len(sol)==1
cols=sol[0];print('unique labeled nine-column multiset:',cols)
# Assume the three S_j have labels 0,1,4 and the triggering doubles 2,3.
assert all(sum(v>>a&v>>b&1 for v in cols)==2 if (a,b)==(0,1)else sum(v>>a&v>>b&1 for v in cols)==1 for a,b in combinations((0,1,4),2))
N=[{t for t,c in enumerate(cols)if c>>j&1}for j in range(5)]
A,B,P,Q,M=N;AB=A&B;A0=A-B-M;B0=B-A-M
assert len(AB)==2 and len(A0)==len(B0)==1
assert all(A0|B0<=Z and len(Z&AB)==1 for Z in (P,Q))
assert len(set.union(A,B,M))==8
# All possible third-double neighbor sets under these necessary constraints:
assert not any(len(Z&P)<=2 and len(Z&Q)<=2 for u in combinations(range(9),4)if (Z:=set(u))>=A0|B0 and len(Z&AB)==1)
# Rank one on each possible private kernel is immediate: if two independent
# ternary words live on 13 seats, the four projective directions have
# total weight <=39, not >=4*12. Enumerate defect costs under label symmetry.
I=range(4);S=[('S',j)for j in I];Q=list(combinations(I,2))
def cset(i):
 return {'p',*(v for v in S if v[1]!=i),*(v for v in Q if i in v)}
C=[cset(i)for i in I]
for i in I:
 for x in C[i]:
  T={j for j in I if i!=j and x not in C[i]-C[j]}
  assert len(T)==(3 if x=='p'else 2 if x[0]=='S'else 1)
print('Fifth-double alternatives zero; missing p/S/Q costs 3/2/1 distinct exceptional pools.')