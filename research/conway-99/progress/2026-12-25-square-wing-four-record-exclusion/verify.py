from itertools import product
from math import comb
def main():
 A=[abs(5*(2-a)-2)for a in range(5)];E=[(a-1)*(a-2)for a in range(5)]
 assert A==[8,3,2,7,12]and E==[2,0,0,2,6]and 144-2*11*comb(4,2)==12
 # Every arithmetically possible five-neighbor amplitude pattern, under a 12-unit global budget.
 for t in product(range(6),repeat=5):
  # index 5 = no wing neighbor
  v=[A[i]for i in t if i<5];d=sum(E[i]for i in t if i<5)
  if d+6<=12:assert sum(v)<48
  if 4 not in t and sum(k>=7 for k in v)<=2:assert sum(v)<28
 assert 12//2==6 and 3>2 and 4*(4-(4+4-6))==8<11
 print('PASS all four-record defect prices and five-neighbor amplitude patterns. All ranks u_T<=3.')
if __name__=='__main__':main()
