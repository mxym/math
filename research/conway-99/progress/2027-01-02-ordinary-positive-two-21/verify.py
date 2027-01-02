n=22
s=16*n
q,r=divmod(s,99)
assert (q,r)==(3,55)
assert (99-r)*q*q+r*(q+1)**2==16*n+2*n*(n-1)==1276
for h in (0,1):
  ds={d for d in range(15) for b in range(d+1) for c in range(15-d) if 6*d+b-c==54+4*h}
  assert ds==({8,9} if not h else {9,10})
cases=[(L,t) for L in range(-11,12,2) for t in range(12) if 7*t==L*L]
assert cases==[(-7,7),(7,7)]
assert all(9*abs(L)>7*t for L,t in cases)
print('PASS 22: 44/55 sites; 28t=14t+2L^2; both signs require 63>49')
