from itertools import product
for e in range(12,137):
 G=[[99,-44,-143,-44,-88],[-44,60,104,32,64],[-143,104,611-14*e,104,12],[-44,32,104,116,-20],[-88,64,12,-20,212]]
 w=[4,-4,2,1,3]
 assert sum(w[i]*w[j]*G[i][j] for i in range(5)for j in range(5))==-20-56*(e-12)<0
for l in range(4):
 H=[v for v in product(range(1,7),repeat=4) if sum(v)==23+l]
 assert (len(H),l) in [(4,0),(1,1),(0,2),(0,3)]
assert 44-2*16==12 and 12*2-12==12 and 4*(-5)==-20
print('PASS full integer Gram: norm=-20-56(e-12), e>=12; 4/1/0/0 cross-overlap multisets in ordered cells.')
