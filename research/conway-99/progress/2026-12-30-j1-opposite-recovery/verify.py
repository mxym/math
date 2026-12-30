from itertools import product
from math import comb
Z=(-7,-4,-3,-2,-1,0,1,2,3,4,7)
def cross(j):
 return [k for k in product(Z,repeat=4) if sum(k)==15+2*j and k[3]==k[0]+7 and k[1]<=4 and k[2]<=4]
assert cross(0)==[(0,4,4,7)] and cross(2)==[]
assert 42+36-2*0-2*28==36-2*7
assert [22+2*t for t in (0,2)]==[22,26] and 26+23-28==21 and 28+23-28==23
assert 9*(21-2)-21*(8-1)==24  # low trace−4 with two C positives: 2+6, alpha=1
assert 9*22-21*2*5<0
assert {3,2+2/2}=={3}
assert max([s*t if s<6 and t<6 else min(s*t,5*min(s,t) if s==t==6 else s*t) for s in range(7) for t in range(7)])==30
assert max(min(a*b,6)for a,b in product(range(4),repeat=2))==6
assert comb(4,2)*30==180 and comb(4,2)*6==36
def phi(s,k):q,r=divmod(s,k);return (k-r)*q*q+r*(q+1)**2
def psi(m):return phi(8*m,71)+2*phi(4*m,12)-56*m
assert (psi(15),psi(16))==(-22,34)
assert all(psi(i+1)-psi(i)>=56 for i in range(15,2079))
assert all(max(0,-(-psi(i)//4))>=9*(i-15) for i in range(2080))
assert 15*231==3465 and 144//9==16 and 504//9==56 and 5*(5546-3465)==10405
assert all( -( -(10405-280*f)//70)==m for f,m in [(0,149),(1,145)])
print('shared-key products: 15 -> (0,4,4,7); 19 -> none. 121 budget 3/owner; zero-key adjacencies <=180/36 per genuine 123; conditional matchings 149/145 PASS')
