from fractions import Fraction as F
from itertools import combinations
X=[[3077,2089,616,553,106,170,417,281,2086,1546],[1424,2656,2566,401,1345,3216,1304,549,2596,2704]]
minus=(0,60,202,774,322,642,276,548,88,168)
U,V=[[sum((1-(bits>>x&1))<<i for i,bits in enumerate(q))for x in range(12)]for q in X]
def eye(n):return [[F(int(i==j))for j in range(n)]for i in range(n)]
def inv(M):
 n=len(M);D=[list(map(F,x))+y for x,y in zip(M,eye(n))]
 for i in range(n):
  j=next(j for j in range(i,n)if D[j][i]);D[i],D[j]=D[j],D[i]
  t=D[i][i];D[i]=[v/t for v in D[i]]
  for j in range(n):
   if i!=j and (t:=D[j][i]):D[j]=[x-t*y for x,y in zip(D[j],D[i])]
 return [r[n:]for r in D]
def tr(A):return list(zip(*A))
def mm(A,B):return [[sum(x*y for x,y in zip(a,b))for b in tr(B)]for a in A]
def psd(A):
 n=len(A)
 if not n:return True
 if A[0][0]<0:return False
 if not A[0][0]:return not any(A[0]) and psd([r[1:]for r in A[1:]])
 return psd([[A[i][j]-A[i][0]*A[0][j]/A[0][0]for j in range(1,n)]for i in range(1,n)])
pairs={(0,1),(0,2),(1,13),(2,14),*((3+i,4+i)for i in range(0,10,2))}
P=[[F(27*int(i==j)-9*int(tuple(sorted((i,j)))in pairs)+1,63)for j in range(15)]for i in range(15)]
R=inv(P);O=[]
for q in (U,V):
 B=[[F(x,3)for x in row]for row in [[4]*10,[-2]*10,[-2]*10]+[[1-3*(z>>i&1)for i in range(10)]for z in q]]
 O.append(mm(mm(tr(B),R),B))
def H(short=(),long=False):
 return [[26 if i==j else 15 if tuple(sorted((i,j)))in short else 1 if long and {i,j}=={0,2} else 6 if minus[i]>>j&1 else 8 for j in range(10)]for i in range(10)]
def quad(A,x):return sum(x[i]*x[j]*A[i][j] for i in range(10)for j in range(10))
x=[0,4,3,3,3,3,1,0,2,0];assert quad(H(),x)==3606 and quad(O[0],x)==3606+F(37,40)
assert [sum(w*(m>>j&1)for j,w in enumerate(x))for m in U]==[11,11,17,3,19,0,13,15,18,13,19,13]
edges=[p for p in combinations(range(10),2)if not minus[p[0]]>>p[1]&1]
cand25=[(i,j)for i,j in edges if all((q[i]&q[j])==0 for q in X)];assert cand25==[(0,2)]
seen=0;live=[]
for q in [()]+[(p,)for p in edges]:
 for ex in (False,True):
  if ex and (0,2)in q:continue
  seen+=1;A=H(q,ex)
  if all(psd([[F(A[i][j])-R[i][j]for j in range(10)]for i in range(10)])for R in O):live.append((q,ex))
assert seen==61 and live==[(((2,8),),True),(((3,4),),True)]
print('PASS weighted seven: 3606 < 3606+37/40; 61 two-frame cases leave',live)

# Test an ordinary private site on the other wing. We include *every*
# pair of distinct base-wing sites, even the five impossible mate pairs.
# Its two common neighbors with the other root must lie on its private wing,
# since it has no common-neighbor satellite adjacency of its own.
mins=[]
for j,sh in enumerate((((2,8),),((3,4),))):
 base,outer=((U,V),(V,U))[j]
 B=[[F(x,3)for x in row]for row in [[4]*10,[-2]*10,[-2]*10]+[[1-3*(m>>i&1)for i in range(10)]for m in base]]
 G=[p+b for p,b in zip(P,B)]+[list(b)+h for b,h in zip(tr(B),H(sh,True))]
 # The inverse represents a squared projection, so check positive definiteness.
 assert psd(G);I=inv(G)
 vals=[]
 for ys in combinations(range(12),2):
  D=[1,0,0]+[int(y in ys)for y in range(12)]
  g=[F(1-9*v,63)for v in D]+[F(1-3*(outer[3]>>i&1),3)for i in range(10)]
  vals.append(sum(v*w[0]for v,w in zip(g,mm(I,[[v]for v in g]))))
 assert len(vals)==66 and min(vals)>F(4,9);mins.append(min(vals))
print("All 66 adjacency pairs per residual eliminated:",mins)

