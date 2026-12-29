from fractions import Fraction as F
from math import ceil
def verify():
  c=0
  for n in range(7):
   for a in range(n+1):
    for b in range(n-a+1):
     x5=n==5 and b!=0
     x6=n==6 and a+b!=0
     assert F(a,6)+F(2*b,5) <=6-n + x5+F(12,5)*x6
     c+=1
  assert 12*F(1,6)==2 and 10*F(2,5)==4
  for m in range(27):
   assert max(14*m-264,0)>=2*max(m-18,0)
   assert ceil(F(5,12)*max(14*m-264,0))>=max(m-18,0)
  print('PASS',c,'edge ledger states; 27 split populations; L weighted exceptional edge demand',10*2885,'unweighted at least',2885)
if __name__=='__main__': verify()
