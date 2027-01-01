from itertools import combinations,permutations,product
from collections import Counter
def match(S):
 if not S:return [()]
 i=S[0];return [((i,j),)+T for j in S[1:]for T in match(tuple(x for x in S if x not in(i,j)))]
V=tuple(range(6));M=match(V);idx={x:i for i,x in enumerate(M)}
def perm(g,M):return tuple(sorted(tuple(sorted(g[x] for x in T)) for T in M))
def rot(a,b,s,m):return tuple((a+s*i)%m+b for i in range(m))
def perms(ns):
 typ=[n for n in ns];cuts=[];p=0
 for n in ns:cuts.append(p);p+=n
 for k in permutations(range(len(ns))):
  if any(ns[j]!=ns[t]for j,t in enumerate(k)):continue
  for sh in product(*[range(n) for n in ns]):
   for ss in product((-1,1),repeat=len(ns)):
    u=[];v=[]
    for j,t in enumerate(k):
     n=ns[j];a=sh[j];b=cuts[t];s=ss[j]
     u+=rot(a,b,s,n);v+=rot(a+(s-1)//2,b,s,n)
    yield u,v
def pool():
 out=[]
 for ns in [(6,),(4,2),(3,3),(2,2,2)]:
  A=[[0]*6 for _ in V];p=0
  for n in ns:
   for k in range(n):
    A[p+k][p+k]=A[p+k][p+(k-1)%n]=1
   p+=n
  # K2,2 components have additional flipping on one side independently; for n=2 our two signs supply both
  GA=list(perms(ns));seen=set();ct=0
  for j,k in product(range(15),repeat=2):
   if (j,k)in seen:continue
   # pairs in same marked double class cannot have a common L on opposite shore
   a,b=M[j],M[k]
   if any(any(A[i][t]*A[l][t]for t in V)for i,l in a):continue
   if any(any(A[t][i]*A[t][l]for t in V)for i,l in b):continue
   # different groups already share one selected W
   if any(sum(A[i][t]*A[l][t]for t in V)>1 for i,l in combinations(V,2)):continue
   if any(sum(A[t][i]*A[t][l]for t in V)>1 for i,l in combinations(V,2)):continue
   # for one W root vs one L root on its own shore: at most two common L (automatic)
   seen|={(idx[perm(u,a)],idx[perm(v,b)])for u,v in GA};ct+=1
   F=[[0]*9 for _ in range(9)]
   for x in V:
    for y in V:F[3+x][3+y]=A[x][y]
    for i in range(3):F[i+0][3+x]=int(x not in b[i]);F[3+x][i]=int(x not in a[i])
   for G in (F,list(zip(*F))):assert all(sum(g)==4 for g in G)and max(sum(x*y for x,y in zip(g,h))for g,h in combinations(G,2))<=2
   out.append(tuple(sum(z<<i for i,z in enumerate(r)) for r in F))
  print('shape',ns,'orbit',ct,'named',len(seen),flush=True)
 return out
def triple(F):
 G=[x<<9 for x in F]+[sum(1<<v for v,r in enumerate(F)if r>>j&1)for j in range(9)]
 ret=Counter()
 for a,b in product(combinations(range(9),3),combinations(range(9,18),3)):
  v=sum(1<<j for j in a+b)
  if any((G[j]&v).bit_count()>2-(v>>j&1)for j in range(18)):continue
  if any((G[i]&G[j]).bit_count()>=2 for x in (a,b) for i,j in combinations(x,2)):continue
  ret[((v&7).bit_count(),((v>>9)&7).bit_count())]+=1
 return ret
if __name__=='__main__':
 O=pool();assert len(O)==8
 vec=[]
 for F in O:
  hist=triple(F);assert set(hist)<=set([(0,0),(1,1)])
  vec.append((hist[0,0],hist[1,1]))
 assert vec==[(0,12)]*4+[(4,12),(0,12),(0,16),(0,18)]
 print('PASS: 8 coloured physical incidence types; triple neighbour roles',vec)
