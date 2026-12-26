from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod
def det(A):
 if len(A)==0:return 1
 if len(A)==1:return A[0][0]
 return sum((-1)**j*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(len(A)))
def inv(A):
 S=[[F(a) for a in row]+[F(int(i==j)) for j in range(len(A))] for i,row in enumerate(A)]
 for i in range(len(S)):
  k=next(k for k in range(i,len(S)) if S[k][i]);S[i],S[k]=S[k],S[i]
  s=S[i][i];S[i]=[v/s for v in S[i]]
  for j in range(len(S)):
   if j!=i and S[j][i]:s=S[j][i];S[j]=[a-s*b for a,b in zip(S[j],S[i])]
 return [row[len(A):] for row in S]
def sectors(h):
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 res=defaultdict(set)
 for a in range(h+1):
  for b in range(h+1-a):
   for c in range(h+1-a-b):
    n=(a,b,c,h-a-b-c)
    M=[[14*(i==j)+K[i][j]*n[j] for j in range(4)] for i in range(4)]
    J=inv(M); I=range(4)
    D=det(M)
    S=[[int(D*sum(J[i][k]*K[k][j] for k in I)) for j in I]for i in I]
    for y in product(*[range(-x,x+1,2) for x in n]):
     v=sum(y[i]*y[j]*S[i][j] for i in I for j in I)
     res[n].add(F(h*D-v,56*D))
 return res

def adjugate(B):
 n=len(B);M=[r[:]+[int(i==j)for j in range(n)] for i,r in enumerate(B)]
 prev=1
 for k in range(n):
  pivot=M[k][k];assert pivot>0
  for i in range(n):
   if i==k:continue
   c=M[i][k];M[i]=[(pivot*v-c*w)//prev for v,w in zip(M[i],M[k])]
  prev=pivot
 D=M[0][0];S=[row[n:] for row in M]
 assert all(sum(B[i][k]*S[k][j] for k in range(n) if B[i][k])==D*(i==j)for i in range(n) for j in range(n))
 assert D>0 and all(M[i][i]==D for i in range(n))
 return S,D
def graphs18():
 def mates(U):
  if not U:yield {};return
  a=U[0]
  for b in U[1:]:
   for f in mates([x for x in U if x not in [a,b]]):yield {a:b,b:a,**f}
 M=sorted({tuple(p[i] for i in range(6)) for p in mates(list(range(6)))})
 P=M[0];S=list(permutations(range(6)));I=tuple(range(6))
 def compose(f,g):return tuple(f[x] for x in g)
 def invperm(f):return tuple(f.index(i) for i in I)
 def conj(g,f):return compose(g,compose(f,invperm(g)))
 Z=[g for g in S if conj(g,P)==P];named=[]
 for q in M:
  for r in M:
   if (q,r)!=min((conj(g,q),conj(g,r)) for g in Z):continue
   z=[g for g in Z if conj(g,q)==q and conj(g,r)==r]
   pi=set(S)
   while pi:
    f=min(pi);orb={conj(g,f) for g in z};pi-=orb;named.append((q,r,f,len(orb)*len(Z)//len(z)))
 assert sum(p[-1] for p in named)==162000
 assert len(named)==3802
 def blocks(q,r,f):
  N=[set() for i in range(18)]
  for i in I:
   for a,b in [(i,P[i]),(i+6,6+q[i]),(12+i,12+r[i]),(i,6+i),(6+i,12+i),(12+i,f[i])]:
    N[a].add(b);N[b].add(a)
  return N
 def conn(g):
  F=[0];S={0}
  while F:i=F.pop();t=g[i]-S;S|=t;F+=list(t)
  return len(S)==len(g)
 
 for q,r,f,orb in named:
  G=blocks(q,r,f)
  if not conn(G):continue
  m={(i,j):2-int(j in G[i])-len(G[i]&G[j])-int(i//6==j//6) for i,j in combinations(range(18),2)}
  if min(m.values())>=0:yield G,m,(q,r,f)
def energies18(G,m):
 S,d=adjugate([[3*(i==j)-int(j in G[i])for j in range(17)]for i in range(17)])
 S=[row+[0] for row in S]+[[0]*18];t=[sum(row) for row in S];T=sum(t);e={}
 for i,j,k in combinations(range(18),3):
  if not m[i,j] or not m[i,k] or not m[j,k]:continue
  U=36*(S[i][i]+S[j][j]+S[k][k]+2*(S[i][j]+S[i][k]+S[j][k]))-12*(t[i]+t[j]+t[k])+T
  e[i,j,k]=F(23,70)-F(U,252*d)
 return e
def find18():
 R=sectors(11);ns=sorted(R);D=defaultdict(int)
 for i,n in enumerate(ns):
  for v in R[n]: D[v]|=1<<i
 allones=(1<<len(ns))-1; count=0; types=Counter();surv=[]
 for G,m,b in graphs18():
  count+=1
  e=energies18(G,m); support=defaultdict(int)
  for (i,j,k),val in e.items():
   mask=D.get(val,0)
   if mask:
    for pair in ((i,j),(i,k),(j,k)):support[pair]|=mask
  keep=allones
  for key,n in m.items():
   if n:keep&=support[key]
  types[keep.bit_count()]+=1
  if keep:surv.append((b,[ns[j] for j in range(len(ns)) if keep>>j&1]))
 print('18 output',count,types,[(b,ns[:2])for b,ns in surv[:6]],flush=True)
 assert count==2413 and types=={0:2412,4:1}
 return surv

def verify():
 surv=find18()
 expected=[(0,4,3,4),(3,4,0,4),(4,0,4,3),(4,3,4,0)]
 assert len(surv)==1 and surv[0][1]==expected
 sel=((2,4,0,5,1,3),(5,3,4,1,2,0),tuple(range(6))); assert surv[0][0]==sel
 G,m,_=next(t for t in graphs18() if t[2]==sel)
 E=set(energies18(G,m).values());I=range(4);K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 for n in expected:
  J=inv([[14*(i==j)+K[i][j]*n[j]for j in I] for i in I]);M=[[sum(J[i][k]*K[k][j]for k in I) for j in I]for i in I]
  V=defaultdict(set)
  A,B=[i for i in I if n[i]==4];C=n.index(3)
  for y in product(*[range(-x,x+1,2)for x in n]):
   d=F(11-sum(y[i]*y[j]*M[i][j]for i in I for j in I),56)
   if d in E: V[d].add((y[C]**2,y[A]**2+y[B]**2,y[A]*y[B]))
  assert K[A][B]==0
  assert set(V)=={F(37,252),F(209,1260),F(83,420)}
  assert V[F(37,252)]=={(9,16,0)} and V[F(83,420)]=={(1,0,0)}
  assert V[F(209,1260)] in ({(1,32,16)},{(1,32,-16)})
  # B-count zero because all its products have same sign and Gram requires zero.
  a,rem=divmod(4*(14*3+9)-60,8); assert not rem and a==18
  assert a*16==288<2*4*(14*4+16)==576
 print("PASS all 3-prism triangles: 162000 labeled mother, 3802 simultaneous orbits, 2413 boards, one four-sector exception, opposite 4-sectors orthogonal -> 288<576")
if __name__=='__main__':verify()
