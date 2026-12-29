from itertools import product
from math import comb
def balanced(n,s):
 q,r=divmod(s,n);return n*q*q+(2*q+1)*r
assert balanced(14,32)==76 and balanced(84,24)==24
assert 64+balanced(14,32)+balanced(84,24)==164>19*8
assert (2*61+38)//8==20 and 38//4==9
assert 55*comb(7,2)==1155 and 55*20==1100 and 2*comb(11,4)==660
assert [(g-8662+1)//2 for g in (15571,15577)]==[3455,3458]
assert [82+21*k+2*k*k-44*k for k in (2,3,4)]==[44,31,22]
for v,w,x,y in product((-1,0,1),repeat=4):
 if v-w!=x-y:continue
 assert v+y==x+w
 assert (v-y)**2+(w-x)**2==2*(v-w)**2+2*(v-x)**2
 if abs(v-w)<2 and max(v,w)==max(x,y)==1:
  assert (v==x==1 or w==y==1)
  assert (v==1 and y!=-1)or(w==1 and x!=-1)
print('PASS: residual 3455/3458, unit 20 (nine for k=2), nonunit 2, actual 444 refund 1155/1100 and four-positive true 022 bill 660.')
