from itertools import product, combinations
from collections import Counter
def shapes(n,lower=(1,0)):
 if not n:
  yield ();return
 for s in range(lower[0],n+1):
  for c in range(1+(s>=3)):
   k=(s,c)
   if k>=lower:
    for rest in shapes(n-s,k):yield(k,)+rest
def inv(M):
 r=[a+list(b)for a,b in zip(M,zip(*[[int(i==j)for j in range(5)]for i in range(5)]))];det=1
 for j in range(5):
  k=next((i for i in range(j,5)if r[i][j]%7),None)
  if k is None:return None
  if k!=j:r[j],r[k]=r[k],r[j];det=-det
  p=r[j][j]%7;det=det*p%7;r[j]=[x*pow(p,-1,7)%7 for x in r[j]]
  for i in range(5):
   if i!=j and (c:=r[i][j]%7):r[i]=[(x-c*y)%7 for x,y in zip(r[i],r[j])]
 if det%7 not in (1,2,4):return None
 return [u[5:]for u in r]
signs=list(product((2,-2),repeat=4))
Q=[[2,*u]for u in signs]
# (1,sm)*(S^-1)*(1,sm)^T bound, only 32 projective root-normalized possibilities.
quad=[[v[i]*v[j]*int(1+(i!=j))for i,j in combinations(range(5),2)]for v in Q]
pairs=list(combinations(range(5),2));free=list(combinations(range(1,5),2))
report=Counter();rows=[]
for shape in shapes(5):
 edges=[];z=0
 for s,c in shape:
  edges.extend((z+j,z+j+1)for j in range(s-1))
  if c:edges.append((z,z+s-1))
  z+=s
 e=len(edges)
 if not e:continue
 M=[[1 if i==j else 3 if (min(i,j),max(i,j))in edges else 2 for j in range(5)]for i in range(5)]
 base=[M[i][j]for i,j in free];peak=0;ok=0
 for sign in product((1,-1),repeat=6):
  for (i,j),h,r in zip(free,base,sign):M[j][i]=M[i][j]=h*r%7
  D=inv(M);report['signed']+=1
  if D is None:continue
  ok+=1;t=[D[i][j]for i,j in pairs];di=4*sum(D[i][i]for i in range(5))
  ct=sum((di+sum(x*y for x,y in zip(t,row)))%7==1 for row in quad)
  peak=max(peak,ct);assert ct<8+2*e
 rows.append((shape,e,ok,peak));report['invertible']+=ok;report['shapes']+=1
for v in rows:print(v)
print('peak',max(row[3]for row in rows))
print('Exact profile count:',dict(report),'maximum all-good pool 6 against required >=10.')
