#!/usr/bin/env python3
from itertools import combinations_with_replacement
from math import comb
B=(0,0,4,7,10,2,0,0,0)
def beta(k,n):
 if not n:return 0 if k==0 else 10**20
 return n*comb(k//n,2)+(k%n)*(k//n)
def price():
 costs=[-1]*8; kd={}
 for h in range(12):
  n=11-h
  for Z in combinations_with_replacement(range(1,min(n,8)+1),h):
   if sum(comb(z,2) for z in Z)>2*comb(n,2):continue
   left=2*comb(h,2)-beta(sum(Z),n)-2*beta(3*h,11)
   if left<0:continue
   count=left//2
   local=sum(B[z] for z in Z)
   for d in range(count+1):kd[d]=max(kd.get(d,0),local)
   for a in range(8):costs[a]=max(costs[a],local+a*count)
 assert costs==[37,37,37,37,40,49,58,67]
 assert kd=={0:37,1:34,2:31,3:26,4:20,5:20,6:16,7:12,8:8,9:4}
 return costs,kd
def turan(n):return comb(n,2)-beta(n,5)
if __name__=='__main__':
 assert (99%7,135%7)==(1,2) and pow(99,5,7)*((99+6*135)%7)%7==6
 assert 6 not in {j*j%7 for j in range(7)}
 assert all(comb(m,2)-5*(m-3)==(m-5)*(m-6)//2>=0 for m in range(100))
 assert (turan(194),5*(3233-194),turan(195),5*(3233-195))==(15054,15195,15210,15190)
 assert next(n for n in range(3234) if turan(n)>=5*(3233-n))==195
 print('PASS whole-axis actual/board hull',price())
 print('PASS residue clique determinant 6 nonsquare, reverse graph K6-free, 15054<15195: at least 195 actual shorts outside both classes.')
