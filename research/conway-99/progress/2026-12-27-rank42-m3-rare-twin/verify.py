from itertools import combinations_with_replacement,combinations,product
from collections import Counter
def main():
 S=[(a,b)for a,b in product(range(7),repeat=2)if (a*a+b*b)%7==6]
 A={(3,2),(3,5)};neg=lambda x:tuple(-v%7 for v in x)
 assert len(S)==8
 Q=[w for w in combinations_with_replacement(S,4)if all(sum(v[i]for v in w)%7==0 for i in range(2))]
 for w in Q:
  assert Counter(w)==Counter(map(neg,w)) and sum(v in A for v in w)<=2
 # all paired colors of a three-H footprint through z
 assert [tuple(sorted(w))for w in combinations_with_replacement(S,2)if (1+sum(x[0]for x in w))%7==0 and sum(x[1]for x in w)%7==0]==[tuple(sorted(A))]
 # three nonempty low private sets can be hit by <=2 sites only with a repeated pair;
 # no private triple and at most one pair-overlap.
 low=({0,1},{0,2},{3,4});hits=[x for x in combinations(range(5),2)if all(set(x)&f for f in low)]
 assert hits==[(0,3),(0,4)]and all(all(len(set(x)&f)==1 for f in low)for x in hits)
 assert all(set(x)&set(y)for x in combinations(range(3),2)for y in combinations(range(3),2))
 print('PASS',len(Q),'unordered zero norm-six quartets; unique rare pair, two-contact transversal and low C cap. Repeated physical positive pair and neutral remote forced.')
if __name__=='__main__':main()
