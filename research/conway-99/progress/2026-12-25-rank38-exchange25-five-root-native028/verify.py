"""Finite rank-38 form and exact real/finite sign obstructions, standard library."""
from itertools import product,combinations_with_replacement
def det(A):
 if not A:return 1
 return sum((-1)**j*a*det([r[:j]+r[j+1:]for r in A[1:]])for j,a in enumerate(A[0]))
for n in (4,5):
 G=[[1+(i==j)for j in range(n)]for i in range(n)]
 assert det(G)==n+1
sq={x*x%7 for x in range(1,7)};assert 6 not in sq and 5 not in sq and 6*5%7 in sq
v=[(a,pow(a,-1,7))for a in (1,2,4)]
def inner(x,y):return 4*(x[0]*y[1]+x[1]*y[0])%7
assert all(inner(x,y)==(1 if i==j else 3)for i,x in enumerate(v)for j,y in enumerate(v))
assert set(v)|{((-a)%7,(-b)%7)for a,b in v}=={(a,b)for a,b in product(range(7),repeat=2)if a*b%7==1}
surv=[]
for size in combinations_with_replacement(range(10),3):
 ok=True
 for a in product(*(range(-k,k+1)for k in size)):
  n=sum(map(abs,a));T=56*n-6*sum(x*x for x in a)+20*sum(a[i]*a[j]for i in range(3)for j in range(i))
  rem=[sum(a[i]*v[i][j]for i in range(3))%7 for j in range(2)]
  if T<50*(n%2) or (T==0 and any(rem)) or (n%2==0 and (0<T<56 or T in(72,96))):
   ok=False;break
 if ok:surv.append(size)
assert max(map(sum,surv))==8 and [x for x in surv if sum(x)==8]==[(0,0,8),(1,1,6)]
assert all(sum(k>=2 for k in s)<=1 for s in surv)
print('PASS: rank 6 determinant obstruction; split plane and six norm-one vectors; maximum eight sign-lines, endpoint patterns 008/116.')
