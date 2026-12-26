from itertools import product

def sati(r,qx,ds,do):
 h=7+r-qx; gap=r+h
 nonnative=[(i,j)for i,j in product(ds,repeat=2)if abs(i-j)==gap]
 native=[(i,j)for D in (ds,do)for i,j in product(D,repeat=2)if abs(i-j)==gap] if h in (3,4)else []
 return (h,gap,nonnative,native)
assert sati(2,7,range(4,8),range(2,8))==(2,4,[],[])
assert sati(2,6,range(4,8),range(2,7))==(3,5,[],[])
assert sati(1,6,range(5,9),range(2,7))==(2,3,[(5,8),(8,5)],[])
for sign,di,dp in [(-1,5,8),(1,8,5)]:
 assert sign*(di-dp)==3
 assert [a for a in(0,1)if di-7+a==sign*2]==([0]if di==5 else[1])
 for q,ax,ay in product(range(2,6),range(2),range(2)):
  if q==2 and not ax or q==5 and ax:continue
  sval=(-sign)*(q-4+ax)-ay
  if sval not in (0,-1):continue
  if sign<0:
   if q==5 or (q==4 and ax):assert ay
   if q==2:assert not ay
  elif q==2:assert ay
print('PASS 117/0 q7 global signed-unit, q6 global radius two; 118/1 q6 only true extra 5/8 extreme exceptions')