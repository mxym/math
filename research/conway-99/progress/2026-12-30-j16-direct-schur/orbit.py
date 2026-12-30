from pathlib import Path
from collections import defaultdict
import json,runpy,sys
def dot(a,b):return sum(int(p)*int(q)for p,q in zip(a,b))
def loadgraph(g,m,n,NW):
    B,L,U=zip(*(map(int,s.split(':'))for s in m.split()));B=list(B)
    H,B1,_,Y,V,E,D=NW(g,B,n);assert B1==B
    h=[[9*(b>>j&1)-2 for j in range(n)]for b in B]
    return H,B,L,U,Y,V,E,D,h
def group(H,B,L,U,perms,k):
 n=len(H);ix={b:i for i,b in enumerate(B)};parent=list(range(len(B)))
 def root(a):
  while a!=parent[a]:parent[a]=parent[parent[a]];a=parent[a]
  return a
 for p in perms:
  assert sorted(p)==list(range(n)) and all(H[p[i]][p[j]]==H[i][j]for i in range(n)for j in range(n))
  for i,b in enumerate(B):
   bt=sum(1<<p[j]for j in range(n)if b>>j&1);t=ix[bt];assert L[i]==L[t] and U[i]==U[t] and (i!=k or t==k)
   i0,t0=root(i),root(t)
   if i0!=t0:parent[t0]=i0
 return [root(i)for i in range(len(B))]
def check(G,k,proof,mc):
 H,B,L,U,Y,V,E,D,h=G;n=len(H);rows=proof
 var=[];h0=H
 if k is None:var=[(i,0,U[i])for i in range(len(B))]
 else:
  h0=[r+[s]for r,s in zip(H,h[k])]+[h[k]+[28]];dif=28*D-E[k];assert dif>=0
  for i,b in enumerate(B):
   v=dot(Y[i],V[k])
   for a in (0,1):
    if a and b&B[k]:continue
    mx=U[i]-int(i==k);w=(1-9*a)*D-v
    if dif:
     q=E[i]*dif+w*w
     if q>28*D*dif:continue
     if q>D*dif:mx=min(mx,27*D*dif//(q-D*dif))
    elif w:continue
    if mx>0:var.append((i,a,mx))
 cv=[0]*len(var);rhs=0
 for tag,p in rows:
  assert type(p)==int and p and isinstance(tag,list)
  typ=tag[0]
  if typ in ('s','a'):
   m=tag[1];st=[j for j in range(n)if m>>j&1];assert m==sum(1<<j for j in st);cnt=len(st);hk=int(k is not None and (B[k]&m)==m)
   if typ=='a':
    assert k is not None and cnt<2;t=14 if not cnt else 4*(1-hk);s=1
   else:
    s=tag[2];assert s in(-1,1)
    if cnt<3:assert s==1;t=(99 if not cnt else 22 if cnt==1 else 1 if H[st[0]][st[1]]==-5 else 8)-hk
    else:
     assert cnt==3 and p>0;big=all(H[st[j]][st[i]]==4 for j in range(3)for i in range(j));assert big or s==1;t=(4 if big else 1)-hk if s==1 else hk-3
   for j,(i,a,c)in enumerate(var):
    if B[i]&m==m and (typ!='a'or a):cv[j]+=p*s
  elif typ=='mu':
   _,j0,s=tag;assert k is not None and p>0 and 0<=j0<len(B) and s in(-1,1)
   t=U[j0]-int(k==j0)if s==1 else int(k==j0)-L[j0]
   for j,(i,a,c)in enumerate(var):
    if i==j0:cv[j]+=p*s
  elif typ=='cap':
   _,j0,a0,s=tag;assert p>0 and s in(-1,1)
   it=next(j for j,(i,a,c)in enumerate(var)if i==j0 and a==a0);assert k is None or s==1
   t=var[it][2]if s==1 else -L[j0];cv[it]+=p*s
  else:
   assert typ=='cov'and p>0;_,a,z=tag;assert 0<=a<n and len(z)==len(h0)and all(type(w)==int for w in z)
   gap=dot(z,[dot(r,z)for r in h0]);t=27*gap+dot(h0[a],z)**2
   if k is not None and B[k]>>a&1:t-=dot(h0[-1],z)**2
   for j,(i,adj,c)in enumerate(var):
    if B[i]>>a&1:cv[j]+=p*dot(h[i]+([]if k is None else[1-9*adj]),z)**2
  rhs+=p*t
 agg=defaultdict(int)
 for (i,a,c),v in zip(var,cv):agg[mc[i],a]+=v
 assert min(agg.values())>=0 and rhs<0,(min(agg.values()),rhs)
 return len(rows),-rhs,len(var),len(agg)
