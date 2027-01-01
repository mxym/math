from itertools import combinations,product
from collections import Counter,defaultdict
from math import comb
from functools import cache
def qsq(s,n):
 if not n:return 0 if not s else 10**7
 x,y=divmod(s,n)
 return x*x*(n-y)+(x+1)**2*y
@cache
def subs(w):
 return [frozenset(s)for k in range(1,len(w)+1) for s in combinations(sorted(w),k)]
def run(n,m,B):
 def accept(V,row):
  cells=Counter()
  for s in reversed(subs(V)):cells[s]=row[s]-sum(v for t,v in cells.items()if t>s)
  cells[frozenset()]=U=99-sum(cells.values())
  if min(cells.values())<0 or qsq(15*n,U)>B:return False
  if B-90*n+9*U<8 and 9*qsq(5*n,U)>B:return False
  part=[(s,v)for s,v in cells.items()if v]
  if len(V)>2:
   blocks=[(v,14*v,14*v+4*comb(v,2))if s==V else (v,10*v,14*v+4*comb(v,2)-qsq(4*v,cells[V-s]))for s,v in part if len(s)>=len(V)-1]
   for k in range(1,len(blocks)+1):
    for take in combinations(blocks,k):
     y,d,h=map(sum,zip(*take));h+=4*sum(a[0]*b[0]for a,b in combinations(take,2))
     W=15*n;Y=3*n*y
     if h*U<d*d or max(0,d*W-U*Y)**2>(U*h-d*d)*(U*B-W*W):return False
     if any(qsq(W+i*d,U)>B+2*i*Y+i*i*h for i in range(1,6)):return False
  for x in V:
   rows=[(s,c)for s,c in part if x in s]
   outside=[(s,c)for s,c in part if x not in s]
   choices={s:[(t,v)for t,v in rows if not t&s]for s,c in outside}
   for J in subs(V-{x}):
    z=sum(c for s,c in rows if not s&J)
    need=14*z;weight=0;steps=[]
    for s,c in outside:
     a=sum(v for t,v in choices[s]if not t&J);b=sum(v for t,v in choices[s]if t&J)
     l=max(0,4-b);h=min(4,a)
     if h<l:return False
     need-=c*l;weight+=c*comb(l,2);steps+=list(range(l,h))*c
    if not 0<=need<=len(steps) or weight+sum(sorted(steps)[:need])>z*(z-1):return False
  return True
 # Add one labelled subset at a time; for each partial face require a prefix
 # of a previously viable labelled diagram. No second face is glued.
 layers=[[],[{frozenset({0}):22}]]
 for z in range(2,m+1):
  V=frozenset(range(z));order=subs(V);dicts=[]
  faces=[]
  for x in V:
   labels=[s for s in order if x not in s]
   # local labels are relabelled in increasing order
   seen=defaultdict(set)
   for smaller in layers[-1]:
    old=tuple(smaller[s]for s in subs(frozenset(range(z-1))))
    for j,s in enumerate(labels):
     seen[(s,old[:j])].add(old[j])
   faces.append((labels,seen))
  def visit(tab):
   s=order[len(tab)]
   if s==V:
    high=min(tab[V-{x}]for x in V)
    for top in ((1,8) if z==2 else (3,4) if z==3 and high==8 else range(high+1)):
     full=tab|{s:top}
     if accept(V,full):dicts.append(full)
    return
   opt=None
   for x in V-s:
    lab,see=faces[x]
    vals=see[s,tuple(tab[w]for w in lab[:lab.index(s)])]
    opt=vals if opt is None else opt&vals
    if not opt:return
   for t in opt:visit(tab|{s:t})
  visit({});layers.append(dicts);print(n,z,len(dicts),flush=True)
  if not dicts:break
 return list(map(len,layers[2:]))
for n,m,cap,expected in [(9,4,399,[2,7,0]),(8,5,328,[2,8,9,0]),(7,6,263,[2,8,61,61,0])]:
 assert run(n,m,cap)==expected
print('PASS alternate labeled diagrams')
