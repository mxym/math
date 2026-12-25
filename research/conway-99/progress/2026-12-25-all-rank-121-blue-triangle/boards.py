from itertools import product,permutations,combinations,combinations_with_replacement as cwr
from collections import Counter
pc=int.bit_count
bits=lambda s:sum(1<<i for i in s)
def grades():
 ans=[]
 for k in range(3,9):
  types=[]
  for a in range(5):
   b=k-a
   for e in range(max(0,k-4),min(a,b)+1):
    A=bits(range(a));B=bits([*range(e),*range(a,a+b-e)])
    if any(pc( B&~(1<<j))>2 for j in range(4)if A>>j&1):continue
    if any(pc((15^A)&~(1<<j))>2 for j in range(4)if not(B>>j&1)):continue
    types.append((a,b,e,A,B))
  for m in cwr(types,3):
   aa=sum(i[0]for i in m);bb=sum(i[1]for i in m);lp=8+bb-k;ln=aa-k-3
   if lp<8 or ln<0 or any(a[1]+b[1]<4 for a,b in combinations(m,2)):continue
   ans.append((k,m,lp,ln))
 return ans
def profiles():
 old=[(i,None)for i in range(4)];old2=[(None,j)for j in range(4)];mix=[(None,None)]+list(product(range(4),repeat=2))
 for sel,delta in ((old,1),(old2,-1),(mix,0)):
  for a in product(sel,repeat=3):yield delta,a
def make(data):
 k,types,lp,ln=data;U=[];B=[];R={};rows=[];cols=[];vs=[];n=0
 def row(key,tar,u=False):R[key]=len(B);B.append(tar);U.append(u)
 def col(d):
  nonlocal n
  for key,q in d.items():
   if q:rows.append(R[key]);cols.append(n);vs.append(int(q))
  n+=1
 K=range(24);L=list(combinations(K,2));F=[];I=[]
 for g,(_,_,_,A,H)in enumerate(types):
  for side,j in product((0,1),range(4)):
   if not side:
    z=[(int(A>>j&1) if i==g else -int(not(A>>j&1)))for i in range(3)]
   else:z=[(-int(H>>j&1) if i==g else int(not(H>>j&1)))for i in range(3)]
   F.append(z);I.append((g,side,j))
 row('p',lp);row('n',ln);row('bal',0);row('NNp',2*(ln*(ln-1)//2),True)
 for i in range(3):row(('e',i),1,True)
 for x,y in combinations(range(3),2):
  for sq in range(2):row(('matching',x,y,sq),1)
 def cen(u):return [8*I[u][0]+4*(1-I[u][1])+j for j in range(4)if j!=I[u][2]]
 for v in K:
  neigh=cen(v)
  for j in range(3):
   z=F[v][j];row(('val',v,j),2-4*z-sum(F[t][j]for t in neigh))
   if z:row(('nv',v,j),(2 if z==1 else 1)-sum(F[t][j]==-1 for t in neigh),z==-1)
 for i in K:
  # Vertex outside a prescribed cube can have <=1 per sign, and fixed actual cube-to-cube matching.
  row(('ext',i),9,True)
  # common positive p edge-weight: number of (common negative,core station) two-walks through p.
  row(('nz',i),2*ln,True)
 for i,j in L:
  x,s,a=I[i];y,t,b=I[j]
  if x==y:cap=(1+int(a==b)if s!=t else 0)
  else:cap=2
  row(('pair',i,j),cap,True)
 for tag in ('p','n'):
  for delta,ss in profiles():
   ls=[8*i+4*h+a for i,pair in enumerate(ss)for h,a in enumerate(pair)if a is not None]
   neg=[sum(F[x][j]<0 for x in ls)for j in range(3)];pos=[sum(F[x][j]>0 for x in ls)for j in range(3)]
   if tag=='p':
    if any(pos) or len(set(neg))!=1:continue
    number=2-neg[0]
    if not 0<=number<=ln:continue
   else:
    if any(sum(x<0 for x in F[t])>=2 for t in ls)or max(neg)>1:continue
    nn=[6+zz-z for zz,z in zip(neg,pos)]
    if len(set(nn))!=1:continue
    number=nn[0]
    if not 0<=number<=lp:continue
   d={tag:1,'bal':number*(1 if tag=='p'else-1)}
   if tag=='p':d['NNp']=number*(number-1)//2
   else:
    for j,v in enumerate(neg):d['e',j]=v
   for i in ls:
    for j in range(3):
     d['val',i,j]=1 if tag=='p'else -1
     if tag=='n'and F[i][j]:d['nv',i,j]=1
    d['ext',i]=1
    if tag=='p':d['nz',i]=number
   for i,j in combinations(sorted(ls),2):d['pair',i,j]=1
   col(d)
 for x,y in combinations(range(3),2):
  for side in range(2):
   for perm in permutations(range(4)):
    pairs=[(8*x+4*side+l,8*y+4*side+perm[l])for l in range(4)]
    if any(any(F[u][k]==F[v][k]==1 for k in range(3))or sum(F[u][k]==F[v][k]==-1 for k in range(3))>1 for u,v in pairs):continue
    d={('matching',x,y,side):1}
    def add(key,v=1):d[key]=d.get(key,0)+v
    for u,v in pairs:
     add(('pair',u,v))
     for m in cen(u):add(('pair',*sorted((m,v))))
     for m in cen(v):add(('pair',*sorted((m,u))))
     for j in range(3):
      if F[u][j]==F[v][j]==-1:add(('e',j))
      for a,b in((u,v),(v,u)):
       add(('val',a,j),F[b][j])
       if F[a][j] and F[b][j]==-1:add(('nv',a,j))
    col(d)
 cs=[[]for _ in range(n)]
 for i,j,v in zip(rows,cols,vs):cs[j].append((i,v))
 return cs,B,U
