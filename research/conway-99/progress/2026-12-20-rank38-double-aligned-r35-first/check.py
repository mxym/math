import json,sys
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
def shell(pi):
 def join(A,i,j): A[i].add(j);A[j].add(i)
 W=[set()for i in range(39)]
 for i,j in combinations(range(3),2):join(W,i,j)
 for i in range(36):
  join(W,3+i,i//12)
  if not i%2:join(W,3+i,4+i)
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:join(W,a,b)
 A=[{j-3 for j in w if j>=3}for w in W[3:]]
 D=[[12*(i==j)+2-int(3+j in W[3+i])-len(W[3+i]&W[3+j])for j in range(36)]for i in range(36)]
 assert all(D[i][i]==10 for i in range(36))
 return A,D
@lru_cache(None)
def _rawmask(pi):
 A,D=shell(pi);out=[]
 L=[list((a,b)for a,b in combinations(range(12*j,12*j+12),2)if (a^1)!=b)for j in range(3)]
 for tri in product(*L):
  w=tri[0]+tri[1]+tri[2]; pairs=list(combinations(w,2))
  if any(D[i][j]==0 for i,j in pairs):continue
  sums=Counter(w)
  for i in w:sums.update(A[i])
  if max(sums.values())>2:continue
  out.append(w)
 return out
def rref(X):
 X=[[a%7 for a in row]for row in X]; piv=[]
 for j in range(len(X[0])):
  p=len(piv);i=next((i for i in range(p,len(X))if X[i][j]),None)
  if i is None:continue
  X[p],X[i]=X[i],X[p];iv=pow(X[p][j],-1,7);X[p]=[v*iv%7 for v in X[p]]
  for i,row in enumerate(X):
   if i!=p and row[j]:X[i]=[(a-row[j]*b)%7 for a,b in zip(row,X[p])]
  piv.append(j)
  if len(piv)==len(X):break
 return piv
def det(W):
 W=[row[:]for row in W];d=1
 for j in range(len(W)):
  k=next(i for i in range(j,len(W))if W[i][j]%7)
  if j!=k:W[j],W[k]=W[k],W[j];d=-d
  v=W[j][j]%7;d=d*v%7
  for i in range(j+1,len(W)):
   z=W[i][j]*pow(v,-1,7)
   W[i]=[(a-z*b)%7 for a,b in zip(W[i],W[j])]
 return d%7
def gj(v):return next(x for x in v if x%7)
def tau(w,K,b):
 x=sum(K[i]for i in w)-b
 assert x%7==0
 n=x//7
 return n*(n-1)//2
def quota(K,D,b):
 num=sum(K[i]*K[j]*D[i][j]for i in range(36)for j in range(36))-10*(2*b+7)*sum(K)+60*b*(b+7)
 assert num%98==0
 return num//98

def check(z):
 p=tuple(z['pi']);W,D=shell(p)
 G=[[4+3*(i==j)-int((i<3 and j<3 and i!=j) or (i<3<=j and i==(j-3)//12) or (j<3<=i and j==(i-3)//12) or (min(i,j)>=3 and j-3 in W[i-3])) for j in range(39)] for i in range(39)]
 I=rref(G);disc=det([[G[i][j]for j in I]for i in I])
 H=[[3*(i==j)-int(j in W[i])for j in range(36)]for i in range(36)]+[[int(i//12==j)for i in range(36)]for j in range(3)]
 h=z['h'];assert len(I)==35 and 36-len(rref(H))==1 and any(h) and all(sum(x*y for x,y in zip(h,row))%7==0 for row in H)
 L=[w for w in _rawmask(p) if sum(h[a]for a in w)%7==0];kind,(v,b,K)=z['round']
 assert kind=='ROUND' and all(tau(w,K,b)>=0 for w in L) and v==quota(K,D,b)<0
 print('old regular rank / determinant / hidden-ray bank / negative cost',len(I),disc,len(L),v)
 import base64,zlib
 def dec(b):return json.loads(zlib.decompress(base64.b64decode(b)))
 n,m,s,c,b=z['report'];R=dec(b);assert n==m==len(R)>0 and len({r[1]for r in R})==n
 k=R[0][5];assert k>0
 for j,(i,u,mul,norm,done,sz,V) in enumerate(R):
  assert i==j and mul==1 and 0<=norm<7 and done==sz==k==sum(V)and len(V)==5 and V[3:]==[0,0] and min(V)>=0
 if len(sys.argv)>2:
  L=[l.split() for l in open(sys.argv[2]) if l.startswith('AXREPORT ')];assert len(L)==1 and list(map(int,L[0][1:5]))==[n,m,s,c] and dec(L[0][5])==R
 print('center / first cap / pairs / gates',s,c,n*k,[sum(row[-1][i]for row in R)for i in range(5)])
if __name__=='__main__':check(json.load(open(sys.argv[1])))
