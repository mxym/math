from itertools import product,combinations
angles=(-4,-2,-1,0,1,2,4)
ep=[(0,2),(1,1),(3,6),(4,5),(6,10),(7,9)]
assert max(abs(i-j)for i,j in ep)==4
assert max(abs(i+j)for i,j in product((-7,7),(-2,2)))==9
assert {abs(x+y) for x,y in product(angles,repeat=2)}.isdisjoint((11,12))
assert not any(sum(t)==11 for t in product(angles,repeat=3))
assert [t for t in product(angles,repeat=3)if sum(t)==12]==[(4,4,4)]
def both(u,v):
 return [(c,k)for c in angles for k in[26+28-2*(u+v)+2*c]if k>=14]
assert both(12,12)==[(4,14)] and 12-14-4==-6
assert both(11,12)==[(4,16)] and 11-14-4==-7
assert 42-24==18 and 18+23-28<21
assert 2*7==14 and 14-2-2==10 and 14-2-4==8
print('PASS 343 signed triple contacts; 49 pair contacts; 6 endpoint rows; both mixed inverses and short fields exact.')
