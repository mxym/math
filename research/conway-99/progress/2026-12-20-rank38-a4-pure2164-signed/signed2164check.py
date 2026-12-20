"""Check the signed quotient and a genuine four-word positive control, using Python's standard library."""
import sys,itertools as I
from collections import Counter
from functools import lru_cache
MODEL=[8,29,31,46,61,68,82,102,111,114,128,132,149,155,171,185,197,207,219,224,234,253,268,280,291,301,307,328,343,364,377,380,406,419,427,431,447,467,483,486,496,502,505,523,538,554,557,571,584,586,599,605,617,629,634,646,659,707,714,716]
def calc(inp):
 t=iter(map(int,open(inp).read().split()));n=next(t);Q=[[next(t)for _ in range(24)]for i in range(24)];glob=[next(t)for _ in range(30)];R=[[next(t)for _ in range(5)]for j in range(n)];bk=[[Counter(next(t)for _ in range(10))for _ in range(next(t))]for i in range(24)];A=[[next(t)for _ in range(24)]for i in range(24)];assert list(t)==[]
 h=[1,6,2,5,3,2,4,5,5,2,3,4,2,6,5,1,4,3,2,5,5,1,2,6];a=[3,-1,-5,5,1,-3];b=[5,3,1,-1,-3,-5];p=[a[v-1]for v in h];q=[b[v-1]for v in h];X=[set(w[1:])for w in R]
 for c in range(3):assert sum(p[8*c:8*c+8])==sum(q[8*c:8*c+8])==0
 for i in range(24):
  assert -p[i]-sum(p[j]for j in range(24)if A[i][j])== -p[i]+q[i]
  assert -q[i]-sum(q[j]for j in range(24)if A[i][j])==p[i]+q[i]
 for (t,*w) in R:
  y=int(t==19)-int(t==21);z=int(t in(17,24))-int(t in(22,28))
  assert sum(p[j]for j in w)==14*y and sum(q[j]for j in w)==14*z
 assert len(set(MODEL))==len(MODEL)==60
 for i in range(24):
  near=[j for j in MODEL if i in X[j]];assert len(near)==10 and Counter(R[j][0]for j in near)in bk[i]
  for l in range(i):assert sum(l in X[j]for j in near)==Q[i][l]
 assert all(len(X[i]&X[j])<=2 for i,j in I.combinations(MODEL,2))and all(sum(R[i][0]==k for i in MODEL)==glob[k]for k in range(30))
 need={j:tuple(2-int(i in X[j])-sum(A[i][k]for k in X[j])for i in range(24))for j in MODEL}
 def star(j):
  opt=tuple(i for i in MODEL if len(X[i]&X[j])<=1 and all(need[i][k]for k in X[j])and all(need[j][k]for k in X[i]))
  def dfs(vs,b):
   if not any(b):return ()
   slack,u,first=min((len(w)-k,i,w)for i,k in enumerate(b)if k for w in [[z for z in vs if i in X[z]]])
   if slack<0:return None
   omitted=set()
   for z in first:
    bn=tuple(k-int(i in X[z])for i,k in enumerate(b));omitted.add(z)
    if min(bn)<0:continue
    oth=tuple(i for i in vs if i not in omitted and len(X[i]&X[z])<2 and all(bn[k]for k in X[i]))
    p=dfs(oth,bn)
    if p is not None:return (z,)+p
   return None
  return dfs(opt,need[j])
 passed=[(x,star(x))for x in MODEL];good=[p for p in passed if p[1] is not None];assert len(good)==1 and len(good[0][1])==8
 print('Signed intertwiner checked; 60 four-word rows meet all pair and profile quotas. Of their 60 eight-neighbour tests, 59 are impossible and 1 passes:',good[0])
if __name__=='__main__':calc(sys.argv[1]if len(sys.argv)>1 else 'global4-2164.in')
