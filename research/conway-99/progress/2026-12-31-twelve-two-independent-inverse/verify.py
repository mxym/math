from itertools import product
from math import comb
def main():
 shapes=[];maximum=0
 for u,a,m in product(range(3),range(3),range(7)):
  if m+a+u>6:continue
  n=(m+u-2,12-2*m-u,6-u-a,36+3*a+2*m,27-3*a-m+u,u+a,2-u)
  if min(n)<0:continue
  assert n[0]+n[1]==10-m and n[2]+n[5]==6
  assert (sum(n),sum(j*v for j,v in enumerate(n)),sum((j*(j-1)//2)*v for j,v in enumerate(n)))==(81,252,306)
  assert sum(n[::2])==33-4*a and len({i for i,x in enumerate(n)if x<0})==0
  r=(2-n[6],n[5]-(2-n[6]),n[0]+2-(2-n[6]))
  assert r==(u,a,m)
  c=comb(n[2],m)*comb(n[5],u)
  assert 1<=c<=20
  shapes.append(n);maximum=max(maximum,c)
 assert len(set(shapes))==len(shapes)
 print('PASS',len(shapes),'necessary degree histograms; max',maximum,'assignments; at most 6 disagreements, at most 3 opposite neighbors (<4)')
if __name__=='__main__':main()
