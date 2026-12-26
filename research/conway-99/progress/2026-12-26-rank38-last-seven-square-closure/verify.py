from fractions import Fraction as F
from itertools import combinations
from math import comb
A=(53,77,83,106,154,166,169,212)
assert all(x.bit_count()==4 for x in A)
signed_core=sum(comb((x&y).bit_count(),2)for x,y in combinations(A,2))
whole=99*(99-1-14)//4
assert (signed_core,whole)==(20,2079)
w=(1,-1,1,-1); E=((0,1),(1,2),(2,3),(3,0))
g=7*(3*sum(i*i for i in w)-2*sum(w[i]*w[j]for i,j in E))+2*sum(w)**2
assert g==140
for p,tmax,dm in ((0,2,207),(2,3,311)):
 # (28t)^2 <= 140[16t+p t(t-1)]
 t=F(140*(16-p),28**2-140*p)
 assert t.numerator//t.denominator==tmax
 assert whole*tmax//signed_core==dm<375
 print('product cap',p,'rational multiplicity bound',t,'integer cap',tmax,'016 cap',dm)
print('PASS terminal seven-family square contradiction: 207 < 375.')
