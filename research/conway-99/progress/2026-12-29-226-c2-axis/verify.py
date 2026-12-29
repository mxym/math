from itertools import product
from math import comb
# Roles: roots (two j3); shared negatives (nine blind + two j1);
# all other exterior Z have j=1 or 2.
good=[]
for a in range(61):
    b=60-a
    if a+2*b+2*3+2==10*13-4*2:good.append((9,2+a,b,2))
assert good==[(9,8,54,2)]
# Two P3 plus three isolated sites, order H,L,R.
ed={(0,2),(0,3),(1,4),(1,5)}
deg=[sum(i in e for e in ed) for i in range(9)]
assert deg==[2,2,1,1,1,1,0,0,0]
j3=[2,2,1,1,1,1,0,0,0]
one=[2-2*d+s for d,s in zip(deg,j3)]
assert one==[0,0,1,1,1,1,2,2,2] and sum(one)==10
for k in range(3):assert k==int(k>0)+comb(k,2)
print('PASS rank-free exceptional 026 histogram',good[0],'; two hats, four leaves and three isolates; ten one-contacts.')
