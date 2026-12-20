
import numpy as np,itertools as I,sys
from collections import Counter
def inv(M):
 T=np.asarray(M,dtype=np.int64)%7;n=len(T);P=[];v=0
 for j in range(n):
  idx=np.flatnonzero(T[v:,j])
  if not len(idx):continue
  s=v+idx[0];T[[s,v]]=T[[v,s]];T[v]=T[v]*pow(int(T[v,j]),-1,7)%7;T[v+1:]=(T[v+1:]-T[v+1:,j,None]*T[v])%7;P.append(j);v+=1
 T=np.hstack((M[np.ix_(P,P)],np.eye(v,dtype=int)))%7;d=1
 for j in range(v):
  i=j+np.flatnonzero(T[j:,j])[0];T[[j,i]]=T[[i,j]];d=(-d if i!=j else d)*int(T[j,j])%7;T[j]=T[j]*pow(int(T[j,j]),-1,7)%7
  for i in range(v):
   if i!=j:T[i]=(T[i]-T[i,j]*T[j])%7
 return np.array(P),T[:,v:],d
def setup(row=(6,12,4,14,17,4),mask=0):
 duo=list(I.combinations_with_replacement(range(6),2));B=[duo[z]for z in row]
 occ=[0]*6;pi=[]
 for k,(a,b)in enumerate(B):
  for h in [a,b]if not(mask>>k&1)else[b,a]:
   pi.append(2*h+occ[h]);occ[h]+=1
 A=np.zeros((39,39),dtype=int)
 def edge(i,j):A[i,j]=A[j,i]=1
 for c in range(3):
  edge(c,(c+1)%3)
  for i in range(12):edge(c,3+12*c+i);edge(3+12*c+i,3+12*c+(i^1))
 for i in range(12):edge(3+i,15+i);edge(15+i,27+i);edge(27+i,3+pi[i])
 G=4-4*np.eye(39,dtype=int)-A;P,N,d=inv(G);Q=(2-A-A@A)[3:,3:];np.fill_diagonal(Q,0);W=A[3:,3:];
 return pi,G,P,N,d,Q,W

row=(6,12,4,14,17,4);slots=list(I.combinations_with_replacement(range(6),2));ax=[slots[k]for k in row]
def p0(m):
 occ=[0]*6;t=[]
 for i,(a,b)in enumerate(ax):
  for v in ((b,a) if m>>i&1 else(a,b)):
   t.append(2*v+occ[v]);occ[v]+=1
 return tuple(t)
A0={p0(m) for m in range(64)}
def fpi(f,p):return tuple(2*(i//2)+((i&1)^(f>>(i//2)&1))for i in p)
full=set(fpi(m,p) for p in A0 for m in range(64))
def invp(t):
 v=[0]*len(t)
 for i,a in enumerate(t):v[a]=i
 return tuple(v)
def conj(a,p):ip=invp(p);return tuple(p[a[ip[t]]]for t in range(12))
axp=[v for v in I.permutations(range(6))if all(sorted(v[a]for a in ax[i])==sorted(ax[v[i]])for i in range(6))]
perm=[tuple(2*v[i//2]+i%2 for i in range(12))for v in axp]+[fpi(1<<j,range(12))for j in range(6)]
reps=[];left=set(full)
while left:
 pp=min(left);orbit={pp};stack=[pp]
 while stack:
  p=stack.pop()
  for k in perm:
   q=conj(p,k);assert q in full
   if q not in orbit:orbit.add(q);stack.append(q)
 left-=orbit
 i=min(i for i in range(64)if p0(i)in orbit);p,G,P,N,dd,Q,W=setup(mask=i);reps.append((i,len(orbit),len(P),dd,sum(np.diag(W@W@W))//6))
print('count',len(full),len(A0),len(axp),len(reps));print(sorted(reps))
