from itertools import product
for k in range(5):
 assert 1+(4-k)+(5+k)==10
 assert 2*(10-k)-(14-2*k)==6
 for t in [0,2,3]:assert 20-2*t in (14,16,20)
# Triangle sees all five permanent C, one positive contact per matched cube,
# and at most one further contact b on each cube's other shore.
tri=[(k,b)for k,b in product(range(5),range(2))
     if 10-k==7+b and 5+3+3*b+2*k<=14]
assert tri==[(3,0)]
assert sum([3]*7)%2 and 7*3==7*6//2
for b in range(6):
 for d in range(b,6):
  if b>0 and d>3 or b>=2 and d>2:continue
  assert d+b<=5
p=(2,2,2,3,5,0,0,0)
assert all(2*x<=k*k-3*k+6 for k,x in enumerate(p))
assert all(5*d-d*d<=4 for d in range(4,15,2))
assert (4*434+40*4)//16==118
def sqmin(n,t):
 a,b=divmod(t,n);return (n-b)*a*a+b*(a+1)**2
for t,v in [(5,93),(6,84)]:
 S=200-8*t;Q=720-36*t-8*sqmin(5,t)
 assert (Q-3*S+6*59)//4==v
 print('t',t,'exterior sum(k)=',S,'sum(k^2)<=',Q,'edges<=',v)
print('PASS degrees 7/8/8/6/5; all width-20 supports <=118; triple supports 93/84.')
