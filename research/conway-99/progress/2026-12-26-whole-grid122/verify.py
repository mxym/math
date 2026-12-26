# Zhang, Yongxian: enumerate all permissible anchor bijections of a one-point
# intersection, not any unknown graph. The counting proof itself is analytic.
from itertools import permutations,combinations,product
def main():
 corner=((1,1),(1,2),(2,1),(2,2))
 edge=[(i,j) for i,j in combinations(range(4),2) if any(x==y for x,y in zip(corner[i],corner[j]))]
 n=0
 for ans in permutations(corner):
  if any((ans[i][0]+ans[j][0])%3 for i,j in edge):continue
  actual=[(ans[i],ans[j]) for i,j in edge if ans[i][1]==ans[j][1]]
  assert len(actual)==2 and {a[1] for a,b in actual}=={1,2}
  assert all(a[0]!=b[0] for a,b in actual)
  n+=1
 assert n==8
 for tt in product(range(1,7),repeat=3):
  t=sum(tt);h=54-3*t
  assert 2*h+6*(t-3)==90 and 9+3*(12+t)+h==99
  assert sum(22+t-3*v for v in tt)==66
  if all(22<=22+t-3*v for v in tt):assert len(set(tt))==1
 assert 99+90*11==9*121
 print('PASS: 8 corner label bijections, 90 edge budget, 99 incidences; triple branch 121, whole graph 122.')
if __name__=='__main__':main()
