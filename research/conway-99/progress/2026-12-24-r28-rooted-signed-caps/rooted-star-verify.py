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
 T=set(tuple(L)for L in combinations(neigh,3)if all(ok(i,j)for i,j in combinations(L,2))and cap((0,)+L))
 out=[];tot=len(T)
 while T:
  a=min(T);out.append((0,)+a);T.remove(a);q=[a]
  while q:
   a=q.pop()
   for P in gens:
    w=tuple(sorted(P[i]for i in a))
    if w in T:T.remove(w);q.append(w)
 return I,G,ok,F,out,tot
def starmax(I,G,ok,F,A):
 c=Counter(k for i in A for k in F[i]);sat={k for k,n in c.items()if n>=2};used=set(c)
 K=[i for i,s in enumerate(I)if all(ok(i,j)for j in A)and not sat&F[i]]
 K=list(A)+K
 U=[[G[i][j]%7 if i==j or (ok(i,j)and (i in A or j in A or not (used&F[i]&F[j])))else -1 for j in K]for i in K]
 res=Counter()
 def val(B,R,K):
  # B a regular seed, R required candidates; all lists pairwise filtered as necessary.
  B=list(B);K=list(K);R=list(R);b=len(B)
  if b>=4:
   D=det([[U[i][j]for j in B]for i in B]); assert D
   S=prodG(U,B,R+K)
   if b==4:v=c2(S,D)
   elif b==5:
    d=1 if D in(1,2,4)else 3;O=[(i,t)for i,row in enumerate(S)for t in range(7)if d*t*t%7==row[i]];A=[0]*len(O)
    for m,(i,t)in enumerate(O):
     for n,(j,s)in enumerate(O[:m]):
      if i!=j and d*t*s%7==S[i][j]:A[m]|=1<<n;A[n]|=1<<m
    v=len(clq(A)[0])
   res[b+v]+=1;return
  I=R+K; S=prodG(U,B,I)
  n=len(I);j0=len(R)
  # Required singleton/pair pivot whenever possible.
  for i in range(j0):
   if S[i][i]:return val(B+[I[i]],[x for x in R if x!=I[i]],K)
  for i,j in combinations(range(j0),2):
   if S[i][j]:return val(B+[I[i],I[j]],[x for x in R if x not in [I[i],I[j]]],K)
  V=list(range(j0,n))
  # All residual products within R zero; try first used optional point pairing nontrivially against each forced point.
  for i in range(j0):
   for j in V:
    if S[i][j]>0:
     val(B+[I[i],I[j]],[x for x in R if x!=I[i]],[I[t]for t in V if t!=j and (t>j or S[i][t]==0)and S[j][t]>=0])
   V=[j for j in V if S[i][j]==0]
  # Remaining optional all orthogonal to required rows, including possible nonzero isotropics.
  for j in V:
   if S[j][j]:
    val(B+[I[j]],R,[I[t]for t in V if t!=j and (t>j or S[t][t]==0)and S[j][t]>=0])
  V=[i for i in V if S[i][i]==0]
  for i,j in combinations(V,2):
   if S[i][j]>0:val(B+[I[i],I[j]],R,[I[t]for t in V if t!=i and t!=j and S[i][t]>=0 and S[j][t]>=0])
  adj=[sum(1<<t for t,y in enumerate(V)if t!=k and S[x][y]==0)for k,x in enumerate(V)]
  res[b+j0+len(clq(adj)[0])]+=1
 # Every mandatory star begins with the (regular) central norm-20 line and a product-4 neighbor.
 assert det([r[:2]for r in U[:2]])!=0
 val([0,1],[2,3],list(range(4,len(K))))
 return len(K)-4,res
if __name__=='__main__':
 import sys
 I,G,ok,F,L,n=starcores();print('cores',len(L),n,flush=True)
 assert len(L)==37 and n==19920
 st,step=map(int,sys.argv[1:3])
 R=Counter();MX=Counter()
 for z,A in enumerate(L):
  if z%step!=st:continue
  k,h=starmax(I,G,ok,F,A); m=max(h); assert m<=10; MX[m]+=1;R.update(h)
  print(z,A,k,m,sum(h.values()),flush=True)
 print('FINAL',st,step,sorted(MX.items()),sorted(R.items()),flush=True)
