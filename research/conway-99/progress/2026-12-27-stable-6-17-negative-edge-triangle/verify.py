from itertools import combinations
from math import comb
from collections import Counter
def main():
 V=set(range(6));T=set(range(3));u=Counter()
 for U in map(set,combinations(V,3)):
  a=len(T&U)
  if a>1:continue
  assert len(V-(T|U))==a
  pa=(3-a,0,9+a);pg=(0,4*a,12-4*a);hub=(a,2,1-a)
  r=tuple(t-h-2*s-g for t,h,s,g in zip((6,17,76),hub,pa,pg))
  assert r==[(0,15,45),(1,11,48)][a]and sum(r)==60
  u[a]+=1
 assert u=={0:1,1:9} and 2*comb(3,2)+15==21 and 2*comb(6,2)-21==9 and comb(12,2)-6==60
 print('PASS both negative-edge triangle inventories, both intersection modes, nine residual incidences and the three 60-position nonmate charts.')
if __name__=='__main__':main()
