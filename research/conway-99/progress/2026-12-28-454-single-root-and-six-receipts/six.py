from itertools import combinations,permutations,combinations_with_replacement,product
from collections import Counter, defaultdict
from pathlib import Path
import time,json,sys,hashlib
assert len(sys.argv)>=3, 'supply pinned five454.json and negative_star.json, optionally an output directory'
F454=Path(sys.argv[1]);FSTAR=Path(sys.argv[2]);assert hashlib.sha256(F454.read_bytes()).hexdigest()=='990d2720a25b7c586a4246119a59cce11a5a45754a65fd282a3343d10e8d66aa'
assert hashlib.sha256(FSTAR.read_bytes()).hexdigest()=='f71a61de422e21d9a3ffaa30541c839fe4715f9b407f70d8079f78cfd3eb0133'
OUT=Path(sys.argv[3]) if len(sys.argv)>3 else None
from functools import lru_cache
sq=tuple(combinations(range(5),2))
ban={'2.0','3.0','3.4','4.0'}
def parents(m):
 sh={}
 for st in json.loads(F454.read_bytes())['rows']:
  n,b=map(int,st.split('.'))
  if n!=m or st in ban:continue
  for p in product(permutations(range(m)),permutations(range(m,5))):
   t=sum((list(s) for s in p),[]);j=sum(1<<i for i,(a,c) in enumerate(sq) if b>>sq.index(tuple(sorted((t[a],t[c]))))&1)
   sh[j]=st
 return sh
D={m:parents(m) for m in range(6)};FIVE=200
def bit(i,j):
 a,b=sorted((i,j));return 1<<(b*(b-1)//2+a)
@lru_cache(maxsize=200000)
def amt(m,ye,no):
 return tuple((b,n) for b,n in D[m].items() if ye&~b==0 and not b&no)
def into(labels,yes,no):
 for c,(a,b) in enumerate(sq):
  if yes>>c&1:yield bit(labels[a],labels[b])
def compute_masks(m,pts,E,NO):
 bits=[bit(pts[i],pts[j]) for i,j in sq];ye=sum(1<<i for i,b in enumerate(bits) if b&E);ne=sum(1<<i for i,b in enumerate(bits) if b&NO)
 opts=[]
 for b,st in amt(m,ye,ne):
  AL=sum(v for k,v in enumerate(bits) if b>>k&1);NN=sum(bits)^AL
  opts.append((st,AL,NN))
 return opts
def upper(v,E):
 G=[0]*v
 for i,j in combinations(range(v),2):
  if E&bit(i,j):G[i]|=1<<j;G[j]|=1<<i
 return all((G[i]&G[j]).bit_count()<=2-int(bool(G[i]>>j&1)) for i,j in combinations(range(v),2))
def isoP(M):
 n=4
 def mm(p,v):return sum(1<<p[i] for i in range(n) if v>>i&1)
 return min(tuple(sorted(mm(p,x) for x in M)) for p in permutations(range(n)))
def cores(exceptional):
 if exceptional:
  for k in range(3):yield ((0,)*(3-k)+(1,)*k),1
 else:
  for M in combinations_with_replacement([m for m in range(16) if m.bit_count()>=2],3):
   if M!=isoP(M) or any((u&v).bit_count()>2 for u,v in combinations(M,2)):continue
   if any(sum(int((m>>i&1) and (m>>j&1)) for m in M)>2 for i,j in combinations(range(4),2)):continue
   yield M,4
def gen(M,np,T,exceptional):
 Q=[(i,j) for i,j in combinations(range(3),2)]; opts=[];c=3+np if exceptional else None;U=3+np+int(exceptional)
 PS=set(range(3,3+np));ns={};pair={};Z3=list(range(U,U+T));U+=T
 for i,m in enumerate(M):
  r=m.bit_count()-(0 if exceptional else 2);ns[i]=list(range(U,U+r));U+=r
 for i,j in Q:
  r=2-int(exceptional)-(M[i]&M[j]).bit_count()-T
  if r<0:return
  pair[i,j]=list(range(U,U+r));U+=r
 assert U<=18
 neigh=[set() for _ in range(3)]
 for i,m in enumerate(M):
  neigh[i]|={3+p for p in range(np) if m>>p&1}|set(ns[i])|set(Z3)
  if exceptional:neigh[i].add(c)
 for (i,j),K in pair.items():neigh[i]|=set(K);neigh[j]|=set(K)
 E=0;N=0
 for i in range(3):
  for j in range(i+1,U):
   if j in neigh[i]:E|=bit(i,j)
   else:N|=bit(i,j)
 if exceptional:
  N|=bit(c,3)
 if not upper(U,E):return
 for i,j in Q:
  missed=sorted(PS-(neigh[i]|neigh[j]));mm=[i,j]+missed;pp=[3-i-j]+ns[i]+ns[j]+pair[i,j]+Z3;pts=mm+pp;assert len(set(pts))==len(pts)==5,(pts,M,i,j,T)
  opts.append(compute_masks(len(mm),pts,E,N))
 for i in range(3):
  mm=sorted(set(range(3))-{i})+ns[i];pp=[i]+sorted(PS-neigh[i])+([c] if exceptional else []); pts=mm+pp
  assert len(pts)==len(set(pts))==5
  opts.append(compute_masks(len(mm),pts,E,N))
 if any(not o for o in opts):return
 out=set();cnt=0
 for x in product(*opts):
  ee=E;nn=N
  for s,a,b in x:ee|=a;nn|=b
  if ee&nn or not upper(U,ee):continue
  # Signed adjacency in the known nodes: each negative singleton or zero has
  # a fixed remaining demand among unlabelled, ordinary zero/single neighbors.
  Pmask=sum(1<<p for p in PS);NamedM=7;G=[0]*U
  for a,b in combinations(range(U),2):
   if ee&bit(a,b):G[a]|=1<<b;G[b]|=1<<a
  # Bounds if omitted unknown edges to positive sites; all M-neighbour flags fixed.
  val=[-2]*3+[1]*np+([2] if exceptional else [])+[0]*T+[-1]*sum(len(r) for r in ns.values())+[0]*sum(len(r) for r in pair.values())
  ok=True
  for v in range(U):
   fixed=sum(val[s] for s in range(U) if G[v]>>s&1)
   left=14-G[v].bit_count();mn=0;mx=0
   # All unlabelled stations of L are zero or single-negative; among unresolved
   # labelled-possibly-positive neighbours get the widest safe upper bound.
   for s in range(U):
    if s!=v and val[s]>0 and not ((ee|nn)&bit(v,s)):mx+=val[s]
   if left<0 or not fixed-left<=-4*val[v]-6<=fixed+mx:ok=False;break
  if ok:
   # Every common external station sees at most two points in any pair codegree;
   # known-only checks above already impose this. Preserve all other possibilities.
   pass
  if ok:out.add((tuple(sorted(w[0] for w in x[:3])),tuple(sorted(w[0] for w in x[3:]))));cnt+=int(ok)
 return out,cnt
def triads():
 out=[];tt=time.time()
 for ex in (True,False):
  r=0
  for M,np in cores(ex):
   for t in range(3):
    b=gen(M,np,t,ex)
    if not b or not b[0]:continue
    X,C=b;out.append([int(ex),list(M),t,C,[[*k[0],*k[1]] for k in sorted(X)]]);r+=len(X)
  B={tuple(v) for e,M,t,c,y in out if e==ex for v in y};print(ex,r,len(B),sum(c for e,m,t,c,y in out if e==ex),time.time()-tt,flush=True)
 raw=(json.dumps(out,separators=(',',':'))+'\n').encode()
 if OUT:(OUT/'six347.json').write_bytes(raw)
 assert (Path(__file__).parent/'six347.json').read_bytes()==raw
 cuts={i:{tuple(v) for e,m,t,c,X in out if e==i for v in X} for i in (0,1)}
 assert (len(cuts[0]),len(cuts[1]))==(202,21)
 assert [len(set(k[:3] for k in cuts[t]))for t in (0,1)]==[60,14]
 print('PASS all six receipts; original pair projections unchanged')
 return out


if __name__=='__main__':triads()
