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
def enumerateboards():
 # Gauge two matchings to identity. Quotient item by simultaneous permutation of the four subscripts.
 m=4; I=range(m)
 mats=[(1,0,3,2),(2,3,0,1),(3,2,1,0)]
 seen=set();bt=Counter()
 for u,v,w in product(mats,repeat=3):
  for pi in permutations(I):
   X=(u,v,w,pi)
   if X in seen:continue
   for s in permutations(I):
    sinv=[s.index(i) for i in I]
    seen.add(tuple(tuple(s[t[sinv[i]]] for i in I) for t in X))
   N=[set()for i in range(12)]
   for i in I:
    for a,b in ((i,u[i]),(4+i,4+v[i]),(8+i,8+w[i]),(i,4+i),(i,8+i),(4+i,8+pi[i])):N[a].add(b);N[b].add(a)
   S={0}; old=0
   while len(S)>old:old=len(S);S|=set.union(*(N[i] for i in S))
   if len(S)!=12:continue
   if any(len(N[i]&N[j])+int(i//4==j//4)>2-int(j in N[i]) for i,j in combinations(range(12),2)):continue
   # Rational Laplacian pseudoinverse = (L+J/12)^-1 - J/12
   X=inv([[3*(i==j)-int(j in N[i])+F(1,12) for j in range(12)]for i in range(12)])
   energy={}
   for i,j in combinations(range(12),2):
    if len(N[i]&N[j])+int(i//4==j//4)+1>2-int(j in N[i]): continue
    e=X[i][i]+X[j][j]+2*X[i][j]-F(4,12)
    diag=(F(37,12)-F(47,45)-e)/7
    energy[i,j]=diag
   yield N,energy

def flow(h,k,C):
 # unit residual capacities; source=A, sink=B, forbidden compatibility omitted
 P=[[-1]*len(k) for _ in h];H=[x[1] for x in h]; K=[x[1] for x in k]
 for i,j in C:P[i][j]=0
 def aug(i,vis):
  for j,n in enumerate(P[i]):
   if n<0 or j in vis:continue
   vis.add(j)
   if K[j]:K[j]-=1;P[i][j]+=1;return True
   for b in range(len(h)):
    if P[b][j]>0 and aug(b,vis):
     P[b][j]-=1;P[i][j]+=1;return True
  return False
 return all(aug(i,set()) for i in range(len(h)) for _ in range(H[i]))
def twotwelve():
 R=sectors(11);nR=len(R);T=dict()
 for N,ef in enumerateboards():
  hist=Counter()
  for (i,j),v in ef.items():
   E=F(37,12)-F(47,45)-7*v
   hist[E]+=2-int(j in N[i])-int(i//4==j//4)-len(N[i]&N[j])
  h=tuple(sorted(hist.items()));T[h]=T.get(h,0)+1
 assert sum(T.values())==35
 print('types',len(T),flush=True)
 A=sorted(T)
 out=Counter();survs=[]
 for i,h in enumerate(A):
  for j,k in enumerate(A[:i+1]):
   d=defaultdict(list)
   for a,(x,n) in enumerate(h):
    for b,(y,m) in enumerate(k):
     d[(F(37,12)-F(47,90)-x-y)/7].append((a,b))
   hits=[]
   for n,V in R.items():
    rows=[ab for v in set(d)&V for ab in d[v]]
    if len(set(a for a,b in rows))<len(h) or len(set(b for a,b in rows))<len(k):continue
    if flow(h,k,rows):hits.append(n)
   out[len(hits)]+=1
   if hits:survs.append((i,j,hits))
 print('transport',out,[(a,b,len(h))for a,b,h in survs],flush=True)
 assert out=={0:119,4:1}
 return A,R,survs

def finalcheck():
 A,R,S=twotwelve(); assert len(A)==15 and len(R)==364
 h=A[-1];assert h==tuple((F(x,180),m) for x,m in [(103,12),(109,24),(127,24)])
 assert len(S)==1 and S[0][:2]==(14,14); cases=S[0][2]
 I=range(4);K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 for n in cases:
  assert sorted(n)==[0,3,4,4]
  J=inv([[14*(i==j)+K[i][j]*n[j] for j in I]for i in I])
  M=[[sum(J[i][k]*K[k][j]for k in I) for j in I]for i in I]
  E={(F(37,12)-F(47,90)-x-y)/7 for x,_ in h for y,_ in h}
  j=n.index(3);cap=[]
  for y in product(*[range(-x,x+1,2)for x in n]):
   if (11-sum(y[i]*y[k]*M[i][k]for i in I for k in I))/56 in E:cap.append(y[j]**2)
  assert len(cap)==6 and set(cap)=={1} and 60<4*(14*3+3**2)==204
 print("PASS g=2 triangle: 35 labelled representatives, 15 single-block energy types, 120 pairs, 364 sectors; 4 exceptions -> 60 < 204")
if __name__=='__main__':finalcheck()
