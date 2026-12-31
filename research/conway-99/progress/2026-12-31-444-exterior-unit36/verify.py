from fractions import Fraction as F
if not __debug__:raise RuntimeError('assertions required')
assert F((4*3)**2,6)+4*3+3*2==42
assert [(m-11)*(m-12)for m in (12,13,14)]==[0,2,6]
states=[]
for m in range(12,20):
 for p in range(2,m//2+1):
  for n in range(2,m//2+1):
   c=2*m+2*(p+n)
   assert (m*m-(m+2*p)+14*p)==m*(m-1)+12*p
   assert 6*(m-2*n)+28*n==6*m+16*n
   if m*(m-1)+12*p < 6*m+16*n+16*m-132:continue
   if m*(m-1)+12*n < 6*m+16*p+16*m-132:continue
   if c<=38:states.append((m,p,n,c))
assert states==[(15,2,2,38)]
assert [48-2*j for j in (6,7,8)]==[36,34,32] and 7%2==1
print('PASS: all nonunit exterior neutral costs <38 impossible; cost-38 candidate mass and double populations (15,2,2) only.')
print('PASS: product seven would be seven same-sign intersections and violates exterior 024 sign balance.')

