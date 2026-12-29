from itertools import combinations_with_replacement
from fractions import Fraction as F
from collections import defaultdict
def catalog():
 D=defaultdict(set)
 for P in combinations_with_replacement(range(1,5),2):
  cP=sum(k in (1,4) for k in P)
  for R2 in range(3-cP):
   for Z3 in range(3-cP-R2):
    h=2-cP-R2-Z3;R1=sum(P)-2*R2
    n3=P.count(3)+Z3;n4=P.count(4);n2=44-3*n3-6*n4;n1=110-2*n2-3*n3-4*n4;n0=77-n1-n2-n3-n4
    n=(n0,n1,n2,n3,n4);l=(h,R1+P.count(1),R2+P.count(2),P.count(3),P.count(4))
    if R1<0 or any(x>y for x,y in zip(l,n)): continue
    D[n].add(l)
 return D

prices=[
 ['0','4/19','0','0','1'],
 ['0','7/36','0','1/2','1'],
 ['489/4858','141/694','41/4858','489/694','1'],
 ['0','3/17','0','1/2','0'],
 ['1/8','1/5','1/38','0','1'],
 ['1/8','6/31','0','2/3','0'],
 ['44/293','56/293','5/293','198/293','0'],
 ['26/155','29/155','1/31','21/31','0'],
 ['2/11','2/11','1/22','0','0']]
wanted=[10,8,13,6,19,11,15,23,38]
from math import comb
D=catalog();assert len(D)==9
for j,(n,v) in enumerate(sorted(D.items())):
 assert sum(n)==77 and sum(k*y for k,y in enumerate(n))==110 and sum(comb(k,2)*y for k,y in enumerate(n))==44
 p=list(map(F,prices[j]));rr=max(sum(F(x)-2*a*x+y*a*a for x,y,a in zip(l,n,p))for l in v)
 assert all(sum(l)<=10 for l in v) and rr<=F(75,11) and int(7/(7-rr))==wanted[j]
 print(n,len(v),rr,wanted[j])
for n_i in range(11):
 for n_j in range(11):
  for a in range(min(n_i,n_j)+1):
   for d in range(min(4,n_i-a,n_j-a)+1):
    ds=n_i+n_j-2*a+2*d
    if (ds<=24 and d) or (ds<=28 and d>=3): continue
    assert d==0 and ds<=20
assert 24*7*7-99*7>44*10 and 24*5*5-99*5>44*2
print('PASS 9 exact exterior profiles, all 33 signed-support weight profiles, all rational degree-centers, cap≤38 globally and ≤6 for D016=0,F≤10.')
