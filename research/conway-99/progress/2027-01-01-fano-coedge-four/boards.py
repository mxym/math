from pathlib import Path
from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter,defaultdict
import itertools,collections,json,sys,hashlib
K=Path(__file__).resolve().parent
V=range(1,8)
sq=[frozenset([a,b]+[7+x for x in V if (x&a).bit_count()%2 and (x&b).bit_count()%2]) for a,b in combinations(V,2)]
edges=[(i,7+y) for i in V for y in V if (i&y).bit_count()%2]
assert len(sq)==21 and len(edges)==28
def div(j):
 cent={1}if j==1 else {1,8}
 blind=[set(a)for a in combinations(range(2,8),3)]if j==1 else [{p,7+q}for p in range(2,8)for q in range(2,8)if not p&1 and not q&1 and not(p&q).bit_count()%2]
 return cent,blind
def private(S):
 a,b=sorted(s for s in S if s<=7);u,v=sorted(s-7 for s in S if s>7);return {a^b,7+(u^v)}
def rootcls(S,x,sg=1):
 if x in S:return int((x<=7)!=(sg>0))
 return 2 if x in private(S)else 3
def pop(j,s):
 a=s;b=s^(j<0);m=[[0]*4 for _ in range(4)]
 if abs(j)==4:
  m[0][int(j<0)]=2;m[1][int(j>0)]=2
  m[0][2]=m[1][2]=m[2][0]=m[2][1]=1;m[2][2]=5
 elif abs(j)==2:
  m[0][int(j<0)]=1;m[1][int(j>0)]=1
  m[0][2]=m[1][2]=m[2][0]=m[2][1]=1;m[2][2]=2
 else:m[a][b]=1;m[a][2]=m[2][b]=m[2][2]=3
 for u,t in enumerate([7,7,15]):m[u][3]=t-sum(m[u]);m[3][u]=t-sum(row[u]for row in m)
 m[3][3]=70-sum(m[3]);return m
def bb(x,y):
 return x<=7<y and (x&(y-7)).bit_count()%2==1 or y<=7<x and (y&(x-7)).bit_count()%2==1
cap=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
def group(j,rev):
 G=[];L=range(1,8)
 for aa in permutations(L,3):
  if aa[0]^aa[1]==aa[2]:continue
  g=[(aa[0]if u&1 else 0)^(aa[1]if u&2 else 0)^(aa[2]if u&4 else 0)for u in range(8)]
  h=[next(v for v in range(8)if all(((v&g[t]).bit_count()-(u&t).bit_count())%2==0 for t in (1,2,4)))for u in range(8)]
  if g[1]!=1 or(j==2 and h[1]!=1):continue
  z=(0,)+tuple((x+7 if rev else x)for x in g[1:])+tuple((x if rev else x+7)for x in h[1:]);S=tuple(sq.index(frozenset(z[x]for x in t))for t in sq);G.append((z,S))
 return G
p,q=1,8
edge={p,q}; ss=[s for s in sq if edge<=s]; f0=ss[0]; bs=list(map(frozenset,div(2)[1]));V=range(1,15);xx=[x for x in V if x not in f0];hi={x:(x-1 if x in f0 else 14+xx.index(x))for x in V}
def sign(x):return int(x>7)
def weak(W,x):return sign(x)if x in edge else 2 if x in W else 3
def phys(C):
 fields=C;f,h,*z=C;L=24;hidx=hi;fixed=f0
 M0=[0]*L;must=[0]*L;no=[0]*L
 def put(B,x,y):B[x]|=1<<y;B[y]|=1<<x
 for x,y in combinations(range(1,15),2):
  for a0,b0 in [(x-1,y-1),(hidx[x],hidx[y])]:put(M0 if bb(x,y)else no,a0,b0)
 for x,y in combinations(range(L),2):
  if any(cap[C[x]][C[y]]==0 for C in fields):put(no,x,y)
 for i,C in enumerate(z):
  for k,P in enumerate(z[:i]):
   v=[ii for ii in range(L)if C[ii]<2 and P[ii]<2]
   if len(v)==2:put(must,*v)
 for i in range(L):
  if (M0[i]|must[i])&no[i]:return [],[],fields
  M0[i]|=must[i]
 cl=[[sum(1<<k for k,t in enumerate(C)if t==z)for z in range(4)]for C in fields]
 masks=[[((1<<L)-1)for s in range(x)]for x in range(L)]
 for x in range(L):
  for y in range(x):
   for C,cl0 in zip(fields,cl):
    if C[x]==C[y]and C[x]<2:masks[x][y]&=cl0[1-C[x]]
 rules=[[(m,u)for C,cs in zip(fields,cl) for m,u in zip(cs,cap[C[x]])if u<m.bit_count()]for x in range(L)]
 def ok(M):
  for x,B in enumerate(M):
   if any((m&B).bit_count()>u for m,u in rules[x]):return False
   for y,mask in enumerate(masks[x]):
    z=B&M[y]
    if z&~mask or z.bit_count()>2-(B>>y&1):return False
  return True
 if not ok(M0):return [],[],fields
 groups=[]
 for s,t in product(range(2),repeat=2):
  E=[x-1 for x in xx if f[x-1]==s and h[x-1]==3 and not any(M0[x-1]>>hidx[k]&1 for k in range(1,15)if int(k>7)==t)]
  T=[hidx[x]for x in xx if h[hidx[x]]==t and f[hidx[x]]==3 and not any(M0[hidx[x]]>>(k-1)&1 for k in range(1,15)if int(k>7)==s)]
  if len(E)!=len(T):return [],[],fields
  pp=[list(zip(E,p))for p in permutations(T)if all(not(no[x]>>y&1)for x,y in zip(E,p))]
  if not pp:return [],[],fields
  groups.append(pp)
 rooms=[]
 def rec(i,m):
  if i==len(groups):rooms.append(m);return
  for es in groups[i]:
   v=m[:]
   for x,y in es:put(v,x,y)
   if ok(v):rec(i+1,v)
 rec(0,M0)
 return [len(t)for t in groups],rooms,fields
def central():
 return [[sign(x)for x in V]+[rootcls(f0,x)for x in xx],[rootcls(f0,x)for x in V]+[sign(x)for x in xx]]
def cat(C,ang):
 d=[]
 for (i,j),a in zip(itertools.combinations(range(len(C)),2),ang):
  m=pop(a,0);z=collections.Counter(zip(C[i],C[j]))
  if any(m[x][y]<h for (x,y),h in z.items()):return
  d.append(tuple(tuple(m[x][y]-z[x,y]for y in range(4))for x in range(4)))
 return d
def arms():
 # A weak-other arm meets each central axis in exactly pq and the chosen blind pair.
 # Or an arm may meet the second central axis at a square through pq, necessarily not f0.
 for sa in [None]+[f for f in ss if f!=f0]:
  for sa_w in bs if sa is None else [None]:
   for sb_w in bs:
    pre=[weak(sa_w,x)if sa is None else rootcls(sa,x)for x in V];oth=[weak(sb_w,x)for x in V];assert all(pre[z-1]==oth[z-1]for z in f0)
    yield (4 if sa else 2,2),pre+[oth[x-1]for x in xx]
def inputs():
 L=list(arms());A,B=central()
 for graph in [2,3]:
  # F,G and H,I share two (strong) squares; H connects F in P4 only.
  for i,(a,U)in enumerate(L):
   if a!=(graph==3 and 4 or 2,2):continue
   for j,(d,Y)in enumerate(L):
    if d!=(2,2)or(graph==2 and j<i):continue
    C=[A,B,U,Y];T=cat(C,(4,a[0],2,2,2,4))
    if T:yield graph,i,j,C,T
@lru_cache(None)
def masks(j):
 sel=sum(1<<(x-1)for x in f0)
 I=[0]+[(1<<(x-1))|(1<<(y-1))for x in range(1,8)for y in range(8,15)]
 J=[0]+[(1<<hi[x])|(1<<hi[y])for x in range(1,8)for y in range(8,15)]
 return [(i|j,2+bool(i),2+bool(j))for i in I for j in J if i&sel==j&sel]

assertions={}
def maps(C,j):
 # True rooted automorphisms fixing the distinguished edge as a set, the square, and the two anchor fields ordered or legally permuted.
 perms={2:[(d,2+d2)for d in(0,1)for d2 in(0,1)],3:[(0,2)]}[j]
 for sw,armfirst in perms:
  for rev in range(2):
   for a,_ in group(2,rev):
    if {a[x]for x in f0}!=f0:continue
    for b,_ in group(2,rev):
     if not all(a[x]==b[x]for x in f0):continue
     if sw:im=[hi[a[x]]for x in V]+[b[x]-1 for x in xx]
     else:im=[a[x]-1 for x in V]+[hi[b[x]]for x in xx]
     assert len(set(im))==24
     order=[sw,1-sw,armfirst,5-armfirst];T=[[-1]*24 for x in range(4)]
     for i,jj in enumerate(order):
      for x,k in enumerate(im):
       z=C[jj][x];T[i][k]=(z^rev)if z<2 else z
     sig=tuple(sum(1<<x for x,t in enumerate(z)if t==2)for z in T)+tuple(sum(1<<x for x,t in enumerate(z)if t==0)for z in T[2:])
     full=tuple(tuple(c)for c in T);assert assertions.setdefault((j,sig),full)==full
     yield sig,im
def code(m,perm):
 fs=[(x,y)for x in range(24)for y in range(x)if m[x]>>y&1]
 return min(sum(1<<(max(a,b)*(max(a,b)-1)//2+min(a,b))for x,y in fs for a,b in [(p[x],p[y])])for p in perm)
def cases():
 out={}
 for j,i,k,C,T in inputs():
  rec=list(maps(C,j));key=min(z[0]for z in rec);per=[t for a,t in rec if a==key]
  for m in phys(C)[1]:
   kk=j,key,code(m,per)
   if kk not in out:out[kk]=(j,i,k,C,T,m)
 return list(out.values())
def raw(m,C,j,tab):
 h=len(C);K=len(m);q=tuple(combinations(range(h),2));typ=[[sum(1<<i for i,x in enumerate(c)if x==t)for t in range(4)]for c in C]
 req=[(1<<i|1<<k)for i,k in combinations(range(K),2)if (m[i]&m[k]).bit_count()==2-(m[i]>>k&1)]
 out=[]
 low={(i,t):0 for i in range(2,h) for t in (0,1)}
 for i,t in low:
  for x,tx in enumerate(C[i]):
   if tx==t:low[i,t]|=m[x]&~typ[i][1-t]
 for v,a,b in masks(j):
  if any(v&g==g for g in req)or any((v&t).bit_count()>2-(v>>i&1)for i,t in enumerate(m)):continue
  opts=[]
  for i in range(2,h):
   cnt=[(v&t).bit_count()for t in typ[i]]
   opts.append([k for k in range(4)if all(x<=y for x,y in zip(cnt,cap[k])) and (not cnt[0]>1 or k==1) and (not cnt[1]>1 or k==0) and (k>=2 or not v&low[i,k])])
  for pp in product(*opts):
   z=(a,b,*pp)
   if all(F[z[i]][z[k]]>0 for F,(i,k)in zip(tab,q)):out.append((v,z))
 return out
def lines(m,C,cols,M):
 h=len(C);K=len(m);n=99-K
 adj=[0]*K;terms=[[0]*4 for i in C]
 for l,(v,z)in enumerate(cols):
  w=1<<l
  for i,t in enumerate(z):terms[i][t]|=w
  while v:
   bit=v&-v;adj[bit.bit_length()-1]|=w;v-=bit
 yield (1<<len(cols))-1,n
 for x in range(K):
  yield adj[x],14-m[x].bit_count()
  for y in range(x):yield adj[x]&adj[y],2-(m[x]>>y&1)-(m[x]&m[y]).bit_count()
 for i,c in enumerate(C):
  for t,g in enumerate((7,7,15)):
   T=sum(1<<a for a,s in enumerate(c)if s==t)
   yield terms[i][t],g-T.bit_count()
   for x in range(K):yield terms[i][t]&adj[x],cap[c[x]][t]-(m[x]&T).bit_count()
 for L,(i,k)in zip(M,combinations(range(h),2)):
  for a,b in product(range(3),repeat=2):yield terms[i][a]&terms[k][b],L[a][b]
def elim(rr,ii,n):
 U=(1<<n)-1
 for a,k in rr:
  if k<0:return 'negative'
  if k==0:U&=~a
 for depth in range(12):
  ds={}
  for a,k in rr:
   a&=U
   if a in ds and k!=ds[a]or not a and k:return 'inconsistent'
   ds[a]=k
  pos=sorted([(a.bit_count(),v,a)for a,v in ds.items()if a and v]);drop=0
  for i,(na,v,a)in enumerate(pos):
   for _,w,b in pos[i+1:]:
    if w>v or a&b!=a:continue
    if w<v:return 'contained'
    drop|=b^a
  if not drop:break
  U&=~drop
 return None

def serial(obj,m):return json.dumps([obj,list(m)],separators=(',',':'))
def price(rr,n,p):
 weights=p[1];assert len(set(i for i,x in weights))==len(weights) and all(0<=i<len(rr) and type(x)is int for i,x in weights)
 t=sum(rr[i][1]*x for i,x in weights);assert t==-p[0]<0
 assert all(sum(x for i,x in weights if rr[i][0]>>k&1)>=0 for k in range(n))
 return -t,len(weights)

def role(z,p,r):return tuple((z[i]^r)if z[i]<2 else z[i]for i in p)
def mlabel(m,S):return sum(1<<i for i,x in enumerate(S)if m>>x&1)
def setup(row,p=(0,1,2,3),r=0):
 j,i,k,C,M,m=row;Z=[role(t,p,r)for t in zip(*C)];S=tuple(sorted((x for x in range(24)if min(C[2][x],C[3][x])<2),key=lambda x:Z[x]))
 assert len(S)==(2 if j==2 else 4) and len({Z[x]for x in S})==len(S)
 sk=tuple((Z[x],mlabel(m[x],S))for x in S)
 ds=tuple(sorted(Counter((Z[x],mlabel(m[x],S))for x in range(24)if x not in S).items()))
 return sk,ds,S
def build(j,dir):
 dir=Path(dir);dir.mkdir(parents=True,exist_ok=True)
 rows=cases();print('single boards',Counter(r[0]for r in rows),flush=True)
 assert Counter(r[0]for r in rows)=={2:1276,3:1690} and len(assertions)==135
 low=range(2 if j==2 else 1)
 G=[((2+f,3-f,s,1-s),r)for f,s,r in product(low,low,range(2))]
 inv=[G.index((tuple(p.index(i)for i in range(4)),r))for p,r in G]
 templates={};sigs={}
 for i,row in enumerate(rows):
  if row[0]==j:sigs[i]=[templates.setdefault(setup(row,p,r)[:2],len(templates))for p,r in G]
 D={};stats=Counter()
 rawfile=dir/f'rows-{j}.dat'
 with rawfile.open('w')as out:
  for i,rrr in enumerate(rows):
   if rrr[0]!=j:continue
   _,a,b,C,M,m=rrr;X=raw(m,C,4,M);rr=list(lines(m,C,X,M));fail=elim(rr,None,len(X))
   if fail is not None:stats[fail]+=1;continue
   U=(1<<len(X))-1
   for bits,rhs in rr:
    assert rhs>=0
    if rhs==0:U&=~bits
   X=[u for l,u in enumerate(X)if U>>l&1];sk,ds,S=setup(rrr)
   present={(t,mlabel(w,S))for w,t in X if min(t[2:])<2}
   ma=sum(1<<u for (z,d),u in templates.items()if z==sk and all(k in present for k,_ in d))
   if not ma:stats['no opposite shape']+=1;continue
   D[i]=(ma,sigs[i]);stats['keep']+=1
   def enc(t):return sum(v<<(2*k)for k,v in enumerate(t))
   print(i,len(X),file=out);print(*m,file=out);print(*map(enc,zip(*C)),file=out);print(*(y*256+enc(t)for y,t in X),file=out)
 print('screens',j,stats,flush=True)
 with(dir/f'boards-{j}.clean').open('wb')as out:out.write((str(len(D))+'\n').encode());out.write(rawfile.read_bytes())
 rawfile.unlink();num=0
 with(dir/f'pairs-{j}.clean').open('w')as out:
  for i,(ma,sa)in D.items():
   for k,(mb,sb)in D.items():
    if i>k:continue
    for g in range(len(G)):
     if ma>>sb[g]&1 and mb>>sa[inv[g]]&1:print(i,k,g,file=out);num+=1
 print('candidate pair embeddings',j,num,flush=True)
if __name__=='__main__':
 build(int(sys.argv[1]),sys.argv[2])
