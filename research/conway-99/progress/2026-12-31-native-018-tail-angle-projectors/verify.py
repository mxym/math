from fractions import Fraction as F
c=0
for n in range(1,121):
 for k in range(1,40):
  for d in range(1,5):
   j=d*n*(n-1)//2
   for H in {0,j,j//2,max(0,j-1)}:
    assert F(H,n)<=F(d*(k-1),4)+F(H,2*k);c+=1
   if n in (k,k+1):assert F(j,n)==F(d*(k-1),4)+F(j,2*k)
assert F(2*7,18)==F(7,9)
assert F(15*14,12)+F(1692,90)==F(363,10)
print('PASS grouped high-angle tangent',c,'integer endpoint/interior tests, no020 excess at s=k=15 is',F(363,10))
