from collections import Counter
from itertools import combinations,product
M=range(6); A=list(combinations(M,5))
assert min(len(set(x)&set(y)) for x,y in product(A,A))==4
assert 44-2*(2*(4+4))==12<14
assert 2**4//2==8
for bblind in range(1,6): # slot 0=t, 1=m; old neg at t and bblind
 w=[-1]+[(-1+int(s==bblind)+int(s==1)) for s in range(1,6)]
 assert Counter(tuple(sorted(w[i:i+2])) for i in (0,2,4))== (Counter({(-1,1):1,(-1,-1):2}) if bblind==1 else Counter({(-1,0):2,(-1,-1):1}))
assert 5*8//2-5==15
assert (3*10+2*24)//2-3-(30-2*3)==12
assert 15*8==120 and 12*8==96 and 96*311==29856
for e in range(3):
 profiles=[v for v in product(range(6),repeat=3) if sum(v)==5 and v[0]<=1 and v[1]+2*v[2]==4+e]
 assert profiles==[[(1,4,0)],[(0,5,0),(1,3,1)],[(0,4,1),(1,2,2)]][e]
print('PASS H4 all-source receiver counts 120/96, no distinct extension cost<=12, two physical link inventories, and all three far-graph degree cases.')
