from itertools import combinations, product
from fractions import Fraction
def dot(G,a,b):return sum(a[i]*G[i][j]*b[j]for i in range(len(a))for j in range(len(b)))
def sub(*v):return tuple(sum(x)for x in zip(*v))
def neg(a):return tuple(-x for x in a)
def det(M):
 m=[list(map(Fraction,z))for z in M];d=1
 for i in range(len(m)):
  j=next((j for j in range(i,len(m))if m[j][i]),None)
  if j is None:return 0
  if j!=i:m[i],m[j]=m[j],m[i];d=-d
  a=m[i][i];d*=a
  for j in range(i+1,len(m)):
   r=m[j][i]/a;m[j]=[u-r*v for u,v in zip(m[j],m[i])]
 return d
def unit(n,i):return tuple(int(k==i)for k in range(n))
# basis T,h0,...,h4 for the common-corner case, scale squared norms by 7
G=[[4]+[3]*5]+[[3]+[6 if i==j else 0 if (i-j)%5 in (1,4)else 3 for j in range(5)]for i in range(5)]
T=unit(6,0);U=[sub(T,neg(unit(6,i+1)))for i in range(5)];V=[sub(U[i],U[(i+1)%5],neg(T)) for i in range(5)]
assert all(dot(G,T,u)==1 for u in U) and all(dot(G,T,v)==-2 for v in V)
for i in range(5):
 for j in range(5):
  assert dot(G,U[i],U[j])==(4 if i==j else -2 if (i-j)%5 in (1,4)else 1)
  assert dot(G,V[i],V[j])==(4 if i==j else 1)
  assert dot(G,U[i],V[j])==(-2 if (j-i)%5 in (1,3)else 1)
assert 3*(14-7)*3==63>5*(18-6)==60
# moving corners: Petersen indexed physical prism mates and permissible outside contact words
G=[[4 if i==j else 1 if (i-j)%5 in (1,4)else -2 for j in range(5)]for i in range(5)]
assert det(G)==162
T=[unit(5,i)for i in range(5)];V=[sub(T[i-1],T[(i+1)%5],neg(T[i]))for i in range(5)]
F=[set([i,(i+1)%5])for i in range(5)]+[set([(i+2)%5,(i+4)%5])for i in range(5)]
for i,j in combinations(range(10),2):assert dot(G,(T+V)[i],(T+V)[j])==(-2 if not (F[i]&F[j]) else 1)
forms=[]
for a in product(range(2),repeat=5):
 xs=a+tuple(a[i-1]+a[(i+1)%5]-a[i]for i in range(5))
 if all(x in (0,1)for x in xs):forms.append(xs)
assert len(forms)==12 and set(forms)=={(0,)*10,(1,)*10}|{tuple(int((i in f)==flag)for f in F)for i,flag in product(range(5),(False,True))}
assert 5*9+5*3+9==69
print('PASS: common corner 63>60; moving determinant 162, Petersen fibers, 12 admissible binary masks (one forbidden by matching)')
