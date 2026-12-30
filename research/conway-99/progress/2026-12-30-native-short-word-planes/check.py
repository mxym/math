from pathlib import Path
from itertools import combinations
import hashlib,json,base64,gzip,subprocess,tempfile,os,sys
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def check(g,marked,w,n):
 a,b=map(int,g.split());G=a<<64|b
 def ed(i,j):return G>>(j*(j-1)//2+i)&1
 B,L,U=zip(*(list(map(int,r.split(':')))for r in marked.split()))
 # Rows +eq, -eq, triple uppers, triple-eight lowers, upper caps, negative lower caps.
 def mk(S):return sum(1<<i for i in S)
 X=[(0,99,1)]+[(1<<i,22,1)for i in range(n)]+[(mk((i,j)),1 if ed(i,j) else 8,1)for i,j in combinations(range(n),2)]
 rows=X+[(m,-v,-1)for m,v,k in X]
 tr=[(mk(T),any(ed(i,j) for i,j in combinations(T,2))) for T in combinations(range(n),3)]
 rows += [(m,1 if single else 4,1)for m,single in tr]+[(m,-3,-1)for m,single in tr if not single]
 nrows=len(rows);tot=0;V=[0]*len(B);seen=set()
 for i,p in w:
  assert type(i)==type(p)==int and p>0 and i not in seen and 0<=i<nrows+2*len(B);seen.add(i)
  if i<nrows:
   m,v,sg=rows[i];tot+=p*v
   for j,b in enumerate(B):
    if b&m==m:V[j]+=p*sg
  else:
   k=i-nrows
   if k<len(B):tot+=p*U[k];V[k]+=p
   else:k-=len(B);tot-=p*L[k];V[k]-=p
 assert min(V)>=0 and tot<0
 return len(w),-tot
