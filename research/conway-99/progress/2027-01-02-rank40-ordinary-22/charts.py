from itertools import combinations,product,permutations
from collections import defaultdict,Counter
from pathlib import Path
def match(V):
 if not V:yield [];return
 a,*rest=V
 for b in rest:
  for r in match([i for i in rest if i!=b]):yield [(a,b),*r]
def hosts():
 mp=[(2,3),(4,5),(6,7)]
 assert sum(1 for m in match(list(range(2,12))))==945
 S=[]
 for m in match(list(range(2,12))):
  g={j:[]for j in range(2,12)}
  for a,b in m+mp:g[a].append(b);g[b].append(a)
  types=[];v=set(g)
  for i,j in mp:
   if (i,j)in m:break
  else:
   while v:
    x=v.pop();cc=[x]
    for u in cc:
     for i in g[u]:
      if i in v:cc.append(i);v.remove(i)
    types.append((sum(j>=8 for j in cc),len(cc)))
   k=tuple(sorted(types))
   if k not in [u for u,_ in S]:S.append((k,m))
 return S
def prod(a,b):return (3*(sum(i*j for i,j in zip(a[:3],b[:3]))+sum(a[:3])*sum(b[:3]))+a[3]*b[3])%7
def domain(m):
 ma={j:i for a,b in [(0,1),*m] for i,j in [(a,b),(b,a)]};old=[(1<<0)|(1<<i)|(1<<(i+1))for i in [2,4,6]];V=[]
 for c in combinations(range(12),3):
  if any(ma[u]in c for u in c):continue
  mask=sum(1<<i for i in c);sz=[(mask&o).bit_count()for o in old]
  if max(sz)>1:continue
  for p in product(*[[4]if k else [0,1,2] for k in sz]):
   for z in range(7):
    s=(*p,z)
    if prod(s,s)==2:V.append((mask,s))
 return V

from itertools import combinations_with_replacement
from math import comb
def tip(k,tt):
 out=[]
 for t in range(1,11):
  for y in range(t+1):
   for ll in combinations_with_replacement(range(5),12):
    c=(0,*[ll.count(j)for j in range(1,5)],0);d=sum(c)
    if y+d>min(k-1,12) or sum(j*c[j]for j in range(5))!=3*t-y:continue
    if tt[t]is not None and (y,*c[1:5])not in tt[t]:continue
    if d<2 or 3*t-2*y>comb(d,2)-max(0,d-6) or 3*t>comb(d+y,2)-max(0,d+y-6):continue
    n=sum(comb(j,2)*c[j]for j in range(1,5))
    if n>comb(t,2):continue
    L=[j for j in range(1,5)for _ in range(c[j])]
    if any(s+max(0,s-y)>d-1 for s in L):continue
    b=[min(j,t-y,max(0,d-1-j))for j in L]
    if sum(b)<3*(t-y):continue
    if sum(max(0,2*j-d+1) for j in L)>2*y:continue
    full=[[]]
    for j in L:
     full=[Q+[a]for Q in full for a in range(max(0,2*j+1-d,j-(t-y)),min(j,y)+1) if sum(Q)+a<=2*y and (not Q or j!=L[len(Q)-1]or a>=Q[-1])]
    if not any(sum(q)==2*y for q in full):continue
    out.append((t,y,d,c))
 return list(set(out))
def kind(t, y, d):
    # 5 is the maximum occupancy; only record whether each role is possible.
    return (d, 5 if t > y else 0, 5 if y else 0)


def tips(profiles):
    for t, y, d, c in profiles:
        T = kind(t, y, d)
        row = {"k": 1, "t": t, "y": y, "d": d,
               "sing": d - 1 if t == 1 else -c[1],
               (T, "P"): 2 * y, (T, "C"): t - y}
        for j in range(1, 6):
            row[T, j] = c[j]
        yield row


def edges(types):
    for T, U in combinations_with_replacement(sorted(types), 2):
        for j in range(1, 6):
            def counts(K):
                d, central, peripheral = K
                return range(max(0, 2*j+1-d, j-central), min(j, peripheral)+1)
            for u in counts(T):
                for v in counts(U):
                    if u + v > j:
                        continue
                    row = {}
                    for K, x in ((T, u), (U, v)):
                        for key, val in ((j, 1), ("P", x), ("C", j-u-v)):
                            row[K, key] = row.get((K, key), 0) - val
                    yield row


