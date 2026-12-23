"""Exact arithmetic for the six independent-bin and disjoint matching bounds."""
from fractions import Fraction as F
from itertools import combinations,product
from math import ceil,factorial
LB=F(15282303343382464124859309714468072907194766571,77674074425465538398904777272086551709733)
def avg(k,n):
 ax=[[4,4]]*k+[[3,1]]*(6-2*k)+[[0,0]]*(k+1)
 w=[n*(x+y-4) for U,V in combinations(ax,2) for x,y in product(U,V)]
 assert len(w)==84 and sum(w)==-48*n
 z=[a//8 for a in w]
 inc=sorted((8*y+8-a)**2-(8*y-a)**2 for a,y in zip(w,z))
 need=-6*n-sum(z);assert 0<=need<=len(w)
 pen=F(sum((8*y-a)**2 for a,y in zip(w,z))+sum(inc[:need]),64)
 return (F(n*n*(73-7*k),4)-pen)/F(n*(n-1)//2)
assert avg(0,3)==53 and avg(0,4)==F(143,3) and avg(1,3)==F(95,2) and avg(2,3)==F(251,6)
assert avg(0,5)<46 and avg(0,6)<44 and avg(0,8)<42
mult=[factorial(7)//(factorial(k)*factorial(6-2*k)*factorial(k+1))*2**(6-2*k) for k in range(4)]
assert mult==[448,1680,840,35]
for cap,want in [([2,2,1,1],(507969,27427,13714)),([2,2,1,2],(511434,26272,13136)),([1,1,1,2],(300762,96496,48248)),([4,1,1,2],(433818,52144,26072)),([5,1,1,2],(478170,37360,18680)),([7,1,1,2],(566874,7792,3896))]:
 K=99*sum(x*y for x,y in zip(cap,mult));C=ceil(LB-F(K,3));M=(C+1)//2
 assert (K,C,M)==want
 print(cap,'capacity',K,'cover',C,'matching',M)
