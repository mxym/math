from fractions import Fraction as F
from math import comb,ceil
def bin(n,i):return comb(n,i)if 0<=i<=n else 0
def K(n,j,v):return sum((-1)**t*bin(v,t)*bin(n-v,j-t)for t in range(j+1))
def verify(n,W,D,a,b,c,k):
 assert min(k)>=0
 for v in W:assert a+b*(v==0)+c*(v==6)+sum(t*K(n,j,v)for j,t in enumerate(k,1))<=D(v)
def Q(s):return [F(a)for a in s.split()]
w=[0,6,8,12,14,16,18,20,22,24]
verify(24,w,lambda v:int(v==8),*Q('3/16 -54/5 -9/4'),Q('83/1280 1/64 3/1280'))
for n,b,k in [(17,'-2688/53','27/53 17/106 3/106'),(18,'-896/11','20/33 7/33 1/22')]:
 verify(n,[v for v in w if v!=6 and v<=n],lambda v:-1,0,F(b),0,Q(k))
assert [ceil(F(3,16)*256-F(54,5)-F(9,4)*h)for h in range(5)]==[38,35,33,31,29]
assert 32<36<=64<=F(896,11)<128 and F(2688,53)<64
assert 64*(1+9)>2**9 and 64*4**2>12*(8*4+4*4*(4-1))
print('PASS: all 3 binomial polynomials; subcode h=0..4 lower [38,35,33,31,29], shortened dim=6, 640>512.')
