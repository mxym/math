from itertools import combinations, product
def run():
 assert [a for a in range(-4,4)if 0<=1-1-a<=1 and a>=0]==[0]
 possible=[(i,j) for i,j in combinations(range(4),2) if {i,j}.isdisjoint({0,1})];assert possible==[(2,3)]
 # q has <= 1 local positive, misses R, cannot see both z and v: three required cannot occur.
 assert max(l+z+v for l,z,v in product(range(2),repeat=3)if z+v<=1)==2
 assert 23+29+2*(-5)==42 and 42+23-2*(14+4)==29 and 23-5-9==9
 for phase in (0,1):
  sol=[(a,b,E)for a,b,E in product(range(-2,2),range(-2,2),range(2))if a+b==phase-2-E]
  if not phase:assert all((min(a,b)==-2 if E else min(a,b)==-2 or a==b==-1)for a,b,E in sol)
 print('PASS positive remote contradiction; mirror 29/9; exact cross pairs.')
if __name__=='__main__':run()
