from math import comb
assert 36+2*23+2*2-2*2*14==30
assert 36+2*23-2*2-2*2*14==22
assert 9*8*4==288 and 36*9==324
r=[]
for D in range(0,379,4):
 for n4 in range(73):
  n2=(D-4*n4)//2; n0=72-n2-n4
  if min(n2,n0)<0: continue
  assert 4*n2+16*n4==2*D+8*n4
  if 2*D+8*n4+10*(378-D)-24*27>1404+D:continue
  for a in range(37):
   if 2*a<n4:continue
   J=36+a-D//4
   if J<0:continue
   d,t=divmod(2*a,9);sq=(9-t)*d*d+t*(d+1)**2
   assert 3<=sq-9*a and 4*comb(9,2)>=a
   r.append((D,n4,a,J,(sq-9*a+2)//3))
assert tuple(min(q[i] for q in r) for i in (0,1,2))==(232,44,22)
assert max(q[3] for q in r)==14 and min(q[4] for q in r)==6
print('PASS: cut >=232; >=44 high dark degrees; >=22 diagonal pairs and >=6 diagonal triangles; <=14 disjoint opposite edges.')
