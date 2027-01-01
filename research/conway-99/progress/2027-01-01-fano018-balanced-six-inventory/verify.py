from itertools import combinations
from math import comb
def audit():
 n2=comb(15,2);n1=15*comb(14,2)-2*n2;n0=comb(70,2)-n2-n1
 first=70*comb(12,3);second=n2*comb(11,2)+n1*10+n0
 poly=2*second-6*first+12*comb(15,6)
 assert (n2,n1,n0,first,second,poly//12)==(105,1155,1155,15400,18480,385)
 for sig,expected in [((0,1,2),6),((1,0,2),4),((1,2,0),3)]:
  rows=[sum(1<<(3*j+y) for j in range(3) for y in range(3) if i!=j and y!=(sig[x]if(i,j)==(1,2)else x))for i in range(3)for x in range(3)]
  col=[sum(1<<v for v,r in enumerate(rows)if r>>j&1)for j in range(9)]
  for side in (rows,col):
   assert all(x.bit_count()==4 for x in side)
   assert max((x&y).bit_count()for x,y in combinations(side,2))==2
  cand=[set(t) for t in combinations(range(9),3)if not rows[t[0]]^rows[t[1]]^rows[t[2]]]
  assert len(cand)==expected
  for t in cand:
   D=[j for j,v in enumerate(col)if not any(v>>i&1 for i in t)]
   assert len(D)==3 and [i for i,v in enumerate(rows)if not any(v>>j&1 for j in D)]==sorted(t)
  print(sig,len(cand))
 print('PASS preliminary 385 per Fano; six per ordinary; three canonical supports')
if __name__=='__main__':audit()
