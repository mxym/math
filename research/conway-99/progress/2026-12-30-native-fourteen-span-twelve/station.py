from pathlib import Path
from itertools import combinations
import math,sys,json,hashlib,tempfile,subprocess,base64,gzip
P=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def inv(H):
 # Use exact Gaussian elimination with Fractions, independently of the search's Bareiss inverse.
 from fractions import Fraction as Fr
 V=[[Fr(x)for x in r]for r in H];I=[];k=0
 for c in range(14):
  u=next((j for j in range(k,14) if V[j][c]),None)
  if u is None:continue
  V[k],V[u]=V[u],V[k];p=V[k][c];V[k]=[v/p for v in V[k]]
  for j in range(k+1,14):
   if V[j][c]:V[j]=[v-V[j][c]*z for v,z in zip(V[j],V[k])]
  I.append(c);k+=1
 assert len(I)==11
 A=[[Fr(H[i][j])for j in I]+[Fr(int(i==j))for j in I] for i in I]
 for j in range(k):
  p=A[j][j];assert p>0;A[j]=[v/p for v in A[j]]
  for i in range(k):
   if i!=j and A[i][j]:A[i]=[v-A[i][j]*w for v,w in zip(A[i],A[j])]
 Q=[r[k:]for r in A];D=math.lcm(*(v.denominator for r in Q for v in r));return I,[[int(D*v)for v in r]for r in Q],D
def data(g,marks):
 u,v=map(int,g.split());G=(u<<64)|v
 def ed(i,j):a,b=sorted((i,j));return G>>(b*(b-1)//2+a)&1
 H=[[22 if i==j else -5 if ed(i,j)else 4 for i in range(14)]for j in range(14)]
 I,Q,D=inv(H);B,lo,hi=map(list,zip(*(tuple(map(int,r.split(':')))for r in marks.split())))
 Y=[[7 if b>>j&1 else -2 for j in I]for b in B];V=[[dot(q,w)for q in Q]for w in Y];E=[dot(z,y)for z,y in zip(Y,V)]
 assert all(0<=q<=28*D for q in E);return H,B,lo,hi,Y,V,E,D
def domain(A,k):
 H,B,lo,hi,Y,V,E,D=A;d=28*D-E[k];cols=[];mx=[]
 for i,b in enumerate(B):
  z=dot(V[k],Y[i])
  for a in (0,1):
   if a and b&B[k]:continue
   dl=(1-9*a)*D-z
   if d==0:
    if dl:continue
    t=98
   else:
    q=E[i]*d+dl*dl
    if q>28*D*d:continue
    t=98 if q<=D*d else (27*D*d)//(q-D*d)
   t=min(t,hi[i]-int(k==i))
   if t>0:cols.append((i,a));mx.append(t)
 return cols,mx
def price(A,k,w):
 H,B,lo,hi,Y,V,E,D=A;C,U=domain(A,k)
 if w=='empty':assert not C;return 0,0
 assert C;X=[];R=[];r=B[k]
 # Each row is (kind, mask/index, desired-adjacency/unused, coefficient sign, rhs).
 for i in range(len(B)):
  R.append(('id',i,0,1,hi[i]-(i==k)));R.append(('id',i,0,-1,(i==k)-lo[i]))
 for i,cap in enumerate(U):R.append(('col',i,0,1,cap))
 for n in range(4):
  for S in combinations(range(14),n):
   m=sum(1<<i for i in S);rr=int(m&r==m)
   if n==3:
    t=all(H[i][j]==4 for i,j in combinations(S,2))
    R.extend((('mask',m,0,1,(4 if t else 1)-rr),('mask',m,0,-1,rr-(3 if t else 0))))
   else:
    v=99 if not n else 22 if n==1 else (1 if H[S[0]][S[1]]==-5 else 8)
    X.append(('mask',m,0,1,v-rr))
    if n<2:X.append(('adj',m,0,1,14 if n==0 else 0 if rr else 4))
 R=X+[(t,i,a,-sg,-v)for t,i,a,sg,v in X]+R
 rhs=0;out=[0]*len(C);keys=set()
 for row,num in w:
  assert type(row)==type(num)==int and 0<=row<len(R)and num>0 and row not in keys;keys.add(row)
  t,i,_,sg,v=R[row];rhs+=v*num;y=sg*num
  if t=='col':out[i]+=y
  else:
   for j,(q,a)in enumerate(C):
    if (t=='id' and i==q) or (t in ('mask','adj') and B[q]&i==i and(t=='mask' or a)):out[j]+=y
 assert min(out)>=0 and rhs<0
 return len(C),-rhs
def contradict(A):
 H,B,lo,hi,*_=A
 return sum(hi)<99 or any(x>y for x,y in zip(lo,hi))or any(H[i][j]==-5 and not any(h and b>>i&1 and b>>j&1 for b,h in zip(B,hi))for i in range(14)for j in range(i))
def run(S,M,bank):
 cells=0;leaves=0;mg=10**90
 for ix,(kind,receipt) in sorted(bank.items(),key=lambda kv:int(kv[0])):
  i=int(ix);A=data(S[i],M[i]);H,B,lo,hi,*_=A
  if kind=='scope':
   ks=set(int(b)for b in receipt)
   assert any(H[a][b]==-5 and ks=={m for m,h in zip(B,hi)if h and m>>a&1 and m>>b&1}for a in range(14)for b in range(a))
   for b,w in receipt.items():
    nc,g=price(A,B.index(int(b)),w);cells+=nc;leaves+=1;mg=min(mg,g or mg)
  elif kind=='arc':
   for k,w in receipt:
    assert 0<=k<len(hi)and hi[k]>0
    nc,g=price(A,k,w);cells+=nc;leaves+=1;mg=min(mg,g or mg);hi[k]=0
   assert contradict(A)
  else:raise ValueError(kind)
  print('PASS',i,kind,len(receipt),flush=True)
 print('TOTAL',len(bank),leaves,cells,mg,flush=True)
