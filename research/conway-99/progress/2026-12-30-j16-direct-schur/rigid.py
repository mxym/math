from fractions import Fraction as F
from itertools import combinations
def population(G):
 H,B,lo,hi,*_=G;n=len(B);assert n==69
 def bvec(m):return [int((b&m)==m)for b in B]
 eq=[bvec(0)+[99]]+[bvec(1<<i)+[22]for i in range(16)]+[bvec((1<<i)|(1<<j))+[1 if H[i][j]<0 else 8]for i,j in combinations(range(16),2)]
 a=[list(map(F,r))for r in eq];piv=[];i=0
 for j in range(n):
  k=next((k for k in range(i,len(a))if a[k][j]),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i];y=a[i][j];a[i]=[t/y for t in a[i]];piv.append(j)
  for k in range(len(a)):
   if k!=i and a[k][j]:
    z=a[k][j];a[k]=[u-z*v for u,v in zip(a[k],a[i])]
  i+=1
 assert len(piv)==68 and all(not any(r)for r in a[i:]);t,=set(range(n))-set(piv)
 sols=[]
 for u in range(lo[t],hi[t]+1):
  x=[F(0)]*n;x[t]=u
  for j,r in zip(piv,a):x[j]=r[-1]-u*r[t]
  if any(q.denominator!=1 or not l<=q<=h for q,l,h in zip(map(F,x),lo,hi)):continue
  good=True
  for T in combinations(range(16),3):
   m=sum(1<<i for i in T);z=sum(val for b,val in zip(B,x)if b&m==m);ls=[H[i][j]for i,j in combinations(T,2)]
   if not ((3<=z<=4)if min(ls)==4 else (0<=z<=1)):good=False;break
  if good:sols.append(list(map(int,x)))
 assert len(sols)==1;P=sols[0];assert P.count(1)==39 and P.count(2)==30
 return P
def check(G,w):
 B=G[1];P=population(G);n=len(B);k=B.index(335);assert P[k]==1
 I=[(i,a)for i in range(n)for a in (0,1)if P[i]-(i==k)>0 and(not a or not B[k]&B[i])];C=len(I)
 arcs=[(u,v)for v,(j,b)in enumerate(I)for u,(i,a)in enumerate(I[:v+1])if not(B[i]&B[j]) and(i!=j or P[i]-(i==k)>=2)]
 N=C+len(arcs);e=[];L=[]
 for i in range(n):e.append(([(h,1)for h,(j,a)in enumerate(I)if i==j],P[i]-(i==k)))
 for m in [-1,*range(16)]:e.append(([(h,1)for h,(j,a)in enumerate(I)if a and(m<0 or B[j]>>m&1)],14 if m<0 else 4*(1-(B[k]>>m&1))))
 inc=[[]for x in I]
 for j0,(h,t)in enumerate(arcs):
  j0+=C;i,a=I[h];j,b=I[t];inc[h].append((j0,t));inc[t].append((j0,h))
  if h==t:L.append(([(j0,2),(h,1-P[i]+(i==k))],0))
  else:L.extend([([(j0,1),(h,-P[j]+(k==j)+(i==j))],0),([(j0,1),(t,-P[i]+(i==k)+(i==j))],0)])
 for h,(i,a)in enumerate(I):
  for m in [-2,-1,*range(16)]:
   t=2-a if m==-2 else 14-a if m==-1 else 4*(1-(B[i]>>m&1))-a*(B[k]>>m&1)
   e.append(([(h,-t)]+[(z,1)for z,u in inc[h]if m==-1 or(m==-2 and I[u][1])or(m>=0 and B[I[u][0]]>>m&1)],0))
 rows=e+[([(j,-b)for j,b in x],-v)for x,v in e]+L
 total=0;cv=[0]*N;assert len(w)==28
 for i,c in w:
  assert type(c)==int and c>0 and 0<=i<len(rows);x,v=rows[i];total+=v*c
  for j,z in x:cv[j]+=z*c
 assert min(cv)>=0 and total<0
 return len(e),N,len(w),-total

