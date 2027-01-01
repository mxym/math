from itertools import combinations,product
from math import comb
from collections import Counter
def main():
 rows={}
 for s4,s3,s2 in product(range(2),range(9),range(9)):
  if s4+s3+s2!=8 or 4*s4+3*s3+2*s2!=20:continue
  for missing3 in [0,1]:
   n3=s3+missing3;n2=20-6*s4-3*n3
   assert n2>=s2
   total=(s4,n3,n2);sel=(s4,s3,s2)
   selected=[4]*s4+[3]*s3+[2]*s2
   outside=[3]*(n3-s3)+[2]*(n2-s2)+[1]*99
   bound=max(sum(selected[:i])+sum(outside[:9-i])for i in range(4))
   assert bound<20
   rows[total]=sel,bound
 assert rows=={(0,4,8):((0,4,4),19),(0,5,5):((0,4,4),18),(1,2,8):((1,2,5),19),(1,3,5):((1,2,5),18)}
 print('PASS physical profiles and outside degree caps',rows)
if __name__=='__main__':main()
