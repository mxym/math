"""Explicit labelled bijection of the last two equivalent path layouts, including every pre-existing physical edge."""
from pathlib import Path
from itertools import permutations, combinations
P=list(permutations(range(7)));H=((1,4),(1,5),(2,3),(2,6),(3,5),(4,6),(5,6))
rows=[list(map(int,l.split())) for l in (Path(__file__).parent/'epath8.in').read_text().splitlines()]
def full(r):
 p,q,e,*m=r;A=[[False]*28 for _ in range(28)]
 def ed(i,j):A[i][j]=A[j][i]=True
 for j in range(3):
  for a,b in [(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(5,6),(1,5),(3,5),(2,6),(4,6)]: ed(7*j+a,7*j+b)
 for i,j in combinations((0,7,14),2):ed(i,j)
 for i in range(7):
  for j,h in enumerate((i,P[p][i],P[q][i])):
   for a in H[h]:ed(21+i,7*j+a)
  for k in range(i):
   if m[i]>>k&1:ed(21+i,21+k)
 return A
A,B=map(full,rows[1:3]);f=list(range(7,14))+list(range(7))+[14+i for i in (0,4,3,2,1,6,5)]+[21+i for i in (0,1,5,4,3,2,6)];assert sorted(f)==list(range(28))
assert all(A[i][j]==B[f[i]][f[j]] for i,j in combinations(range(28),2))
assert f[21+2]==21+5
print('row 1→2: every one of 378 pairs, the entire island/D partition, high order 120→021, and the D path verified')
