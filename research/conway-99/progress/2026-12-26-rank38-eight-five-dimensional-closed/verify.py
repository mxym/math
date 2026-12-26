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
 K=len(E); n=2*C+3*K
 
 def ii(j,w=0):return 2*C+w*K+j
 def ave(seq):
  seq=list(seq);return Q(sum(seq),len(seq))
 def cnt(F):return {t:ave(F(Z[i])for i in o)for t,o in enumerate(OR)}
 def inc(t,F,w=0):return {ii(j,w):ave(F(Z[i])for i in E[j][2])for j in by[t]}
 def plus(*ds):
  r=defaultdict(Q)
  for d,z in ds:
   for k,v in d.items():r[k]+=v*z
  return dict(r)
 eq=[];le=[]
 def add(rows,a,b,name):rows.append((a,Q(b),name))
 add(eq,{t:1 for t in range(C)},99,'vertices')
 for i in range(8):
  add(eq,cnt(lambda v:v[i]==1),6,'positive');add(eq,cnt(lambda v:v[i]==-1),17,'negative')
  for j in range(i):
   g=G[i][j]
   add(eq,cnt(lambda x:x[i]*x[j]),g,'Gram')
   if g==-5:add(le,cnt(lambda x:x[i]==x[j]==-1),1,'low common negative')
   if g==2:add(le,cnt(lambda x:x[i]==x[j]==1),2,'middle common positive')
 for j,(u,v,sub)in enumerate(E):
  w=edges[v,u]
  if w>j:
   for a in range(3):add(eq,{ii(j,a):1,ii(w,a):-1},0,'reverse')
  add(le,{ii(j,1):1,ii(j):-20},0,'deficit <=20')
  add(le,{ii(j):4,ii(j,1):-1,ii(j,2):-1},0,'shortfall below four')
 for t,o in enumerate(OR):
  u=Z[o[0]]
  add(eq,plus((inc(t,lambda x:1),1),({t:-14},1)),0,'degree')
  add(eq,plus((inc(t,lambda x:1,1),1),({C+t:-4},1)),0,'deficit degree')
  add(le,{C+t:1,t:-70},0,'trivial root deficit') # nonnegative physical coverage
  if 1 in u:add(le,{t:11,C+t:-1},0,'integer positive deficit eleven')
  for i in range(8):
   add(eq,plus((inc(t,lambda x:x[i]),1),({t:2+4*u[i]},1)),0,'one-neighbor moment')
   if u[i]==-1:add(le,plus((inc(t,lambda x:x[i]==-1),1),({t:-1},1)),0,'matching at a negative')
   if u[i]==1:add(le,plus((inc(t,lambda x:x[i]==-1,1),3),({C+t:-8,t:-20},1)),0,'six tip cap')
   if u[i]==1:add(le,plus((inc(t,lambda x:x[i]==-1,1),-1),({t:25,C+t:1},1)),0,'separating positive pair')
 add(le,{},0,'placeholder')
 # Number of ordered negative-negative incidences, summed over eight fields
 add(eq,{ii(j):sum(a==b==-1 for a,b in zip(Z[u],Z[v]))for j,(u,v,_)in enumerate(E)},16,'eight single negative edges')
 # Exceptions to epsilon >=4 on directed positive->negative edges
 add(le,{ii(j,2):sum(a==1 and b==-1 for a,b in zip(Z[u],Z[v]))for j,(u,v,_)in enumerate(E)},64,'total shortfall')
 add(le,{ii(j,1):-max(0,sum(x*y==-1 for x,y in zip(Z[u],Z[v]))-2) for j,(u,v,_)in enumerate(E)},-240,'two-wing excess')
 add(le,{ii(j,1):-sum(x*y==-1 for x,y in zip(Z[u],Z[v]))+Q(sum(x==1 for x in Z[u])+sum(x==1 for x in Z[v]),4) for j,(u,v,_)in enumerate(E)},-2400,'two-wing price')
 objective=[int(C<=j<2*C)for j in range(n)]
 bounds=[99]*C+[6930]*C+[1386]*K+[27720]*K+[5544]*K
 return (len(Z),C,K,n),objective,bounds,eq,le
 def dense(a):return [a.get(i,0)for i in range(n)]
 
def replay(key,cert):
 (N,C,K,n),obj,cap,eq,le=make(key)
 H,L=json.loads(zlib.decompress(base64.b64decode(cert)));lhs=[Q(0)]*n;rhs=Q(0)
 for rows,mult,isle in [(eq,H,False),(le,L,True)]:
  for i,x in mult.items():
   price=Q(x,10**9);a,b,_=rows[int(i)];assert (not isle)or price<=0;rhs+=price*b
   for j,v in a.items():lhs[j]+=price*v
 # Coordinates of an actual graph are bounded separately; budget any positive rounding excess on the left.
 loss=sum(max(Q(0),x-y)*z for x,y,z in zip(lhs,obj,cap))
 lower=rhs-loss
 target=338
 assert lower>target,(key,lower,float(lower),float(rhs),float(loss))
 print('PASS',key,N,'site words',n,'columns, total deficit >',target,'(exact rounding budget',int(loss*10**6)+1,'millionths)',flush=True)
if __name__=='__main__':
 import pathlib
 for key,cert in json.loads(pathlib.Path(__file__).with_name('duals.json').read_text()).items():replay(key,cert)
