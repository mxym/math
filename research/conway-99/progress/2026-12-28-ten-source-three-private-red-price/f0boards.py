from itertools import permutations,combinations,product
from functools import lru_cache
from collections import Counter
F=tuple(tuple(i for i in range(8)if f>>i&1)for f in sorted([20,40,50,74,81,100,134,152,161,192],key=lambda f:(f.bit_count(),f)))
@lru_cache
def boards():
  R=tuple(range(8,12));P0=(8,9,10);T=set(F); A=[]
  for p in permutations(range(8)):
    t=tuple(tuple(sorted(p[v]for v in k))for k in F)
    if set(t)==T:A.append((p,tuple(F.index(h)for h in t)))
  opt=lambda a,m:all(a[j]!=m[i-4]for j in range(3)for i in F[j]if i>=4)
  L=[m for m in permutations(R)if opt(P0,m)]
  allb={(pi,u,v)for pi in permutations(R,3)if all(x!=y for x,y in zip(pi,P0))for u in L for v in permutations(R)if opt(pi,v)}
  red=set(); reps=[]
  def move(s,aut,flip):
    right,u,v=s;p,q=aut
    l,t=(right,P0)if flip else(P0,right)
    a,b=(v,u)if flip else(u,v)
    f={l[j]:8+q[j]for j in range(3)}
    f[next(i for i in R if i not in l)]=11
    r=[-1]*3;left=[-1]*4;rr=[-1]*4
    for j in range(3):r[q[j]]=f[t[j]]
    for j in range(4,8):left[p[j]-4]=f[a[j-4]];rr[p[j]-4]=f[b[j-4]]
    return tuple(r),tuple(left),tuple(rr)
  ix=sorted(allb)
  for x in ix:
    if x in red:continue
    orb={move(x,a,f)for a in A for f in(0,1)};assert orb<=allb and not (orb&red);red|=orb
    reps.append((ix.index(x),len(orb)))
  assert red==allb
  return tuple(ix),tuple(reps)
if __name__=='__main__':
 s,r=boards();print(F,len(s),len(r),Counter(n for _,n in r),r[:3])
