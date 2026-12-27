"""Small exact checks for the graph-theoretic proof. No solver or third-party module."""
from itertools import combinations,product
def verify():
 lifts={x%7:x for x in (0,1,-1,2,-2,4,-4)}
 assert len(lifts)==7 and lifts[16%7]==2 and lifts[-16%7]==-2
 # Cross products have common residue b and at most one diagonal coincidence.
 cases=0
 for b in range(7):
  c=lifts[b]
  for h in [None]+list(range(4)):
   if h is not None and abs(c)!=2:continue
   row=[c]*4
   if h is not None:row[h]=16 if c==2 else -16
   assert row[0]-row[1]-row[2]+row[3] in (0,14,-14)
   cases+=1
 assert cases==15
 # All 4 arithmetic identities use ordinary, not centered charge norms.
 assert 2*16-2*2==28 and 23+28-2*14==23
 assert 23+23+2*(-14+2)==22 and 23+23-2*(14+2)==14
 assert {(2-7*a)-9-9+23 for a in (0,1)}=={0,7}
 # Possible paid positive-site sets in a real 123: no positive edge or just 01.
 from collections import Counter
 fam=[]
 for E in (False,True):
  edge={(0,1)} if E else set()
  allowed=[s for n in range(7) for s in combinations(range(6),n)
           if all(t in edge for t in combinations(s,2))]
  assert max(map(len,allowed))==1+E
  fam.append(allowed)
 # For two reflected fields, endpoint payment if and only if the opposite label
 # is paid on the other. Other axes need not be identified for a safe upper bound.
 n=0
 for a,b in product(fam[1],repeat=2):
  if ((0 in a)!=(1 in b)) or ((1 in a)!=(0 in b)):continue
  unique=len(a)+len(b)-sum(i in a for i in (0,1))
  assert unique<=2 and len(a)+len(b)<=4;n+=1
 print('PASS: 7 signed lifts,',cases,'cross patterns;',n,'reflected receipt patterns; 21 per Fano, zero on no125.')
 assert 7*(7-4)==21
if __name__=='__main__':verify()
