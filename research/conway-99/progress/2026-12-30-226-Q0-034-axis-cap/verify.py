from itertools import product,combinations
from functools import lru_cache
from collections import Counter
def trees(w):
 g=[]
 for s in w:
  stack=[]
  for c in s:
   if c=='(':
    i=len(g); g.append([])
    if stack:g[i].append(stack[-1]);g[stack[-1]].append(i)
    stack.append(i)
   else:stack.pop()
 return g
def canonical(g):
 def code(i,j):
  return '('+''.join(sorted(code(k,i) for k in g[i] if k!=j))+')'
 V=set(range(len(g)));out=[]
 while V:
  k=min(V);v={k};Q=[k];V.remove(k)
  while Q:
   i=Q.pop()
   for j in g[i]:
    if j in V:Q.append(j);v.add(j);V.remove(j)
  out.append(min(code(i,-1)for i in v))
 return tuple(sorted(out))
def edge_rows(w):
 g=trees(w);E=[(i,j)for i in range(len(g))for j in g[i]if i<j]
 def alt(i,j,k):
  return ((1<<i)if k else 0)+sum(alt(t,i,not k) for t in g[i] if t!=j)
 F=[]
 for u,v in E:
  z=alt(u,v,1)|alt(v,u,1);parts=[]
  ix=0
  for word in w:
   n=len(word)//2
   if not ix<=u<ix+n:
    a=alt(ix,-1,1);parts.append((a,(((1<<n)-1)<<ix)^a))
   ix+=n
  F.append([z|sum(t)for t in product(*parts)if (z|sum(t)).bit_count()<=9])
 return g,E,F
def partitions(g):
 n=len(g);X=[0]*n
 def v(i,m):
  if i==n:yield tuple(X);return
  forbidden={X[k] for t in g[i] for k in [t]+g[t] if k<i}
  for k in range(m+2):
   if k not in forbidden:
    X[i]=k;yield from v(i+1,max(k,m))
 yield from v(0,-1)
def test(w,roots=False):
 g,E,F=edge_rows(w);n=len(E);ix=list(combinations(range(n),2))
 if any(len({v for u in L for v in u})==10 for L in combinations(E,5)):return False

 if not roots:labs=[None]
 else:labs=list(partitions(g))
 for X in product(*F):
  I=[(X[i]&X[j]).bit_count() for i,j in ix]
  O=[1+int(bool(set(E[i])&set(E[j])))for i,j in ix]
  if any(d+o>4 for d,o in zip(I,O)):continue
  def tri(L):
   T={p for p,v in zip(ix,L) if v==4}
   return any((a,b)in T and(a,c)in T and(b,c)in T for a,b,c in combinations(range(n),3))
  if tri([d+o for d,o in zip(I,O)]):continue
  if not roots:return True
  prof=[]
  for lab in labs:
   P=[frozenset((lab[u],lab[v]))for u,v in E]
   if len(set(P))!=n:continue
   overlaps=tuple(len(P[i]&P[j])for i,j in ix)
   missed=sum(1<<(i*len(g)+k) for i in range(n) for k in range(len(g))if X[i]>>k&1 and lab[k]not in P[i])
   prof.append((overlaps,missed))
  prof=list(set(prof))
  for a,(oo,h)in enumerate(prof):
   for pp,hh in prof[a:]:
    if h&hh:continue
    J=[d+v+w for d,v,w in zip(I,oo,pp)]
    if all(v+w>=1 for v,w in zip(oo,pp)) and max(J,default=0)<=4 and not tri(J):return True
 return False
def census(k,roots):
 S={()};log=[]
 for n in range(1,k+1):
  C=set()
  for s in S:
   C.add(tuple(sorted(s+('(())',))))
   g=trees(s);i=len(g)
   for j in range(i):
    g.append([j]);g[j].append(i);C.add(canonical(g));g[j].pop();g.pop()
  S={s for s in C if test(s,roots)};log.append((len(C),len(S)))
  print('forest',roots,n,len(C),len(S),flush=True)
  if n>=5:print('shapes',n,sorted(S),flush=True)
 return log
if __name__=='__main__':
 expected=[(1,1),(2,2),(4,4),(8,8),(16,4),(12,1)]
 assert census(6,True)==expected
 assert test(('((()()()()()))',),True)
 print('six-edge forest: only the six-star')
