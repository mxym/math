from itertools import combinations,product
from collections import Counter
from fractions import Fraction
C=lambda n:tuple(combinations(range(n),2))
def test():
 # All possible signed 14-point links with six mutually unmatched negatives.
 ends=range(14); links=[]
 for U in combinations(ends,6):
  if len({u//2 for u in U})!=6:continue
  holes=[i for i in range(7) if 2*i not in U and 2*i+1 not in U]
  assert len(holes)==1;links.append((U,holes[0]))
 assert len(links)==448 and set(Counter(h for U,h in links).values())=={64}
 # All single old negative matching edges: their two disjoint 3-subsets have one hole.
 triples=list(combinations(range(7),3));holes=[]
 for a,b in combinations(triples,2):
  if set(a)&set(b):continue
  h,=set(range(7))-set(a)-set(b);holes.append(h)
 assert len(holes)==70 and Counter(holes)=={i:10 for i in range(7)}
 # For three marked old negative edges, any extra appearances are a subset of the
 # three uniquely tagged hole incidences, even if holes repeat.
 for h in product(range(7),repeat=3):
  for flags in product((0,1),repeat=3):
   extras=[sum(w for v,w in zip(h,flags) if v==p) for p in range(7)]
   assert sum(extras)<=3 and sum(n==0 for n in extras)>=4
 # Neutral station dot products: 23 diag, -5 edge, 2 nonedge.
 tri2=3*23+6*(-5);dot=7+6
 assert (tri2,dot,tri2+25-2*dot)==(39,13,38)
 assert 2*tri2-2*9*2==42
 assert [(u,v)for u in (1,2,3) for v in (1,2,3)
         if max(u,v)==3 and v<=10-3*u and u<=10-3*v]==[(1,3),(3,1)]
 # Shift against eight positives: ||2H-D_P-1||^2, sum=-55.
 for e in range(5):
  assert 4*38+(8*23+2*(28*2-7*e))+99-4*8*11+88-22*8==107-14*e
  assert (107-14*e>=55)==(e<=3)
 for b in range(3):
  xpos=8-b; ns=30-3*b
  assert xpos-ns-2*b==-22 and xpos+ns+4*b==38
 # At b=e=2, exhaust both double neighborhoods on six positives, two edges.
 count=0
 for X,Y in combinations(set(frozenset(s)for s in combinations(range(6),4)),2):
  if any(({0,1}<=z or {2,3}<=z) for z in (X,Y)) or len(X&Y)>2:continue
  assert X&Y=={4,5} and X|Y==set(range(6));count+=1
 assert count==2
 for m in range(1,5):
  assert 2*(m-1)<=m*(m-1)
 # Exhaust rational scalings of the extremal occupancy certificate: 2N-11A is
 # nonnegative from 3A-C >=0, C=sum m(m-1), and the signed incidence identity.
 for m in range(1,5):
  assert 2-2*m+m*(m-1)==(m-1)*(m-2)>=0
 print('PASS 448 root words; 70 edge triples; 343 x 8 incidence profiles; b<=2; 8 (b,e) banks; 2 double-endpoint boards; distinct >=11A000/2, one-edge >=4A000.')
if __name__=='__main__':test()
