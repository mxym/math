from itertools import combinations
from collections import Counter,defaultdict
from functools import lru_cache
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
def kernel(A,p=7):
 m=[r[:]for r in A];t=0;P=[]
 for j in range(len(m[0])):
  r=next((k for k in range(t,len(m))if m[k][j]%p),None)
  if r is None:continue
  m[t],m[r]=m[r],m[t];v=pow(m[t][j],-1,p);m[t]=[x*v%p for x in m[t]]
  for k in range(len(m)):
   if k!=t:
    h=m[k][j];m[k]=[(x-h*y)%p for x,y in zip(m[k],m[t])]
  P.append(j);t+=1
 return [[int(i==j)if i not in P else (-m[P.index(i)][j])%p for i in range(len(A[0]))]for j in range(len(A[0]))if j not in P]

G=[list(map(int,s.split()))for s in open('cubic14.tsv')]
B=[list(map(int,s.split()))for s in open('pin14r10.tsv')]
def get(board):
 idx,*M=B[board];A=G[idx];H=lambda i,j:(A[i]>>(13-j))&1
 C=[[2 if M[i]==j else H(i,j)for j in range(14)]for i in range(14)]
 ker=kernel([[6 if i==j else -3 if M[i]==j else -H(i,j)for j in range(14)]for i in range(14)]);d=len(ker)
 # identify free columns by unit matrix in increasing order/re-running elimination
 mat=[[6 if i==j else -3 if M[i]==j else -H(i,j)for j in range(14)]for i in range(14)]
 rr=0;pv=set()
 for j in range(14):
  i=next((i for i in range(rr,14)if mat[i][j]%7),None)
  if i is None:continue
  mat[i],mat[rr]=mat[rr],mat[i];z=pow(mat[rr][j],-1,7);mat[rr]=[x*z%7 for x in mat[rr]]
  for i in range(14):
   if i!=rr:mat[i]=[(x-mat[i][j]*y)%7 for x,y in zip(mat[i],mat[rr])]
  rr+=1;pv.add(j)
 fr=sorted(set(range(14))-pv);assert [[k[j]for j in fr]for k in ker]==[[int(i==j)for j in range(d)]for i in range(d)]
 def enum(per,used):
  if len(per)==14:yield tuple(per[i]for i in range(14));return
  pc={i:tuple(j for j in range(14)if j not in used and all(C[i][u]==C[j][v]for u,v in per.items()))for i in range(14)if i not in per}
  i=min(pc,key=lambda i:len(pc[i]))
  for j in pc[i]:
   per[i]=j;yield from enum(per,used|{j});del per[i]
 aut=list(enum({},set()));print('Aut',board,len(aut),flush=True)
 perms={tuple(tuple(k[p[j]]for j in fr)for k in ker)for p in aut}
 def rref(a,b):
  c=([a[:],b[:]]if any(b)else[a[:]]);u=0
  for j in range(d):
   k=next((i for i in range(u,len(c))if c[i][j]),None)
   if k is None:continue
   c[u],c[k]=c[k],c[u];z=pow(c[u][j],-1,7);c[u]=[v*z%7 for v in c[u]]
   for i in range(len(c)):
    if i!=u:c[i]=[(x-c[i][j]*y)%7 for x,y in zip(c[i],c[u])]
   u+=1
  out=[sum(x*(7**j)for j,x in enumerate(y))for y in c];return (out+[0])[:2]
 def act(a,b):
  v=[[z//7**j%7 for j in range(d)]for z in (a,b)]
  return set(tuple(rref(*[[sum(c*x for c,x in zip(row,y))%7 for row in P]for y in v]))for P in perms)
 return act
def dom(d,r):
 from itertools import product,combinations
 for piv in combinations(range(d-1),r):
  items=[(j,k)for j,p in enumerate(piv)for k in range(p+1,d-1)if k not in piv]
  for w in product(range(7),repeat=len(items)):
   a=[[int(k==p)for k in range(d)]for p in piv]
   for (j,k),v in zip(items,w):a[j][k]=v
   for row in a:row[-1]=-sum(row)%7
   z=[sum(x*7**k for k,x in enumerate(row))for row in a]
   yield tuple(z+[0]*(2-r))
if __name__=='__main__':
 for i,d in [(951,5),(1085,6)]:
  act=get(i);s=set(dom(d,d-4));n=len(s);rep=[]
  for z in sorted(s):
   if z not in s:continue
   orb=act(*z);assert z in orb and orb<=s;s.difference_update(orb);rep.append(z)
  assert not s;print('full orbits',i,n,len(rep),flush=True)
  open('pinall%s.tsv'%i,'w').writelines('%d %d\n'%z for z in rep)
