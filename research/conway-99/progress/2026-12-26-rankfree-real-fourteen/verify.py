from itertools import combinations,permutations,product
from functools import cache
from fractions import Fraction as F
from collections import Counter
from math import gcd,lcm
def pairs(n): return list(combinations(range(n),2))
def mat(m,n):
 A=[[0]*n for i in range(n)]
 for k,(i,j) in enumerate(pairs(n)):A[i][j]=A[j][i]=m>>k&1
 return A
def canon(A):
 n=len(A);cs=[sum(v) for v in A]
 while True:
  keys=[(cs[i],tuple(sorted(cs[j]for j in range(n)if A[i][j])))for i in range(n)];ids={s:i for i,s in enumerate(sorted(set(keys)))};new=[ids[s] for s in keys]
  if cs==new:break
  cs=new
 gr=[[j for j,x in enumerate(cs)if x==s]for s in sorted(set(cs))]
 E=pairs(n);return min(sum(A[o[i]][o[j]]<<k for k,(i,j)in enumerate(E))for ords in product(*(permutations(g)for g in gr))for o in [sum(ords,())])
def admiss(A):
 return all(A[i][j]+sum(a*b for a,b in zip(A[i],A[j]))<=2 for i,j in pairs(len(A)))
def pd(A):
 M=[[F(3*(i==j)-x) for j,x in enumerate(row)]for i,row in enumerate(A)]
 for k in range(len(A)):
  if M[k][k]<=0:return False
  for i in range(k+1,len(A)):
   if M[i][k]:
    r=M[i][k]/M[k][k]
    for j in range(k+1,len(A)):M[i][j]-=r*M[k][j]
 return True
def mothers():
 pool={0}
 for n in range(2,8):
  nxt=set()
  for m in pool:
   A=mat(m,n-1)
   for v in product(range(2),repeat=n-1):
    X=[row+[w]for row,w in zip(A,v)]+[list(v)+[0]]
    if admiss(X):nxt.add(canon(X))
  pool=nxt
 return sorted(m for m in pool if min(map(sum,mat(m,7)))>0 and not pd(mat(m,7)))
ZERO=[1723696,1761496];SUP=[1499940,1761944,1972960,1761497,1428848]
assert mothers()==sorted(ZERO+SUP)
def inv(A):
 n=len(A);M=[[F(x-3*(i==j))for j,x in enumerate(row)]+[F(i==j) for j in range(n)]for i,row in enumerate(A)]
 for i in range(n):
  k=next(k for k in range(i,n)if M[k][i]);M[i],M[k]=M[k],M[i];f=M[i][i];M[i]=[x/f for x in M[i]]
  for k in range(n):
   if k!=i and M[k][i]:
    f=M[k][i];M[k]=[x-f*y for x,y in zip(M[k],M[i])]
 M=[x[n:]for x in M];d=lcm(*(x.denominator for r in M for x in r));K=[[int(x*d)for x in r]for r in M];assert min(map(min,K))>=0
 return K,d
def matrix_e(A,u,v,edges):
 for i in range(7):
  for j in range(7):A[i][j]=u[i][j];A[7+i][7+j]=v[i][j]
 for i,j in edges:A[i][7+j]=A[7+j][i]=1
def null(M):
 N=[[F(c)for c in r]for r in M];m=len(N);n=len(N[0]);piv=[];r=0
 for j in range(n):
  k=next((k for k in range(r,m)if N[k][j]),None)
  if k is None:continue
  N[k],N[r]=N[r],N[k];v=N[r][j];N[r]=[q/v for q in N[r]]
  for k in range(m):
   if k!=r and N[k][j]:
    v=N[k][j];N[k]=[q-v*w for q,w in zip(N[k],N[r])]
  piv.append(j);r+=1
 free=[j for j in range(n)if j not in piv];rr=[]
 for j in free:
  v=[F(i==j)for i in range(n)]
  for k,p in enumerate(piv):v[p]=-N[k][j]
  rr.append(v)
 return rr
def cross(m1,m2):
 P=mat(m1,7);N=mat(m2,7);K,dk=inv(P);L,dl=inv(N);den=dk*dl
 A=[[0]*14 for i in range(14)];matrix_e(A,P,N,[])
 moves=[(i,j)for i,j in product(range(7),repeat=2)if K[i][i]*L[j][j]<=den];result=[]
 def dfs(start,es):
  if es:
   E=len(es)
   B=[[sum(K[u][i]*L[j][w]for i,j in es) for v,w in es]for u,z in es];x=[1]*E
   # Pure Collatz lower and upper bounds; undecided cases still branch.
   strictlow=strictup=False
   for _ in range(8):
    y=[sum(p*q for p,q in zip(row,x)) for row in B]
    if all(z==0 or yy>den*z for yy,z in zip(y,x)) and any(x):strictlow=True;break
    if all(yy<den*z for yy,z in zip(y,x)):strictup=True;break
    if not any(y):strictup=True;break
    x=y
   if strictlow:return
   if not strictup:
    # Edge weights x_e=a_{i_e}, y_e=b_{j_e}. Require normalization of both full shores.
    M=[[B[k][l]-den*(k==l)for l in range(E)]for k in range(E)]
    colL=[sum(r[j]for r in L)for i,j in es];colK=[sum(r[i]for r in K)for i,j in es]
    eq=[sum(colK[k]*L[j][w]for k,(i,j)in enumerate(es))-dk*colL[l]for l,(v,w)in enumerate(es)]
    basis=null(M+[eq])
    if basis:
     assert len(basis)==1
     x=basis[0]
     if max(x)<=0:x=[-z for z in x]
     if min(x)>0:
      b=[sum(L[l][j]*z for (i,j),z in zip(es,x))/dl for l in range(7)]
      a=[sum(K[k][i]*b[j]for i,j in es)/dk for k in range(7)]
      if min(a)>0 and min(b)>0:
       assert sum(a)==sum(b)
       result.append((es,tuple(a[i]/sum(a)for i in range(7)),tuple(b[i]/sum(b)for i in range(7))))
  for k in range(start,len(moves)):
   i,j=moves[k];s=j+7
   # Adding edge(i,s) changes only their own common-neighbor budgets and those with neighbors of i or s.
   if sum(x*y for x,y in zip(A[i],A[s]))>1:continue
   if any(A[s][h]+sum(x*y for x,y in zip(A[s],A[h]))>=2 for h in range(14) if A[i][h]):continue
   if any(A[i][h]+sum(x*y for x,y in zip(A[i],A[h]))>=2 for h in range(14) if A[s][h]):continue
   A[i][s]=A[s][i]=1;dfs(k+1,es+((i,j),));A[i][s]=A[s][i]=0
 dfs(0,())
 return result
R=[]
for i,m in enumerate(SUP):
 for n in SUP[i:]:
  g=cross(m,n);print('cross',m,n,len(g),flush=True)
  R.extend((m,n,*v)for v in g)
assert len(R)==3 and all(r[0]==r[1]==1761497 for r in R)
d={r[2]:r[3:]for r in R};a=tuple(F(j,20)for j in [2,2,3,3,3,3,4]);b=(F(1,7),)*7
assert d=={((0,0),(1,1)):(a,a),((0,1),(1,0)):(a,a),((6,6),):(b,b)}
print('PASS seven complete signed one-shore mother graphs; fifteen cross-family pairs, three labeled cross solutions.')

# Linear exterior masks with exact 99-site first and second moments.
CERT={"WT":[0,1,1,1,1,1,1,1,-1,-1,1,1,1,1,1,-1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,-1,-1,-1,-1,-1,1,1,1,1,1,-1,-1,-1,-1,1,1,1,1,1,-1,-1,-1,1,1,1,1,1,-1,-1,1,1,1,1,1,1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,1,-1,-1,-1,1,-1,-1,-1,-1],"TT":[0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,-1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,-1,-1,1,-1,-1,1,1,-1,-1,-1,-1,1,-1,1,-1,1,1,-1,-1,-1,-1,1,-1,-1,1,1,-1,-1,-1,-1,1,-1,1,1,-1,-1,-1,-1,1,-1,-1,1,1,1,1,-1,1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,1,-1,-1,-1,1,-1,-1,-1,-1],"TTcross":[0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,-1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,0,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,-1,1,-1,-1,1,-1,-1,-1,-1,-1,1,-1,1,-1,1,-1,-1,-1,-1,-1,1,-1,-1,-1,1,-1,-1,-1,-1,1,-1,-1,1,-1,-1,-1,-1,1,-1,-1,1,1,1,1,-1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,-1,1,-1,-1,-1,1,-1,-1,-1,-1]}
def ext(name,m,n,v,w,es,expected):
 A=[[0]*14 for i in range(14)];matrix_e(A,mat(m,7),mat(n,7),es);E=pairs(14)
 t=[x*sum(w)for x in v]+[-x*sum(v)for x in w]
 assert sum(t)==0 and [sum(x*y for x,y in zip(row,t))for row in A]==[3*x for x in t]
 cap=[2-A[i][j]-sum(x*y for x,y in zip(A[i],A[j]))for i,j in E]
 assert min(cap)>=0
 y=CERT[name];rhs=[85,*[14-sum(r)for r in A],*cap]
 assert len(y)==len(rhs)==106 and sum(x*z for x,z in zip(rhs,y))>0
 nr=0
 for mask in product([0,1],repeat=14):
  if sum(x*z for x,z in zip(t,mask)):continue
  pair=[mask[i]*mask[j]for i,j in E]
  if any(h and not c for h,c in zip(pair,cap)):continue
  assert sum(x*z for x,z in zip(y,[1,*mask,*pair]))<=0
  nr+=1
 assert nr==expected
 print(name,nr,'columns; strict margin',sum(x*z for x,z in zip(rhs,y)))
W=[1,1,1,1,1,1,2];T=[2,2,3,3,3,3,4]
for m,v in [(1723696,W),(1761496,T)]:
 A=mat(m,7)
 assert [sum(x*y for x,y in zip(row,v))for row in A]==[3*y for y in v] and min(v)>0
ext('WT',1723696,1761496,W,T,[],105)
ext('TT',1761496,1761496,T,T,[],129)
ext('TTcross',1761497,1761497,T,T,[(0,0),(1,1)],34)
A=mat(1761497,7);assert list(map(sum,A))==[3,3,3,3,3,3,4]
print('PASS: three strict exterior contradictions, the windmill pair contradicted analytically, only the uniform double-H remains.')
