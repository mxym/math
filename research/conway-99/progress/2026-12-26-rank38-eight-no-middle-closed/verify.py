"""Exact rational station and ordered-edge certificate replay for rank-38 N=8. Python 3.9+, standard library."""
import itertools as I
from fractions import Fraction as Q
from collections import defaultdict
def dot(a,b):return sum(x*y for x,y in zip(a,b))
import sys,json,zlib,base64,math
def gram(key):
 if key in ('K2Oct','K2L3'):
  def edge(i,j):
   if i<2 or j<2:return i<2 and j<2
   if key=='K2Oct':return i//2!=j//2
   return (i-2)//3==(j-2)//3 or (i-2)%3==(j-2)%3
  return [[23 if i==j else 9 if edge(i,j) else -5 for j in range(8)]for i in range(8)]
 G=[[23 if i==j else 0 for j in range(8)]for i in range(8)]
 for c,(i,j)in zip(key,[(a,b)for a in range(8)for b in range(a)]):G[i][j]=G[j][i]=[-5,2,9][int(c)]
 return G
def inv(M):
 n=len(M);T=[[Q(v)for v in r]+[Q(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  p=next((j for j in range(i,n)if T[j][i]),None)
  if p is None:return None
  T[i],T[p]=T[p],T[i];f=T[i][i];T[i]=[v/f for v in T[i]]
  for j in range(n):
   if j!=i:
    c=T[j][i];T[j]=[x-c*y for x,y in zip(T[j],T[i])]
 return [row[n:]for row in T]
def make(key):
 G=gram(key);D=[[(9*x-11)//7 for x in row]for row in G]
 B=[]
 for i in range(8):
  S=B+[i]
  if inv([[D[j][k]for k in S]for j in S])is not None:B=S
 V=inv([[D[j][k]for k in B]for j in B]);den=math.lcm(*(z.denominator for row in V for z in row));P=[[int(x*den)for x in row]for row in V]
 Z=[];h=[];a=[];r=[]
 for w in I.product([-1,0,1],repeat=8):
  if any((G[i][j]==9 and w[i]*w[j]==-1)or(G[i][j]==-5 and w[i]==w[j]==1)for i,j in I.combinations(range(8),2)):continue
  m=[1+9*w[i]for i in B];p=[dot(row,m)for row in P];res=28*den-dot(m,p)
  if res<0 or any(dot([D[i][j]for j in B],p)!=den*(1+9*w[i])for i in range(8)):continue
  Z.append(w);h.append(m);a.append(p);r.append(res)
 adj={(i,j)for i,u in enumerate(Z)for j,v in enumerate(Z)if not any(x==y==1 for x,y in zip(u,v)) and (-8*den-dot(h[i],a[j]))**2<=r[i]*r[j]}
 perms=[p for p in I.permutations(range(8))if all(G[p[i]][p[j]]==G[i][j]for i,j in I.combinations(range(8),2))]
 index={v:i for i,v in enumerate(Z)}
 A=[tuple(index[tuple(v[i]for i in p)]for v in Z)for p in perms]
 OR=[];rep={}
 for i in range(len(Z)):
  if i not in rep:
   o=sorted({a[i]for a in A});t=len(OR);OR.append(o);rep.update((v,t)for v in o)
 C=len(OR);E=[];edges={};by=[[]for t in OR]
 for t,o in enumerate(OR):
  u=o[0]
  for v in range(len(Z)):
   if (u,v) not in adj or (u,v)in edges:continue
   orb=set((a[u],a[v])for a in A);j=len(E);E.append((u,v,sorted(w for x,w in orb if x==u)));edges.update({z:j for z in orb});by[t].append(j)
 K=len(E)
 bb=[0,1,2,3,4,5,6,7,8,30] if key=='0200202220220202022200222020' else [0,1,2,3,4,8,30]
 bins=list(zip([0]+[1+y for y in bb[:-1]],bb));dist=[(t,max(l,9 if 1 in Z[o[0]]else 0),h)for t,o in enumerate(OR)for l,h in bins if h>=(9 if 1 in Z[o[0]]else 0)]
 n=len(dist);bg=[[]for o in OR];am={};nvar=2*n
 for g,(t,_,_)in enumerate(dist):bg[t].append(g)
 for g,(t,_,_)in enumerate(dist):
  for j in by[t]:
   for f in bg[rep[E[j][1]]]:am[g,j,f]=nvar;nvar+=3
 def ave(x):
  v=list(x);return Q(sum(v),len(v))
 def cb(g,F,w=0,cost=None):
  t=dist[g][0];a={}
  for j in by[t]:
   v=ave(F(Z[i])for i in E[j][2])
   for f in bg[rep[E[j][1]]]:a[am[g,j,f]+w]=v*(cost(f)if cost else 1)
  return a
 def cnt(F):return {g:ave(F(Z[i])for i in OR[t]) for g,(t,_,_)in enumerate(dist)}
 def add(*ds):
  r=defaultdict(Q)
  for d,z in ds:
   for i,x in d.items():r[i]+=x*z
  return r
 eq=[];le=[]
 def put(rows,D,b):rows.append((D,Q(b)))
 put(eq,{g:1 for g in range(n)},99)
 for i in range(8):
  put(eq,cnt(lambda v:v[i]==1),6);put(eq,cnt(lambda v:v[i]==-1),17)
  for j in range(i):
   put(eq,cnt(lambda v:v[i]*v[j]),G[i][j])
   if G[i][j]==-5:put(le,cnt(lambda v:v[i]==v[j]==-1),1)
   if G[i][j]==2:put(le,cnt(lambda v:v[i]==v[j]==1),2)
 for (g,j,f),a in am.items():
  u,v,_=E[j];b=am[f,edges[v,u],g]
  if a<b:
   for d in range(3):put(eq,{a+d:1,b+d:-1},0)
  put(le,{a+1:1,a:-min(20,dist[g][2],dist[f][2])},0)
  put(le,{a:4,a+1:-1,a+2:-1},0)
 for g,(t,l,h) in enumerate(dist):
  U=Z[OR[t][0]];put(le,{n+g:-1,g:l},0);put(le,{n+g:1,g:-h},0)
  put(eq,add((cb(g,lambda v:1),1),({g:-14},1)),0)
  put(eq,add((cb(g,lambda v:1,1),1),({n+g:-4},1)),0)
  put(le,add((cb(g,lambda v:1,0,lambda f:dist[f][1]),2),({n+g:3,g:-338},1)),0)
  for i in range(8):
   put(eq,add((cb(g,lambda v:v[i]),1),({g:2+4*U[i]},1)),0)
   if U[i]==-1:
    put(le,add((cb(g,lambda v:v[i]==-1),1),({g:-1},1)),0)
    put(le,add((cb(g,lambda v:v[i]==1,1),1),({n+g:-2},1),(cb(g,lambda v:v[i]==-1),-20)),0)
   if U[i]==1:put(le,add((cb(g,lambda v:v[i]==-1,1),-1),({g:25,n+g:1},1)),0)
 put(eq,{a:sum(x==y==-1 for x,y in zip(Z[E[j][0]],Z[E[j][1]]))for(g,j,f),a in am.items()},16)
 put(le,{a+2:sum(x==1 and y==-1 for x,y in zip(Z[E[j][0]],Z[E[j][1]]))for(g,j,f),a in am.items()},64)
 obj=[int(n<=j<2*n)for j in range(nvar)]
 cap=[99]*n+[6930]*n+[z for _ in am for z in (1386,27720,5544)]
 return len(Z),nvar,obj,cap,eq,le
def replay(key,data):
 N,n,obj,cap,eq,le=make(key);W=[Q(0)]*n;rhs=Q(0);H,L=json.loads(zlib.decompress(base64.b64decode(data)))
 for rows,price,isle in [(eq,H,False),(le,L,True)]:
  for i,v in price.items():
   q=Q(v,10**10);assert not isle or q<=0
   a,b=rows[int(i)];rhs+=q*b
   for j,t in a.items():W[j]+=q*t
 loss=sum(max(Q(0),x-y)*u for x,y,u in zip(W,obj,cap))
 target=338 if key=='0200202220220202022200222020'else 322
 assert rhs-loss>target,(key,float(rhs),float(loss))
 print('PASS',key,N,'words',n,'columns, total physical deficit >',target,'rounding correction below',(int(loss*10**6)+1),'millionths',flush=True)
if __name__=='__main__':
 import pathlib
 for k in ['0200202220220202022200222020','0102022210220200222201220120','0202122120022222202222221100']:
  replay(k,pathlib.Path(__file__).with_name('dual-'+k+'.b64').read_text().strip())
