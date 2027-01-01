"""Rebuild cube-containing double-grid flags and sew TWO at an identical cube.
Standard library only; numbers are exact.  Zhang, Yongxian.
"""
from collections import Counter,defaultdict
from itertools import product,combinations,permutations
from functools import lru_cache

def seq(m):
 return tuple(i for i in range(8) if (m>>i)&1)
def act(m,p):
 return sum(1<<p[i] for i in seq(m))
def geom(C):
 g=[1<<(i^1) for i in range(8)]
 for i,r in enumerate(C):
  for j in seq(r):
   g[i]|=1<<(4+j); g[4+j]|=1<<i
 return tuple(g)
def mats():
 p4=[p for p in permutations(range(4)) if all(p[i^1]==(p[i]^1) for i in range(4))]
 S=set()
 for C in product((3,5,9,6,10,12),repeat=4):
  if any(sum(c>>j&1 for c in C)!=2 for j in range(4)):continue
  g=geom(C)
  if any(((g[i]&g[j]).bit_count() + (g[i]>>j&1))>2 for i,j in combinations(range(8),2)):continue
  S.add(min(tuple(act(C[i],q) for i in p) for p in p4 for q in p4))
 return sorted(S)
def signs(g):
 return [s for s in range(1,256,2) if s.bit_count()==4 and all((s&ne).bit_count()==(1 if s>>i&1 else 2) for i,ne in enumerate(g))]
@lru_cache(None)
def aut(g):
 return [p for p in permutations(range(8)) if all(act(g[i],p)==g[p[i]] for i in range(8))]
def doublepairs(g):
 b=[[],[],[]]
 for i,j in combinations(range(8),2):
  n=2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()
  assert n>=0
  b[(i>=4)+(j>=4)]+=[(1<<i)|(1<<j)]*n
 assert [len(q) for q in b]==[6,8,6]
 return b
def choices(U,V):
 # sorted multiset on each shore; pair all labels within one sign class.
 banks=[{}, {}, {}]
 for h,(a,b) in enumerate(zip(doublepairs(U),doublepairs(V))):
  seen=set()
  for perm in set(permutations(b)):
   rows=tuple(sorted(zip(a,perm)))
   if rows in seen:continue
   seen.add(rows)
   cnt=Counter(t for u,v in rows for t in ((i,j) for i in seq(u) for j in seq(v)))
   if max(cnt.values())>2:continue
   if any((u&x).bit_count()+(v&y).bit_count()>2 for (u,v),(x,y) in combinations(rows,2)):continue
   banks[h][rows]=cnt
 # one-U/one-V exterior roots are possible only at opposite named signs,
 # but for equal named signs *every* one of the two common neighbors is a double.
 def rect(i,j):return tuple((x,y) for x in range(i,i+4) for y in range(j,j+4))
 # First four on both cubic components are positive. A double sees
 # the same number of positives in U and V.
 LL,RR=rect(0,0),rect(4,4)
 indices=[defaultdict(list),defaultdict(list)]
 for w,box,idx in [(0,LL,0),(2,RR,1)]:
  for rows,count in banks[w].items(): indices[idx][tuple(count[k] for k in box)].append(rows)
 au=[p for p in aut(U) if act(15,p)==15]
 av=[p for p in aut(V) if act(15,p)==15]
 orbit=set()
 for middle,mcount in banks[1].items():
  for left,right in product(indices[0].get(tuple(2-mcount[k] for k in LL),()),indices[1].get(tuple(2-mcount[k] for k in RR),())):
   rows=tuple(sorted(middle+left+right))
   if rows in orbit:continue
   if any((u&x).bit_count()+(v&y).bit_count()>2 for (u,v),(x,y) in combinations(rows,2)):continue
   up={u:tuple(act(u,p) for p in au) for u,v in rows};vp={v:tuple(act(v,p) for p in av) for u,v in rows}
   for a,b in product(range(len(au)),range(len(av))):
    orbit.add(tuple(sorted((up[u][a],vp[v][b]) for u,v in rows)))
   yield rows
def run():
 cls=[geom(C) for C in mats()]
 spl=[len(signs(g)) for g in cls]
 assert sorted(spl)==[1,1,1,3]
 U=cls[spl.index(3)]; H=signs(U)
 assert all((i^j).bit_count()==4 for i,j in combinations(H,2))
 assert all(sum((U[i]&U[j]).bit_count()==0 and (U[i]>>j&1)==0 for j in range(8) if i!=j)==1 for i in range(8))
 # As U is *distinguished*, do not interchange components even when both cubes.
 X=[]
 for V in cls:
  X += [(V,rows) for rows in choices(U,V)]
 print('colored connected cubic types / sign-split counts',len(cls),spl,'distinguished-cube pair chart counts',[sum(k==V for k,_ in X) for V in cls],flush=True)
 # choose ordered pair of actual axes; enumerate unordered chart indices, 
 # since the two labels V,W have no prior order. All cube identifications used.
 c=Counter()
 for ix,(_,X0) in enumerate(X):
  for _,Y0 in X[ix:]:
   for p in aut(U):
    if (15^act(15,p)).bit_count()!=4:continue
    c[0]+=1
    XX=defaultdict(list);YY=defaultdict(list)
    for a,v in X0:XX[a].append(v)
    for a,w in Y0:YY[act(a,p)].append(w)
    keys=sorted(XX)
    assert set(XX)==set(YY) and all(len(XX[u])==len(YY[u]) for u in keys)
    assert sorted(map(len,XX.values()))==[1]*12+[2]*4
    for pools in product(*(permutations(YY[a]) for a in keys)):
     c[1]+=1
     marks=[(a,v,w) for a,pool in zip(keys,pools) for v,w in zip(XX[a],pool)]
     if all((a&b).bit_count()+(v&k).bit_count()+(w&l).bit_count()<=2 for (a,v,w),(b,k,l) in combinations(marks,2)):c[2]+=1
 assert c[2]==0 and c[1]==16*c[0] and c[0]==32*len(X)*(len(X)+1)//2
 print('chart pairs with orthogonal identification / all lifts / survive',c[0],c[1],c[2])
 return tuple(sum(k==V for k,_ in X) for V in cls),c[1]
if __name__=='__main__':assert run()==((2,2,1,4),23040)
