from fields import *
from collections import Counter
def domains():
 D=[]
 for R in ((10,10,10),(10,10,11),(10,11,11),(11,11,11)):
  for M in pops(R):
   perm=[tuple(cells.index(tuple(q[i]for i in z))for q in cells)for z in permutations(range(3))if tuple(R[P.index(tuple(sorted((z[i],z[j]))))]for i,j in P)==R]
   if not any([M[k]for k in p]<M for p in perm):D.append((R,M))
 return D
def ends(M):
 seq=tuple(i for i in range(8,15)for _ in range(M[i]));seen=set()
 E=[[(j,k)for j,k in combinations(range(len(seq)),2)if (seq[j]-7)&(1<<i)and(seq[k]-7)&(1<<i)and all(bool((seq[j]-7)&(1<<a))!=bool((seq[k]-7)&(1<<a))for a in range(3)if a!=i)]for i in range(3)]
 for e in product(*E):
  ep=tuple(sum((j in a)<<i for i,a in enumerate(e))for j in range(len(seq)))
  v=tuple(sorted(zip(seq,ep)))
  if v not in seen:seen.add(v);yield v
def getrows(M,ref,CO,k):
 F=[*[(cells[i],0)for i in range(8)],*[(cells[i],e)for i,e in ref]];m=[*M[:8],*CO];v,e=F[k]
 good=[]
 for j,(q,z)in enumerate(F):
  if j==0 or not m[j] or not ok(v,q)or j==k and m[k]<2:continue
  if any(v[h]==q[h]==-1 and not(e&z&(1<<h))for h in range(3)):continue
  good.append(j)
 minus=[j for j in good if j>=8];plus=tuple((j,m[j]-int(j==k))for j in good if j<8)
 nlim=tuple(int(bool(e&(1<<a)))if x==-1 else 2 if x==1 else 3 for a,x in enumerate(v))
 plim=tuple(0 if x==1 else 6+int(bool(e&(1<<a)))if x==-1 else 5 for a,x in enumerate(v))
 D={}
 for pn in alls(plus,plim,14):
  key=tuple(sum(t*(cells[j][a]==1)for (j,b),t in zip(plus,pn))for a in range(3))
  D.setdefault(key,[]).append(pn)
 for nn in product(*[range(min(m[j]-(j==k),*[nlim[h]for h,v0 in enumerate(F[j][0])if v0])+1)for j in minus]):
  neg=tuple(sum(t*(F[j][0][a]==-1)for j,t in zip(minus,nn))for a in range(3))
  if any(b>u or c==-1 and b!=u for b,u,c in zip(neg,nlim,v)):continue
  ec=tuple(sum(t*bool(F[j][1]&(1<<a))for j,t in zip(minus,nn))for a in range(3))
  if any(ec[h] and neg[h]>=2 and v[h]==0 for h in range(3)):continue
  key=tuple(neg[a]+2-4*v[a] for a in range(3))
  for pn in D.get(key,[]):
   if sum(nn)+sum(pn)>14:continue
   row=[0]*len(m);row[0]=14-sum(nn)-sum(pn)
   for j,x in zip(minus,nn):row[j]=x
   for (j,_),x in zip(plus,pn):row[j]=x
   yield row
def matrix(M,v):
 C=Counter(v);ref=tuple(sorted(C));CO=tuple(C[k]for k in ref)
 F=[*[(cells[i],0)for i in range(8)],*[(cells[i],e)for i,e in ref]]
 m=[*M[:8],*CO];nz=[i for i,a in enumerate(m)if a];E={};B=[];cols=[]
 def idx(v,b):
  if v not in E:E[v]=len(B);B.append(b)
 for i in nz:idx(('n',i),m[i])
 for i,j in combinations(nz,2):idx(('d',i,j),0)
 for i,j in combinations_with_replacement(nz[1:],2):idx(('w',i,j),2*m[i]*m[j]+12*(i==j)*m[i])
 # Exact numbers of positive sites on each two named types of negatives of a common field.
 for h in range(3):
  for i,j in combinations_with_replacement([j for j in nz if F[j][0][h]==-1],2):
   nn=m[i]*m[j] if i!=j else comb(m[i],2)
   if not nn:continue
   ei=int(bool(F[i][1]&(1<<h)));ej=int(bool(F[j][1]&(1<<h)))
   idx(('pp',h,i,j),nn*(1+(ei!=ej)))
 for i in nz:
  n=0
  for row in getrows(M,ref,CO,i):
   n+=1;J=[j for j in nz if row[j]];c={E['n',i]:1}
   for j in J:
    if i!=j:c[E['d',min(i,j),max(i,j)]]=row[j]*(1 if i<j else -1)
   for j,l in combinations_with_replacement([j for j in J if j],2):
    c[E['w',j,l]]=row[j]*row[l]
    for h in range(3):
     z=('pp',h,j,l)
     if F[i][0][h]==1 and z in E:c[E[z]]=row[j]*row[l] if j!=l else comb(row[j],2)
   if i:
    for j in J:
     if i<=j:
      z=E['w',i,j];c[z]=c.get(z,0)+row[j]
   cols.append(c)
  if not n:return B,[],i,E
 return B,cols,None,E
