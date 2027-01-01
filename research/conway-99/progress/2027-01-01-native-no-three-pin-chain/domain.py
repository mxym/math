# Direct reconstruction of the signed Fano boards; shared code after the four-cap-six pair atlas.
from itertools import combinations,permutations,product
from collections import Counter

# indices 0,1,2,3 central positive1,2 negative3,7. 10 sites per arm ordered by sign, private at index4 each.
A,B=[4,7,5,6,3],[1,5,2,6,4]
C=[1,2,3,7]
def hit(x,y):return (x&y).bit_count()%2
def base(n):
 G=[0]*(4+10*n)
 def edge(i,j):
  G[i]|=1<<j;G[j]|=1<<i
 for i,j in product(range(2),range(2,4)):edge(i,j)
 for z in range(n):
  i0=4+10*z
  for i in range(5):
   for j in range(2):
    if hit(A[i],C[j+2]):edge(i+i0,j+2)
    if hit(B[i],C[j]):edge(i+5+i0,j)
   for j in range(5):
    if hit(A[i],B[j]):edge(i+i0,j+5+i0)
 return G
def ruled(G):
 for i in range(len(G)):
  for j in range(i):
   if (G[i]&G[j]).bit_count()+(G[i]>>j&1)>2:return True
 return False
def edge(G,i,j):G[i]|=1<<j;G[j]|=1<<i
def arms(G,i,j,a,b,t):
 G=G.copy();p=4+i*10;q=4+j*10
 for h,k in enumerate(a):edge(G,p+h,q+k)
 for h,k in enumerate(b):edge(G,p+5+h,q+5+k)
 if not t:
  edge(G,p+4,q+9);edge(G,p+9,q+4)
 return G
def pairs(t):
 G=base(2);out=[]
 for a,b in product(permutations(range(4 if t else 5)), repeat=2):
  g=arms(G,0,1,a,b,t)
  if ruled(g):continue
  out.append((a,b))
 return out
from itertools import product,permutations,combinations
from collections import defaultdict,Counter
from functools import lru_cache
def amap():
 A0=[1,2]+A;B0=[3,7]+B;em=(0,1,4,5,6,7,8);en=(2,3,9,10,11,12,13)
 L=[];groups=defaultdict(list)
 for flip in (0,1):
  tarA,tarB=(en,em) if flip else (em,en)
  a,b=(B0,A0)if flip else(A0,B0)
  for c in permutations(range(1,8),3):
   if c[0]^c[1]==c[2]:continue
   cv=[(c[0] if t&1 else 0)^(c[1] if t&2 else 0)^(c[2] if t&4 else 0)for t in range(8)]
   invd=[next(y for y in range(8) if all(hit(z,x)==hit(cv[z],y)for z in (1,2,4)))for x in range(8)]
   p=[-1]*14
   for j,x in zip(em,A0):p[j]=tarA[a.index(cv[x])]
   for j,x in zip(en,B0):p[j]=tarB[b.index(invd[x])]
   if max(p[:4])>3:continue
   groups[tuple(p[:4])].append(p)
 for perm in (u for group in groups.values() for u in group):
  bg=base(1);assert sorted(perm)==list(range(14)) and set(perm[:4])==set(range(4))
  assert all(((bg[i]>>j)&1)==((bg[perm[i]]>>perm[j])&1)for i in range(14)for j in range(14))
 return groups
def board(t,pair):
 a,b=pair;G=arms(base(2),0,1,a,b,t)
 return G
def cols(t,G):
 def mask(*args):return sum(1<<j for j in args)
 Plus=[mask(0,1,*range(4+i*10,9+i*10))for i in range(2)]
 Min=[mask(2,3,*range(9+i*10,14+i*10))for i in range(2)]
 z=defaultdict(set);H={}
 for i in range(2):
  for m in [0]+[(1<<a)|(1<<b) for a,b in product(range(24),repeat=2)if (Plus[i]>>a&1)and(Min[i]>>b&1)]:
   z[i,m&15].add(m)
 bad=[sum(1<<j for j in range(24)if i!=j and (G[i]&G[j]).bit_count()+(G[i]>>j&1)==2)for i in range(24)]
 for h in range(16):
  for m,n in product(z[0,h],z[1,h]):
   x=m|n
   if not any((bad[i]&x) or (G[i]&x).bit_count()>1 for i in range(24) if x>>i&1) and all((g&x).bit_count()<=2 for g in G):
    H[x]=(int(not m),int(not n))
 return H
def subset(x):
 while x:
  a=x&-x;x^=a;yield a.bit_length()-1
def mk(s):return sum(1<<i for i in s)

from collections import deque
D=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
P=[mk((0,1,*range(4,9))),mk((0,1,*range(14,19)))]
M=[mk((2,3,*range(9,14))),mk((2,3,*range(19,24)))]
W=[mk((18,23)),mk((8,13))]
def ftyp(i,x):return 0 if P[i]>>x&1 else 1 if M[i]>>x&1 else 2 if W[i]>>x&1 else 3
def quota(j,x):
 m=[[0]*4 for _ in range(4)]
 if j==4:
  m[0][0]=m[1][1]=2
  m[0][2]=m[1][2]=m[2][0]=m[2][1]=1;m[2][2]=5
 else:
  assert j==-1 and x==1
  m[1][0]=1;m[1][2]=m[2][0]=m[2][2]=3
 for a,num in enumerate((7,7,15)):
  m[a][3]=num-sum(m[a]);m[3][a]=num-sum(t[a]for t in m)
 m[3][3]=70-sum(m[3]);return m
def anchored():
 S=set(pairs(True));L=sorted(S);ans=[];maps=amap()
 for a,b in L:
  if (a,b)not in S:continue
  ans.append((a,b));e=list(enumerate(a))+[(i+5,j+5)for i,j in enumerate(b)]
  for gs in maps.values():
   for f,g in product(gs,repeat=2):
    if f[0]>1:continue
    A=sorted((f[i+4]-4,g[j+4]-4)for i,j in e);c=(tuple(j for i,j in A if i<5),tuple(j-5 for i,j in A if i>=5));assert c in L
    S.discard(c)
 assert not S and len(ans)==60;return ans
def trace(G):
 a=[]
 for u,v in combinations(subset(P[0]),2):
  y=tuple(subset(G[u]&G[v]&M[0]));assert len(y)==2
  s=mk((u,v,*y))
  if s&15:continue
  w=mk(j for j in subset(P[0]|M[0])if not s>>j&1 and not G[j]&s)
  assert w.bit_count()==2
  for t in subset(M[1]):
   for b in combinations(subset(M[1]^(1<<t)),3):
    rb=(1<<t,mk(b));row=[]
    for x in range(24):
     if (P[0]|M[0])>>x&1:c=int(x in subset(M[0])) if s>>x&1 else 2 if w>>x&1 else 3
     else:c=None
     if (P[1]|M[1])>>x&1:
      d=0 if x==t else 2 if rb[1]>>x&1 else 3
      if c!=None and c!=d:break
      c=d
     row.append(c)
    if len(row)!=24:continue
    B=[mk(x for x,v in enumerate(row)if v==j)for j in range(4)]
    if any((G[x]&B[t]).bit_count()>D[c][t]for x,c in enumerate(row)for t in range(4)):continue
    if any((G[i]&G[j])&~B[1-c]for c in (0,1)for i,j in combinations(subset(B[c]),2)):continue
    a.append(tuple(row))
 return a
def marks(G):
 for p in range(2):
  for q,r in product(range(9,13),range(19,23)):
   if all(not(G[i]>>j&1)for i,j in combinations((p,q,r),2)):yield p,q,r
def pre(G):
 A=[(i,j)for i,j in combinations(range(24),2)]
 ids={a:25+i for i,a in enumerate(A)}
 b=[75]+[14-g.bit_count()for g in G]+[2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()for i,j in A]
 X=sorted(cols(True,G))
 cols0=[[0]+[1+i for i in subset(m)]+[ids[k]for k in combinations(subset(m),2)]for m in X]
 return b,X,cols0
def matrix(G,cc,h,old):
 b,X,Y=old;b=b[:];C=mk(cc);HH=[mk(i for i,v in enumerate(h)if v==t)for t in range(4)];u=len(b)
 for i in range(24):b.extend([D[h[i]][t]-(G[i]&HH[t]).bit_count()for t in range(4)]+[4*(i not in cc)-(G[i]&C).bit_count()])
 v=len(b)
 for l in range(2):
  a=quota(4,0)if l==0 else quota(-1,1)
  for x in range(24):a[ftyp(l,x)][h[x]]-=1
  b+=sum(a,[])
 n=len(b);b.extend(s-sum(h[i]==t for i in cc)for t,s in enumerate([1,1,0,20]))
 if min(b)<0:return b,[]
 O=[]
 for m,cc0 in zip(X,Y):
  c=[(m&t).bit_count()for t in HH]
  a=[3 if m&P[l]else 2 for l in range(2)];base=[v+4*a[0],v+16+4*a[1]]
  for ht in range(4):
   if any(x>y for x,y in zip(c,D[ht])):continue
   q=cc0+[p+ht for p in base]+[u+5*i+ht for i in subset(m)]
   if all(b[i]for i in q):
    O.append(q)
    if not m&C and ht!=2 and a==[3,3]:
     f=[n+ht]+[u+5*i+4 for i in subset(m)]
     if all(b[i]for i in f):O.append(q+f)
 return b,O
def propagate(b,O):
 if min(b)<0:return True
 L=[0]*len(O);U=[min(b[i]for i in c)for c in O];R=[[]for t in b]
 for j,col in enumerate(O):
  for i in col:R[i].append(j)
 Q=deque(range(len(b)));want=set(Q)
 while Q:
  i=Q.popleft();want.remove(i);d=b[i];t=R[i];l=sum(L[j]for j in t);u=sum(U[j]for j in t)
  if u<d or d<l:return True
  for j in t:
   lo=max(L[j],d-u+U[j]);up=min(U[j],d-l+L[j])
   if lo!=L[j] or up!=U[j]:
    L[j]=lo;U[j]=up
    for i1 in O[j]:
     if i1 not in want:Q.append(i1);want.add(i1)
 return False
def red_pins(G,cc,h,old):
 C=mk(cc);S=[mk(i for i,x in enumerate(h)if x==t)for t in range(4)]
 blocked=mk(i for i in range(24)if (G[i]&C).bit_count()>=4 or (G[i]&S[0]).bit_count()>=D[h[i]][0])
 return [m for m in old[1]if not(m&(C|S[0]|S[2]|blocked))and (m&S[1]).bit_count()<=4 and all(m&p for p in P)]
def hand(G,h):
 # q0 q1 and q2 q3 ordered square. GL(3,2) is transitive on ordered signed quadrangles.
 a=[i for i in range(25)if h[i]==0];b=[i for i in range(25)if h[i]==1];assert(len(a),len(b))==(4,2)
 sqp=sorted(set(a)&set(subset(P[0])));assert len(sqp)==2 and all(all(G[i]>>j&1 for j in b)for i in sqp)
 hit=lambda x,y:(x&y).bit_count()%2
 p0=a.copy();p0.remove(sqp[0]);p0.remove(sqp[1]);assert set(p0).isdisjoint(sqp)
 # signed Fano automorphism fixing 1,2 and 3,7 acts on the remaining points; all named placements still tried.
 A=[1,2,3,4,5,6,7]
 def fix(j):return 1 if j==sqp[0]else 2
 out=[]
 for x in permutations((3,4,5,6,7),2):
  pm={**dict(zip(p0,x)),sqp[0]:1,sqp[1]:2};nm=dict(zip(b,(3,7)))
  if not all(hit(pm[i],nm[j])==(G[i]>>j&1)for i in a for j in b):continue
  aa={v:i for i,v in pm.items()};bb={v:j for j,v in nm.items()}
  key=[]
  for k,base,other in ((0,aa,nm),(1,bb,pm)):
   for u in A:
    if u not in base:key.append((k,mk(j for j,v in other.items()if hit(u,v))))
  out.append(tuple(sorted(key)))
 return sorted(set(out))
def system(G0,cc,h0,m0,old):
 G=[g|((m0>>i&1)<<24)for i,g in enumerate(G0)]+[m0];h=h0+(0,);c0=mk(cc)|(1<<24)
 bb0,X,_=old
 A=list(combinations(range(25),2));ids={a:26+i for i,a in enumerate(A)}
 b=[74]+[14-g.bit_count()for g in G]+[2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()for i,j in A]
 if min(b)<0:return
 HH=[mk(i for i,v in enumerate(h)if v==t)for t in range(4)]
 u=len(b)
 for i in range(25):
  b.extend([D[h[i]][t]-(G[i]&HH[t]).bit_count()for t in range(4)]+[4*(not(c0>>i&1))-(G[i]&c0).bit_count()])
 v=len(b)
 for l in range(2):
  a=quota(4,0)if l==0 else quota(-1,1)
  for x in range(24):a[ftyp(l,x)][h[x]]-=1
  a[3][0]-=1;b+=sum(a,[])
 n=len(b);b.extend(s-sum(h[i]==t for i in subset(c0))for t,s in enumerate((1,1,0,20)))
 if min(b)<0:return
 H=hand(G,h)
 if not H:return
 # old->new and new-site counts vs f,g known (bright).
 db=len(b)
 for l in range(2):
  b.extend(D[3][t]-sum(ftyp(l,x)==t for x in subset(m0))for t in range(4))
 if min(b)<0:return
 for roles in H:
  rr=defaultdict(list)
  for i,s in enumerate(roles):rr[s].append(i)
  b1=b+[1]*len(roles);O=[]; EX=[]
  for m in X:
   a=[3 if m&P[l]else 2 for l in range(2)]
   for s in range(2):
    m1=m|(s<<24);L=list(subset(m1))
    q0=[0]+[1+x for x in L]+[ids[k]for k in combinations(L,2)]
    if s:q0.extend(db+l*4+a[l]for l in range(2))
    if not all(b[j]for j in q0):continue
    c=[(m1&z).bit_count()for z in HH]
    for t in range(4):
     if any(x>y for x,y in zip(c,D[t])):continue
     q=q0+[v+4*a[0]+t,v+16+4*a[1]+t]+[u+5*i+t for i in L]
     if not all(b[i]for i in q):continue
     if t<2:
      # Neighbours among the 6 old h support points must be the exact type of this named missing h point.
      ks=rr[t,m1&(HH[0]|HH[1])]
      for k in ks:O.append(q+[len(b)+k]);EX.append((m1,t,0))
     else:
      if t==3 and (m1&HH[0]).bit_count()+(m1&HH[1]).bit_count()>2:continue
      O.append(q);EX.append((m1,t,0))
      if t==3 and not m1&c0 and a==[3,3]:
       f=[n+t]+[u+5*i+4 for i in L]
       if all(b[i]for i in f):O.append(q+f);EX.append((m1,t,1))
  yield b1,O,EX,G,h,c0,roles
def hand2(G,h):
 a=list(i for i in range(25)if h[i]==0);b=list(i for i in range(25)if h[i]==1);sqp=sorted(set(a)&set(subset(P[0])));out=set()
 p0=[i for i in a if i not in sqp];assert len(p0)==2
 for xx in permutations((3,4,5,6,7),2):
  pm={**dict(zip(p0,xx)),sqp[0]:1,sqp[1]:2};nm=dict(zip(b,(3,7)))
  hit=lambda x,y:(x&y).bit_count()%2
  if not all(hit(pm[i],nm[j])==(G[i]>>j&1)for i in a for j in b):continue
  t=[];c=[]
  for k,kd,other in ((0,pm,nm),(1,nm,pm)):
   for x in range(1,8):
    if x not in set(kd.values()):t.append((k,mk(j for j,v in other.items()if hit(x,v))));c.append(x)
  z=tuple(mk(j for j,(l,r)in enumerate(t)if l!=k and hit(c[i],c[j]))for i,(k,v)in enumerate(t))
  out.add((tuple(t),z))
 return sorted(out)
def inp(G0,cc,h0,ms,X):
 h=h0+(0,);C=mk(cc)|(1<<24);G=[g|((ms>>i&1)<<24)for i,g in enumerate(G0)]+[ms]
 if any((G[i]&G[j]).bit_count()+(G[i]>>j&1)>2 for i in range(25)for j in range(i)):return
 hh=[mk(i for i,t in enumerate(h)if t==k)for k in range(4)];rels=[[],[]];bad=[]
 for l in range(2):
  a=quota(4,0)if l==0 else quota(-1,1)
  for i,t in enumerate(h):a[ftyp(l,i) if i<24 else 3][t]-=1
  if min(map(min,a))<0:return
  rels[l]=a
 for i in range(25):bad.append(mk(j for j in range(25)if i!=j and (G[i]&G[j]).bit_count()+(G[i]>>j&1)>=2))
 for roles,edge in hand2(G,h):
  out=[]
  for typ,stamp in roles:
   opts=[]
   for m in X:
    sp=stamp>>24;v=m | (sp<<24)
    if v&(hh[0]|hh[1])!=stamp or v&hh[2]:continue
    LS=list(subset(v))
    if any(bad[i]&v or (G[i]&v).bit_count()>1 for i in LS)or any((g&v).bit_count()>2 for g in G):continue
    # no remaining h-support neighbor of this sign at its old neighbours
    if any((G[i]&hh[typ]).bit_count()>=D[h[i]][typ]for i in LS):continue
    a,b=[3 if m&p else 2 for p in P]
    if not rels[0][a][typ]or not rels[1][b][typ]:continue
    opts.append((v,a,b))
   out.append(opts)
  if all(out):yield G,h,C,roles,edge,rels,out
def actual(g,h,C,roles,edge,rel,ops,cap=30000):
 # Full graph on old stations, building remaining eight. Edges among new fixed by h itself.
 sol=[];tally=Counter();ch=[None]*8;nodes=0
 full=(1<<25)-1
 rcap={(a,b,k):rel[a][b][k]for a in range(2)for b in (2,3)for k in(0,1)}
 hh=[mk(i for i,w in enumerate(h)if w==t)for t in (0,1)]
 A=[[D[h[i]][t]-(g[i]&hh[t]).bit_count()for i in range(25)]for t in (0,1)]
 if min(map(min,A))<0:return [],0
 def extend(x):
  nonlocal nodes
  if nodes>cap:return
  nodes+=1
  if x==8:
   if not any(sum(row)for row in A):sol.append(tuple(v[0]for v in ch))
   return
  best=None;cov=[0,0]
  for j in range(8):
   if ch[j]!=None:continue
   good=[]
   for zz in ops[j]:
    v,a,b=zz;t=roles[j][0]
    if any(not A[t][i]for i in subset(v))or not rcap[0,a,t]or not rcap[1,b,t]:continue
    yes=True
    for k,ck in enumerate(ch):
     if ck is None:continue
     vk,ak,bk=ck;adj=edge[k]>>j&1
     if (v&vk).bit_count()+adj+(edge[k]&edge[j]).bit_count()>2:yes=False;break
     if adj and ((a==2 and ak==2)or(b==2 and bk==2)):yes=False;break
     if adj and any((g[i]&v).bit_count()+(vk>>i&1)+(v>>i&1)>2 for i in subset(vk)):yes=False;break
    if not yes:continue
    # All mutually selected new points contribute to the common neighbourhood of each 25-point pair
    for i,i2 in combinations(subset(v),2):
     if (g[i]&g[i2]).bit_count()+(g[i]>>i2&1)+sum(ck is not None and ck[0]>>i&ck[0]>>i2&1 for ck in ch)>=2:yes=False;break
    if yes:good.append(zz);cov[t]|=v
   if not good:return
   if best is None or len(good)<len(best[1]):best=j,good
  if any(w and not cov[t]>>i&1 for t,row in enumerate(A)for i,w in enumerate(row)):return
  j,good=best;k=roles[j][0]
  for v,a,b in good:
   for i in subset(v):A[k][i]-=1
   ch[j]=(v,a,b);rcap[0,a,k]-=1;rcap[1,b,k]-=1;extend(x+1);rcap[0,a,k]+=1;rcap[1,b,k]+=1;ch[j]=None
   for i in subset(v):A[k][i]+=1
   if nodes>cap:break
 extend(0)
 return sol,nodes
def build(g,edge,V):
 Q=[row+sum(1<<(25+j)for j,m in enumerate(V)if m>>i&1)for i,row in enumerate(g)]+[(edge[j]<<25)|m for j,m in enumerate(V)]
 assert all((Q[i]>>j&1)==(Q[j]>>i&1)for i in range(33)for j in range(i))
 if any((Q[i]&Q[j]).bit_count()+(Q[i]>>j&1)>2 for i in range(33)for j in range(i)):return
 return Q
def sys33(G,C,H,X):
 n=len(G);A=list(combinations(range(n),2));ids={a:n+1+i for i,a in enumerate(A)}
 b=[99-n]+[14-g.bit_count()for g in G]+[2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()for i,j in A]
 banks=[]
 for l,(a,c)in enumerate([(P[0],M[0]),(P[1],M[1]),(H[0],H[1])]):
  t=tuple(0 if a>>i&1 else 1 if c>>i&1 else 2 if not(G[i]&(a|c))else 3 for i in range(n))
  for i in range(n):
   if t[i]>=2:assert (G[i]&a).bit_count()==(G[i]&c).bit_count()==int(t[i]==3)
  banks.append(t)
 u=len(b)
 for i in range(n):
  b.append(4*(not(C>>i&1))-(G[i]&C).bit_count())
  for t in banks:
   b.append(D[t[i]][2]-sum(t[j]==2 for j in subset(G[i])))
 v=len(b)
 for l,k in ((0,1),(0,2),(1,2)):b.append((5 if l==0 else 3)-sum(x==y==2 for x,y in zip(banks[l],banks[k])))
 n0=len(b);b.append(18)
 if min(b)<0:return b,[]
 bad=[mk(j for j in range(n)if j!=i and (G[i]&G[j]).bit_count()+(G[i]>>j&1)>=2)for i in range(n)]
 zz=[0]+[(1<<i)|(1<<j)for i in subset(H[0])for j in subset(H[1])]
 O=[];old=(1<<24)-1
 for x in X:
  for y in zz:
   if x&(H[0]|H[1]) != y&old:continue
   m=x|y;L=list(subset(m));t=[not(x&P[0]),not(x&P[1]),not y]
   if any(bad[i]&m for i in L):continue
   if any((g&m).bit_count()+(m>>i&1)>2 for i,g in enumerate(G)):continue
   r=[0]+[1+i for i in L]+[ids[i,j]for i,j in combinations(L,2)]+[u+4*i+1+l for i in L for l in range(3)if t[l]]+[v+q for q,(i,j)in enumerate(((0,1),(0,2),(1,2)))if t[i]and t[j]]
   if all(b[i]for i in r):
    O.append(r)
    if not any(t)and not C&m:
     p=[n0]+[u+i*4 for i in L]
     if all(b[i]for i in p):O.append(r+p)
 return b,O
