from itertools import product
U=range(5)
A=[[0]*5 for i in U]
for i,j in [(0,2),(0,3),(1,3),(0,4),(1,4)]:
 A[i][j]=A[j][i]=1
def dot(x,y):
 assert len(x)==len(y)
 return sum(a*b for a,b in zip(x,y))
e=[8,8,8,-8,-8]
pairs=[(i,j) for i in U for j in range(i)]
b=[94,20]+[14-sum(A[i]) for i in U]+[2-A[i][j]-dot(A[i],A[j])for i,j in pairs]+[-96]+[-4*e[i]-16-dot(A[i],e) for i in U]
cost=[0,0,-8,-8,-8,0,0,0,-32,-32,8,8,8,8,8,8,0,2,-8,-8,-8,4,4]
nr=0
for m in product(range(2),repeat=5):
 if any(dot(A[i],m)>2-m[i] for i in U):continue
 if any(m[i]*m[j] and dot(A[i],A[j])>=2-A[i][j] for i,j in pairs):continue
 banned=any(m[i]for i in [0,2,3,4])
 for w in range(2):
  readings=(range(-8,1 if banned else 9,2) if not w else [-4] if banned else range(-4,5,2))
  for y in readings:
   r=[1,w,*m]+[m[i]*m[j]for i,j in pairs]+[y]+[y*x for x in m]
   assert dot(cost,r)<=y*y
   nr+=1
assert (nr,dot(cost,b))==(112,496)
print('PASS 112 rows: outside square >=496, six pair distances <=116; total shared-mate groups <=3.')
