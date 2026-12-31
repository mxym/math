from itertools import product,combinations,combinations_with_replacement
from collections import defaultdict,Counter
D=[[21,1,1,1,1,1],[1,21,-1,-1,-1,-1],[1,-1,21,-1,-1,1],[1,-1,-1,21,1,-1],[1,-1,-1,1,21,-1],[1,-1,1,-1,-1,21]]
pairs=list(combinations(range(6),2));sigs=list(product((-1,1),repeat=6))
X=[(I,t)for I in combinations(range(6),3)for t in product((-1,1),repeat=3)if all(t[i]*t[j]*D[I[i]][I[j]]==-1 for i,j in combinations(range(3),2))]
M=[sum(1<<z for z,(I,t)in enumerate(X)if tuple(s[i]for i in I)==t)for s in sigs];zero=[i for i,m in enumerate(M)if not m]
Q=list(combinations(range(6),3))
maps=[[sum(1<<j for j,i in enumerate(I)if s[i]==1)for I in Q]for s in sigs]
limits=[[{36:1,38:2,40:2,42:3}[39+sum((1 if m>>i&1==m>>j&1 else -1)*D[I[i]][I[j]]for i,j in combinations(range(3),2))]for m in range(8)]for I in Q]

cnt=Counter();Ht=defaultdict(list);tbl=[tuple(s)+tuple(s[i]*s[j]for i,j in pairs)for s in sigs]
def record(ids):
 cnt['raw']+=1
 for i in range(20):
  hist=Counter(maps[x][i]for x in ids)
  if any(a>limits[i][b]for b,a in hist.items()):return
 cnt['cell']+=1
 sm=tuple(sum(tbl[x][i]for x in ids)for i in range(21))
 Ht[sm].append(ids);cnt['half']+=1
def dfs(m,ids):
 if not m:
  for more in combinations_with_replacement(zero,11-len(ids)):record(ids+more)
  return
 if len(ids)>=11:return
 z=m&-m
 for i,mask in enumerate(M):
  if mask&z and mask&m==mask:dfs(m^mask,ids+(i,))

def det(A):
 if not A:return 1
 return sum((-1)**i*x*det([r[:i]+r[i+1:]for r in A[1:]])for i,x in enumerate(A[0])if x)
def finite():
 from itertools import permutations
 edges=list(combinations(range(1,6),2));orb=set()
 for p in permutations(range(6)):
  t=[1]+[D[p[0]][p[i]]for i in range(1,6)]
  orb.add(tuple(t[i]*t[j]*D[p[i]][p[j]]for i,j in edges))
 accepted=set();rank5=0
 for ss in product((-1,1),repeat=len(edges)):
  A=[[0 if i==j else 1 for i in range(6)]for j in range(6)]
  for (i,j),v in zip(edges,ss):A[i][j]=A[j][i]=v
  if det(A)%7:continue
  minors={det([r[:i]+r[i+1:]for j,r in enumerate(A)if j!=i])%7 for i in range(6)}-{0}
  assert minors and (minors<={1,2,4} or minors<={3,5,6})
  rank5+=1
  if minors<={1,2,4}:accepted.add(ss)
 assert rank5==90 and len(orb)==45 and accepted==orb
finite();assert len(X)==24 and len(zero)==6
assert Counter(m.bit_count() for m in M)=={0:6,1:8,2:28,4:12,7:8,12:2}
dfs((1<<len(X))-1,())
assert cnt=={'raw':20154,'cell':60,'half':60} and len(Ht)==24
pairs0=sum(len(left)*len(Ht.get(k[:6]+tuple(2*D[i][j]-z for (i,j),z in zip(pairs,k[6:])),[])) for k,left in Ht.items())
assert pairs0==0
for n in range(10):
 for b in range(n//2+1):
  if n-b<=5:assert 2*(n*(n-1)//2-b)<=4*n+7*b
print('PASS finite 1024 -> 90 rank five -> 45 square -> one switching orbit; signed shore full enumeration 20154 -> 60, 24 moment vectors, 0 compatible opposite shores; exceptional matching tariff.')
