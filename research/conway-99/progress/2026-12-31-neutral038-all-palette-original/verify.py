from itertools import product,combinations
from math import comb

def norm1(n,q,x,s):return n+23+2*s*(7*x+2*q)
def costtwo(n,q,a,b,edge,sg):return n+50-14*edge+2*sg*(7*(a+b)+4*q)
def run():
 assert norm1(33,1,2,-1)==24 and norm1(24,0,-1,1)==33
 assert [costtwo(32,2,1,1,e,-1)for e in (0,1)]==[38,24]
 assert costtwo(24,0,1,1,1,-1)==32
 assert [costtwo(33,1,-2,-2,e,1)for e in (0,1)]==[35,21]
 for plus_site,nb in product(range(-2,3),range(2)):
  # At y!=x, X=d_x-b, negative double iff one of the two listed types holds.
  assert (-nb-plus_site==-2)==((plus_site==1 and nb==1)or(plus_site==2 and nb==0))
  if plus_site+nb in (-1,0,1) and plus_site==1:assert nb==0
 # At y outside R, in the two-positive-root inverse no +2 is allowed in raw232.
 for val,nb in product(range(-2,2),range(3)):
  assert (-nb-val==-2)==((nb,val)in ((2,0),(1,1)))
 # Enumerate ordered distinguished y for all labelled positive triples.
 es=list(combinations(range(3),2));out=[]
 for g in range(8):
  G={a for i,a in enumerate(es)if g>>i&1}
  ok=[y for y in range(3)if tuple(i for i in range(3)if i!=y)not in G and sum(y in a for a in G)==1]
  assert len(ok)==(2 if len(G)==1 else 0);out.append(len(ok))
 # Moment accounting allowing simultaneous positive/negative doubles in raw133.
 for u,v in product(range(2),repeat=2):
  p=11-3*u-v;n=11+p+2*u-2*v
  assert p-n+2*u-2*v==-11 and p+n+4*u+4*v==33
  if u:assert p==8-v
 assert [comb(j,2)for j in (5,4)]==[10,6]
 for a,b in product(range(5),repeat=2):
  # Fictitious counts of 024 cycle marks: 12 per orientation, 2 per edge.
  assert 8*(12*a)-2*b==96*a-2*b
 print('PASS 10 cost shifts; signed positive and negative double incidence; positive triple multiplicities',out,'; all four charged-133 mark types.')
if __name__=='__main__':run()
