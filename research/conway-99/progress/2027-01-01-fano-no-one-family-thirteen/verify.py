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
 k=len(M);mx=22-n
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
  for s in product((2,5,3,4),repeat=r):
   if s[0]not in(2,4):continue
   x=gi(s);u=[0]*k
   for i,v in zip(Q,s):u[i]=v
   for z in W:
    if (ip(s,x)+quad(z))%7:continue
    for j,rr in enumerate(R):u[rr]=(ip(U[j],x)+ip(twist(root),z))%7
    if any(v not in (2,3,4,5)for v in u):continue
    h=sum((a in(3,4))<<i for i,a in enumerate(u))
    if h.bit_count()<=mx:C.append((s+twist(z),x+z,h))
  m=len(C);rows=[]
  def signed(a):return (0,0,1,-2,2,-1,0)[a%7]
  data=[]
  for row in M:data.append(' '.join(str(x//2) for x in row))
  for i,(s,x,h)in enumerate(C):
   u=[0]*k
   for j,g in enumerate(Q):u[g]=s[j]
   for j,g in enumerate(R):u[g]=(ip(U[j],x[:r])+ip(root,s[r:]))%7
   vs=[signed(v)for v in u]+[0 if i==j else signed(ip(s,p[1]))for j,p in enumerate(C)]
   data.append(' '.join(map(str,vs)))
  yield m,' '.join(str(p[2])for p in C),data,root
def decode(s):
 k=len(s);n=next(n for n in range(3,25) if n*(n-1)//2==k)
 G=[[0]*n for i in range(n)]
 for i in range(n):
  for j in range(i):
   x=ord(s[i*(i-1)//2+j])-67;assert abs(x) in (1,2);G[i][j]=G[j][i]=x
 return G
def canon(s):
 G=decode(s);n=len(G);S=tuple(range(n));best=None
 def sigpair(i,j):
  return abs(G[i][j]),tuple(sorted(G[i][j]*G[i][l]*G[j][l] for l in S if l!=i and l!=j))
 keys=[sorted(sigpair(i,j) for j in S if i!=j) for i in S]
 kn=min(keys)
 for a in S:
  if keys[a]!=kn:continue
  g=[[G[i][j]*(1 if i==a or G[i][a]>0 else -1)*(1 if j==a or G[j][a]>0 else -1) for j in S]for i in S]
  def rec(P):
   while True:
    T=[]
    for C in P:
     if len(C)==1:T.append(C);continue
     B={}
     for i in C:
      h=tuple(tuple(sorted(g[i][j]for j in D))for D in P)
      B.setdefault(h,[]).append(i)
     T.extend(B[h]for h in sorted(B))
    if len(P)==len(T):break
    P=T
   pos=next((k for k in range(len(P))if len(P[k])>1),None)
   if pos is None:
    u=[v[0]for v in P]
    return ''.join(chr(67+g[u[i]][u[j]])for i in S for j in range(i))
   C=P[pos]
   return min(rec(P[:pos]+[[i],[x for x in C if x!=i]]+P[pos+1:])for i in C)
  r=rec([[a],[j for j in S if j!=a]])
  if best is None or r<best:best=r
 return best
KNOWN="DDDDDDDABBDABBBDDAABBDDABBBDDDBABBDDDDDDBBBAADBADBEBBEDEADADDBEBDBEBDDBADDDDBDEBDDABDDDDEDB"
def checkprice():
 G=decode(KNOWN);n=len(G);assert n==14
 P=[(i,j)for i in range(n)for j in range(i)]
 coeff={0:1,2:1,3:1,4:1,5:1,7:1,8:1,15:-2,17:-1,19:1,20:-2,22:-2,23:-1,24:-2,26:-1,27:-1,28:-2,29:-1,31:-1,32:-1,33:-1,34:-1,35:-1,37:-2,39:-2,40:-2,41:1,42:-1,43:-1,45:-2,46:-1,47:-1,48:1,49:1,50:-1,52:1,53:1,54:-1,55:-1,57:-1,58:-1,61:-1,67:-1,72:-1,76:-1,83:-1,88:-1,95:-1}
 T=[14]*n+[2*abs(G[i][j])for i,j in P]
 assert len(coeff)==48 and sum(T[i]*v for i,v in coeff.items())==-2
 cnt=0
 for k in range(1,5):
  for X in combinations(range(n),k):
   s=[1 if G[X[0]][i]>=0 else -1 for i in X]
   if any(s[a]*s[b]*G[i][j]<0 for a,i in enumerate(X)for b,j in enumerate(X[:a])):continue
   x=[i in X for i in range(n)]+[i in X and j in X for i,j in P]
   assert sum(x[i]*v for i,v in coeff.items())>=0
   cnt+=1
 assert cnt==418
 return cnt
def main():
 expect=[(0,0,1140,360),(1,0,384,144),(3,0,36,0),(11,0,384,144),(12,0,36,0),(13,0,0,0),(13,3,30,30),(63,0,1140,360)]
 got=[];sigs={};anchors=0
 with TemporaryDirectory() as tmp:
  exe=Path(tmp)/'verify'
  run(['g++','-std=c++17','-O3',str(P/'verify.cpp'),'-o',str(exe)],check=True)
  for b,l,M in orbs(5):
   anchors+=l
   for m,lab,rows,root in boards(M,14):
    inp=f'14 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n'
    out=run([str(exe)],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
    nodes,found,leaves,bad=map(int,out.pop().split())
    assert found==0 and leaves-bad==len(out)
    for s in set(out):
     if s not in sigs:sigs[s]=canon(s)
     assert sigs[s]==KNOWN
    got.append((b,sum(root),leaves,len(out)))
    print(b,l,root,m,nodes,leaves,len(out),flush=True)
 assert anchors==64 and got==expect
 print('PASS',sum(x[2]for x in got),sum(x[3]for x in got),len(set(sigs.values())),checkprice(),flush=True)
if __name__=='__main__':main()
