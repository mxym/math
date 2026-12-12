from itertools import product,permutations,combinations
import numpy as np
P=list(permutations(range(3)))
def chart(p,f,g,h):
 A=np.zeros((27,27),dtype=np.int16)
 def join(i,j,b):
  for x,y in enumerate(b):A[3*i+x,3*j+y]=A[3*j+y,3*i+x]=1
 for i in range(8):join(i,i,P[3])
 for a,b,u in [(0,1,4),(0,2,6),(1,3,7),(2,3,5)]:
  join(a,b,p if a==2 else P[0]);join(a,u,P[0]);join(u,b,p if a==2 else P[0])
 join(4,5,f);join(6,7,g)
 join(8,4,P[0]);join(8,5,f);join(8,6,h);join(8,7,[g[j]for j in h])
 D=2-A@A-A+12*np.eye(27,dtype=np.int16)
 return A,D
def arr(D,i,j,k):
 a,b,c=[np.arange(3*x,3*x+3)for x in (i,j,k)]
 ab,ac,bc=[D[x[:,None],y[None,:]]for x,y in [(a,b),(a,c),(b,c)]]
 def slices(i):
  for Q in product(*[list(combinations(range(3),int(j)))for j in ab[i]]):
   T=np.zeros((3,3),int)
   for r,t in enumerate(Q):T[r,list(t)]=1
   if np.all(T.sum(axis=0)==ac[i])and np.all(T<=bc):yield T
 U,V,W=[list(slices(i))for i in range(3)]
 M={t.tobytes()for t in W}
 return [np.stack([u,v,bc-u-v])for u in U for v in V if (bc-u-v).astype(int).tobytes()in M]
def solve(p,f,g,h):
 A,D=chart(p,f,g,h)
 if D.min()<0:return None
 J=[(0,5,7),(1,5,6),(2,4,7),(3,4,6)]
 T=[arr(D,*j)for j in J]
 return tuple(map(len,T)),A,D,T

J=[(0,5,7),(1,5,6),(2,4,7),(3,4,6)]
def alltr(A,D,T):
 V=[]
 for h,j in enumerate(J):
  for u in np.argwhere(T[h]):
   V.append(tuple(k*3+t for k,t in zip(j,u)))
 for i,j in [(0,3),(1,2)]:
  for x,y in product(range(3*i,3*i+3),range(3*j,3*j+3)):V.extend([(x,y)]*int(D[x,y]))
 V.extend([tuple(np.flatnonzero(A[x,:24]))for x in range(24,27)])
 return V

def conj(u,q):
 out=[-1]*3
 for i,v in enumerate(u):out[q[i]]=q[v]
 return tuple(out)
import sys
base=charts=cases=0
for z in product(P,repeat=4):
 if any(tuple(conj(u,q)for u in z)<z for q in P):continue
 base+=1
 result=solve(*z)
 if not result or not all(result[0]):continue
 counts,A,D,T=result
 charts+=1
 for t in product(*T):
  V=alltr(A,D,t);cases+=1
  assert len(V)==75 and all(len(r)==3 for r in V[:48]) and all(len(r)==2 for r in V[48:72])
  assert all(len(r)==4 for r in V[72:])
  print(*[sum(1<<i for i,a in enumerate(row[:24])if a)for row in A[:24]])
  print(*[sum(1<<int(j)for j in r)for r in V])
print("canonical",base,"supported",charts,"traces",cases,file=sys.stderr)
assert (base,charts,cases)==(251,84,1959)
