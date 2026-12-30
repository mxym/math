from itertools import *
from collections import Counter
cs=range(4)
P=[(1<<i)|(1<<j)for i,j in combinations(cs,2)]
def opts(c):
 # (positive count, list E masks in wing, Icount, singleton histogram, full negative-overlap array)
 i,j=(c-1)%4,(c+1)%4
 out=[]
 for cols in [()]+[cols for n in (2,4,6) for cols in combinations_with_replacement((0,1<<c|1<<i,1<<c|1<<j,1<<i|1<<j),n)]:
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
  if sum(f)!=4+M:continue
  v=tuple(5-sum(x for z,x in zip(P,f)if z>>c&1)for c in cs)
  if min(v)>=0:yield f,v
def fastO(i,t,m,A):
 if i==4:
  if t==0:yield A
  return
 for r in O[i]:
  z=r[0];d=len(r[1])-z
  if z<=t and d<=m and 5*(3-i)>=t-z:yield from fastO(i+1,t-z,m-d,A+[r])
def enum():
 RF=[list(far(m))for m in range(7)]
 for C in fastO(0,9,3,[]):
  t=sum(v[0]for v in C);m=sum(len(v[1])//2 for v in C)
  if t!=9 or sum(len(v[1])for v in C)>12:continue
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
def parents():
 for t,C,f,y in enum():
  odd=[(c,x)for c in range(4)for x in C[c][1]]+[(-1,1<<i)for i,n in enumerate(y)for _ in range(n)]
  assert len(odd)==12
  yield [k for pr in odd for k in pr]+[k for cc in C for k in (cc[2],*cc[3])]+list(f)

if __name__=='__main__':
 n=0
 for row in parents():
  n+=1
  for e in (0,4):
   for beta in range(4):print(*row,e,beta)
 assert n==57
