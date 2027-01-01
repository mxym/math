from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter
import sys
def parts(n,low=3):
 if n==0:yield ();return
 for s in range(low,n+1):
  for q in parts(n-s,s):yield(s,)+q
def e(i,j):return (min(i,j),max(i,j))
def cycle(path):return {e(p,q)for p,q in zip(path,path[1:]+path[:1])}
def host15():
 n=11;H={(0,1)};seen=set()
 for theta in (False,True):
  # k ordinary vertices internal to each of the three paths
  for a,b,c in product(range(1,10),repeat=3):
   if a+b+c>9 or theta and not a<=b<=c or not theta and (b<2 or c<2 or b>c):continue
   for pp in parts(9-a-b-c):
    G=set();first=2
    for i,j,r in ((0,1,a),(0,1,b),(0,1,c)) if theta else ((0,1,a),(0,0,b),(1,1,c)):
     p=[i,*range(first,first+r),j];first+=r;G.update(e(u,v)for u,v in zip(p,p[1:]))
    for s in pp:G|=cycle(list(range(first,first+s)));first+=s
    assert first==11 and G.isdisjoint(H)
    def hasM(U,k):
     if not k:return True
     if len(U)<2*k:return False
     x=min(U)
     return any(hasM(U-{x,y},k-1)for y in U if e(x,y)in G)or hasM(U-{x},k)
    if hasM(set(range(11)),5):yield H,G
def host16():
 n=12;I=range(n);H=set()
 def match(U,M,C):
  if not U:yield tuple(sorted(M));return
  x=min(U)
  for y in U:
   if y!=x and e(x,y)not in C:yield from match(U-{x,y},M+[e(x,y)],C)
 for runs in parts(12):
  C=set();sets=[];first=0;gener=[]
  for l in runs:
   J=list(range(first,first+l));sets.append(J);C|=cycle(J);first+=l
   for ii in (J[1:]+J[:1],J[::-1]):
    p=list(I)
    for x,y in zip(J,ii):p[x]=y
    gener.append(p)
  for A,B in zip(sets,sets[1:]):
   if len(A)==len(B):
    p=list(I)
    for x,y in zip(A,B):p[x]=y;p[y]=x
    gener.append(p)
  left=set(match(set(I),[],C))
  while left:
   M=min(left);left.remove(M);st=[M]
   while st:
    z=st.pop()
    for g in gener:
     w=tuple(sorted(e(g[k],g[l])for k,l in z))
     if w in left:left.remove(w);st.append(w)
   yield H,C|set(M)
def blocks(H,G,n):
 allp=sorted(set(combinations(range(n),2))-H-G);ix={k:i for i,k in enumerate(allp)}
 tri=[(sum(1<<ix[x]for x in combinations(t,2)),t)for t in combinations(range(n),3)if all(x in ix for x in combinations(t,2))]
 dic=[[u for u in tri if u[0]>>k&1]for k in range(len(allp))]
 def rec(b,T):
  if not b:yield list(sorted(H))+T;return
  p=None
  for j in range(len(allp)):
   if b>>j&1:
    r=[t for t in dic[j]if b&t[0]==t[0]]
    if not r:return
    if p is None or len(r)<len(p):p=r
  for m,t in p:yield from rec(b^m,T+[t])
 yield from rec((1<<len(allp))-1,[])

from itertools import combinations,product
from functools import lru_cache
from collections import Counter
def full14(emit,stats):
 n=10;I=range(n);K=set(combinations(I,2))
 for H in (((0,1),(1,2)),((0,1),(2,3))):
  a=1+max(max(p)for p in H);e=[v for v in combinations(range(a),2)if v not in H]
  for mask in range(1<<len(e)):
   G=set(e[j]for j in range(len(e))if mask>>j&1);i=a
   for v in range(a):
    d=1+sum(v in p for p in H)-sum(v in p for p in G)
    if not 0<=d<=n-i:break
    G.update((v,j)for j in range(i,i+d));i+=d
   else:
    if (n-i)%2:continue
    G.update((j,j+1)for j in range(i,n,2))
    if not any(len(set(sum(p,())))==8 for p in combinations(G,4)):continue
    stats['hosts']+=1
    P=sorted(K.difference(G,H));ix={u:k for k,u in enumerate(P)}
    tri=[(sum(1<<ix[e]for e in combinations(t,2)),t)for t in combinations(I,3) if all(e in ix for e in combinations(t,2))]
    row=[[t for t in tri if t[0]>>j&1]for j in range(len(P))]
    def rec(b,out):
     if not b:stats['full']+=1;emit(list(H)+out);return
     cc=min(([z for z in row[j]if b&z[0]==z[0]]for j in range(len(P)) if b>>j&1),key=len)
     for u,t in cc:rec(b^u,out+[t])
    rec((1<<len(P))-1,[])

def full13(emit,stats):
 n=9;H={(0,5),(1,2),(3,4)};G={(0,1),(2,3),(4,5)}
 stats['hosts']+=1
 for b in blocks(H,G,n):
  stats['full']+=1;emit(b)
def hosts(t,write):
 st=Counter()
 if t==13:full13(write,st)
 elif t==14:full14(write,st)
 else:
  for H,G in (host15()if t==15 else host16()):
   st['hosts']+=1
   for b in blocks(H,G,t-4):st['full']+=1;write(b)
 return st

