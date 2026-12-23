from itertools import combinations,product
from collections import Counter
from functools import lru_cache
from argparse import ArgumentParser
def bits(b):
 while b:
  x=b&-b
  yield x.bit_length()-1
  b-=x
def build(E):
 I=[];seen={}
 for A in combinations(range(7),4):
  for signs in product((1,-1),repeat=3):
   s=[0]*7
   for i,z in zip(A,(1,)+signs):s[i]=z
   seen[tuple(s)]=len(I);I.append(tuple(s))
 base=[];d={}
 for e in E:
  s=[1,1,0,0,0,0,0]
  for t in e:
   s[t+2]=(-1)**d.get(t,0);d[t]=1+d.get(t,0)
  base.append(seen[tuple(s)])
 def pair(s,t):
  k=sum(1 for a,b in zip(s,t) if a*b)
  return (k+1)*sum(a*b for a,b in zip(s,t))
 N=len(I)
 G=[[pair(s,t) for t in I]for s in I]
 def ok(i,j):
  return sum(a*b!=0 for a,b in zip(I[i],I[j]))<4 and abs(G[i][j])!=12
 L=[i for i in range(N) if all(ok(i,j)for j in base)]
 return I,G,ok,base,L
def inverse(G):
 n=len(G);M=[[x%7 for x in r]+[int(i==j)for j in range(n)]for i,r in enumerate(G)]
 for i in range(n):
  j=next(k for k in range(i,n)if M[k][i])
  M[i],M[j]=M[j],M[i];z=pow(M[i][i],-1,7);M[i]=[x*z%7 for x in M[i]]
  for j in range(n):
   if i==j:continue
   z=M[j][i]; M[j]=[(x-z*y)%7 for x,y in zip(M[j],M[i])]
 return [r[n:]for r in M]
def clq(adj):
 best=[];nodes=0
 def search(P,S):
  nonlocal best,nodes
  nodes+=1
  if len(S)+P.bit_count()<=len(best):return
  order=[];cols=[];q=P;d=0
  while q:
   d+=1;a=q
   while a:
    x=a&-a;k=x.bit_length()-1
    q^=x;a=(a^x)&~adj[k];order.append(k);cols.append(d)
  for i in range(len(order)-1,-1,-1):
   if len(S)+cols[i]<=len(best):break
   k=order[i];s=S+[k]
   if len(s)>len(best):best=s
   search(P&adj[k],s)
   P^=1<<k
 search((1<<len(adj))-1,[])
 return best,nodes
def prodG(U,B,L):
 # U may have -1 for physically incompatible; B assumed mutually OK, L filtered against it
 J=inverse([[U[i][j]for j in B]for i in B])
 X=[[U[i][j]%7 for j in B]for i in L]
 Y=[[sum(a*c[k]for a,c in zip(x,J))%7 for k in range(len(B))]for x in X]
 return [[(U[i][j]-sum(a*b for a,b in zip(y,x)))%7 if U[i][j]>=0 else -1 for j,x in zip(L,X)]for i,y in zip(L,Y)]
def det(A):
 if not A:return 1
 return sum((-1)**j*x*det([r[:j]+r[j+1:]for r in A[1:]])for j,x in enumerate(A[0]))%7
def c2(U,dt):
 # max size of any clique embedding into regular binary form with determinant character dt,
 # U includes -1 sentinel; nonzero isotropics are retained in the split form
 c=1 if dt in (1,2,4) else 3
 n=len(U);D=[r[i]for i,r in enumerate(U)]
 places=[[(a,b)for a,b in product(range(7),repeat=2)if (a*a+c*b*b)%7==d]for d in range(7)]
 def graph(O):
  A=[0]*len(O)
  for j,(k,x,y) in enumerate(O):
   for i,(l,a,b)in enumerate(O[:j]):
    if l!=k and U[k][l]==(x*a+c*y*b)%7:A[i]|=1<<j;A[j]|=1<<i
  return A
 S=[i for i,d in enumerate(D)if d==0]
 mx=len(clq(graph([(i,0,0)for i in S]))[0])
 z=1
 for k in range(n):
  a0=next(((a,b)for a,b in places[D[k]]if a or b),None)
  if a0 is None:continue
  x,y=a0;krow=U[k];O=[]
  for i in range(n):
   if i==k or krow[i]<0:continue
   if i<k:
    if not D[i] and not krow[i]:O.append((i,0,0))
   else:
    O.extend((i,a,b)for a,b in places[D[i]]if (a*x+c*b*y)%7==krow[i])
  if len(O)+1>mx:
   mx=max(mx,1+len(clq(graph(O))[0]))
  z+=1
 return mx
def starcores():
 from itertools import combinations
 I,G,ok,A,_=build([])
 inv={s:i for i,s in enumerate(I)}
 U=I[0];assert U==(1,1,1,1,0,0,0)
 neigh=[i for i in range(1,len(I))if ok(0,i) and sum(a*b!=0 for a,b in zip(U,I[i]))==3]
 assert len(neigh)==72
 gens=[]
 for part in ((0,1),(1,2),(2,3),(4,5),(5,6),(4,),(5,),(6,)):
  P={}
  for i in neigh:
   s=list(I[i])
   if len(part)==1:s[part[0]]*=-1
   else:a,b=part;s[a],s[b]=s[b],s[a]
   if next(x for x in s if x)<0:s=[-x for x in s]
   P[i]=inv[tuple(s)]
  gens.append(P)
 def fs(s):
  # Each bin codes an unordered axis pair and its relative phase (independent of overall sign).
  return { (i,j,s[i]*s[j])for i,j in combinations(range(7),2)if s[i]*s[j] }
 F=[fs(s)for s in I]
 def cap(S):
  c=Counter(a for i in S for a in F[i]);return max(c.values())<=2
 T=set(tuple(L)for L in combinations(neigh,2)if all(ok(i,j)for i,j in combinations(L,2)))
 out=[];tot=len(T)
 while T:
  a=min(T);out.append((0,)+a);T.remove(a);q=[a]
  while q:
   a=q.pop()
   for P in gens:
    w=tuple(sorted(P[i]for i in a))
    if w in T:T.remove(w);q.append(w)
 return I,G,ok,F,out,tot
def exq(adj,k):
 def rec(P,S):
  if len(S)==k:
   yield S;return
  if len(S)+P.bit_count()<k:return
  Q=P;col=0;L=[]
  while Q:
   col+=1;a=Q
   while a:
    j=(a&-a).bit_length()-1
    Q^=1<<j;a=(a^(1<<j))&~adj[j];L.append((j,col))
  for j,c in reversed(L):
   if len(S)+c<k:return
   yield from rec(P&adj[j],S+[j])
   P^=1<<j
 yield from rec((1<<len(adj))-1,[])
def listcl(I,G,ok,F,A,target=10):
 # canonical anchor triple. Do not assume any 2-use cap on signed pair bins.
 K=list(A)+[i for i in range(len(I))if all(ok(i,j)for j in A)]
 U=[[G[i][j]%7 if i==j or ok(i,j)else -1 for j in K]for i in K]
 L0=len(A);sol=set();nc=0
 def record(B,J,ids):
  off=[K[i]for i in B]+[K[J[t]]for t in ids]
  if all(j in off for j in A):sol.add(tuple(sorted(off)))
 def pivot(B,R,L):
  nonlocal nc
  b=len(B);J=R+L;S=prodG(U,B,J);n=len(J)
  if b>=4:
   nc+=1;D=det([[U[i][j]for j in B]for i in B]);d=1 if D in(1,2,4)else 3
   P=[[(x,y)for x,y in product(range(7),range(7)if b==4 else [0])if ((x*x+d*y*y)if b==4 else d*x*x)%7==w]for w in range(7)]
   diag=[r[j]for j,r in enumerate(S)]
   for j in range(-1,n):
    O=[];start=[]
    if j==-1:
     O=[(i,0,0)for i in range(n)if not diag[i]]
    else:
     xy=next((p for p in P[diag[j]]if any(p)),None)
     if xy is None:continue
     x,y=xy;start=[j]
     for i in range(n):
      if i==j or S[j][i]<0:continue
      if i<j:
       if not diag[i] and S[j][i]==0:O.append((i,0,0))
      else:
       O.extend((i,a,z)for a,z in P[diag[i]]if ((a*x+d*z*y)if b==4 else d*a*x)%7==S[j][i])
    adj=[0]*len(O)
    for t,(i,x,y)in enumerate(O):
     for h,(k,a,z)in enumerate(O[:t]):
      if i!=k and S[i][k]==((a*x+d*y*z)if b==4 else d*a*x)%7:adj[t]|=1<<h;adj[h]|=1<<t
    for ext in exq(adj,target-b-len(start)):record(B,J,start+[O[h][0]for h in ext])
   return
  j0=len(R);V=list(range(j0,n))
  for i in range(j0):
   if S[i][i]:return pivot(B+[J[i]],[x for x in R if x!=J[i]],L)
  for i,j in combinations(range(j0),2):
   if S[i][j]>0:return pivot(B+[J[i],J[j]],[x for x in R if x!=J[i]and x!=J[j]],L)
  for i in range(j0):
   for j in V:
    if S[i][j]>0:pivot(B+[J[i],J[j]],[x for x in R if x!=J[i]],[J[t]for t in V if t!=j and(t>j or not S[i][t])and S[j][t]>=0])
   V=[j for j in V if not S[i][j]]
  for j in V:
   if S[j][j]:pivot(B+[J[j]],R,[J[t]for t in V if t!=j and(t>j or not S[t][t])and S[j][t]>=0])
  V=[i for i in V if not S[i][i]]
  for i,j in combinations(V,2):
   if S[i][j]>0:pivot(B+[J[i],J[j]],R,[J[t]for t in V if t!=i and t!=j and S[i][t]>=0 and S[j][t]>=0])
  adj=[sum(1<<j for j,y in enumerate(V)if j!=i and S[x][y]==0)for i,x in enumerate(V)]
  for ext in exq(adj,target-b-j0):record(B,J,list(range(j0))+[V[i]for i in ext])
 pivot([0,1],list(range(2,L0)),list(range(L0,len(K))))
 return sorted(sol),nc
def canonfamily(I,S):
 from itertools import permutations
 F=[I[i]for i in S]; n=len(F)
 masks=[sum((a!=0)<<j for j,a in enumerate(s))for s in F]; pairs=[[sum(((m>>i)&(m>>j)&1)for m in masks)for i in range(7)]for j in range(7)]
 # refine axis colors in the unsigned incidence/design graph; colors are absolute, not tied to labels.
 col=[pairs[i][i]for i in range(7)]
 for _ in range(7):
  v=[(col[i],tuple(sorted((col[j],pairs[i][j])for j in range(7)if j!=i)),tuple(sorted(tuple(sorted(col[j]for j in range(7)if j!=i and m>>j&1))for m in masks if m>>i&1)))for i in range(7)]
  K={x:j for j,x in enumerate(sorted(set(v)))};c1=[K[x]for x in v]
  if c1==col:break
  col=c1
 groups=[[i for i in range(7)if col[i]==c]for c in sorted(set(col))]
 answers=[]
 for g in product(*(permutations(y)for y in groups)):
  P=sum(g,());L=[]
  for s in F:
   h=sum((s[j]!=0)<<k for k,j in enumerate(P));v=sum((s[j]<0)<<k for k,j in enumerate(P));L.append((h,v))
  L.sort();par=list(range(7));pot=[0]*7
  def root(i):
   d=0
   while i!=par[i]:d^=pot[i];i=par[i]
   return i,d
  for h,v in L:
   x=(h&-h).bit_length()-1
   for i in bits(h):
    a,da=root(x);b,db=root(i)
    if a!=b:par[b]=a;pot[b]=(v>>i^v>>x)&1^da^db
  neg=sum(root(i)[1]<<i for i in range(7))
  # Complement phases within each row are physically indistinguishable.
  r=tuple((h<<7)|min((v^neg)&h,(~(v^neg))&h)for h,v in L)
  answers.append(r)
 return min(answers)
def clq(adj):
 best=[];nodes=0
 def search(P,S):
  nonlocal best,nodes
  nodes+=1
  if len(S)+P.bit_count()<=len(best):return
  order=[];cols=[];q=P;d=0
  while q:
   d+=1;a=q
   while a:
    x=a&-a;k=x.bit_length()-1
    q^=x;a=(a^x)&~adj[k];order.append(k);cols.append(d)
  for i in range(len(order)-1,-1,-1):
   if len(S)+cols[i]<=len(best):break
   k=order[i];s=S+[k]
   if len(s)>len(best):best=s
   search(P&adj[k],s)
   P^=1<<k
 search((1<<len(adj))-1,[])
 return best,nodes
def prodG(U,B,L):
 # U may have -1 for physically incompatible; B assumed mutually OK, L filtered against it
 J=inverse([[U[i][j]for j in B]for i in B])
 X=[[U[i][j]%7 for j in B]for i in L]
 Y=[[sum(a*c[k]for a,c in zip(x,J))%7 for k in range(len(B))]for x in X]
 return [[(U[i][j]-sum(a*b for a,b in zip(y,x)))%7 if U[i][j]>=0 else -1 for j,x in zip(L,X)]for i,y in zip(L,Y)]
def det(A):
 if not A:return 1
 return sum((-1)**j*x*det([r[:j]+r[j+1:]for r in A[1:]])for j,x in enumerate(A[0]))%7
def c2(U,dt):
 # max size of any clique embedding into regular binary form with determinant character dt,
 # U includes -1 sentinel; nonzero isotropics are retained in the split form
 c=1 if dt in (1,2,4) else 3
 n=len(U);D=[r[i]for i,r in enumerate(U)]
 places=[[(a,b)for a,b in product(range(7),repeat=2)if (a*a+c*b*b)%7==d]for d in range(7)]
 def graph(O):
  A=[0]*len(O)
  for j,(k,x,y) in enumerate(O):
   for i,(l,a,b)in enumerate(O[:j]):
    if l!=k and U[k][l]==(x*a+c*y*b)%7:A[i]|=1<<j;A[j]|=1<<i
  return A
 S=[i for i,d in enumerate(D)if d==0]
 mx=len(clq(graph([(i,0,0)for i in S]))[0])
 z=1
 for k in range(n):
  a0=next(((a,b)for a,b in places[D[k]]if a or b),None)
  if a0 is None:continue
  x,y=a0;krow=U[k];O=[]
  for i in range(n):
   if i==k or krow[i]<0:continue
   if i<k:
    if not D[i] and not krow[i]:O.append((i,0,0))
   else:
    O.extend((i,a,b)for a,b in places[D[i]]if (a*x+c*b*y)%7==krow[i])
  if len(O)+1>mx:
   mx=max(mx,1+len(clq(graph(O))[0]))
  z+=1
 return mx
def starcores():
 from itertools import combinations
 I,G,ok,A,_=build([])
 inv={s:i for i,s in enumerate(I)}
 U=I[0];assert U==(1,1,1,1,0,0,0)
 neigh=[i for i in range(1,len(I))if ok(0,i) and sum(a*b!=0 for a,b in zip(U,I[i]))==3]
 assert len(neigh)==72
 gens=[]
 for part in ((0,1),(1,2),(2,3),(4,5),(5,6),(4,),(5,),(6,)):
  P={}
  for i in neigh:
   s=list(I[i])
   if len(part)==1:s[part[0]]*=-1
   else:a,b=part;s[a],s[b]=s[b],s[a]
   if next(x for x in s if x)<0:s=[-x for x in s]
   P[i]=inv[tuple(s)]
  gens.append(P)
 def fs(s):
  # Each bin codes an unordered axis pair and its relative phase (independent of overall sign).
  return { (i,j,s[i]*s[j])for i,j in combinations(range(7),2)if s[i]*s[j] }
 F=[fs(s)for s in I]
 def cap(S):
  c=Counter(a for i in S for a in F[i]);return max(c.values())<=2
 T=set(tuple(L)for L in combinations(neigh,2)if all(ok(i,j)for i,j in combinations(L,2)))
 out=[];tot=len(T)
 while T:
  a=min(T);out.append((0,)+a);T.remove(a);q=[a]
  while q:
   a=q.pop()
   for P in gens:
    w=tuple(sorted(P[i]for i in a))
    if w in T:T.remove(w);q.append(w)
 return I,G,ok,F,out,tot
def exq(adj,k):
 def rec(P,S):
  if len(S)==k:
   yield S;return
  if len(S)+P.bit_count()<k:return
  Q=P;col=0;L=[]
  while Q:
   col+=1;a=Q
   while a:
    j=(a&-a).bit_length()-1
    Q^=1<<j;a=(a^(1<<j))&~adj[j];L.append((j,col))
  for j,c in reversed(L):
   if len(S)+c<k:return
   yield from rec(P&adj[j],S+[j])
   P^=1<<j
 yield from rec((1<<len(adj))-1,[])
def listcl(I,G,ok,F,A,target=10):
 # canonical anchor triple. Do not assume any 2-use cap on signed pair bins.
 K=list(A)+[i for i in range(len(I))if all(ok(i,j)for j in A)]
 U=[[G[i][j]%7 if i==j or ok(i,j)else -1 for j in K]for i in K]
 L0=len(A);sol=set();nc=0
 def record(B,J,ids):
  off=[K[i]for i in B]+[K[J[t]]for t in ids]
  if all(j in off for j in A):sol.add(tuple(sorted(off)))
 def pivot(B,R,L):
  nonlocal nc
  b=len(B);J=R+L;S=prodG(U,B,J);n=len(J)
  if b>=4:
   nc+=1;D=det([[U[i][j]for j in B]for i in B]);d=1 if D in(1,2,4)else 3
   P=[[(x,y)for x,y in product(range(7),range(7)if b==4 else [0])if ((x*x+d*y*y)if b==4 else d*x*x)%7==w]for w in range(7)]
   diag=[r[j]for j,r in enumerate(S)]
   for j in range(-1,n):
    O=[];start=[]
    if j==-1:
     O=[(i,0,0)for i in range(n)if not diag[i]]
    else:
     xy=next((p for p in P[diag[j]]if any(p)),None)
     if xy is None:continue
     x,y=xy;start=[j]
     for i in range(n):
      if i==j or S[j][i]<0:continue
      if i<j:
       if not diag[i] and S[j][i]==0:O.append((i,0,0))
      else:
       O.extend((i,a,z)for a,z in P[diag[i]]if ((a*x+d*z*y)if b==4 else d*a*x)%7==S[j][i])
    adj=[0]*len(O)
    for t,(i,x,y)in enumerate(O):
     for h,(k,a,z)in enumerate(O[:t]):
      if i!=k and S[i][k]==((a*x+d*y*z)if b==4 else d*a*x)%7:adj[t]|=1<<h;adj[h]|=1<<t
    for ext in exq(adj,target-b-len(start)):record(B,J,start+[O[h][0]for h in ext])
   return
  j0=len(R);V=list(range(j0,n))
  for i in range(j0):
   if S[i][i]:return pivot(B+[J[i]],[x for x in R if x!=J[i]],L)
  for i,j in combinations(range(j0),2):
   if S[i][j]>0:return pivot(B+[J[i],J[j]],[x for x in R if x!=J[i]and x!=J[j]],L)
  for i in range(j0):
   for j in V:
    if S[i][j]>0:pivot(B+[J[i],J[j]],[x for x in R if x!=J[i]],[J[t]for t in V if t!=j and(t>j or not S[i][t])and S[j][t]>=0])
   V=[j for j in V if not S[i][j]]
  for j in V:
   if S[j][j]:pivot(B+[J[j]],R,[J[t]for t in V if t!=j and(t>j or not S[t][t])and S[j][t]>=0])
  V=[i for i in V if not S[i][i]]
  for i,j in combinations(V,2):
   if S[i][j]>0:pivot(B+[J[i],J[j]],R,[J[t]for t in V if t!=i and t!=j and S[i][t]>=0 and S[j][t]>=0])
  adj=[sum(1<<j for j,y in enumerate(V)if j!=i and S[x][y]==0)for i,x in enumerate(V)]
  for ext in exq(adj,target-b-j0):record(B,J,list(range(j0))+[V[i]for i in ext])
 pivot([0,1],list(range(2,L0)),list(range(L0,len(K))))
 return sorted(sol),nc
def canonfamily(I,S):
 from itertools import permutations
 F=[I[i]for i in S]; n=len(F)
 masks=[sum((a!=0)<<j for j,a in enumerate(s))for s in F]; pairs=[[sum(((m>>i)&(m>>j)&1)for m in masks)for i in range(7)]for j in range(7)]
 # refine axis colors in the unsigned incidence/design graph; colors are absolute, not tied to labels.
 col=[pairs[i][i]for i in range(7)]
 for _ in range(7):
  v=[(col[i],tuple(sorted((col[j],pairs[i][j])for j in range(7)if j!=i)),tuple(sorted(tuple(sorted(col[j]for j in range(7)if j!=i and m>>j&1))for m in masks if m>>i&1)))for i in range(7)]
  K={x:j for j,x in enumerate(sorted(set(v)))};c1=[K[x]for x in v]
  if c1==col:break
  col=c1
 groups=[[i for i in range(7)if col[i]==c]for c in sorted(set(col))]
 answers=[]
 for g in product(*(permutations(y)for y in groups)):
  P=sum(g,());L=[]
  for s in F:
   h=sum((s[j]!=0)<<k for k,j in enumerate(P));v=sum((s[j]<0)<<k for k,j in enumerate(P));L.append((h,v))
  L.sort();par=list(range(7));pot=[0]*7
  def root(i):
   d=0
   while i!=par[i]:d^=pot[i];i=par[i]
   return i,d
  for h,v in L:
   x=(h&-h).bit_length()-1
   for i in bits(h):
    a,da=root(x);b,db=root(i)
    if a!=b:par[b]=a;pot[b]=(v>>i^v>>x)&1^da^db
  neg=sum(root(i)[1]<<i for i in range(7))
  # Complement phases within each row are physically indistinguishable.
  r=tuple((h<<7)|min((v^neg)&h,(~(v^neg))&h)for h,v in L)
  answers.append(r)
 return min(answers)
def prodG(U,B,L):
 # U may have -1 for physically incompatible; B assumed mutually OK, L filtered against it
 J=inverse([[U[i][j]for j in B]for i in B])
 X=[[U[i][j]%7 for j in B]for i in L]
 Y=[[sum(a*c[k]for a,c in zip(x,J))%7 for k in range(len(B))]for x in X]
 return [[(U[i][j]-sum(a*b for a,b in zip(y,x)))%7 if U[i][j]>=0 else -1 for j,x in zip(L,X)]for i,y in zip(L,Y)]
def det(A):
 if not A:return 1
 return sum((-1)**j*x*det([r[:j]+r[j+1:]for r in A[1:]])for j,x in enumerate(A[0]))%7
def starcores():
 from itertools import combinations
 I,G,ok,A,_=build([])
 inv={s:i for i,s in enumerate(I)}
 U=I[0];assert U==(1,1,1,1,0,0,0)
 neigh=[i for i in range(1,len(I))if ok(0,i) and sum(a*b!=0 for a,b in zip(U,I[i]))==3]
 assert len(neigh)==72
 gens=[]
 for part in ((0,1),(1,2),(2,3),(4,5),(5,6),(4,),(5,),(6,)):
  P={}
  for i in neigh:
   s=list(I[i])
   if len(part)==1:s[part[0]]*=-1
   else:a,b=part;s[a],s[b]=s[b],s[a]
   if next(x for x in s if x)<0:s=[-x for x in s]
   P[i]=inv[tuple(s)]
  gens.append(P)
 def fs(s):
  # Each bin codes an unordered axis pair and its relative phase (independent of overall sign).
  return { (i,j,s[i]*s[j])for i,j in combinations(range(7),2)if s[i]*s[j] }
 F=[fs(s)for s in I]
 def cap(S):
  c=Counter(a for i in S for a in F[i]);return max(c.values())<=2
 T=set(tuple(L)for L in combinations(neigh,2)if all(ok(i,j)for i,j in combinations(L,2)))
 out=[];tot=len(T)
 while T:
  a=min(T);out.append((0,)+a);T.remove(a);q=[a]
  while q:
   a=q.pop()
   for P in gens:
    w=tuple(sorted(P[i]for i in a))
    if w in T:T.remove(w);q.append(w)
 return I,G,ok,F,out,tot
def exq(adj,k):
 def rec(P,S):
  if len(S)==k:
   yield S;return
  if len(S)+P.bit_count()<k:return
  Q=P;col=0;L=[]
  while Q:
   col+=1;a=Q
   while a:
    j=(a&-a).bit_length()-1
    Q^=1<<j;a=(a^(1<<j))&~adj[j];L.append((j,col))
  for j,c in reversed(L):
   if len(S)+c<k:return
   yield from rec(P&adj[j],S+[j])
   P^=1<<j
 yield from rec((1<<len(adj))-1,[])
def listcl(I,G,ok,F,A,target=10):
 # canonical anchor triple. Do not assume any 2-use cap on signed pair bins.
 K=list(A)+[i for i in range(len(I))if all(ok(i,j)for j in A)]
 U=[[G[i][j]%7 if i==j or ok(i,j)else -1 for j in K]for i in K]
 L0=len(A);sol=set();nc=0
 def record(B,J,ids):
  off=[K[i]for i in B]+[K[J[t]]for t in ids]
  if all(j in off for j in A):sol.add(tuple(sorted(off)))
 def pivot(B,R,L):
  nonlocal nc
  b=len(B);J=R+L;S=prodG(U,B,J);n=len(J)
  if b>=4:
   nc+=1;D=det([[U[i][j]for j in B]for i in B]);d=1 if D in(1,2,4)else 3
   P=[[(x,y)for x,y in product(range(7),range(7)if b==4 else [0])if ((x*x+d*y*y)if b==4 else d*x*x)%7==w]for w in range(7)]
   diag=[r[j]for j,r in enumerate(S)]
   for j in range(-1,n):
    O=[];start=[]
    if j==-1:
     O=[(i,0,0)for i in range(n)if not diag[i]]
    else:
     xy=next((p for p in P[diag[j]]if any(p)),None)
     if xy is None:continue
     x,y=xy;start=[j]
     for i in range(n):
      if i==j or S[j][i]<0:continue
      if i<j:
       if not diag[i] and S[j][i]==0:O.append((i,0,0))
      else:
       O.extend((i,a,z)for a,z in P[diag[i]]if ((a*x+d*z*y)if b==4 else d*a*x)%7==S[j][i])
    adj=[0]*len(O)
    for t,(i,x,y)in enumerate(O):
     for h,(k,a,z)in enumerate(O[:t]):
      if i!=k and S[i][k]==((a*x+d*y*z)if b==4 else d*a*x)%7:adj[t]|=1<<h;adj[h]|=1<<t
    for ext in exq(adj,target-b-len(start)):record(B,J,start+[O[h][0]for h in ext])
   return
  j0=len(R);V=list(range(j0,n))
  for i in range(j0):
   if S[i][i]:return pivot(B+[J[i]],[x for x in R if x!=J[i]],L)
  for i,j in combinations(range(j0),2):
   if S[i][j]>0:return pivot(B+[J[i],J[j]],[x for x in R if x!=J[i]and x!=J[j]],L)
  for i in range(j0):
   for j in V:
    if S[i][j]>0:pivot(B+[J[i],J[j]],[x for x in R if x!=J[i]],[J[t]for t in V if t!=j and(t>j or not S[i][t])and S[j][t]>=0])
   V=[j for j in V if not S[i][j]]
  for j in V:
   if S[j][j]:pivot(B+[J[j]],R,[J[t]for t in V if t!=j and(t>j or not S[t][t])and S[j][t]>=0])
  V=[i for i in V if not S[i][i]]
  for i,j in combinations(V,2):
   if S[i][j]>0:pivot(B+[J[i],J[j]],R,[J[t]for t in V if t!=i and t!=j and S[i][t]>=0 and S[j][t]>=0])
  adj=[sum(1<<j for j,y in enumerate(V)if j!=i and S[x][y]==0)for i,x in enumerate(V)]
  for ext in exq(adj,target-b-j0):record(B,J,list(range(j0))+[V[i]for i in ext])
 pivot([0,1],list(range(2,L0)),list(range(L0,len(K))))
 return sorted(sol),nc
def canonfamily(I,S):
 from itertools import permutations
 F=[I[i]for i in S]; n=len(F)
 masks=[sum((a!=0)<<j for j,a in enumerate(s))for s in F]; pairs=[[sum(((m>>i)&(m>>j)&1)for m in masks)for i in range(7)]for j in range(7)]
 # refine axis colors in the unsigned incidence/design graph; colors are absolute, not tied to labels.
 col=[pairs[i][i]for i in range(7)]
 for _ in range(7):
  v=[(col[i],tuple(sorted((col[j],pairs[i][j])for j in range(7)if j!=i)),tuple(sorted(tuple(sorted(col[j]for j in range(7)if j!=i and m>>j&1))for m in masks if m>>i&1)))for i in range(7)]
  K={x:j for j,x in enumerate(sorted(set(v)))};c1=[K[x]for x in v]
  if c1==col:break
  col=c1
 groups=[[i for i in range(7)if col[i]==c]for c in sorted(set(col))]
 answers=[]
 for g in product(*(permutations(y)for y in groups)):
  P=sum(g,());L=[]
  for s in F:
   h=sum((s[j]!=0)<<k for k,j in enumerate(P));v=sum((s[j]<0)<<k for k,j in enumerate(P));L.append((h,v))
  L.sort();par=list(range(7));pot=[0]*7
  def root(i):
   d=0
   while i!=par[i]:d^=pot[i];i=par[i]
   return i,d
  for h,v in L:
   x=(h&-h).bit_length()-1
   for i in bits(h):
    a,da=root(x);b,db=root(i)
    if a!=b:par[b]=a;pot[b]=(v>>i^v>>x)&1^da^db
  neg=sum(root(i)[1]<<i for i in range(7))
  # Complement phases within each row are physically indistinguishable.
  r=tuple((h<<7)|min((v^neg)&h,(~(v^neg))&h)for h,v in L)
  answers.append(r)
 return min(answers)


KEYS={(1920, 3844, 6544, 7696, 10896, 11536, 13056, 13440, 13578, 14852),
(1920, 6528, 7680, 10880, 11520, 13056, 13440, 14610, 14884, 15408),
(2944, 5504, 7680, 9856, 11520, 13056, 14464, 14640, 14884, 15384),
(2944, 5888, 7688, 11392, 11804, 13088, 13441, 13602, 14592, 14864),
(2944, 5888, 7704, 11024, 11408, 11546, 12707, 12933, 13448, 15400),
(2944, 7424, 7692, 11528, 11796, 12928, 13449, 13570, 14640, 14880),
(2944, 7424, 7692, 9092, 11401, 13448, 13602, 13824, 14594, 14900),
(3456, 5888, 7704, 11416, 11784, 12964, 13090, 13828, 14464, 14624),
(3712, 5888, 6914, 9992, 11401, 12673, 13828, 14513, 14624, 15384),
(3840, 5512, 6916, 7696, 9600, 10625, 11780, 12928, 13856, 14513),
(3840, 6528, 6804, 9600, 11800, 12928, 13570, 13836, 14465, 14640),
(3840, 6528, 9860, 11522, 11800, 12928, 13576, 13868, 14512, 14624),
(3840, 6784, 7313, 9992, 10643, 12964, 13481, 13600, 14626, 14864),
(3840, 7296, 9094, 11393, 13056, 13570, 13864, 14640, 14852, 15384),
(3840, 7432, 7700, 11544, 11780, 13092, 13610, 13856, 14594, 14864),
(4992, 5773, 6934, 9092, 11409, 11530, 11780, 13568, 14464, 15384),
(5504, 6805, 7442, 9602, 10897, 11796, 13056, 13836, 14594, 15392),
(5504, 6912, 7442, 9984, 10880, 11788, 13090, 13860, 14640, 15384),
(5504, 6934, 7692, 9094, 11028, 11409, 11780, 13578, 13824, 14496),
(5760, 6912, 11024, 11528, 11776, 12672, 13480, 13578, 14513, 14868),
(5760, 7313, 7424, 9090, 10640, 11796, 13600, 13832, 14610, 14896),
(5760, 7313, 7688, 11008, 11530, 11792, 12705, 13602, 14512, 15384),
(5760, 7450, 7688, 9992, 10885, 11030, 11392, 12707, 13828, 14608),
(5888, 6916, 7305, 9868, 10624, 11536, 13058, 13860, 14880, 15384),
(5888, 6934, 9608, 11417, 11788, 12933, 13092, 14480, 14626, 15408),
(5888, 7432, 9088, 10900, 11520, 11788, 13440, 13578, 14465, 14880),
(6528, 7680, 9856, 9998, 10884, 11538, 13090, 13448, 14512, 14594),
(6784, 6918, 7312, 9860, 9986, 11530, 13600, 14512, 14868, 15360),
(6784, 6918, 9988, 11392, 11546, 12672, 13058, 13480, 13836, 14497),
(6784, 7424, 9864, 9988, 10885, 11409, 13090, 13578, 14480, 14624),
(6784, 7424, 9868, 9988, 10627, 11030, 13440, 13602, 14512, 14880),
(6784, 7450, 7692, 9864, 11014, 11417, 11776, 12672, 13090, 13570),
(6912, 7321, 7696, 9090, 9869, 11536, 12707, 13608, 14464, 14896),
(6912, 7708, 9992, 10885, 11536, 13441, 13578, 13868, 14480, 14896),
(7296, 7434, 7696, 9984, 10901, 11528, 12674, 12961, 13828, 14608),
(7296, 7696, 9092, 11544, 11784, 13094, 13578, 13856, 14480, 14592),
(7296, 7708, 9600, 11012, 11544, 12929, 13088, 13860, 14496, 15368),
(7424, 7692, 9984, 10896, 11417, 12707, 13062, 13864, 14496, 15376),
(7424, 7696, 9864, 11014, 11776, 12704, 13860, 14497, 14896, 15368),
(7424, 7708, 11536, 11788, 12960, 13578, 13824, 14464, 14626, 14900),
(7424, 7708, 9864, 10640, 11796, 13062, 13602, 13824, 14481, 14896),
(7424, 9600, 10880, 11544, 11788, 12933, 13056, 13856, 14624, 15376),
(7424, 9992, 11012, 11408, 12929, 13094, 13570, 14513, 14880, 15384),
(7680, 9088, 11028, 11528, 11792, 13473, 13568, 13832, 14464, 14884),
(7680, 9984, 10896, 11393, 11538, 12672, 13062, 13864, 14496, 15368),
(7680, 9992, 10885, 11409, 12704, 13570, 13860, 14464, 14608, 14880)}
if __name__=='__main__':
 import sys
 I,G,ok,F,L,n=starcores();assert len(L)==10 and n==2052 and len(KEYS)==46
 st,step=tuple(map(int,sys.argv[1:3])) if len(sys.argv)>1 else (0,1)
 covered=set()
 for j,A in enumerate(L):
  if j%step!=st:continue
  R,nc=listcl(I,G,ok,F,A,10)
  C={canonfamily(I,s)for s in R}
  assert len(R)==[776,1440,756,888,792,713,756,888,728,732][j] and C<=KEYS
  covered|=C;print(j,len(R),len(C),nc,flush=True)
 if step==1:assert covered==KEYS
 print('coverage PASS',st,step,len(covered))
