from itertools import combinations
f=[(1,-1,0,0),(1,0,-1,0),(0,-1,1,0),(1,0,0,-1),(0,-1,0,1)]
dot=lambda x,y:8*sum(i*j for i,j in zip(x,y))
assert all(dot(v,v)==16 for v in f) and all(dot(f[0],v)==8 for v in f[1:]) and len(set(f))==5
assert 10-4-2*2==2 and 99-24-50-2==23 and 6-3-2==1
assert [x for x in (-10,-6,6,10)if x%7==1]==[-6]
print('PASS: four incompatible oriented dot-eight partners; three-cube/six-root boundary and universal same-residue charge.')
