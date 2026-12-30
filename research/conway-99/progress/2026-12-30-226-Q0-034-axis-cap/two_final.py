from itertools import combinations,product
import runpy
D=runpy.run_path('verify.py')
from functools import cache
@cache
def fast(s):return D["test"](s,True)
def norm(EE):
 names=sorted(set.union(*[set(e) for e in EE]));g=[[]for x in names]
 for x,y in EE:
  a,b=names.index(x),names.index(y)
  g[a].append(b); g[b].append(a)
 if all(len(l)==2 for l in g) and len(g)==len(EE):return len(g)%2==1
 v=set()
 def dfs(x,p):
  if x in v:return False
  v.add(x);return all(dfs(y,x)for y in g[x]if y!=p)
 if any(not dfs(i,-1)for i in range(len(g)) if i not in v):return False
 return fast(D["canonical"](g))
E=[[ (0,2),(1,3)],[(0,4),(1,5)]]
# Restrict physical graph: row i contains vertices 0,1,2,3, which induce exactly 02,13;
# similarly row j 0,1,4,5. Thus all possible extra edges between old vertices are in {2,3} x {4,5}.
states=[()];from functools import cache
@cache
def test(s):return norm(s)
for i in range(3):
 nxt=set()
 for s in states:
  n=max([5]+[x for e in s for x in e])+1
  for a,b in combinations(range(n+2),2):
   if a>n or b==n+1 and a<n:continue
   e=(a,b)
   if e in s or any(a in Z and b in Z for Z in [{0,1,2,3},{0,1,4,5}]):continue
   t=tuple(sorted(s+(e,)))
   if all(test(tuple(sorted(t+(y,z)))) for y,z in product(*E)):nxt.add(t)
 states=sorted(nxt)
 print(i+3,len(states),states[:4],flush=True)

assert len(states)==12
meet=runpy.run_path('full.py')['meet']
assert all(not meet(E+[[e]for e in s]) for s in states)
print('two double marks and three further sources: 12 coupled boards, all empty')
