"""Zhang, Yongxian. Finite arithmetic for the actual two-wing price."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
tip=set(range(14));fm={0,2}; signatures=Counter()
for k in combinations(range(4,14),4):
 fp={1,3,*k};zero=tip-(fp|fm);t=Counter()
 for p in fp:
  h=p^1
  if h not in zero:continue
  for z in zero-{h}:
   Q={p,z}|fm
   if any(x^1 in Q for x in Q):continue
   col={x:(1 if x in fp|{z} else -1) for x in tip-{p,h}}
   m=sum(y!=col[x^1] for x,y in col.items())//2
   t[m]+=1
 signatures[t[6],t[4]]+=1
assert signatures=={(8,12):80,(0,8):120,(0,0):10}
def rad(K,D):
 return max(K-x-F((D-2*x)**2,72) for x in range(6,K-5,2))
assert rad(20,36)==rad(22,40)==F(58,9) and rad(22,44)==F(40,9)
assert 16*rad(20,36)<104
s=[]
for M in range(-12,13,4):
 r0=next(i for i in range(6,23,2) if 4*i>=36-M)
 s.append(22-r0-F((36+M)**2,264+2*M))
assert s==[F(38,5),F(212,31),8,F(78,11),F(138,17),F(248,35),8]
assert 20*45-2*(100//3)-20==814>100*max(s)
assert (8*9+12*3)//2==54 and (8*3)//2==12
print("210 signed links, projection radii, 4- and 10-point exclusions, joint prices 12/54 PASS")