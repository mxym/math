from math import comb
def beta(n,q):
 a,r=divmod(n,q)
 return q*comb(a,2)+r*a
def hist(n):
 return [(h,b) for h in range(n//2+1) for b in range(comb(n,2)-h+1)
         if beta(11*n,51)+2*beta(n,10)<=comb(n,2)-b+2*h]
assert 14-2-2==10 and 99-(2+14*2-2)-20==51
assert (beta(88,51),beta(77,51),beta(66,51))==(37,26,15)
assert not hist(8) and hist(7)==[(3,0),(3,1)]
assert all(b<=2*h for h,b in hist(6))
print('PASS',hist(7),[beta(11*k,51) for k in (6,7,8)])
