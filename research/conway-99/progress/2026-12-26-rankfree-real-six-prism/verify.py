from itertools import combinations
from fractions import Fraction
def positive_definite(M):
 A=[[Fraction(x) for x in row]for row in M]
 for k in range(len(A)):
  if A[k][k]<=0:return False
  for i in range(k+1,len(A)):
   if A[i][k]:
    r=A[i][k]/A[k][k]
    for j in range(k+1,len(A)):A[i][j]-=r*A[k][j]
 return True
def graph(n):
 E=list(combinations(range(n),2));labels=0
 for m in range(1<<len(E)):
  N=[0]*n
  for k,(i,j)in enumerate(E):
   if m>>k&1:N[i]|=1<<j;N[j]|=1<<i
  if any((N[i]&N[j]).bit_count()+((N[i]>>j)&1)>2 for i,j in E):continue
  if max(v.bit_count()for v in N)<3:continue
  if positive_definite([[3 if i==j else -((N[i]>>j)&1)for j in range(n)]for i in range(n)]):continue
  assert n==6 and all(x.bit_count()==3 for x in N)
  ts=[(i,j,k)for i,j,k in combinations(range(6),3)if N[i]>>j&N[i]>>k&N[j]>>k&1]
  assert len(ts)==2 and len(set(ts[0])|set(ts[1]))==6
  miss=[(i,j)for i,j in E if ((N[i]&N[j]).bit_count()+((N[i]>>j)&1))<2]
  assert len(miss)==3 and len(set(x for pair in miss for x in pair))==6
  assert all(N[i]>>j&1 for i,j in miss)
  labels+=1
 return labels
assert [graph(n)for n in range(1,7)]==[0,0,0,0,0,60]
assert 6*(14-3)-2*3==60 and 99-6-3-60==30
for c in range(4):assert 12-2*c==2*(6-c) and 5-c>=2
print('PASS: all induced graphs on 1..6 sites, exactly 60 labeled six-site prisms at spectral radius at least three; cap and six-shore gap arithmetic.')
