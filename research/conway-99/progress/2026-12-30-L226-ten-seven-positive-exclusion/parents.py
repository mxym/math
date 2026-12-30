from itertools import *
from collections import Counter
cs=range(4)
P=[(1<<i)|(1<<j)for i,j in combinations(cs,2)]
def opts(c):
 # (positive count, list E masks in wing, Icount, singleton histogram, full negative-overlap array)
 i,j=(c-1)%4,(c+1)%4
 out=[]
 for cols in [()]+[cols for n in (2,4) for cols in combinations_with_replacement((0,1<<c|1<<i,1<<c|1<<j,1<<i|1<<j),n)]:
  t=cols.count(0);q=2+t-len(cols)//2
  one=tuple((4 if x==c else 5 if x in (i,j)else 0)-q*(x!=(c+2)%4)-sum(z>>x&1 for z in cols) for x in cs)
  if min(one)<0:continue
  C=Counter({1<<x:one[x] for x in cs});C[15^(1<<((c+2)%4))]+=q;C.update(cols);C[0]-=t # zero-bit sites E+ counted separately
  assert sum(C.values())==10-t
  out.append((t,cols,q,one,tuple(q+sum(k&z==k for z in cols)for k in P)))
 return out
O=[opts(c)for c in cs]
def wg(C):
 # canonical under square relabel; 4-c list of sorted E masks fully determines all wing data
 A=tuple(tuple(sorted(z[1]))for z in C)
 for k in cs:
  for d in(-1,1):
   s=[()]*4
   for c in cs:s[(k+d*c)%4]=tuple(sorted(sum((1<<((k+d*x)%4)) for x in cs if m>>x&1)for m in A[c]))
   if tuple(s)<A:return False
 return True
def far(M):
 for f in product(*(range(2 if k in (5,10) else 4)for k in P)):
  if sum(f)!=5+M:continue
  v=tuple(5-sum(x for z,x in zip(P,f)if z>>c&1)for c in cs)
  if min(v)>=0:yield f,v
def enum():
 RF=[list(far(m))for m in range(6)]
 for C in product(*O):
  t=sum(v[0]for v in C);m=sum(len(v[1])//2 for v in C)
  if t!=7 or sum(len(v[1])for v in C)>10:continue
  if not wg(C):continue
  def ac(c,i,j):return C[c][4][P.index(1<<i|1<<j)]
  ic=[C[c][2]for c in cs];T=[(c,(c-1)%4,(c+1)%4)for c in cs]
  rng=list(RF[m])
  for c,i,j in T[:2]:
   k=P.index(1<<i|1<<j);v=ac(c,i,j)+ac((c+2)%4,i,j);rng=[(f,y)for f,y in rng if 3<=v+f[k]<=6]
  for c in cs:
   k=(c+1)%4;i,j=ac(c,c,k),ac(k,c,k);p=P.index(1<<c|1<<k)
   if abs(i-j)>1:rng=[];break
   rng=[(f,y)for f,y in rng if i+j+f[p]<=10 and (f[p]<3 or min(i,j)>=3)]
  for f,y in rng:yield t,C,f,y
import sys
from collections import Counter
from itertools import combinations,permutations
from pathlib import Path
B=lambda i:1<<i
def graphs(r,t,e):
 c=r[0:20:2];m=r[1:20:2];P=sum(B(i)for i in range(10)if m[i]==0)
 nw=[sum(u==i for u in c)for i in range(4)]
 if e not in (0,4):raise NotImplementedError
 cy=[()]if e==0 else ((a,b,c0,d)for S in combinations(range(10),4)for b in S[1:] for a in [S[0]]for c0,d in [sorted(set(S)-{a,b})])
 # Here b picks OPPOSITE to a, c0,d are unordered side vertices; return usual cycle order.
 seen=set()
 for L in cy:
  if L:a,b,u,v=L;ring=(a,u,b,v)
  else:ring=()
  j=sum(m[i]==0 for i in ring); cmin=max(0,t+j-3-e//2); nf=5-e//4
  if cmin>nf-sum(x==4 for x in nw):continue
  col=[(c[i],m[i])for i in ring]
  k=()if not ring else min(tuple(col[(j+d*i)%4]for i in range(4))for j in range(4)for d in (-1,1))
  if k in seen:continue
  seen.add(k);G=[0]*10
  for h in range(len(ring)):
   i,y=ring[h],ring[(h+1)%4];G[i]|=B(y);G[y]|=B(i)
  if any((c[i]>=0 and c[i]==c[y] and (G[i]&G[y]).bit_count()+(G[i]>>y&1)>1)for i,y in combinations(range(10),2)):continue
  if any((G[i]>>y&1) and (m[i]&m[y]&(B(c[i])|B(c[y]))) for i,y in combinations(range(10),2) if c[i]>=0 and c[y]>=0):continue
  if any((G[i]>>y&1) and m[i]&m[y] and (c[i]<0 or c[y]<0)for i,y in combinations(range(10),2)):continue
  yield G

def parents():
 for t,C,f,y in enum():
  odd=[(c,x)for c in range(4)for x in C[c][1]]+[(-1,1<<i)for i,n in enumerate(y)for _ in range(n)]
  assert len(odd)==10
  yield [k for pr in odd for k in pr]+[k for cc in C for k in (cc[2],*cc[3])]+list(f)
if __name__=='__main__':
 cnt=Counter();n=0
 for r in parents():
  n+=1
  for e in [0,4]:
   for G in graphs(r,7,e):
    cnt[e]+=1;print(*r,*G)
 assert n==77 and cnt=={0:68,4:598},(n,cnt)
 print('complete profiles',n,'and named cores',dict(cnt),file=sys.stderr)
