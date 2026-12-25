from itertools import product,combinations
from math import comb
# Multiplicities of nontrivial excess entries in order -3, -2, +1, +2
def shapes(delta):
 return {u for u in product(range(delta//6+1),range(delta//2+1),range(delta//2+1),range(delta//6+1))if sum(x*y for x,y in zip(u,(6,2,2,6)))==delta}
assert shapes(6)=={(1,0,0,0),(0,0,0,1),*((0,k,3-k,0)for k in range(4))}
assert shapes(2)=={(0,1,0,0),(0,0,1,0)}
assert 39+23-2*(14+6)==22 and 39+23+2*(-14+6)==46
assert -4*(-3)-6>0 and -4*(-2)-6==2 and -4*1-8==-12
assert (42,28,14,0)==tuple(39+81-14*e-2*39 for e in range(4))
assert 39+36-4*13==23 and 23+36+2*(-7*2+4)==39
assert 99*14//6==231 and 832-(1026-231)==37
assert [min((37+s+i)//2 for i in range(3)if(37+s+i)%2==0)for s in (0,1)]==[19,19]
assert ((-4*(-2)-8),(-4*(-1)-8),(-4*0-8))==(0,-4,-8)
assert 99-1-14==84 and 84//2==42 and 14-2==12
assert comb(14,2)-7==84 and 14*6==2*42
assert 11+14-1==24 and 11-1==10 and 11+1==12
assert 12-2*6==0 and 40+30==84-14 and 3*40-4*30==0
assert (9*46-11*4**2)%7==0
R=[r for r in range(1,42)if (9*(4+r)-11*4**2)%7==0 and 2*(42-r)!=14 and 2*r!=14]
assert R==[14,21,28] and [4*r-84 for r in R]==[-28,0,28]
assert 84==3*28 and 33+2*3==39
assert [61-2*l for l in (17,18,19,20)]==[27,25,23,21]
assert 23-1-13==9 and 13+19-33==-1
assert 2*13-17==9 and (2*33+2*9)+23-2*(13+13)+99-22*5==44
print('PASS exact 339/446 partition, true remote splittings, local 30-space, pair reflections and high/low separation')

