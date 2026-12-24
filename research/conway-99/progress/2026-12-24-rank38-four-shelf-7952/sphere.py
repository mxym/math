from fractions import Fraction as F
from itertools import product,combinations
def all_tables(nonsquare,verify=True):
 def dot(x,y):return (sum(a*b for a,b in zip(x[:4],y[:4]))+(3 if nonsquare else 1)*x[4]*y[4])%7
 def rel(x,y):
  if x==y:return 4
  t=dot(x,y);return min(t,7-t)
 V=[x for x in product(range(7),repeat=5)if dot(x,x)==1 and next(i for i in x if i)<=3]
 x=V[0];rr=[rel(x,z)for z in V];size=[rr.count(k)for k in range(5)];T=[None]*5
 for y,k in zip(V,rr):
  if not verify and T[k] is not None:continue
  row=[[0]*5 for _ in range(5)]
  for a,z in zip(rr,V):row[a][rel(y,z)]+=1
  if T[k]is None:T[k]=row
  else:assert row==T[k]
 return size,T
def determinant(m):
 if len(m)<=1:return m[0][0]if m else F(1)
 return sum(v*((-1)**i)*determinant([r[:i]+r[i+1:]for r in m[1:]])for i,v in enumerate(m[0])if v)
def kernels():
 sq=[[F(-1,24),F(17,192),F(-1,24),F(-1,24)],[F(1,12),F(-1,48),F(-1,24),F(1,48)]]
 ns=[[F(-2,25),F(1,50),F(1,25),F(-1,50)],[F(1,25),F(-3,25),F(1,25),F(1,25)]]
 for t in (F(-140,99),F(140,99)):
  sq.append([(-1+t)/24,-F(1,48),F(1,24)+t/48,-t/24])
  ns.append([(1+t)/25,F(1,50),(-2+t)/50,-t/25])
 return sq,ns
def certify():
 for nonsquare,phis in zip((False,True),kernels()):
  size,T=all_tables(nonsquare)
  assert size==([175,300,350,350,1]if nonsquare else[168,384,336,336,1])
  for phi in phis:
   p=phi+[F(1)]
   C=[[size[k]*sum(t*v for t,v in zip(T[k][j],p))for j in range(5)]for k in range(5)]
   assert all(C[i][j]==C[j][i]for i,j in product(range(5),repeat=2))
   for n in range(1,6):
    for J in combinations(range(5),n):
     assert determinant([[C[i][j]for j in J]for i in J])>=0
  print('PASS shell PSD',size,'four rational kernels, all nonempty principal minors')
if __name__=='__main__':certify()
