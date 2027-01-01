"""Zhang, Yongxian. One physical shore of all seventy-two remote stations."""
from itertools import combinations
from math import gcd
def bits(t):return [j for j in range(12)if t>>j&1]
def extend(S,pr):
 its=iter(pr);return [v|(1<<next(its))if v.bit_count()==2 else v for v in S]
def mates(A):
 ban=[1<<i for i in range(12)]
 for t in A:
  for i in bits(t):ban[i]|=t
 def rec(U):
  if not U:yield ();return
  z=U&-U;i=z.bit_length()-1
  for j in bits(U&~ban[i]):
   for m in rec(U^z^(1<<j)):yield ((i,j),)+m
 return list(rec(4095))
def geometry(S,gram,pr,m,legacy=False):
 A=extend(S,range(9,12));B=extend(S,pr);gs=iter(map(int,gram));R={}
 for i in range(len(S)):
  for j in range(i):
   v=next(gs);r=2+(A[i]&A[j]).bit_count()+(B[i]&B[j]).bit_count()-v
   assert 0<=r<=2
   if r:R[i,j]=r
 n=len(A)
 keys=[1<<j for j in range(12)]+[(1<<i)|(1<<j)for i,j in combinations(range(12),2)if (i,j)not in m]
 assert len(keys)==72
 mt={x:y for p in m for x,y in [p,p[::-1]]}
 rh={('key',v):1 for v in keys}
 for i,(a,bb)in enumerate(zip(A,B)):
  rh[i,'plus']=rh[i,'minus']=4
  for j in range(i):
   if (i,j) in R:rh[i,'opp',j]=R[i,j]
  for j in range(12):rh[i,'adj',j]=4*((a>>j)&1)-1+((a>>mt[j])&1)-((bb>>j)&1)
  c=a^S[i]
  if c:
   vset={c,S[i]}|{c|(1<<h)for h in bits(S[i])}
   for v in (vset if legacy else sorted(vset)):rh[i,'shape',v]=1
  else:
   for v in bits(a):rh[i,'bal',v]=0
 return A,B,R,keys,rh
def certificate(S,g,pe,m,w):
 A,B,R,keys,rh=geometry(S,g,pe,m)
 mult=[int(w.get(str(i),0))for i in range(len(rh))]
 assert set(map(int,w))<=set(range(len(rh)))
 Y=dict(zip(rh,mult));cost=sum(Y[k]*v for k,v in rh.items());assert cost<0
 ans=999999999999;ncol=0
 for v in keys:
  lists=[[(None,0)],[(None,0)]] # first positive, second negative
  for i,(s,a,bb)in enumerate(zip(S,A,B)):
   c=a^s; h=v&a
   if not h:
    lists[1].append((i,Y[i,'minus']-sum(Y[i,'adj',j]for j in bits(v))))
   if c:
    if (i,'shape',h)not in Y:continue
    z=Y[i,'shape',h]
   else:
    if h.bit_count()not in (1,2):continue
    z=sum(Y[i,'bal',j]*(int(h==(1<<j))-int(h==(a^(1<<j))))for j in bits(a))
   lists[0].append((i,Y[i,'plus']+sum(Y[i,'adj',j]for j in bits(v))+z))
  for i,u in lists[0]:
   for j,vv in lists[1]:
    g=Y['key',v]+u+vv
    if i is not None and j is not None:
     k,l=max(i,j),min(i,j)
     if(k,l)not in R:continue
     g+=Y[k,'opp',l]
    ncol+=1;ans=min(ans,g)
 assert ans>=0
 return ncol,-cost
