# Zhang, Yongxian. Exact integer core for the rank-38 ten-Fano 016 inventory.
from itertools import combinations, product
from collections import Counter
W=["aaaaaaaaaaaaaabaaacccaacaccaacaaccaacaaaccaaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaaacaaca","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaacaacac","aaaaaaaaaaaaaccaacacaacaacaacaaacaaaccccaaaaa"]
def inverse(B):
 n=len(B);a=[[(v%7)for v in r]+[int(i==j)for j in range(n)]for i,r in enumerate(B)]
 for i in range(n):
  js=[j for j in range(i,n)if a[j][i]] 
  if not js:return None
  j=js[0];a[i],a[j]=a[j],a[i];p=pow(a[i][i],-1,7);a[i]=[p*v%7 for v in a[i]]
  for j in range(n):
   if i!=j and a[j][i]:p=a[j][i];a[j]=[(v-p*u)%7 for v,u in zip(a[j],a[i])]
 return [r[n:]for r in a]
def half(i):
 w=W[i];n=10;G=[[0]*n for _ in range(n)];p=0
 for a in range(n):
  for b in range(a):
   G[a][b]=G[b][a]={'a':1,'b':-1,'c':2,'d':-2}[w[p]];p+=1
 assert p==45 and all(v>=0 for r in G for v in r)
 for I in combinations(range(10),6):
  J=inverse([[G[i][j]for j in I]for i in I])
  if J:break
 else:raise AssertionError()
 Q=[[sum(J[k][r]*G[I[r]][i]for r in range(6))%7 for k in range(6)]for i in range(n)]
 assert all(sum(G[j][r]*Q[i][k]for k,r in enumerate(I))%7==G[i][j]%7 for i in range(n)for j in range(n))
 X=[];L=[]
 for x in product((0,2,3,4,5),repeat=6):
  if next((v for v in x if v),7)>3:continue
  l=[sum(a*b for a,b in zip(r,x))%7 for r in J]
  if sum(a*b for a,b in zip(l,x))%7!=1:continue
  if any(sum(a*b for a,b in zip(t,x))%7 in (1,6)for t in Q):continue
  X.append(x);L.append(l)
 H=[[ (0,1,2,-4,4,-2,-1)[(2*sum(a*b for a,b in zip(l,y)))%7]for y in X]for l in L]
 assert H==[list(t)for t in zip(*H)]and all(r[i]==2 for i,r in enumerate(H))
 return (X,L,H)
def inertia(H):
 A=[r[:]for r in H];n=len(A);pos=neg=0;d=1
 for k in range(n):
  if A[k][k]==0:
   j=next((j for j in range(k+1,n)if A[j][j]),n)
   if j<n:
    A[k],A[j]=A[j],A[k]
    for r in A:r[j],r[k]=r[k],r[j]
   else:
    p=next(((i,j)for i in range(k,n)for j in range(i+1,n)if A[i][j]),None)
    if p is None:break
    i,j=p
    if i!=k:
     A[k],A[i]=A[i],A[k]
     for r in A:r[i],r[k]=r[k],r[i]
    A[k][k]=2*A[k][j]
    for l in range(k+1,n):A[k][l]+=A[j][l];A[l][k]=A[k][l]
  p=A[k][k];assert p
  if (p>0)==(d>0):pos+=1
  else:neg+=1
  r=A[k]
  for i in range(k+1,n):
   c=r[i];u=A[i]
   for j in range(i,n):
    q=(p*u[j]-c*r[j])//d;u[j]=q;A[j][i]=q
  d=p
 return pos,neg,n-pos-neg
if __name__=='__main__':
 import sys
 for i in ([int(sys.argv[1])]if len(sys.argv)>1 else [1,2,4]):
  X,L,H=half(i);print('host',i,len(X),flush=True)
  for m,t in [(1,14)]:
   C=[[m*v+(t if a==b else 0)for b,v in enumerate(r)]for a,r in enumerate(H)]
   s=inertia(C);print('signature',i,m,t,s,flush=True)
   if (m,t)==(1,14):assert s=={1:(240,154,0),2:(238,151,0),4:(263,172,0)}[i]
