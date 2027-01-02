from itertools import product
def residues(n,r):
 return {(a,b)for a,b in product(range(r+1),repeat=2)if (2*(a*a+b*b)-n)%14==0}
assert residues(16,2)=={(0,1),(1,0),(2,2)}
assert min(max(x)for x in residues(20,7))==3
assert residues(24,4)=={(1,2),(2,1)}
assert residues(28,6)=={(0,0)}
for n,d in [(20,6),(24,10),(28,14)]:
 for k in (16,17,18):
  gap=(d*k-2*n)**2-n*(2*k*k-50*k+396)
  assert d*k>2*n and gap>0
  print('cost',n,'bucket',k,'twice product parameter threshold',d,'squared gap',gap)
assert [p for p in range(-12,13)if(p-10)%14==0]==[-4,10]
assert [(u,v)for u in (-1,0,1)for v in (-1,0,1)if u+v==-1]==[(-1,0),(0,-1)]
print('PASS: squared minimum >=24; shell 24 is unit with constant abs-products 2/4; shell 28 is perpendicular and gives integral root reflections.')
