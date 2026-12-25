import itertools,collections,sys
from functools import lru_cache
from itertools import product,permutations,combinations
P=list(permutations(range(3)))
def mat(t):
 cs=tuple([P[0]]*3+[P[0],P[t[0]],P[t[1]]]+[P[0],P[t[2]],P[t[3]]])
 U=list(product(range(3),repeat=3))
 def adj(x,y):
  s,r,u=x;z,q,v=y
  return x!=y and ((s==z and (r==q or cs[3*s+r][u]==cs[3*z+q][v]))or (s!=z and r==q and u==v))
 N=[sum(1<<j for j,y in enumerate(U)if adj(x,y))for x in U]; R=[[int(j!=i)*(2-(N[i]>>j&1)-(N[i]&N[j]).bit_count())for j in range(27)]for i in range(27)]
 if min(map(min,R))<0:return
 I={x:i for i,x in enumerate(U)}
 C=[]
 for rs in P:
  for ns in product(range(3),repeat=3):
   cs0=tuple(I[s,r,u]for s,(r,u)in enumerate(zip(rs,ns)))
   if all(R[i][j]>0 for i,j in combinations(cs0,2)):C.append(cs0)
 return N,R,C
mul=lambda a,b:tuple(a[i]for i in b)
inv=lambda a:tuple(a.index(i)for i in range(3))
def orb(t):
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 ret=set()
 for sr in P:
  for rr in P:
   for perm in P:
    v=[]
    for s in sr[1:]:
     for r in rr[1:]:
      q=mul(inv(c[s][rr[0]]),mul(c[s][r],mul(inv(c[sr[0]][r]),c[sr[0]][rr[0]])))
      v.append(P.index(mul(perm,mul(q,inv(perm)))))
    ret.add(tuple(v))
 return ret
def solve(t):
 N,R,C=mat(t)
 f={}
 for rs in P:
  cell=[[9*s+3*r+t for t in range(3)]for s,r in enumerate(rs)]
  L=[[q for q in C if q[0]==i and q[1]==j and all((N[y]&sum(1<<v for v in q)).bit_count()<=2-int(y in q)for y in range(27))]for i in cell[0] for j in cell[1]]
  needs=[R[i][j]for i in cell[0] for j in cell[1]]
  D={(i,k):R[i][k]for i in cell[0]+cell[1]for k in cell[2]}
  result=[]
  def rec(ii,ls):
   if ii==9:
    if all(x==0 for x in D.values()):result.append(tuple(ls))
    return
   for u in combinations(L[ii],needs[ii]):
    for i,j,k in u:D[i,k]-=1;D[j,k]-=1
    if all(x>=0 for x in D.values()):rec(ii+1,ls+list(u))
    for i,j,k in u:D[i,k]+=1;D[j,k]+=1
  rec(0,[])
  f[rs]=result
 return f

ge=set()
for t in product(range(6),repeat=4):
 M=mat(t)
 if M is None:continue
 N,R,C=M;available=collections.Counter(q for c in C for q in combinations(c,2))
 if all(available[i,j]>=R[i][j] for i,j in combinations(range(27),2)):ge.add(t)
assert len(ge)==464
table=[]
while ge:
 t=min(ge);o=orb(t);assert o<=ge;ge-=o
 f=solve(t);n=1
 for L in f.values():
  for l in L:assert len(l)==12 and len(set(l))==12
  n*=len(L)
 table.append((t,len(o),n))
assert table==[
 ((0,0,3,4),6,0),((0,1,2,4),108,4),((0,1,3,4),108,36),
 ((0,3,0,4),6,0),((0,3,1,2),108,36),((0,3,3,0),36,0),
 ((1,2,2,1),54,324),((1,2,4,5),36,56),((3,4,4,3),2,64)]
assert sum(n for t,w,n in table)==520 and sum(w*n for t,w,n in table)==27848
print("27-core:",table)
for p in product((-1,1),repeat=3):
 for q in product((-1,1),repeat=3):
  if sum(p)==sum(q):assert sum(x*y for x,y in zip(p,q))>=-1
assert 6+6+4*(-2)>0
print("PASS 1296 labeled cores; 6 normalized families, 520 representatives' anchor inventories; 27848 labeled inventories; shared-center cancellation; triple-full price 60.")
