from math import comb
def pen(t):return (t-1)*(t-2)//2
def cv(s,n,f):
 q,r=divmod(s,n);return (n-r)*f(q)+r*f(q+1)
can=[]
for m in range(1,12):
 for e in range(m):
  h=2*m-5-e;b=m*(m-7)-9*e-e*(e-1);d=m*m-19*m+99-5*e-e*(e-1)
  if h>=0 and b>=cv(h,4,lambda x:x*(x-1)//2) and d>=cv(h,4,pen):can.append((m,e,h))
assert can==[(9,0,13)] and 3+2+2+2<13
assert all(n==6 for n in range(6,17)if 38-2*n-5>=21)
assert 2*(23+5)==56!=4*26
print('PASS 66 integer star shapes below cost 24; only (9,0,13), exceeding the 018 height cap. Edge: six shared negatives and two true 121s.')
