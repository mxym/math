from itertools import permutations
from math import comb
def det(A):
 if not A:return 1
 return sum((-1)**j*a*det([r[:j]+r[j+1:]for r in A[1:]])for j,a in enumerate(A[0]))
ds=[]
for e in range(3):
 A=[[3*(i==j)+3+2*(min(i,j)%2==0 and max(i,j)==min(i,j)+1 and max(i,j)<2*e)for j in range(5)]for i in range(5)]
 ds.append(det(A)%7)
assert ds==[2,2,1] and 5 not in {i*i%7 for i in range(7)}
assert det([[4*(i==j)+2 for j in range(6)]for i in range(6)])%7!=0
n=24;q,r=divmod(8*n,28);lower=4*n*n+(28-r)*q*q+r*(q+1)**2
assert (6*n*n+10*n+4*(n//2)-lower)//2==4*comb(6,2)==60
print('PASS: matching determinants 2,2,1; balanced 28-seat square; exact quartet of six-cliques impossible.')
