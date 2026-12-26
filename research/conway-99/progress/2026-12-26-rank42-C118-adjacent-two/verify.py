from pathlib import Path
import sys
from itertools import product,combinations_with_replacement
from math import comb
s=(Path(sys.argv[1])/'verify.py').read_text().rsplit("if __name__=='__main__':",1)[0];v={};exec(s.replace('for e in range(n*(27+n)//18+1):','for e in [105]:'),v)
R={(e,t,m,c)for t in range(3)for e,m,c,_ in v['both'](33,6,t,64)if v['walkcut'](33,6,e,t,m,c)}

S=set()
# The pair a,b has no common vertex inside S, so its 12 other neighbors are distinct.
# h are the endpoint nonnegative square deficits. t is total triangles hitting an endpoint.
for l1,l2,h1,h2,t in product(range(7),range(7),range(3),range(3),range(3)):
 if l1+l2>9 or (l1+h1)%2 or (l2+h2)%2 or h1+h2+t>2:continue
 # With internal edge ab unmarked, number of squares on ab is 6−nu_ab,
 # where nu_ab <= sum of missing-degree incidences at a = l1+h1; same at b.
 for z in range(max(0,6-l1-h1,6-l2-h2),7):
  l=l1+l2;h=h1+h2
  if (105,2-t,1344+2*l,119+(l+h)//2+t+z)in R:S.add((l,h,t,z))
assert S=={(4,0,2,6),(6,0,2,5),(6,0,2,6),(8,0,2,5),(8,0,2,6)}
print('PASS all five two-station deletion parameters have both triangle incidences and zero defect')
# Nonnegative shell: type 3 is the one remaining special site y; physical 335 is absent on the selected face.
for eps in (0,6,10):
 for V in range(-8,0):
  cost=53+eps+28*V
  assert cost<33 or cost==35
# Roots have even integer coordinates in the saturated graph-field basis, so Kab multiple of four;
# their mixed edge gives Kab>=−8, and normalized norm-one vectors permit only the following products.
unit=[(x,y)for x,y in product(range(7),repeat=2)if (x*x+y*y)%7==1]
D={x for x,y in unit};neg=[q for q in range(-8,0)if q%4==0 and q%7 in D];assert neg==[-8] and [a for a in unit if a[0]==6]==[(6,0)]
print('PASS ring positivity and unique negative mixed root edge value')

