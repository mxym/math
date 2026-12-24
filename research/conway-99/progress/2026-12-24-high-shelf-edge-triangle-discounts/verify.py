from math import comb
for k,m,expect,price in [(26,2,1,4),(28,3,2,5),(30,4,2,8),(32,5,2,11),(34,6,3,12)]:
 es=[e for e in range(comb(m,2)+1) if 8*m+2*e-(22+m)<=2*comb(m,2)-e]; assert max(es)==expect and min(6*m-4*e for e in es)==2*price
assert 6*6-6*3==2*9 and 36+26-2*(4+11)==32
assert 3*23-6*5==39 and 39-36==3
for t in range(12):
 assert 231-33*7+33-t==33-t>=22
 for K in (3,4,5):
  assert K+(10-2*K)+(K-3)==7 and 2*K+10-2*K==10
  assert 231-35*7+49-t-K - (12-2*(K-3))==17+K-t>=9
print("PASS: five double-edge caps, triple-free 040, 333 and 335 clean triangle ledgers.")