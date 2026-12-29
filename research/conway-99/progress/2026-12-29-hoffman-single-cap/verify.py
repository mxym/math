from fractions import Fraction as Q
from itertools import combinations_with_replacement

def ch(x):return x*(x-1)//2
rem=[]
for j in range(1,22):
 s=22-j
 budget=s*(s-7)-10*s+99-2*s
 assert budget==s*s-19*s+99
 assert budget-j==(s-7)*(s-11)
 assert budget-j+42-(88-4*j)==(j-11)**2-2
 if s*(s-7)<0 or budget<j or (j-11)**2-2<0:continue
 if s==7:
  assert 99-2*s-10*s==j==15 and 21*3>4*(j-1)
  continue
 rem.append(j)
assert rem==list(range(1,10))
f=lambda z:(z+7)*(z-1)
g=lambda z:(z+6)*(z-1)
cap1=Q(f(14),1)/(Q(196,9)-7)
cap2=Q(g(14),1)/(Q(196,9)-6)
assert (int(cap1),int(cap2))==(18,16)
trips=[v for v in combinations_with_replacement(range(-7,2),3) if sum(v)==0]
costs=[-sum(f(z) for z in v) for v in trips]
assert sorted(costs)==[15,19,21]
for m in range(17,19):
 assert 15*(m-3)>(f(14)*m-Q(133,9)*m*m)/2
assert 414-1-22*16-1==60
print("PASS: same pin j=1..9; first quadratic",cap1,"no-partition quadratic",cap2,
      "partition costs",costs,"unconditional pin cap 16; face H8 >= 60")
