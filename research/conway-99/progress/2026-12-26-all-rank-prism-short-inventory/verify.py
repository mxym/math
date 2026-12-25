from math import comb,gcd
assert gcd(18,7)==1 and 49*44==99*23-121
schemas=[(a,b,c)for a in range(7)for b in range(3)for c in range(2)if a+3*b+6*c==6]
assert schemas==[(0,0,1),(0,2,0),(3,1,0),(6,0,0)]
assert [b for b in range(16)if 17+4*(b+1)<=2*comb(6,2)-b]==[0,1]
for t in range(13):
 for k in range(15):
  assert (23+14*k)+39-2*(7*(1+1+9-t)-6)==14*(k+t)-80
  if 14*(k+t)-80>=44:assert k+t>=9
p=1103;K=162162-147*p;d=2772-2*p;b=(d-K//3+2)//3;E=3*b-K
assert (K,d,b,E,(E+2)//3,(E+1)//2)==(21,566,187,540,180,270)
assert 99-2*K//7==93
print('PASS: seven-divisible site budgets; 1103 needs 540 nonstation edges, 180 distinct fields (270 without Fano).')
