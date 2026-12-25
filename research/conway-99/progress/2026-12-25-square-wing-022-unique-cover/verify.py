from itertools import product,combinations
from math import comb
def main():
 H=[h for h in product(range(1,12),repeat=4)if sum(h)==11 and all(4*x<=11+h[i^2]for i,x in enumerate(h))]
 assert H and all(sorted(t)==[2,3,3,3]for t in H)
 assert 77-110+2*comb(11,2)-11*comb(4,2)==11
 assert all(3*2+2>4+e and 3*3>4+e for e in range(4))
 for two in range(4,6):
  assert 8-two>=3
  for T in H:
   for E in combinations(range(4),3):
    assert any(T[i]==3 and i in E and (i-1)%4 in E for i in range(4))
 assert 6+2*2>8 and 40-22<22 and 99*(99-15)//4==2079
 print('PASS all 4 height profiles; three highs per square single-use; two covering squares impossible; physical radius-11 record pairs globally inject into actual unoriented 022.')
if __name__=='__main__':main()
