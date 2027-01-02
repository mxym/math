from math import comb
def c2(x):return x*(x-1)//2
tab={}
for m in range(15):
 for d in range(15):
  if m and d<4:continue
  if 6*m>c2(d):continue
  if d:
   q,r=divmod(4*m,d)
   if (d-r)*c2(q)+r*c2(q+1)>c2(m):continue
  l=2*m*(d-9)+30-13*m+m*m
  assert l>=0
  if l<=6:tab[m,d]=l
assert tab=={(2,7):0,(2,8):4,(3,9):0,(3,10):6,(4,10):2,(5,10):0}
assert 99*30-13*304+988==6
hs=[]
for d in range(100):
 for c in range(4):
  a=3*(99-c-d)+4*c+5*d-304
  b=99-a-c-d
  if min(a,b)<0 or 4*a+9*b+16*c+25*d!=988:continue
  hs.append((a,b,c,d))
assert hs==[(14,74,1,10)]
assert 13*7+8+74*9+11*10==875
print('PASS six cheap types; remaining histogram 14/74/1/10; cut degree sum 875 is odd')
