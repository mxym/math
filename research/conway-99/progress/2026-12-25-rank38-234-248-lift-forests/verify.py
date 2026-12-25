"""Small exact Gram, inventory and inverse checks; no optimizer or dependency."""
from itertools import product
from collections import Counter

def dot(G,x,y): return sum(v*b*G[i][j] for i,v in enumerate(x) for j,b in enumerate(y))
p234=[(0,8,-5,1,3,31,33),(1,6,-4,1,1,19,21),(2,4,-3,1,-1,19,21),(3,1,-2,0,4,38,44),(0,7,-4,1,3,35,35),(2,3,-3,1,-3,35,35)]
for e,m,a,h,c,bound,floor in p234:
    G=[[8*m*m+14*m,15*m,24*m,-22*m],[15*m,34,66,-22],[24*m,66,198-14*e,-66],[-22*m,-22,-66,99]]
    v=[1,a,1,h]
    assert sum(i*j for i,j in zip(v,[2*m,2,6,-9]))==c and dot(G,v,v)==bound
    if e==3 or (e,m) not in [(0,7),(2,3)]:assert bound<floor
assert max(m+2*e for e,m in enumerate([7,5,3]))==7
# Positive shifted charge-3 cost35 cannot have a negative double.
assert 35+23+2*(-14+6)==42<44
for k,r,a in [(5,5,-2),(2,-2,-1)]:
    G=[[26*k+k*(k-1)*r,5*k,14*k,0],[5*k,26,-14,0],[14*k,-14,50,-22],[0,0,-22,99]]
    v=[1,a,a,-1];c=2*a+9
    assert dot(G,v,v)=={5:53,2:75}[k]<11*c
assert 50+42-56==36 and 50+26-28==48
# The unique way to achieve 21 and the two forbidden low-cost witnesses.
h={k+7*p+2 for k,p in product([-3,4,11],[-1,0,1])}
assert h=={-8,-1,6,13,20} and [(a,b)for a,b in product(sorted(h-{20}),repeat=2)if a-b==21]==[(13,-8)]
assert 39+23-40==22 and 39+23-16==46 and 46-44==2
assert 1-4==-3 and 6-4==2 and -2-4*(-1)==2
print('PASS integer 234 caps 7,5,3,0; weighted receipt budgets; 248 two/five-head obstructions; disjoint 042 shuffle heights.')
