"""Physical role rows and exact compatibility for the thirty singleton classes."""
from itertools import combinations
from math import lcm
V=[0]+[1<<i for i in range(6)]+[(1<<i)|(1<<j)for i,j in combinations(range(6),2)]
edges=list(combinations(range(6),2))
def roleclasses(S,every=False):
 g,e,D,Y,C=S; assert len(g)==18 and set(e)==set(V)
 sizes=[1]*18+[e[r]for r in V]
 assert sorted(sizes)==[1]*30+[2]*3+[4]*6+[39]
 coord=[tuple((m>>j)&1 for j in range(18)) for m in g]
 def pool(r,m,tip):
  may=[D[u]for u in V];lo=[0]*len(V);hi=[e[u]for u in V]
  A=[2-((m>>j)&1)-(g[j]&m).bit_count() for j in range(18)]
  if tip is not None:A[tip]=14-m.bit_count()
  if tip is not None and tip<6:
   N=tuple(e[u]*((u>>tip)&1)for u in V);return {tuple(coord[tip])+N}
  bs=list(A[:6]);M=tuple((m>>j)&1 for j in range(18));co=C(r)if tip is None else Y[tip]
  zero=sum(1<<j for j in range(18)if A[j]<=0)
  if tip is None:
   may=[[v for v in ll if (m&v).bit_count()<=1 and not (zero&v)]for ll in may]
   hi[V.index(r)]-=1
   for j,ll in enumerate(may):
    if not ll:hi[j]=0
  else:
   for j,ll in enumerate(may):
    a=[(v>>tip)&1 for v in ll];lo[j]=sizes[18+j]*min(a);hi[j]=sizes[18+j]*max(a)
  for j in range(7,len(V)):hi[j]=min(1,hi[j])
  low=[];up=[]
  for j,ll in enumerate(may):
   if not ll:low.append(0);up.append(0);continue
   a,b=ll[0],0
   for h in ll:a&=h;b|=h
   low.append(a);up.append(b)
  if tip is None and not every and e[r]!=1:return set()
  need=[-4*co[k]-6-sum(Y[j][k]for j in range(18)if M[j])for k in range(2)]
  yy=[C(uu)for uu in V];result=set();flags=[0]*len(V)
  def rec(k,d):
   if k<len(edges):
    u,v=edges[k]
    if lo[7+k]==0:
     flags[7+k]=0;rec(k+1,d)
    if bs[u]>0 and bs[v]>0 and hi[7+k]:
     flags[7+k]=1;bs[u]-=1;bs[v]-=1;rec(k+1,d+1);bs[u]+=1;bs[v]+=1
    return
   flags[1:7]=bs
   flags[0]=14-m.bit_count()-d-sum(bs)
   if any(x<a or x>b for x,a,b in zip(flags,lo,hi)):return
   if any(sum(n*uv[k]for n,uv in zip(flags,yy))!=need[k]for k in range(2)):return
   for j,b in enumerate(A):
    if tip==j:continue
    if sum(t for t,v in zip(flags,low)if v>>j&1)>b or sum(t for t,v in zip(flags,up)if v>>j&1)<b:return
   result.add(M+tuple(flags))
  rec(0,0);return result
 pools=[pool(None,g[i],i)for i in range(18)]
 for r in V:
  out=set()
  if every or e[r]==1:
   for m in D[r]:out.update(pool(r,m,None))
  pools.append(out)
 return sizes,pools
def verify30(S):
 sz,raw=roleclasses(S);one=[i for i,a in enumerate(sz)if a==1];oth=[i for i,a in enumerate(sz)if a>1]
 dom=[];P=[];F=[];home=[]
 for h,i in enumerate(one):
  row=[]
  for q in sorted(raw[i]):
   row.append(len(P));p=sum(q[a]<<k for k,a in enumerate(one));P.append(p)
   F.append(tuple(q[a]for a in oth));home.append(h)
  dom.append(sum(1<<x for x in row))
 al=[0]*len(P);ss=[sz[z]for z in oth]
 for a,b in combinations(range(len(P)),2):
  i,j=home[a],home[b]
  if i==j:continue
  e=P[a]>>j&1
  if e!=P[b]>>i&1:continue
  left=2-e-(P[a]&P[b]).bit_count()
  if left<sum(max(0,x+y-s)for x,y,s in zip(F[a],F[b],ss)) or left>sum(min(x,y)for x,y in zip(F[a],F[b])):continue
  al[a]|=1<<b;al[b]|=1<<a
 def it(x):
  while x:
   b=x&-x;yield b.bit_length()-1;x-=b
 nodes=0
 def search(z):
  nonlocal nodes;nodes+=1
  changed=True
  while changed:
   changed=False
   for i,m in enumerate(z):
    for a in it(m):
     if not all(i==j or al[a]&d for j,d in enumerate(z)):
      z[i]&=~(1<<a);changed=True
    if not z[i]:return False
  rem=[j for j,m in enumerate(z)if m.bit_count()>1]
  if not rem:return True
  j=min(rem,key=lambda j:(z[j].bit_count(),j))
  for a in it(z[j]):
   q=z[:];q[j]=1<<a
   if search(q):return True
  return False
 ok=search(dom);return ok,nodes
