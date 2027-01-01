"""Zero-cap debit and nonzero T windows. Standard library only."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import runpy,sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2027-01-02-native339-gram-interval'/'census.py'
assert sha256(p.read_bytes()).hexdigest()=='b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db'
fns=runpy.run_path(str(p))['forms']
assert len(fns)==2 and all(row[-1]>0 for row in fns)
trip=list(map(frozenset,combinations(range(6),3)))
nc=0
for A in trip:
 for B in trip:
  b=len(A&B)
  if b>1:continue
  js=[1+int(i in A&B) for i in range(6)]
  assert sum(js)==6+b and sum(j for i,j in enumerate(js) if i in A|B)==6
  marks=sum(j*(4-2*int(i not in A|B)) for i,j in enumerate(js))
  holes=sum(j*(2-int(i not in A|B)) for i,j in enumerate(js))
  assert (marks,holes)==(24+2*b,12+b)
  nc+=1
assert nc==200
# An isolated positive has six negative neighbours in seven disjoint edges.
for w in combinations(range(14),6):
 s=set(w)
 a=sum(2*k in s and 2*k+1 in s for k in range(7))
 z=sum(2*k not in s and 2*k+1 not in s for k in range(7))
 assert z==a+1
ep=[A|B for A in trip for B in trip if len(A&B)<=1]
for U in set(ep):
 for V in set(ep):
  for X in combinations(range(6),4):
   loss=sum(int(i not in U)+int(i not in V) for i in X)
   assert loss<=2 and 4*4-2*loss>=12 and 8-loss>=6
def witnesses(n,f):
 budget=21700*n-14992136-25064*(2-2*f)
 for h in range(budget//1764172+1):
  for t in range(1,(budget-1764172*h)//188137+1):
   for e in range(0,t+1,2):
    w=9*t-5*e
    delta=max(51 if t>e else 24,(3*w+1)//2)
    L=4*w+(24 if t>e else 12)
    if budget<188137*t+1764172*h+12887*e+4753*delta+294*L:continue
    v=(1,t-1,h,e,2*f-6,n-695,delta)
    a,b=(sum(x*y for x,y in zip(row,v)) for row in fns)
    for u in range(-( (-a.numerator)//a.denominator),(-b.numerator)//b.denominator+1):
     yield (t,e,h,delta,L,u)
if __name__=='__main__':
 old=[709,707,704,702,700,697,695,693,690]
 bounds=[];ends=[]
 for f in range(9):
  k=next(n for n in range(650,750) if next(witnesses(n,f),None))
  assert 21700*649-14992136-25064*(2-2*f)<188137
  bounds.append(k);ends.append(next(witnesses(k,f)))
 print('zero-cap audits',nc,'zero-mate masks=3003')
 print('T-positive first permissive N, F=0..8:',bounds)
 print('Endpoint necessary tuples (T,E,H,Delta floor,L floor,U):',ends)
 assert all(x>y for x,y in zip(bounds,old))
 assert bounds==[714,712,710,708,705,703,700,698,696]
 assert all(z[:5]==(1,0,0,51,60) for z in ends)

