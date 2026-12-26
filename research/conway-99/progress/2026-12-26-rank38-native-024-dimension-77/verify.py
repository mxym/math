from itertools import combinations,product
from fractions import Fraction as F
from math import comb
assert set(a%7 for a in (0,-1,1,-2,2,-4,4))==set(range(7))
assert (24*24-16*16)%7==5 and 24%7==3
assert {16*s-8 for s in (-1,0,1)}=={-24,-8,8}
D=lambda m:F(14,m)-2
assert D(2)*D(5)==D(3)*D(4)==4 and 2*24-2*9*2==12
assert D(5)==F(4,5)
max0=maxAll=0
for m4 in range(6):
 for m5 in range(6-m4):
  for m2 in range(44):
   for m3 in range(22):
    if m2+2*m3+4*m4+5*m5>43:continue
    t=m2+3*m3+6*m4+10*m5
    assert 2*t<=129+5*m5
    assert t<=m2*2+3*m3+4*m4+5*m5+2*(m4+m5)+3*m5
    maxAll=max(maxAll,t)
    if not m5:max0=max(max0,t)
assert (max0,maxAll)==(64,77)
E=list(combinations(range(5),2))
def adjacent(G,i,j):return tuple(sorted((i,j))) in G
best=0
for mask in range(1<<len(E)):
 G={e for k,e in enumerate(E) if mask>>k&1}
 if all(sum(adjacent(G,i,v) and adjacent(G,j,v) for v in range(5) if v not in (i,j))<=1 for i,j in E):best=max(best,len(G))
assert best==6 and 60+4*10+4*best<125
print('PASS unrestricted constant cross bins; matching and dimensions; 64/77; same true P14; max four other singleton splits per five-bin.')