from itertools import combinations
from collections import Counter
P=[{8,9,2},{8,9,6},{10,11,3},{10,11,7}]
N=[{4,5,7},{0,1,3},{4,5,6},{0,1,2}]
D=list(range(12))
def getcols():
 cols=[]
 for k in range(5):
  for t in combinations(D,k):
   s=frozenset(t)
   if any(len(s&(p|n))>2 for p,n in zip(P,N)):continue
   v=tuple(int(len(s&n)==2)-int(len(s&p)==2)for p,n in zip(P,N))
   if any(v)and v[0]-v[1]==v[2]-v[3]:cols.append((s,v))
 return cols
def run(a):
 cols=getcols();rows=[]
 def eq(L,R,fn):
  X=[(i,c)for i,(s,v)in enumerate(cols)if(c:=int(fn(s,v)))]
  rows.append((L,R,X))
 for i in range(4):
  for t in(1,-1):eq(6,6,lambda s,v:v[i]==t)
  for j in range(i):
   target=7 if i//2==j//2 else a if i%2==j%2 else a-11
   dot=sum((int(k in P[i])-int(k in N[i]))*(int(k in P[j])-int(k in N[j]))for k in D)
   eq(target-dot,target-dot,lambda s,v:v[i]*v[j])
  for k in D:
   t=-4*(int(k in P[i])-int(k in N[i]))
   eq(t,t,lambda s,v:v[i]*(k in s))
 same=set(z for t in P+N for z in combinations(sorted(t),2))
 for z in combinations(D,2):
  eq(2 if z in same else 0,2,lambda s,v:set(z)<=s)
 for z in combinations(D,3):
  eq(0,1,lambda s,v:set(z)<=s)
 sols=[];nodes=0
 def go(lo,hi):
  nonlocal nodes
  nodes+=1
  while True:
   ch=False
   for l,r,X in rows:
    L=sum(c*(lo[i]if c>0 else hi[i])for i,c in X);R=sum(c*(hi[i]if c>0 else lo[i])for i,c in X)
    if L>r or R<l:return
    for i,c in X:
     if lo[i]==hi[i]:continue
     if c==1:
      z=max(lo[i],l-R+hi[i]);w=min(hi[i],r-L+lo[i])
     else:
      z=max(lo[i],L-r+hi[i]);w=min(hi[i],R-l+lo[i])
     if z>lo[i] or w<hi[i]:lo[i]=z;hi[i]=w;ch=True
   if not ch:break
  if lo==hi:
   sols.append(tuple(sorted(sum(([sum(1<<i for i in s)]*k for k,(s,v)in zip(lo,cols)),[]))));return
  j=min((i for i in range(len(lo))if lo[i]!=hi[i]),key=lambda i:(hi[i]-lo[i],-len(cols[i][0])))
  for t in range(lo[j],hi[j]+1):
   aa=lo.copy();bb=hi.copy();aa[j]=bb[j]=t;go(aa,bb)
 go([0]*len(cols),[2 if len(s)==2 else 1 for s,v in cols])
 print('cross',a,'nodes',nodes,'sols',len(sols),Counter(map(len,sols)),flush=True)
 return sorted(sols)
if __name__=='__main__':
 s4=run(4);s7=run(7)
 for sol in s7:print('core',*sol,flush=True)

