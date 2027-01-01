from fractions import Fraction as F
from math import lcm
from functools import lru_cache
rows=[tuple(map(F,s.split()))for s in (
'193068/833 6728/833 -188/17 -1278/833 7/17 -24/17',
'-1011156/4361 -53936/4361 596/89 -7674/4361 41/89 48/89',
'10289/30527 -7005/4361 321/623 -12331/30527 96/623 -719/623',
'-2082/5831 3742/5831 -178/119 -1962/5831 5/119 114/119',
'2299507/3264 46781/4896 -52577/4896 553/1224 -9359/1632 -12397/3264 -14539/9792',
'1490051/2119 -16191/2119 9597/2119 768/2119 -4403/2119 -4487/2119 852/2119')]
def anchored(j,pf=None):
 if pf is None:return rows[j]
 w={(t,k):F(v)for t,k,v in pf['weights']};e=lambda k:w.get(('e',k),0)
 return (F(pf['rhs']),e('FF1')*(2 if j<4 else 1)-2*w.get(('i','fn1'),0),*(e(k)for k in (('UU323','NN702','DeltaStar','Ifix')if j<4 else ('UU323','DS','II','QQ','KK'))))
def scale(x):
 l=lcm(*(s.denominator for s in x));return l,[int(l*y)for y in x]
p=list(map(scale,rows))
def ceiling(j,vs):
 l,a=p[j];assert len(vs)==len(a);return -((-sum(x*y for x,y in zip(a,vs)))//l)
@lru_cache(None)
def bounds(n,f,u,D,I):
 v=(1,f-1,u-323,n-702,D-44,I-48)
 return ceiling(0,v),-ceiling(1,v),ceiling(2,v),-ceiling(3,v)
def nlower(j,f,u,D,I,Q,K):
 assert j in (4,5)
 return ceiling(j,(1,f-1,u-323,D-42,I-46,Q-2,K-(233 if j==4 else 235)))
