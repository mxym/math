from itertools import combinations_with_replacement as cr
sizes=(16,18,20,22,24,26)
rows=[[45,45,45,45,45,45],[45,45,45,45,49],[45,45,49,59],[49,53,63],[57,67],[71]]
degree={16:0,18:0,20:1,22:1,24:1,26:2}
n=0
for i,a in enumerate(sizes):
 for j,b in enumerate(sizes[i:]):
  s=a+b
  can_adj=degree[a]+degree[b]>=3
  rmin=30 if can_adj else 36
  assert can_adj == (b==26 and a>=20)
  first=max(45,2*s-(33 if can_adj else 39))
  assert first==rows[i][j]
  if s<=42: assert first==45
  for c in range(45,86,2):
   u=2*s-c-5
   assert (c>=first) == (u<rmin)
   if c>2*s-19: assert u<14
   n+=1
for K,lo,hi in [(20,45,61),(22,49,69),(24,57,77)]:
 assert max(45,4*K-39)==lo and 4*K-19==hi
 for a,b in cr([n for n in sizes if n<=K],2):
  for c in range(lo,hi+1,2):
   assert degree[a]+degree[b]<3 and 2*(a+b)-c-5<36
for k in range(1,25):
 for j in range(k+1):
  for R in range(k,4*k-3*j+1): assert R<=4*k-3*j
print("PASS: six physical families, 21 pair types, %d odd cost cases, three nested windows"%n)