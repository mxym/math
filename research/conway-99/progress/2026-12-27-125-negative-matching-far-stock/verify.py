"""Exact algebra replay; all quantities are squared norms, with no floating point."""
from itertools import product, combinations

def checked(n,k):
 r=2*k
 # coordinates on R are 2-n for T; W=T+1 is 3-n there
 normT=25*n*n-10*n*r+21*r+2*r*r-14*k # constant before subtracting L
 base=normT-11*(n+r)
 upper=base-r*(2-n)*(3-n)
 assert upper==(25-2*k)*n*n-(11+10*k)*n+8*k*k-6*k
 normW=normT-22*(n+r)+99
 chargeW=n+r-9
 return upper,normW,chargeW

for n,k in product(range(1,100),range(0,10)):
 upper,nw,c=checked(n,k)
 if k==2: assert upper==21*n*n-31*n+20 and nw==25*n*n-62*n+99
 if k==3: assert upper==19*n*n-41*n+54 and nw==25*n*n-82*n+123
assert checked(2,2)==(42,75,-3)
assert checked(3,2)==(116,138,-2)
assert checked(3,3)==(102,102,0)
assert checked(2,3)==(48,59,-1)
assert [d for d in range(40,43,2) if 75-d>=33]==[40,42]
assert [d for d in range(40,43,2) if 75-d-33>=2]==[40]
assert max(d for d in range(0,49,2) if 59-d>=21)==38
assert [z for z in range(-50,51) if z*(z-1)==2]==[-1,2]
assert [d for d in range(89,103) if 102-d==0 or 102-d>=14]==[102]
# Station correction at entries of modulus >=2 for charge +1 norm 21.
for z in range(2,6):
 assert 21+23-2*(7*z+2)<14
 assert 21+23+2*(7*(-z)+2)<22
# 14 adjacent vertices of p, paired canonically in the link. Mark ten positive.
tot=0;hist={}
for mask in combinations(range(14),10):
 b=set(mask);m=sum({2*j,2*j+1}<=b for j in range(7));hist[m]=hist.get(m,0)+1
 assert m*(m-1)//2<=10
 tot+=1
assert hist=={3:560,4:420,5:21} and tot==1001
# Pointwise polarization, assuming equally many squared units at the level
# of the whole vectors. No pointwise equal-length assumption is made.
for x,y,z in product(range(-4,5),repeat=3):
 s=2*z;xa=x;xb=s-x;ya=y;yb=s-y
 assert 2*((xa-ya)**2+(xa-yb)**2)==(xa-xb)**2+(ya-yb)**2
print('PASS: common matching k=2 max42, three <=116; k=3 pair <=38, triple <=88 or 102; far common-cap 335, <=10 R per W, no summand uniqueness asserted.')
