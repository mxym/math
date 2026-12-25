from itertools import combinations,product
def embed(s):
 n=next(n for n in range(1,25) if n*(n-1)//2==len(s));G=[[0]*n for i in range(n)];k=0
 for i in range(n):
  G[i][i]=2
  for j in range(i):G[i][j]=G[j][i]=int(s[k]);k+=1
 F=list(range(7))
 # independent variable basis transformation P, reduce Gram by congruence; Z=P G P^t
 Z=[row[:]for row in G];P=[[int(i==j) for j in range(n)]for i in range(n)]
 def add(i,j,g):
  Z[i]=[(a+g*b)%7 for a,b in zip(Z[i],Z[j])]
  for row in Z:row[i]=(row[i]+g*row[j])%7
  P[i]=[(a+g*b)%7 for a,b in zip(P[i],P[j])]
 def swap(i,j):
  Z[i],Z[j]=Z[j],Z[i]
  for row in Z:row[i],row[j]=row[j],row[i]
  P[i],P[j]=P[j],P[i]
 r=0
 while r<n:
  i=next((i for i in range(r,n)if Z[i][i]),None)
  if i is None:
   ij=next(((i,j)for i in range(r,n)for j in range(r,i)if Z[i][j]),None)
   if ij is None:break
   i,j=ij;add(i,j,1)
  swap(i,r)
  for j in range(r+1,n):
   if Z[j][r]:add(j,r,-Z[j][r]*pow(Z[r][r],-1,7))
  r+=1
 assert r<=6; d=[Z[i][i]for i in range(r)]; v=[[0]*6 for _ in range(n)]; nons=[i for i,g in enumerate(d)if g in (3,5,6)];assert not (r==6 and len(nons)%2)
 def rt(a):return next(z for z in F if z*z%7==a%7)
 for i,g in enumerate(d):
  if i not in nons:v[i][i]=rt(g)
 if len(nons)%2:nons.append(r)
 for i,j in zip(nons[::2],nons[1::2]):
  q=rt(5*d[i]);v[i][i]=q;v[i][j]=3*q
  if j<r:q=rt(5*d[j]);v[j][i]=(-3*q)%7;v[j][j]=q
 # v is 2*(projective coordinate) in normalized G metric. Solve P X=v.
 for i in range(n):
  j=next(j for j in range(i,n)if P[j][i]);P[i],P[j]=P[j],P[i];v[i],v[j]=v[j],v[i]
  q=pow(P[i][i],-1,7);P[i]=[x*q%7 for x in P[i]];v[i]=[x*q%7 for x in v[i]]
  for j in range(n):
   if i!=j and P[j][i]:
    q=P[j][i];P[j]=[(x-q*y)%7 for x,y in zip(P[j],P[i])];v[j]=[(x-q*y)%7 for x,y in zip(v[j],v[i])]
 v=[[4*x%7 for x in row]for row in v];assert all(4*sum(x*y for x,y in zip(v[i],v[j]))%7==G[i][j]for i in range(n)for j in range(n))
 return v
