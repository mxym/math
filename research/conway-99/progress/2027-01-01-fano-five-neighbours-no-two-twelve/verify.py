#!/usr/bin/env python3
from itertools import combinations,permutations,product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from collections import Counter
P=Path(__file__).resolve().parent
def inv(M):
 n=len(M);A=[[x%7 for x in row]+[int(i==j)for j in range(n)]for i,row in enumerate(M)];det=1
 for j in range(n):
  k=next((i for i in range(j,n)if A[i][j]),None)
  if k is None:return (),0
  if k!=j:A[j],A[k]=A[k],A[j];det=-det
  det=det*A[j][j]%7;t=pow(A[j][j],-1,7)
  A[j]=[x*t%7 for x in A[j]]
  for k in range(n):
   if k!=j and A[k][j]:f=A[k][j];A[k]=[(x-f*y)%7 for x,y in zip(A[k],A[j])]
 return [r[n:]for r in A],det%7
def orbs(k):
 E=list(combinations(range(1,k),2));seen=set()
 for b in range(1<<len(E)):
  if b in seen:continue
  M=[[2*(i!=j) for i in range(k)]for j in range(k)]
  for a,(i,j)in enumerate(E):
   if b>>a&1:M[i][j]=M[j][i]=-2
  O=set()
  for p in permutations(range(k)):
   a=M[p[0]]
   O.add(sum((a[p[i]]*a[p[j]]*M[p[i]][p[j]]<0)<<l for l,(i,j) in enumerate(E)))
  assert b in O and not O&seen;seen|=O
  yield b,len(O),M
def ip(a,b):return sum(x*y for x,y in zip(a,b))%7
def boards(M,n):
 k=len(M);mx=4
 for r in range(min(6,k),3,-1):
  for Q in combinations(range(k),r):
   G=[[M[i][j]for j in Q]for i in Q];I,d=inv(G)
   if I:break
  if I:break
 assert I
 R=sorted(set(range(k))-set(Q))
 def gi(s):return tuple(ip(s,row)for row in I)
 U=[[M[i][j]for j in Q]for i in R]
 if any((M[i][j]-ip(gi(U[p]),U[q]))%7 for p,i in enumerate(R)for q,j in enumerate(R)):return
 ed=6-r;D=pow(d,-1,7)
 if ed==0 and d not in(1,2,4):return
 assert ed<=2 and len(R)<=1
 lam=()if ed==0 else ((D,)if ed==1 else (1,D))
 W=list(product(range(7),repeat=ed))
 def twist(z):return tuple(x*l%7 for x,l in zip(z,lam))
 def quad(z):return ip(twist(z),z)
 zero=(0,)*ed;roots=[zero]
 if R and ed==2:
  w=next((z for z in W if z!=zero and not quad(z)),None)
  if w:roots.append(w)
 for root in roots:
  C=[]
  for s in product((2,5,1,6),repeat=r):
   if s[0]not in(2,1):continue
   x=gi(s);u=[0]*k
   for i,v in zip(Q,s):u[i]=v
   for z in W:
    if (ip(s,x)+quad(z))%7:continue
    for j,rr in enumerate(R):u[rr]=(ip(U[j],x)+ip(twist(root),z))%7
    if any(v not in (1,2,5,6)for v in u):continue
    h=sum((a in(1,6))<<i for i,a in enumerate(u))
    if h.bit_count()<=mx:C.append((s+twist(z),x+z,h))
  m=len(C);mat=[]
  for i,c in enumerate(C):
   mat.append(''.join('0'if i==j else str((0,2,1,0,0,1,2)[ip(c[0],d[1])])for j,d in enumerate(C)))
  yield m,' '.join(str(c[2])for c in C),mat,root
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mm(A,B):return [[dot(r,c)for c in zip(*B)]for r in A]
def signs(x):return 1 if x>=0 else -1
def psd(R):
 prev=1
 while R:
  if any(row[i]<0 or (not row[i] and any(row))for i,row in enumerate(R)):return False
  k=next((i for i in range(len(R)) if R[i][i]),None)
  if k is None:return True
  if k:
   R[0],R[k]=R[k],R[0]
   for row in R:row[0],row[k]=row[k],row[0]
  d=R[0][0]
  # Singular PSD blocks may survive. Bareiss exact divisibility holds at each positive pivot.
  R=[[(a*d-row[0]*b)//prev for a,b in zip(row[1:],R[0][1:])]for row in R[1:]];prev=d
 return True
def star():
 I=range(7);N=range(7,14);V=range(14);E=list(combinations(range(5),2))
 def A(i,j):return (i<7<=j or j<7<=i)and (bool(((i%7+1)&(j%7+1)).bit_count()%2))
 Q=[{i,j,k,l}for(i,j),(k,l)in product(combinations(I,2),combinations(N,2))if all(A(u,v)for u,v in product((i,j),(k,l)))]
 W=[]
 for X in Q:
  rows=[{u,v}for u,v in product(I,N)if u not in X and v not in X and not A(u,v) and not any(A(u,t)or A(v,t)for t in X)]
  assert len(rows)==1;W.append(rows[0])
 pos=[()]
 for j in range(1,7):
  pos=[C+(i,)for C in pos for i in range(0 if not C else 1+C[-1],21)if all(len(Q[i]&Q[a])<=1 for a in C)]
  assert len(pos)==[21,126,238,105,21,0][j-1]
  if j==5:packs=pos
 K0=[[27*(i==j)+1-9*A(i,j)for j in V]for i in V]
 I0=[[(19+105*(i==j)if (i<7)==(j<7)else 9+35*A(i,j))for j in V]for i in V]
 assert mm(K0,I0)==[[63*35*(i==j)for j in V]for i in V]
 checked=0
 for pack in packs:
  X=[Q[j]for j in pack];B=[W[j]for j in pack];sg=[]
  for i,j in E:
   p=(X[i]&X[j])|(X[i]&B[j]);q=(X[i]&X[j])|(X[j]&B[i])
   a={1 if v<7 else -1 for v in p};b={1 if v<7 else -1 for v in q}
   assert len(a)==len(b)==1;sg.append((a.pop(),b.pop()))
  neg=[(i,j)for (i,j),(a,b)in zip(E,sg)if a*b<0]
  assert sorted(sum(i in e for e in neg)for i in range(5))==[0,2,2,2,2]
  assert len(neg)==4
  MD=[[0]*6 for _ in range(6)]
  for i in range(1,6):MD[0][i]=MD[i][0]=4
  for (i,j),(a,b)in zip(E,sg):MD[i+1][j+1]=MD[j+1][i+1]=a*b
  # Exact six-by-six Leibniz determinant.
  from math import prod
  d=sum((-1)**sum(p[i]>p[j] for i in range(6)for j in range(i+1,6))*prod(MD[i][p[i]]for i in range(6))for p in permutations(range(6)))
  assert d==432 and d%7==5
  Y=[[int(i in x)*(1 if i<7 else -1)for i in V]for x in X]+[[-4+9*(i in x)+18*(i in b)for i in V]for x,b in zip(X,B)]
  T=mm(mm(Y,I0),list(zip(*Y)))
  D=[((1,2)if X[i]&X[j]else(a*b,2,-2))for (i,j),(a,b)in zip(E,sg)]
  for z in product(*D):
   if sum(abs(t)==2 for t in z)<9:continue
   # At least nine blue; the determinant restriction is not needed if Schur already fails.
   H=[[0]*10 for _ in range(10)]
   for i in range(5):H[i][i]=35*14;H[5+i][5+i]=35*63*70
   for k,((i,j),(a,b))in enumerate(zip(E,sg)):
    v=z[k];H[i][j]=H[j][i]=35*v
    val=35*63*(-2 if abs(v)==2 else 7);H[5+i][5+j]=H[5+j][5+i]=val
    if abs(v)==1:
     H[i][5+j]=H[5+j][i]=35*63*a;H[j][5+i]=H[5+i][j]=35*63*b
   ok=psd([[u-v for u,v in zip(row,oth)]for row,oth in zip(H,T)])
   if ok:
    M=[[0]*6 for _ in range(6)]
    for i in range(1,6):M[0][i]=M[i][0]=4
    for (i,j),v in zip(E,z):M[i+1][j+1]=M[j+1][i+1]=v
    assert inv(M)[1]in (3,5,6)
   checked+=1
 assert checked==3024
 print('star square packs',len(packs),'high-blue records',checked,flush=True)
def main():
 star();expect=[(477,314177),(474,516691),(467,610469),(474,510802),(467,603602),(425,210440),(466,744733),(477,313827)];obs=[];w=0
 with TemporaryDirectory()as tmp:
  exe=Path(tmp)/'extend';run(['g++','-O3','-std=c++17',str(P/'extend.cpp'),'-o',str(exe)],check=True)
  for b,num,M in orbs(5):
   w+=num
   for m,lab,rows,root in boards(M,13):
    inp=f'13 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n'
    out=run([str(exe)],input=inp,text=True,capture_output=True,check=True).stdout.split()
    assert len(out)==2 and out[1]=='0'
    obs.append((m,int(out[0])));print(b,num,root,*obs[-1],flush=True)
 assert obs==expect and w==64
 print('PASS',sum(v for _,v in obs),len(obs),flush=True)
if __name__=='__main__':main()
