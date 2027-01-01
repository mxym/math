from itertools import product
F=(1,2,4);O=(-2,0,1,2,4)
assert min(20+2*sum(v)for v in product(O,repeat=3)if v.count(-2)<=1)==16
# Apply the mixed bound, signed double restriction, L evaluations and fields' own norms.
mrows=[(f,c,k,j)for f,c,k,j in product((2,4),range(-4,5),range(-4,5),O)
       if f-c==1 and k-j==1 and f-k==1 and c<3 and k<3]
assert mrows==[(2,1,1,0)]
for n,expect in zip(range(23,27),(0,1,4,5)):
 rows=[(b,c)for b in range(20)for c in range(5)if 4*c<=b and 2*b-4*c<=2*(n-23)]
 assert max(b for b,c in rows)==expect
 print('far tickets',n,'=> mixed double contacts at most',expect)
print('Three-ordinary complement, two-inverse diagram and four endpoint cases: PASS.')
