from itertools import combinations,product
from pathlib import Path
from collections import Counter
import os,sys,subprocess,tempfile
HERE=Path(__file__).resolve().parent
def basis(A,p):
 A=[list(row) for row in A];d=len(A[0]);piv=[];k=0
 for j in range(d):
  i=next((i for i in range(k,len(A))if A[i][j]%p),None)
  if i is None:continue
  A[k],A[i]=A[i],A[k]
  inv=pow(A[k][j],-1,p);A[k]=[x*inv%p for x in A[k]]
  for i,row in enumerate(A):
   if i==k or not (u:=row[j]%p):continue
   A[i]=[(v-u*w)%p for v,w in zip(row,A[k])]
  piv.append(j);k+=1
 out=[]
 for j in range(d):
  if j not in piv:
   w=[0]*d;w[j]=1
   for i,x in enumerate(piv):w[x]=-A[i][j]%p
   out.append(w)
 return out
stats=Counter();ex=[];rsol=Counter()
with tempfile.TemporaryDirectory() as td:
 exe=Path(td)/'graphs';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(HERE/'graphs.cpp'),'-o',str(exe)],check=True)
 graphs=subprocess.check_output([exe],text=True).splitlines()
assert len(graphs)==299 and len(set(graphs))==299
for line in graphs:
 n,g=map(int,line.split());M=[[2 if i==j else -((g>>(max(i,j)*(max(i,j)-1)//2+min(i,j)))&1)for j in range(n)]for i in range(n)]
 # exact real rank using min determinant bound; for psd this Gram's determinant <=3^n.
 if basis([[u+1 for u in row]for row in M],1000003):stats[n,'red']+=1;continue
 D=basis([[m-t for m,t in zip(row,M[0])]for row in M[1:]]+[[1]*n],7)
 if not D:continue
 us=[mask for mask in range(1<<n)if not any(M[i][j]==-1 and mask>>i&mask>>j&1 for i in range(n)for j in range(i))]
 for co in product(range(7),repeat=len(D)):
  a=[sum(t*x for t,x in zip(co,ar))%7 for ar in zip(*D)]
  if a[0]!=1 or not all(a):continue
  stats[n,'co']+=1;ms=[m for m in us if sum(a[i]for i in range(n)if m>>i&1)%7==0]
  if basis([[m>>i&1 for i in range(n)] for m in ms],1000003):stats[n,'rank']+=1;continue
  # Events per zero, one, or two test sets: area and mask incidence
  evts=[];ns=(1<<len(ms))-1
  for i in range(n):
   T=sum(1<<j for j,m in enumerate(ms)if m>>i&1);evts.extend([(T,21),(ns^T,42)])
   for j in range(i):
    S=sum(1<<k for k,m in enumerate(ms)if m>>j&1)
    x=0 if M[i][j]==-1 else 7;evts.extend([(T&S,x),(T&(ns^S),21-x),((ns^T)&S,21-x),(ns^(T|S),21+x)])
  if any(not (u & ~v)and x>y for u,x in evts for v,y in evts):stats[n,'events']+=1;continue
  ex.append((n,g,a,len(ms)));stats[n,'open']+=1
print(sorted(stats.items()));print('open',len(ex))
assert not ex and sum(v for (n,k),v in stats.items() if k=='co')==43
assert sum(v for (n,k),v in stats.items() if k=='events')==2
print('PASS: all 299 disjointness graphs; 43 finite full-support relations; 41 rank contradictions and 2 containment contradictions.')
