from itertools import combinations
from collections import Counter
n=10
def t(i,j):
 if i<4 and j<4:return 4
 if i<4 or j<4:return 3
 return 4 if (i-4)//2==(j-4)//2 else 6
target=[0]+[t(0,i) for i in range(1,n)]
adj=[0]*n;sol=[];c=Counter()
def rec(i):
 if i==n:sol.append(tuple(adj));return
 need=target[i]-adj[i].bit_count()
 if need<0:return
 cand=[k for k in range(i+1,n)if adj[k].bit_count()<target[k]]
 for q in combinations(cand,need):
  added=sum(1<<k for k in q);adj[i]|=added
  for k in q:adj[k]|=1<<i
  ok=True
  for j in range(1,i):
   edge=((adj[j]>>i)&1);d=(adj[i]^adj[j]).bit_count();h=(10-d if edge else d)
   if h!=t(i,j):ok=False;break
  if ok:rec(i+1)
  adj[i]^=added
  for k in q:adj[k]^=1<<i
rec(1)
def spectrum(a):
 C=Counter()
 for S in range(1<<9):
  e=sum((a[i]^(S if not(S>>i&1)else ((1<<10)-1)^S)).bit_count()for i in range(10))//2
  C[e]+=1
 return tuple(sorted(C.items()))
for a in sol:c[spectrum(a)]+=1
expected={15:4,16:18,17:24,18:24,19:36,20:30,21:42,22:72,23:60,24:62,25:54,26:24,27:28,28:18,29:6,30:8,33:2}
assert len(sol)==24 and c=={tuple(sorted(expected.items())):24}
mint=120
for a in sol:
 for S in range(512):
  h=[a[i]^(S if not(S>>i&1)else ((1<<10)-1)^S)for i in range(10)]
  tr=sum((h[i]>>j & h[i]>>k & h[j]>>k)&1 for i,j,k in combinations(range(10),3))
  mint=min(mint,tr)
assert mint==2
print('PASS 24 normalized graphs, 512 physical switches each; 15..33 unit-040 lines and at least two equilateral distance-20 triangles.')


from itertools import product, permutations, combinations
from collections import Counter, defaultdict
B = [(0,4,0,0,1,3),(6,1,4,4,2,3),(4,2,4,5,0,0),
     (3,5,0,1,5,6),(1,2,0,0,0,0),(6,1,5,5,4,0),
     (6,1,6,0,4,0),(6,0,1,3,2,2),(3,6,2,6,3,3),(1,6,5,1,2,1)]
def dot(a,b): return sum(x*y for x,y in zip(a,b)) % 7
def rank(X):
    X = [list(x) for x in X]
    r = 0
    for i in range(len(X[0])):
        j = next((j for j in range(r,len(X)) if X[j][i]),None)
        if j is None: continue
        X[r],X[j] = X[j],X[r]
        X[r] = [x*pow(X[r][i],-1,7)%7 for x in X[r]]
        for j in range(r+1,len(X)):
            w = X[j][i]
            X[j] = [(b-w*a)%7 for a,b in zip(X[r],X[j])]
        r += 1
    return r
def orient(a,x,k):
    h = dot(a,x)
    assert h in (k,7-k)
    return tuple(t if h==k else (-t)%7 for t in x)
assert rank(B)==6 and all(dot(x,x)==5 for x in B)
assert all(dot(B[0],x)==1 for x in B[1:])
G = tuple(sum((dot(x,y)==6)<<j for j,y in enumerate(B)) for x in B)
def reindex(G,p):
    return tuple(sum(((G[i]>>j)&1)<<k for k,j in enumerate(p)) for i in p)
def relabelings():
    for aa in permutations(range(1,4)):
        for bb in permutations(range(3)):
            for flips in product(range(2),repeat=3):
                yield (0,)+aa+tuple(k for a,b in zip(bb,flips)
                                   for k in (4+2*a+b,5+2*a-b))
assert len(sol)==24 and {reindex(G,p) for p in relabelings()}==set(sol)
lines = [x for x in product(range(7),repeat=6)
         if dot(x,x)==5 and next(t for t in x if t) in (1,2,3)]
M = defaultdict(list)
for x in lines:
    M[tuple(i for i,a in enumerate(B) if dot(a,x) not in (1,6))].append(x)
deg = Counter()
for I,L in M.items(): deg[len(I)] += len(L)
assert tuple(deg[i] for i in range(1,11)) == (10,18,120,88,744,1296,2248,2631,1008,265)
assert not deg[0] and len(lines)==8428
assert all(len(M[(i,)])==1 and dot(B[i],M[(i,)][0]) in (2,5)
           for i in range(10))
A = set(combinations(range(4),2))
C = {(4,5),(6,7),(8,9)}
assert {I for I in M if len(I)==2}==A|C
for I in A|C:
    i,j = I; a,b = B[i],B[j]
    x,y = M[I]
    assert dot(x,y) in (1,6)
    if I in A:
        e = 1 if dot(a,b)==1 else -1
        x,y = orient(a,x,2),orient(a,y,2)
        assert dot(b,x)==dot(b,y)==(-2*e)%7 and dot(x,y)==6
        assert all((u+v-s+e*t)%7==0 for u,v,s,t in zip(x,y,a,b))
        assert rank((a,b,x,y))==3
    else:
        assert all(dot(u,v)==0 for u in (a,b) for v in (x,y))
        assert rank((a,b,x,y))==4
    assert len(M[I])==2
for z in range(10):
    deps = sorted((next(k for k in I if k!=z),M[I]) for I in A|C if z in I)
    tally = Counter()
    for choices in product(range(3),repeat=len(deps)):
        S = [(i,L[c-1]) for c,(i,L) in zip(choices,deps) if c]
        if not all(dot(a,b) in (1,6) for a,b in combinations((a for i,a in S),2)):
            continue
        tally[len(S)] += 1
        if len(S)==3:
            U = [orient(B[z],B[i],1) for i,a in S]
            V = [orient(B[z],a,2) for i,a in S]
            assert rank(U+V)==6
            assert all(dot(a,b)==6 for Q in (U,V) for a,b in combinations(Q,2))
            assert all(dot(a,b)==(5 if i==j else 1) for i,a in enumerate(U)
                       for j,b in enumerate(V))
    assert tally==({0:1,1:6,2:6,3:2} if z<4 else {0:1,1:2})

print('PASS anchor spectrum and sparse three-edge cases')

def canonical(x):
    return x if next(t for t in x if t) in (1,2,3) else tuple((-t)%7 for t in x)
passes = 0
for choice in product(range(2),repeat=3):
    fresh = [M[(0,i)][c] for i,c in enumerate(choice,1)]
    if not all(dot(x,y) in (1,6) for x,y in combinations(fresh,2)):
        continue
    V = B[1:] + fresh
    pairs = list(combinations(range(12),2))
    triples = list(combinations(range(12),3))
    hist = Counter()
    for switch in range(1<<11):
        W = [tuple((-t)%7 for t in x) if (switch>>i)&1 else x
             for i,x in enumerate(V)]
        E = {(i,j) for i,j in pairs if dot(W[i],W[j])==6}
        D = {canonical(tuple((x-y)%7 for x,y in zip(W[i],W[j])))
             for i,j in E}
        assert len(D)==len(E)
        T = [(i,j,k) for i,j,k in triples if {(i,j),(i,k),(j,k)}<=E]
        hist[(len(E),len(T),sum(k>=9 for i,j,k in T))] += 1
    assert min(e for e,t,fresh_t in hist)==20 and max(e for e,t,fresh_t in hist)==45
    assert min(t for e,t,fresh_t in hist)==2 and min(fresh_t for e,t,fresh_t in hist)==0
    assert sum(q for (e,t,fresh_t),q in hist.items() if e==20)==6
    assert sum(q for (e,t,fresh_t),q in hist.items() if t==2)==6
    passes += 1
assert passes==2

print('PASS both all-nondoubling 3K2 patterns and every physical switch')
