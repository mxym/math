from math import comb
from itertools import product
def C(k):return k*(k-1)//2
for s in range(8,11):
 for d in range(0,s//2+1):
  weights=(2,)*d+(1,)*(s-2*d)
  assert 2*sum(a*b for i,a in enumerate(weights)for b in weights[i+1:])+14*sum(C(a)for a in weights)==s*(s-1)+12*d
  assert sum(C(4*a)for a in weights)==6*s+16*d
for n,t in product([1,2],range(15)):assert C(4*n+t)>=C(4*n)+4*n*t
for c in range(29):assert 2*c-C(c)<=3
assert 2*29-C(29)<0  # decreasing thereafter
for a,b in product((0,1),repeat=2):
 h=a+b;s=10-h;ub=2*(s*s-11*s+24+3);edge=9*(4-2*h)
 assert (s,ub,edge)==[(10,34,36),(9,18,18),(8,6,0)][h]
 if h==0:assert edge>ub
 if h==1:assert edge+2*C(3)>ub
 if h==2:assert 9>ub and 4*C(3)>ub
print('PASS: weighted sign-pair totals; three lower/upper contradictions 36>34, 24>18, 12>6.')
