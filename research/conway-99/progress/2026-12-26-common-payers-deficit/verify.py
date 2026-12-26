from itertools import product
from math import comb
def upper(k,t,h,q):return 9*k*k+14*k-8*q*(k-q)+2*t*t+12*t+4*h-14*k*t
def allowed(k,t,h,q):
 charge=k-2*q;lo=(21 if charge==1 else 11*charge)
 return [n for n in range(upper(k,t,h,q),-1,-14) if n>=lo and (charge or n==0 or n>=14)]
assert not any(allowed(4,5,h,q) for h,q in product(range(4),range(3)))
assert not any(allowed(3,5,h,q) for h,q in product(range(3),range(2)))
assert allowed(3,5,3,0)==[35] and not allowed(3,5,3,1)
assert allowed(3,4,0,0)==[35] and not allowed(3,4,0,1)
print('PASS four/five heavy >=4; three/five heavy >=3; three/four light forces true 335')
