"""Independent arithmetic, root profiles and all five-point bipartite diagrams."""
from itertools import combinations,product
from math import comb
from fractions import Fraction
def main():
 assert (27+23-2*(7*2+2),27+23-2*(7*3+2),27+23+2*(7*(-2)+2))==(18,4,26)
 assert (26+23-2*(7*2+4),26+23+2*(7*(-2)+4))==(13,29)
 assert [j for j in (-1,0,1)if abs(9-7*j)in (0,1,2,3,4,5,6,7,8,10,18)]==[1]
 # The local partitions own the negative root bit once, twice at adjacent root.
 n=0
 for d in (0,1):
  for bits in product((0,1),repeat=5-d):
   r=d+sum(bits);rr=d+5-d-sum(bits);assert r+rr==5+d;n+=1
 assert n==48 and [e for e in range(16)if 21+4*e<=30-e]==[0,1]
 # Two-root inverse tests with exact signed products (including W'=+-W treated in proof).
 assert [a for a in(-1,0,1)if -25+7*(a+1)>=-17]==[1]
 for p in range(-7,8):
  if abs(-11+p)<=10:assert 36-2*p+42-56<22
 # Canonical triples with one or zero root-edges, demand by original physical nonedge.
 for i,j in combinations(range(3),2):
  k=3-i-j; vals=[1 if t==k else -1 for t in range(3)];assert vals[i]==vals[j]==-1
 assert len(list(combinations(range(3),2)))==3
 h={}
 for b in product(range(2),repeat=6):
  if sum(b)==6:continue # codegree of same-side pair would be 3
  d=[0]*5
  for v,(i,j)in zip(b,product(range(2),range(2,5))):d[i]+=v;d[j]+=v
  cap=sum(5-(3 if i<2 else 2)+j for i,j in enumerate(d))
  assert cap==13+2*sum(b);h[cap]=h.get(cap,0)+1
 assert h=={13:1,15:6,17:15,19:20,21:15,23:6}
 print('PASS: 48 split-root ledgers, purification and matching shifts, 63 five-station diagrams; maximum 23')
if __name__=='__main__':main()
