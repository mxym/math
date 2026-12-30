from itertools import combinations, product
from collections import Counter
from math import comb

# Aggregate anchors D_I,d_r,C. r blind exterior.
G=((50,4,6),(4,23,-4),(6,-4,22))
def inner(u,v):
    return sum(u[i]*v[j]*G[i][j] for i,j in product(range(3),repeat=2))
def ch(u):return sum(x*y for x,y in zip(u,(2,1,-2)))
def fc(u,sgn):return 14*u[0]+7*sgn*u[1]
def nx(u,m,j,sgn):return inner(u,u)+18*m+2*j-2*m*fc(u,sgn)
ep=(1,1,-1); em=(1,-1,-1)
assert (inner(ep,ep),ch(ep),fc(ep,1),inner(ep,(0,0,1)))==(99,5,21,-20)
assert (inner(em,em),ch(em),fc(em,-1),inner(em,(0,0,1)))==(67,3,21,-12)
sj=sorted({sum(p) for p in product((2,3,4,7),repeat=3) if nx(ep,3,sum(p),1)>=55})
assert sj[0]==14 and nx(ep,3,14,1)==55 and 99+55-110==44 and -22+20==-2
assert nx(em,2,7,-1)==33 and nx(em,3,21,-1)==37
F=[sum(1<<i for i in a) for a in combinations(range(6),4)]
hist=Counter()
for n in range(1,5):
    for ff in combinations(F,n):
        if any((x&y).bit_count()>2 for x,y in combinations(ff,2)):continue
        assert all((x&y).bit_count()==2 and (x|y)==63 for x,y in combinations(ff,2))
        if n==3:assert all(sum(x>>i&1 for x in ff)==2 for i in range(6))
        hist[n]+=1
assert hist=={1:15,2:45,3:15}
ns=[a for a in range(22) for b in range(22-a) if b+2*(21-a-b)==24]
assert max(ns)==9 and 22-12-4==6 and max(ns)*(6//2)==27
assert 2*(2*18+2*7)-2*4*7==44>42
assert 2*(3*18+6*7)-2*9*7==66>56
assert 3*18+6*7==96 and 2*18+2*7==50
print('PASS: positive triple sum >=14; 15/45/15/0 hole families; 333/337 inverse caps 27/1.')
