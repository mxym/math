#!/usr/bin/env python3
from random import Random
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(x*y for x,y in zip(a,b))for b in tr(B)]for a in A]
def gram(A,B):return mm(mm(tr(A),B),A)
def echelon(A,n):
 A=[[v%7 for v in a]for a in A];pivs=[]
 for j in range(n):
  p=len(pivs);i=next((i for i in range(p,len(A)) if A[i][j]),None)
  if i is None:continue
  A[p],A[i]=A[i],A[p];v=pow(A[p][j],-1,7);A[p]=[x*v%7 for x in A[p]]
  for i in range(len(A)):
   if i!=p and A[i][j]:
    h=A[i][j];A[i]=[(x-h*y)%7 for x,y in zip(A[i],A[p])]
  pivs.append(j)
 return A,pivs
def rank(A):return len(echelon(A,len(A[0]))[1])
def ker(A,n):
 A,p=echelon(A,n);out=[]
 for j in range(n):
  if j not in p:
   y=[0]*n;y[j]=1
   for h,i in enumerate(p):y[i]=-A[h][j]%7
   out.append(y)
 return tr(out)
def diag(n,v):return [[v*int(i==j)for j in range(n)]for i in range(n)]
def embedding():
 R=[[int((b-a)%7 not in (0,1,3)) for b in range(7)]for a in range(7)]
 assert mm(tr(R),R)==[[2+2*int(i==j) for j in range(7)]for i in range(7)]
 E=[(i,j,k) for i in range(7)for j in range(7)for k in range(2-R[i][j])]
 assert len(E)==70
 P=[[int(a==i)for a,b,k in E]for i in range(7)]
 B=[[int(b==i)for a,b,k in E]for i in range(7)]
 K=[[27*int(i==j)+1-9*(R[i][j-7] if i<7<=j<14 else R[j][i-7] if j<7<=i<14 else 0) for j in range(29)]for i in range(29)]
 assert rank(K)==22
 W=mm(tr(R),P)
 F=[[b-2*w for b,w in zip(bb,ww)]for bb,ww in zip(B,W)]
 V=ker([[u-v for u,v in zip(row,F[0])]for row in F[1:]],70)
 assert len(V[0])==65
 def basis(terms):
  y=[0]*70
  for e,c in terms:y[E.index(e)]=c
  return y
 L=[]
 for i,j,k in E:
  if k:L.append(basis([((i,j,0),1),((i,j,1),-1)]))
 for i in range(1,7):
  for j in range(1,7):
   L.append(basis([((i,j,0),1),((0,0,0),1),((i,0,0),-1),((0,j,0),-1)]))
 assert rank(L)==len(L)==57 and not any(any(row)for row in mm(P+B,tr(L)))
 return E,R,P,B,K,F,V,tr(L)
def test(seed):
 E,R,P,B,K,F,V,L=embedding();rng=Random(seed)
 N=tr([[int(i in ids) for i in range(15)]for ids in [rng.sample(range(15),3)for _ in E]])
 edges={(i,j) for i in range(70)for j in range(i) if rng.randrange(9)==0}
 A=[[int((i,j) in edges or (j,i) in edges)for j in range(70)]for i in range(70)]
 Cx=[[1-9*x for x in a]for a in P+B+N]
 full=([old+cross for old,cross in zip(K,Cx)]+[cross+[27*int(i==j)+1-9*A[i][j]for j in range(70)]for i,cross in enumerate(tr(Cx))])
 XA=mm(tr(P),P);XN=mm(tr(N),N)
 Z=[[-int(i==j)-2*A[i][j]+4*XA[i][j]+4*XN[i][j]-4*F[0][i]*F[0][j]for j in range(70)]for i in range(70)]
 S=gram(V,Z)
 assert rank(full)==32+rank(S)
 G=[[9*int(i==j)-3*A[i][j]-XN[i][j]for j in range(70)]for i in range(70)]
 red=gram(L,G)
 assert all((u-3*v)%7==0 for r,s in zip(gram(L,Z),red)for u,v in zip(r,s))
 # Independently verify every canonical core correction reproduces its complete cross pairing.
 alpha,beta,n,t=mm(P,V),mm(B,V),mm(N,V),mm(F[:1],V)[0]
 LB=[[-2*tj if i==0 else 0 for tj in t]for i in range(7)]
 LA=[[2*x-2*y for x,y in zip(a,b)]for a,b in zip(alpha,mm(R,LB))]
 lift=LA+LB+[[2*x for x in a]for a in n]
 assert all((u-v)%7==0 for a,b in zip(mm(K,lift),mm(Cx,V))for u,v in zip(a,b))
 return rank(full),rank(S)
if __name__=='__main__':
 results=[test(seed) for seed in (327,2841)]
 print('PASS: core rank 22, evaluation rank 5, complete V dimension 65; cycle basis 57 (21+36); full congruence, all 65 lifts, independent cycle restrictions',results)
