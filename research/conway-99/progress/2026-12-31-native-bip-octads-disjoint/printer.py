from domain import *
from full import *
from exact import *
import sys,json
def problem(s,num):
 labs,L,st,Q,ks=make(s);K,M,b,H,U,*_=build(s);n=len(labs)
 masks,h=list(charts(s))[num];F=[m|(st[0][0]if i<3 else st[0][1]) for i,m in enumerate(masks)]
 A=[[0]*6 for i in range(6)]
 if h:
  i,j=divmod(h-1,3);A[i][j+3]=A[j+3][i]=1
 y=[[9*(m>>i&1)-2 for i in labs] for m in F]
 G=[r+list(c) for r,c in zip(H,zip(*y))]+[y[i]+[27*(i==j)+1-9*A[i][j] for j in range(6)] for i in range(6)]
 gi=invert(G)
 if gi is None:return
 Y=[[9*(m>>i&1)-2 for i in labs]+[0]*6 for m in K];T=[[0]*n+[1-9*(t>>i&1)for i in range(6)]for t in range(64)]
 PA=[prep(gi,z) for z in Y];PB=[prep(gi,z)for z in T];col=[];l,r=st[0]
 for j,m in enumerate(K):
  z=m&(l|r)
  if z in (l,r):continue
  forb=mask(i for i,f in enumerate(F) if m&f)
  for t in range(64):
   if t&forb or not z and pc(t) not in (2,3):continue
   if compare(PA[j],Y[j],PB[t],T[t],28*gi[0]):col.append((j,t))
 if not col:return ([],[-1],[])
 idx=[K.index(f) for f in F];br=[d-sum(row[j]for j in idx)for row,d in zip(M,b)]
 rows=[[row[j] for j,t in col]for row in M];er=[];eb=[]
 def add(row,h):er.append(list(row));eb.append(h)
 for i in range(6):add((t>>i&1 for j,t in col),14-sum(A[i]))
 for i,j in combinations(range(6),2):add((int(t&(1<<i|1<<j)==(1<<i|1<<j))for k,t in col),2-A[i][j]-dot(A[i],A[j]))
 for i,j in product(range(6),labs):add(((t>>i&1)*(K[k]>>j&1)for k,t in col),4*(1-(F[i]>>j&1))-sum(A[i][a]*(F[a]>>j&1)for a in range(6)))
 for i in range(6):add(((t>>i&1)*int(K[k]&(l|r)==0)for k,t in col),6+sum(A[i]))
 return rows+er+[[-v for v in rr] for rr in er],br+eb+[-z for z in eb],col
