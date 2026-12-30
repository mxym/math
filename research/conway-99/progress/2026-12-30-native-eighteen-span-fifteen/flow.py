from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from math import gcd
from functools import reduce
def group(n,maps):
 a=list(range(n))
 def root(i):
  while a[i]!=i:a[i]=a[a[i]];i=a[i]
  return i
 for p in maps:
  assert sorted(p)==list(range(n))
  for i,j in enumerate(p):
   h=root(i);k=root(j)
   if h!=k:a[k]=h
 ix={};return [ix.setdefault(root(i),len(ix))for i in range(n)]
def populations(G):
 H,B,lo,hi,*_=G;n=len(H);assert len(B)==70 and n==18;I=[(i,j)for i,j in combinations(range(n),2)if H[i][j]==-5]
 fixed=set()
 for i,j in I:
  S=[k for k,b in enumerate(B)if b>>i&b>>j&1];assert len(S)==1;fixed.add(S[0])
 assert len(I)==81 and len(fixed)==39
 E=sorted(set(range(len(B)))-fixed);rows=[]
 for m in [0]+[1<<i for i in range(n)]+[(1<<i)|(1<<j)for i,j in combinations(range(n),2)]:
  S=[i for i in range(n)if m>>i&1];t=99 if not S else 22 if len(S)==1 else 1 if H[S[0]][S[1]]<0 else 8
  rows.append([F(int(B[j]&m==m))for j in E]+[F(t-sum(B[j]&m==m for j in fixed))])
 piv=[];ii=0
 for j in range(len(E)):
  k=next((k for k in range(ii,len(rows))if rows[k][j]),None)
  if k is None:continue
  rows[ii],rows[k]=rows[k],rows[ii];d=rows[ii][j];rows[ii]=[x/d for x in rows[ii]]
  for k in range(len(rows)):
   if k!=ii and rows[k][j]:
    d=rows[k][j];rows[k]=[x-d*y for x,y in zip(rows[k],rows[ii])]
  piv.append(j);ii+=1
 assert ii==30 and all(not any(r)for r in rows[ii:]);j0,=set(range(len(E)))-set(piv);sol={}
 for v in range(lo[E[j0]],hi[E[j0]]+1):
  x=[F(0)]*len(E);x[j0]=v
  for j,row in zip(piv,rows):x[j]=row[-1]-v*row[j0]
  q=[1]*len(B)
  for j,t in zip(E,x):
   if t.denominator!=1:break
   q[j]=int(t)
  else:
   if all(a<=v<=b for a,v,b in zip(lo,q,hi)):sol[v]=q
 assert set(sol)=={1,2,3};return sol
def check(G,VV,proof):
 H,B,lower,upper,Y,V,E,D,_=G;n=len(H);dot=lambda x,y:sum(a*b for a,b in zip(x,y));sol=populations(G);stats=[]
 for key,q in sol.items():
  K=[j for j,u in enumerate(q)if u];r=len(K);edges=list(combinations_with_replacement(K,2));ix={e:i for i,e in enumerate(edges)};kix={v:i for i,v in enumerate(K)}
  perm=[]
  for p in VV:
   if all(q[p[i]]==q[i]for i in range(len(B))):perm.append([ix[tuple(sorted((p[i],p[j])))]for i,j in edges])
  cl=group(len(edges),perm);nc=max(cl)+1;rep=[cl.index(z)for z in range(nc)]
  L=[0]*len(edges);U=[9999]*len(edges);Q=[];rhs=[]
  for i in K:
   dd=28*D-E[i];assert dd>=0
   for j in K:
    z=q[j]-(i==j);hi=[];s=dot(Y[j],V[i])
    for a in [0,1]:
     m=z;de=(1-9*a)*D-s
     if a and B[i]&B[j]:m=0
     elif dd:
      v=E[j]*dd+de*de
      if v>28*D*dd:m=0
      elif v>D*dd:m=min(m,27*D*dd//(v-D*dd))
     elif de:m=0
     hi.append(m)
    p=ix[tuple(sorted((i,j)))];L[p]=max(L[p],q[i]*(z-hi[0]));U[p]=min(U[p],q[i]*hi[1])
   for z in range(-1,n):
    I=[ix[tuple(sorted((i,j)))]for j in K if z<0 or B[j]>>z&1];Q.append([(t,1)for t in I]);rhs.append(q[i]*(14 if z<0 else 4*(1-(B[i]>>z&1))))
  assert all(L[i]<=U[i] and L[i]==L[rep[cl[i]]]and U[i]==U[rep[cl[i]]]for i in range(len(edges)))
  Q.insert(0,[(i,1 if a==b else 2)for i,(a,b)in enumerate(edges)]);rhs.insert(0,1386)
  cuts,wt=proof[str(key)];RR=[];bb=[]
  for h,v in cuts:
   assert h in (0,1)and len(v)==r and all(type(u)==int for u in v);u=dict(zip(K,v))
   # Apply floor/gcd to the actual integral edge variables BEFORE taking any orbit average.
   mu=-9*D if h==0 else 11;l=[-mu*u[i]*u[j]*(1+(i!=j))for i,j in edges];a=sum(q[i]*u[i]for i in K);b=sum(q[i]*u[i]**2 for i in K)
   bound=D*(27*b+a*a)-sum(q[i]*u[i]*q[j]*u[j]*dot(Y[i],V[j])for i in K for j in K)if h==0 else 44*b-2*a*a
   gg=max(1,reduce(gcd,l));RR.append([x//gg for x in l]);bb.append(bound//gg)
  final=[0]*nc;v=0;neq=len(Q);seen=set()
  for j,c in wt:
   assert type(c)==int and c>0 and j not in seen and 0<=j<2*neq+2*nc+len(RR);seen.add(j)
   if j<2*neq:
    z=j%neq;m=c if j<neq else -c;v+=m*rhs[z]
    for p,t in Q[z]:final[cl[p]]+=m*t
   elif j<2*neq+2*nc:
    z=j-2*neq;sg=1 if z<nc else -1;z%=nc;v+=c*(U[rep[z]]if sg==1 else -L[rep[z]]);final[z]+=c*sg
   else:
    z=j-2*neq-2*nc;v+=c*bb[z]
    for p,t in enumerate(RR[z]):final[cl[p]]+=c*t
  assert min(final)>=0 and v<0;stats.append((len(wt),-v,len(edges),nc));print('PASS unique-81-cover population',key,'orbits/terms/gap',nc,len(wt),-v,flush=True)
 return stats
