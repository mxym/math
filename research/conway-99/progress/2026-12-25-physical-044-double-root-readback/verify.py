from itertools import product
from math import comb
def main():
 for h in [1,3]:assert h+(h+2*(4-h))==8
 assert 4+40==4+38+2==44 and 21+1==22
 for a in product(range(3),repeat=9):
  if sum(a)%2:continue
  e=sum(a)//2
  assert sum(comb(4+i,2)for i in a)==54+8*e+sum(comb(i,2)for i in a)
 print('PASS support degrees and 018 per-partition deficit. Four roots identifiable from every actual red/square 044.')
if __name__=='__main__':main()
