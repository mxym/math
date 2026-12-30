from itertools import product
from fractions import Fraction as Q
from math import gcd
def check():
 p={(0,2),(1,1),(3,6),(4,5),(6,10),(7,9)}
 p|={(b,a)for a,b in p}
 out={}
 for (a,b),(c,d) in product(p,p):
  j=a+d-b-c
  if j not in (1,2,4) or (a,c) not in p or (b,d) not in p:continue
  rr=[(3*(a+b)-6)//7,(3*(c+d)-6)//7];cc=[(3*(a+c)-6)//7,(3*(b+d)-6)//7]
  u=rr[0]+cc[1]-b;assert u==rr[1]+cc[0]-c
  k=15+u-sum(rr);assert k==15+u-sum(cc)
  m=sum(rr)-2*u;assert m==sum(cc)-2*u
  dmax=0
  def parts(b,lo=4):
   if b==0:yield ();return
   for v in range(lo,b+1):
    for s in parts(b-v,v):yield(v,)+s
  for s in parts(k):
   # Each comp yields b|k' h for all physical outside heights. There is a positive one.
   if any(all(v*h%k==0 for v in s)for h in range(1,7)):dmax=max(dmax,len(s))
  rank=43-(30-u)+dmax-2
  q=14-Q(7*m,3);assert q>j
  out[j,u]=(k,m,dmax,rank)
 assert out=={(1,3):(9,3,1,15),(2,2):(11,2,1,14),(4,0):(15,0,3,14),(4,5):(8,2,2,18)}
 # In the angle-one type three roots in one shore of the first Fano belong
 # to the other blind set; every site in its opposite seven-shore is bright.
 dist=[z for z in product(range(8),repeat=4)if sum(z)==7 and sum(i*z[i]for i in range(4))==12 and z[2]+3*z[3]==6]
 assert sorted(dist)==[(0,3,3,1),(1,0,6,0)] and all(z[2] for z in dist)
 assert Q(4*8,11)<3
 for cap,rank,maxj in [(8,15,17),(11,14,15),(5,14,17),(4,18,24)]:
  assert max(j for j in range(100) if j-j//cap<=rank)==maxj
 print('PASS',sorted(out.items()),'; two height distributions',dist,'; size cutoffs 17,15,17,24')
if __name__=='__main__':check()
