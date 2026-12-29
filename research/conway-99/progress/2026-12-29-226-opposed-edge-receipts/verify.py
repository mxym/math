from itertools import combinations,product
from math import comb
def F(n,x):
 a,r=divmod(x,n)
 return n*comb(a,2)+r*a
E=set(range(10)); boards=0; sig=set(); by={}
for i,j,k in product(range(5),range(5),range(6)):
 L=i+j+k
 if abs(i-j)>1 or L>11 or k>min(comb(1+i,2),comb(1+j,2)):continue
 if sum(F(n,2*k) for n in (5,5,1+i,1+j))>k*(k-1):continue
 assert k<=3
 if k==3:assert min(i,j)>=3
 by.setdefault(L,set()).add((min(i,j),max(i,j),k));sig.add((i,j,k))
 # Complete matching of the ten tips is 5K2. Without restricting the other wing,
 # check every possible five b-negative tips and every subset of i removed.
 for B0 in combinations(E,5):
  B=set(B0);m=sum(t^1 in B for t in B)//2
  assert m==sum(t^1 not in B for t in E-B)//2 and 0<=m<=2
  for X in combinations(B,i):
   U=B-set(X);e=1+sum(t^1 in U for t in U)//2
   assert 1<=e<=1+m
   if e>=2:assert L<=10 and len(U)>=2 and i<=3
   if e==3:assert L<=4
   if e>=2 and L in (8,9):assert i==3 and 4-i==1
   boards+=1
assert all((j,i,k) in sig for i,j,k in sig)
assert by[8]=={(4,4,0),(3,4,1),(3,3,2)}
assert by[9]=={(4,4,1),(3,4,2),(3,3,3)}
assert by[10]=={(4,4,2),(3,4,3)} and by[11]=={(4,4,3)}
for a,b,c,d in product(range(6),repeat=4):
 A=a+b+c+d;E=b+2*c+3*d
 for n1 in range(c+1):
  assert 6*(3*A-E-n1)-(12*b+c-n1)==18*a+5*(c-n1)>=0
for a,b,c in product(range(8),repeat=3):assert 2*(a+b+c)-(b+2*c)>=b
print('PASS',len(sig),'ordered population signatures;',boards,'negative-wing subsets; unmarked receipt bounds, P3 debit and M=0 specialization')
