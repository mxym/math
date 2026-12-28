from itertools import product,combinations
from math import comb
# Literal ordinary nucleus from the published canonical C8-deck; avoid importing a solver.
A=(13568, 19712, 21248, 27136, 39424, 42496, 43264, 54272, 71, 60, 163, 90, 149, 105, 142, 240)
assert len(A)==16 and all(r.bit_count()==4 for r in A)
assert all((A[i]>>j&1)==(A[j]>>i&1) for i,j in product(range(16),repeat=2))
for shore in (range(8),range(8,16)):
 assert all(not (A[i]>>j&1) for i,j in product(shore,repeat=2))
 residual={(i,j):2-(A[i]&A[j]).bit_count() for i,j in combinations(shore,2)}
 assert set(residual.values())=={0,1}
 assert all(sum(residual[tuple(sorted((i,j)))] for j in shore if j!=i)==2 for i in shore)
 assert all(not all(residual[(i,j)] for i,j in combinations(v,2)) for v in combinations(shore,3))
assert 2*comb(8,2)-8*comb(4,2)==8
assert 8*14-8*4==80 and (99-16)-(80-16)-8==11
out=[];cases=joint=0
for T in (15,14,13,12):
 vals=[]
 for g,u,k2,k0 in product(range(9),range(7),range(9),range(12)):
  d=8-g;t=T-2-g;h=4+g+k2-k0
  if not 0<=t<=12 or not 0<=h<=4*g:continue
  assert 12+4*u+2*(6-u)+4*d+2*h==4*(u+d)+2*(24-u-d)+2*(k2-k0)
  L=2+3*t+4*g-h
  assert L==3*T-8-k2+k0
  if L%2==0:vals.append(L//2)
  cases+=1
 out.append(min(vals))
assert out==[15,13,12,10]
for c,G,B in product(range(2),range(9),range(12)):
 tip=4-2*c;dark=4+c-G
 if dark<0 or dark+B>12:continue
 assert tip+dark+c+G==8
 assert tip+2*dark==12-2*G
 assert (2*(3*15-8)-tip-2*dark+2*B)//2==31+G+B
 joint+=1
print("PASS",out,cases,"one-companion arithmetic cases;",joint,"joint zero-channel cases and both ordinary defect cycles")
