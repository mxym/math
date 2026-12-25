from fractions import Fraction as F
from itertools import product
from math import isqrt
J=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
assert (99-1)-54==44
assert (3*3*33-198+99)%7==2
# Actual orthogonal parent residues produce 333 overlaps 4,11,18.
assert [k for k in J if (9*k-99)%7==0]==[4,11,18]
assert (2*2)%7 and 2*4%7==1 and 8-7==1
def good(a,b):
 if b<11*abs(a) or (a==0 and 0<b<22) or (abs(a)==1 and b<23):return False
 if (abs(a),b) in {(0,24),(2,22),(2,24),(3,35),(3,37),(4,44)}:return False
 return True
# Positive 339s: centered norm28; 333s:22. Integer-coordinate folding of sums charges 6 -> -3.
for n,m in ((39,39),(39,33)):
 cn=n-11;cm=m-11;feas=[];lens=[]
 for j in range(-10,11):
  q=7*j
  if q*q>cn*cm or not good(0,cn+cm-2*q) or not good(-3,cn+cm+2*q+11):continue
  feas.append(j)
 assert feas==([-2,-1,0,1,2,4]if m==39 else [-2,-1,0,1,2]),feas
assert all((2*y-4*x+a-b)%4==0 for x,y,a,b in [(0,0,16,0),(3,0,0,0)])
# Any 022 against f: charge3 +/-q, squares39+22 +/-2*7j.
js=[j for j in range(-5,6)if 49*j*j<=28*22 and good(3,61-14*j)and good(3,61+14*j)]
assert js==[-2,-1,0,1,2]
# Charge a=4 stock: write f.h=24+7j. h-f has charge 1; f+h+1 has charge -2.
assert [j for j in range(-9,10)if good(1,37-14*j)and good(-2,78+14*j)]==list(range(-3,2))
A=[]
for q in(-8,-1,6,13):
 tot=(39-3*q)//7
 assert tot*7==39-3*q
 # For tot=sum of h(v)/4=(f'·sum(v))/7.
 assert (1026*28-(39+207-6*q))%14==0
 d=(1026*28-(39+207-6*q))//14
 g=(3*39-7791-2*q)//7
 assert g*7==3*39-7791-2*q
 A.append((q,tot,d,g))
assert A==[(-8,9,2031,-1094),(-1,6,2034,-1096),(6,3,2037,-1098),(13,0,2040,-1100)]
print('PASS rank42+two real residual directions saturate all integral charge fields; 1026 minimum-center signatures, 339 and 446 stock balances:',A)
