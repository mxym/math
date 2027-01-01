"""Independent small integer checks. Zhang, Yongxian."""
from itertools import combinations,product
def local():
 # In the s=5 case, enumerate all possible incidence rows of the remaining
 # negatives carrying >=2 positive incidences; at most two incidence units remain.
 for e in (0,1):
  assert 30+2*e-30==2*e
  for a in range(2*e+1):
   for b in range(2*e+1):
    if 2*a+3*b<=2*e:assert a+3*b<6-e
 # s=4, e=1: positive c has two free slots; both endpoints have three;
 # enumerate the endpoint intersections with those same two slots.
 for a,b in product(range(4),repeat=2):
  if a.bit_count()==b.bit_count()==2:assert (a&b).bit_count()>1
 for p in range(5):
  assert 4*((4-p)//2)==8-2*p-2*(p%2)
 for p in range(4):assert 2*((3-p)//2)<=2
def marks():
 ps=list(combinations(range(3),2))
 count=0
 for m in range(8):
  edges=[ij for i,ij in enumerate(ps)if m>>i&1]
  if len(edges)==2:continue
  iso=[i for i in range(3)if all(i not in ij for ij in edges)]
  assert len(iso)=={0:3,1:1,3:0}[len(edges)]
  count+=1
 assert count==5
def aggregate():
 for G in range(64):
  for P in range(6*G,1387):
   C=(1386-P)//2
   # The linear right sides are affine in pi1. Test both endpoints and
   # their two parity fibers; integer floors have period two.
   m=P-6*G
   for j in {i for i in (0,1,m-1,m)if 0<=i<=m}:
    i=m-j
    S=min(2*C,C+(3*i+j)//2)
    assert S<=693+i-3*G and 2*S+9*G<=2079
    assert S-2*i<=693-i-3*G
if __name__=='__main__':
 local();marks();aggregate()
 print('PASS: local s=5/e0,1 and s=4/e1; 5 cap edge masks; all 64 grid slices and 76,672 prism totals.')
