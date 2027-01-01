from fractions import Fraction as Q
from itertools import combinations as cb,product
from collections import Counter,deque
V=range(5); edges=list(cb(V,2));D=[tuple(int(i==j) for j in range(6)) for i in range(5)]
one=(0,0,0,0,0,1)
def linear(*ts):return tuple(sum(k*u[j] for k,u in ts)for j in range(6))
def dot(u,v):
 return sum(u[i]*v[j]*(39 if i==j<5 else 18 if i<5 and j<5 else 99 if i==j==5 else -33)for i in range(6)for j in range(6))
def charge(u):return 3*sum(u[:5])-9*u[-1]
S=linear(*[(1,x)for x in D]);P=linear((Q(1,2),one),(Q(1,2),S));assert (charge(P),dot(P,P))==(3,81)
W=[linear((1,P),(-1,x))for x in D]
F={p:linear((1,D[p[0]]),(1,D[p[1]]),(-1,P))for p in edges}
assert all((charge(w),dot(w,w))==(0,42)for w in W)
assert all((charge(f),dot(f,f))==(3,39)for f in F.values())
assert all(linear((1,one),(1,S),(-1,D[i]),(-2,W[i]))==D[i]for i in V)
assert len(set(F.values()))==10
pc=0
for (e,x),(f,y) in cb(F.items(),2):
 if set(e)&set(f):assert dot(x,y)==18;continue
 k,=set(V)-set(e)-set(f);assert linear((1,x),(1,y), (1,D[k]),(1,one))==(0,)*6 and dot(x,y)==-3;pc+=1
assert pc==15
for p,f in F.items():
 n={tuple(e):x for e,x in F.items() if not set(p)&set(e)}
 for (e,a),(g,b)in cb(n.items(),2):
  k,=set(e)&set(g)
  assert linear((-1,one),(-1,f),(-1,a),(-1,b))==W[k]
for k in (1,3,5):
 for h in cb(V,k):
  phi=(1-k)//2
  for e in edges:
   val=-sum(i in h for i in e)-phi
   assert -1<=val<=1 and (val==1)==(set(e)==set(V)-set(h))
  assert all(abs(phi+int(i in h))<=1 for i in V)
assert [(a,b,c)for a in range(85)for b in range(85-a) for c in [84-a-b]if a+3*b+5*c==180 and 3*b+10*c==180]==[(45,30,9)]
def girth7(g):
 # removing one edge must not leave a path of at most five edges between its ends
 for v in range(len(g)):
  for w in g[v]:
   if w<=v:continue
   q=deque([(v,0)]);seen={v}
   while q:
    x,n=q.popleft()
    if n==5:continue
    for y in g[x]:
     if x==v and y==w:continue
     if y in seen:continue
     if y==w:return False
     seen.add(y);q.append((y,n+1))
 return True
cap=Counter();ok=Counter();best=1000
for mask in range(1<<10):
 L={p for j,p in enumerate(edges)if mask>>j&1}
 n=[{j for j in V if tuple(sorted((i,j)))in L}for i in V]
 if max(map(len,n))>3 or any(len(n[i]&n[j])>2 for i,j in edges):continue
 cap[len(L)]+=1
 g=[set()for _ in range(15)]
 def join(i,j):
  assert i!=j;g[i].add(j);g[j].add(i)
 for z,(i,j) in enumerate(edges):
  c=sorted(n[i]&n[j])
  for k in c:join(k,5+z)
  if len(c)==2:join(5+z,5+edges.index(tuple(c)))
 if not girth7(g):continue
 Qs=set(edges)-L
 t=0
 for e in Qs:
  m=sum(not set(e)&set(f)for f in Qs)
  t+=m*(m-1)//2
 best=min(t,best);ok[len(L)]+=1
assert max(cap)==6 and best==1
assert ok==Counter({0:1,1:10,2:45,3:120,4:205,5:222,6:120})
assert (39+23-2*(7*3+6),39+23-2*(7*2+6))==(8,22)
for ep in range(4):assert 30+2*ep+2*(6-ep)==42
assert 14*13//2//3==30
print('PASS 5 marks, 10 distinct genuine 339s, 15 reflections; 1024 graphs, girth filter',sorted(ok.items()),'minimum all-nonliteral paths',best,'maximum center multiplicity',30)
