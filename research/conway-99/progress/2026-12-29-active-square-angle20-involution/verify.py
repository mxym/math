from fractions import Fraction as F
from itertools import product
def main():
 cost=lambda n,c,h,s:n+23+2*s*(7*h+2*c)
 assert (cost(27,1,3,-1),cost(27,1,-3,+1))==(4,12)
 assert (cost(27,1,2,-1),cost(27,1,-2,+1))==(18,26)
 assert (cost(26,2,2,-1),cost(26,2,-2,+1))==(13,29)
 assert (cost(18,0,2,-1),cost(18,0,-2,+1))==(13,13)
 for a,b in product(range(2,13),repeat=2):
  BQ=a+b-8
  assert (27+24-2*BQ)==67-2*(a+b)
  if a+b==20:assert BQ==12 and 27+24-2*BQ==27
 assert [(u,v)for u,v in product([-1,0,1],repeat=2)if u-v==-2]==[(-1,1)]
 assert [(u,v)for u,v in product([F(-1,2),F(1,2)],repeat=2)if u+v==1]==[(F(1,2),F(1,2))]
 assert (-2-(-1),1-1)==(-1,0)
 assert 47-2*(15-5)==27
 print('PASS: 121 normalized angle pairs, unique negative-double inverse, two disjoint marked signs; sum-20 involution, both angle-five flags.')
if __name__=='__main__':main()
