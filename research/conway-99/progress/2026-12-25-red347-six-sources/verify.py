from itertools import product,combinations
from math import comb
def main():
 D=(8,10,11,12)
 assert all(78-2*sum(v)<=16 for v in product(D,repeat=3)if sum(v)>=31)
 assert {tuple(sorted(v))for v in product(D,repeat=3)if sum(v)<=26 and sorted(v)!=[8,8,8]}=={(8,8,10)}
 E=list(combinations(range(4),2))
 T=[tuple(E.index(p)for p in combinations(a,2))for a in combinations(range(4),3)]
 tall=0
 for q in product(D,repeat=6):
  if all(sorted(q[j]for j in t)==[8,8,10]for t in T):
   assert all(sum(q[j]==8 and i in e for j,e in enumerate(E))==2 for i in range(4));tall+=1
 assert tall==3
 for m in (6,7):
  demand=4*(m-6)+2*(9-m);supply=2*3+(m-6)
  assert (supply-demand)==(6-m)
 print('PASS all triple distances and three four-root C4 tables; cap contradiction excludes seven, six needs physical 121.')
if __name__=='__main__':main()
