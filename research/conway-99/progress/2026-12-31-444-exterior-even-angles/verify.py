from fractions import Fraction as F
from math import comb
if not __debug__:raise RuntimeError('assertions required')
def shapes(j):
 r=set()
 for p in range(2,20):
  for n in range(2,p+1):
   m=24-j-p-n
   if m<12 or (m-11)*(m-12)<max(16*n-12*p,16*p-12*n) or (n==2 and p!=2):continue
   r.add((p,n))
 return r
assert [shapes(j)for j in (1,3,5)]==[{(2,2),(3,3)},{(2,2),(3,3)},{(2,2)}]
for j in (1,3,5):
 for k,_ in shapes(j):
  u=24-j-4*k;emin=4 if k==2 else 5;left=[]
  for m in range(13):
   n=u-m
   if not emin<=m<=n<=12:continue
   d=n-m
   for a in range(emin,m+1):
    b=a+4*d;L=n-b
    if L<0 or 2*L+3*d>7 or m>7+2*L-3*d:continue
    if 2*L+3*d==7 and L not in (3,4):continue
    left.append((m,n,a,b))
  assert not left
print('PASS: all five (product, double shape) odd candidates 1/3/5 excluded.')
per=[]
for j in (0,2,4,6,8):
 ss={j}|{j+2*(p+n)for p,n in shapes(j)};per.append(max(ss))
 for s in ss:
  z=128-8*s-j*j;assert z>=12 or (z==0 and (j,s)in ((0,16),(8,8)))
assert per==[16,14,12,6,8]
for d,n in ((8,23),(7,16)):
 assert int(F(80)/(F(576,55)+F(72,d)-16))==n
N=23;q,r=divmod(24*N,55);isum=(55-r)*comb(q,2)+r*comb(q+1,2);ss=576*(F(N*N,8)-N)/2
assert isum==2495 and ss==12420 and 128*comb(N,2)-8*isum-ss==4
assert all(k%64 for k in range(int(ss),int(ss)+5))
print('PASS: physical upper intersections',per,'; 23 leaves slack 4 and no multiple of 64, hence 22/16 lines.')

