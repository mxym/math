from itertools import product,combinations,permutations
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
def load(p):
 s=spec_from_file_location('decks',p/'boards.py');b=module_from_spec(s);s.loader.exec_module(b);return b
def boardfilter(A,X,W,sg,books):
 b=load(books);lens,rooms,_=b.phys(b.central());assert lens==[24,1,1,24] and len(rooms)==576
 T=range(len(X));I=range(7);H=range(7,14);V=range(14)
 G=[]
 for a,b0,c in permutations(range(1,8),3):
  d=[(a if i&1 else 0)^(b0 if i&2 else 0)^(c if i&4 else 0)for i in range(1,8)]
  if len(set(d))!=7:continue
  v=[next(x for x in range(1,8)if all(((x&i0).bit_count()-(j&i).bit_count())%2==0 for i,i0 in enumerate(d,1)))for j in range(1,8)]
  G.append(tuple(t-1 for t in d)+tuple(t+6 for t in v))
 assert len(G)==168
 const=sorted(t-1 for t in b.f0);assert len(const)==4
 # Any permutation on each shore of the common square is attainable, so the identification in b.central() loses nothing.
 perms={tuple(p[t]for t in const)for p in G if {p[t]for t in const}==set(const)};assert len(perms)==4
 pp=[next(p for p in G if {p[t]for t in const}==Z)for Z in X]
 edges=[{u,v}for u,v in product(I,H)if A(u,v)]
 def legal(mat,cs):
  for h,part in enumerate(cs):
   x=part
   while x:
    i=(x&-x).bit_length()-1;x&=x-1
    if any((mat[i]&u).bit_count()>v for u,v in zip(cs,b.cap[h])):return False
    if h<2:
     y=x
     while y:
      j=(y&-y).bit_length()-1;y&=y-1
      if mat[i]&mat[j]&~cs[1-h]:return False
  return True
 @lru_cache(None)
 def domain(c,j,k):
  p=pp[c];old=[int(p[i]>6)if p[i]in X[j] else 2 if p[i]in W[j]else 3 for i in V]
  roots=[{i}for i in V if (i>6)==(sg[c][j]<0)]if abs(k)==1 else edges
  opts=[]
  for x in roots:
   ws=(map(set,combinations([t for t in V if t not in x and (t>6)==(next(iter(x))>6)],3)) if abs(k)==1 else
       ({u,v}for u,v in product(I,H)if not ({u,v}&x)and all(not A(u,t)and not A(v,t)for t in x|{u,v})))
   for w in ws:
    new=[(int(t>6)^(k<0))if t in x else 2 if t in w else 3 for t in V]
    if any(old[t]!=new[t]for t in const):continue
    row=old+[new[t-1]for t in b.xx]
    opts.append(tuple(sum(1<<i for i,v in enumerate(row)if v==r)for r in range(4)))
  return sum(1<<i for i,mat in enumerate(rooms)if any(legal(mat,v)for v in opts))
 def run(M):
  for c in T:
   p=(1<<len(rooms))-1
   for j in T:
    if j!=c:p&=domain(c,j,M[c][j])
   if not p:return False
  return True
 return run
