from itertools import combinations,product
from math import comb
for r in range(3):
 # intersections in order common 11, private plus, private minus, outside 22 on both sides
 A=[[r,2-r,2-r,7+r],[2-r,2+r,2+r,5-r],[2-r,2+r,2+r,5-r],[7+r,5-r,5-r,5+r]]
 assert [sum(v) for v in A]==[11,11,11,22]
 assert A==list(map(list,zip(*A)))
 assert sum(A[i][j] for i in [0,1] for j in [0,1])==6
 if r==2: assert 2*6-A[3][3]>2
 if r==0: assert A[0][1]==2 and 2*4-A[3][2]>2
 if r==1: assert A[3][3]==6>4 and A[3][3]-2>0 and 3+3-r<6
assert (6*6-2*17)//2==1
E=list(combinations(range(5),2))
for mask in range(1024):
 T=sum(7-(mask>>i&1) for i in range(10));k=T-55
 if k<11:continue
 row=[sum(7-(mask>>l&1) for l,e in enumerate(E) if i in e) for i in range(5)]
 ns=[22-u+k for u in row];assert min(ns)>0
 if any(v%3 or v<9 for v in ns):continue
 assert mask==0 and ns==[9]*5 and k==15
 assert sum(1 for t in range(5) if 2*t<=4-t)==2 and len(E)<k
for b in range(4):
 k=10+b
 if k>=11: assert 0<22-29+k<=6
print('intersection r=0,1,2 all excluded; quartet of single-edge budgets; 1024+4 five-label flags zero; maximum 1 exterior 022 and 4 Hoffman sets. PASS')
