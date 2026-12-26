from math import comb
for k in range(15):
 assert comb(k,2)>=k-1+3*(k==4)
assert max(2*k-comb(k,2)for k in range(8))==3
for j,cap in [(7,4),(8,5)]:
 for e in range(8):
  assert (j*(j-1)-9*j+33-3*e)//3==cap-e
for k in range(8):
 for e in range(8):assert (10-3*e+2*k-comb(k,2))//3<=4-e
for norm in (43,45,47,49):
 for m in range(5,10):
  for j in range(7,m+1):
   if norm>33+2*m: assert (norm,m,j)==(49,7,7)
print('PASS all positive-mass cases, degree-square charges and negative-double corrections; rooted coefficients 1/3/4/5.')
