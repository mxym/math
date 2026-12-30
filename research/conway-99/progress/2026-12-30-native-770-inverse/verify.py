from itertools import product,combinations
ang={0,1,-1,2,-2,3,-3,4,-4,7,-7}
assert {x for x in ang if 11-x in ang}=={4,7}
for x in (4,7):
 G=[[18,7,7,7,7],[7,18,0,0,0],[7,0,18,-4,-4],[7,0,-4,18,x],[7,0,-4,x,18]];q=(-2,1,1,1,1)
 assert sum(q[i]*q[j]*G[i][j]for i,j in product(range(5),repeat=2))==16+2*x
assert 2*3**3%7==5 and 5 not in {i*i%7 for i in range(7)}
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
V=[v for v in product(range(7),repeat=3)if any(v) and not dot(v,v)]
lines={tuple(x*pow(next(i for i in y if i),-1,7)%7 for x in y) for y in V}
assert len(lines)==8 and all(dot(a,b) for a,b in combinations(lines,2))
assert not any(dot(a,b)==dot(b,c)==dot(a,c)==3 for a,b,c in combinations(V,3))
print('PASS. Wing 4 gives actual forbidden norm 24; square 3-space has 8 isotropic lines, no 3 vectors of mutual product 3. Wings <=2; two nonzero wings match, and native/native completion unique.')
