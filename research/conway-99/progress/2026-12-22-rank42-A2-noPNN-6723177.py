"""
# Unique six-group allocation 666;6723177 cannot realize a Conway graph with all six A2 native fields PNN-free
The nine-to-five census leaves exactly one six-row mask multiset for each signed chamber of this key. Thus the three central triangle vertices, the twelve nonzero far vertices and all 36 private vertices can be individually named (51). Within a physical chamber there is a perfect matching on its twelve vertices, and between two different chambers there is one 12-to-12 matching. For every private vertex its far mask gives the sign in each matching by the established signed-row identities. Adjacent private vertices of different sign and different chambers must have complementary restrictions on the four shared potential far stations. Same-sign interchamber neighbors share at most one far station. Within one chamber only opposite sign can be matched. For each private vertex x and each chamber j, if precisely one partner is allowed, include its edge in the known undirected adjacency K. K also includes the central triangle, its chamber contacts, all far-far edges, and all mask contacts. The other 48 vertices Z are the all-zero far stations, with no contacts to the central triangle.

We enumerate all possible rows of adjacency from a single arbitrary vertex to the 51 named vertices, retaining a superset; this argument uses no assumed graph automorphism. For an internal root or far station its named row is exactly K[x]. At a private vertex x choose exactly one allowed neighbor in each chamber. Add these to K[x] and reject if a named y has >2-[xy] common stations with x (using K[y]), if the selected neighborhood induces known degree >1, or if a new common-neighbor occurrence on y,z exceeds the budget of 2-[yz] already used by K[y]∩K[z]. For an exterior vertex there are two neighbors in each private chamber by its common-neighbor equation with each root. Choose six such names and a subset of at most eight among the twelve nonzero far names; the latter bound follows from degree 14. The six plus the subset must satisfy the zero b-weight equation (two independent coordinates suffice). Every pair in this row must retain positive common-neighbor budget after K, and the known induced neighborhood has degree ≤1. This gives exactly 238,310 external candidate masks. All are included.

Let D be the hypothetical whole graph's adjacency. On 51 named coordinates the identity D²+D=12I+2J is necessary. For an unordered off-diagonal pair take twice this identity: each full vertex contributes 2 for jointly seeing both; for a named endpoint seeing the other add one (the two endpoints give 2D_xy). Diagonals give raw neighborhood count 14. Also require one row for each named station, 48 exterior rows, and symmetry of the labeled internal adjacency (one row signed by direction for x,y). One may sum these equations over candidate reindexings stabilizing the known 51-point diagram. There is no assumption of symmetry of an actual global graph: summing actual equations is valid. The code generates 24 such reindexings, checks their bijections preserve K, and obtains 192 aggregated rows. There are 10,090 distinct integer columns after merging identical projected contributions, including 47 from internal profiles. The fixed integer multiplier in the script is nonnegative on each column while evaluating to −999,888 on the required total. Thus no actual graph realizes this one of the five necessary all-PNN-free keys. No numerical solver is needed for verification. The other four are not decided by this proof.

Independent standard-library replay checked group closure for all 24 relabelings, generated 238310 external masks, 47 internal projected columns and 10090 total distinct columns in 192 rows; the minimum integer column price was 999994 and the required total price −999888. No solver was used.

"""
from itertools import combinations,product, permutations
from functools import lru_cache
def pc(n): return n.bit_count()
def nodes(n,m): return [i for i in range(n) if m>>i&1]
def restore(d,cc,code):
 assert d==0
 G={(i,s):[4*i+2*(s<0)+b for b in range(2)] for i in range(3)for s in (1,-1)}
 a=[0]*12
 def setblock(mask,pairs):
  for j,(x,y) in enumerate(pairs):
   if mask>>j&1: a[x]|=1<<y; a[y]|=1<<x
 for i in range(3):setblock(cc[i],product(G[i,1],G[i,-1]))
 setblock(code,[p for s in (1,-1)for i,j in combinations(range(3),2)for p in product(G[i,s],G[j,s])])
 return a,None,G
def choices(A,G,i,s):
 inds=[G[i,-s],G[(i+1)%3,s],G[(i+2)%3,s]]
 X=sum(inds,[]); lists=[]
 for m in range(64):
  ys=[X[z] for z in nodes(6,m)];b=sum(1<<z for z in ys)
  h=[pc(m>>(2*j)&3)for j in range(3)]
  if min(h[0]+h[1],h[0]+h[2])<1 or max(h[0]+h[1],h[0]+h[2])>2:continue
  # a site's selected far-neighbors induce a matching (edges have exactly one cap)
  if any(pc(A[y]&b)>1 for y in ys):continue
  if any(pc(A[x]&A[y])+1>2-(A[x]>>y&1)for x,y in combinations(ys,2)):continue
  lists.append((m,b))
 def rec(start,rs,d,used,mismatch):
  if len(rs)==6:
   if d==[2]*6 and mismatch==(2,2):yield tuple(rs)
   return
  cnt=6-len(rs)
  for k in range(start,len(lists)):
   m,b=lists[k];vs=nodes(6,m)
   if any(d[z]>=2 for z in vs)or any(d[z]+cnt-1<2 for z in range(6)if z not in vs):continue
   if any(pc(b&old)>1 for old in rs):continue
   h=[pc(m>>(2*j)&3)for j in range(3)];mm=tuple(x+(h[0]+a==2) for x,a in zip(mismatch,h[1:]))
   if max(mm)>2:continue
   dd=[v+(j in vs)for j,v in enumerate(d)]
   yield from rec(k+(pc(m)>1),rs+[b],dd,used,mm)
 return list(rec(0,[],[0]*6,0,(0,0)))


from collections import Counter
a,b,G=restore(0,(6,6,6),6723177);profiles=[choices(a,G,i,s)for i,s in G];assert all(len(z)==1 for z in profiles);E=[z[0]for z in profiles];m=sum((list(x)for x in E),[]);grp=lambda p:p//6;axis=lambda p:p//12
def cross(x,y):
 i,j=axis(x),axis(y);s,t=grp(x)%2,grp(y)%2
 if i==j:return s!=t
 I=3<<(4*i+2*(1-s));J=3<<(4*j+2*s);I2=3<<(4*j+2*(1-t));J2=3<<(4*i+2*t)
 if (pc(m[x]&(I|J))==2)!=(s!=t) or (pc(m[y]&(I2|J2))==2)!=(s!=t):return False
 return pc(m[x]&m[y])<=int(s==t)
Y=[[y for y in range(36)if cross(x,y)]for x in range(36)]

import time
from collections import Counter
from itertools import *
K=[0]*51 # far 0..11, normal 12..47, root 48..50
def add(x,y): K[x]|=1<<y;K[y]|=1<<x
for x in range(12):
 for y in nodes(12,a[x]):add(x,y)
for x in range(36):
 add(12+x,48+axis(x))
 for f in nodes(12,m[x]):add(f,12+x)
for i,j in combinations(range(3),2):add(48+i,48+j)
for x in range(36):
 for j in range(3):
  ys=[y for y in Y[x]if axis(y)==j]
  if len(ys)==1:add(12+x,12+ys[0])
B=[[int((2-(K[x]>>y&1)) -pc(K[x]&K[y])) if x!=y else 14-pc(K[x]) for x in range(51)]for y in range(51)]
assert min(min(x)for x in B)>=0
H=[sum(1<<j for j in range(48) if B[i][j]>0)for i in range(48)]
C2=[[(1<<x)|(1<<y) for x,y in combinations(range(12+12*i,24+12*i),2)if (H[x]>>y)&1]for i in range(3)]
u=[(0,1,-1),(-1,0,1),(1,-1,0)]
def bvec(i,s):return tuple(s*t for t in u[i])
b=[bvec(i//4,2*(1-2*((i//2)%2)))for i in range(12)]+[bvec(axis(x),1-2*(grp(x)%2))for x in range(36)]
def bsum(pts):return tuple(sum(b[x][j]for x in pts)for j in (0,1))
def indproj(M):
 Z=nodes(48,M)
 return all(pc(K[x]&M)<=1 for x in Z)
from collections import defaultdict
F=defaultdict(list)
for f in range(1<<12):
 pts=nodes(12,f)
 if pc(f)>8 or any(not((H[x]>>y)&1)for x,y in combinations(pts,2)) or not indproj(f):continue
 F[bsum(pts)].append(f)
def colgen():
 for i in C2[0]:
  hx=((1<<48)-1)
  for v in nodes(48,i):hx&=H[v]
  for j in C2[1]:
   if j&hx!=j:continue
   hx2=hx
   for v in nodes(48,j):hx2&=H[v]
   for k in C2[2]:
    if k&hx2!=k:continue
    P=i|j|k
    if not indproj(P):continue
    pts=nodes(48,P);sig=tuple(-t for t in bsum(pts))
    hf=hx2
    for z in nodes(48,k):hf&=H[z]
    for f in F[sig]:
     if (f&hf)==f and indproj(P|f):yield P|f
t=time.time();cols=list(colgen());print('MASKS',list(map(len,C2)),sum(map(len,F.values())),len(cols),Counter(pc(z&4095)for z in cols),time.time()-t,flush=True)




from functools import lru_cache
def permutations51():
 # central root axis permutation and optional common sign swap; independent flips of the two far points in each color
 for W in permutations(range(3)):
  for S in (0,1):
   for signs in product(range(2),repeat=6):
    pi=[4*W[x//4]+2*((x//2)%2^S)+(x%2^signs[x//2])for x in range(12)]
    if any(not(a[pi[x]]>>pi[y]&1)for x in range(12)for y in nodes(12,a[x])):continue
    ix={(grp(x),m[x]):x for x in range(36)}
    pn=[ix[(2*W[axis(x)]+(grp(x)%2^S),sum(1<<pi[f]for f in nodes(12,m[x])))]for x in range(36)]
    p=pi+[12+v for v in pn]+[48+v for v in W]
    assert all(sum(1<<p[y]for y in nodes(51,K[x]))==K[p[x]]for x in range(51))
    yield p
ps=list(permutations51());print('GROUP',len(ps),flush=True)
Pset={tuple(p) for p in ps};assert len(Pset)==len(ps)==24 and tuple(range(51)) in Pset
assert all(tuple(p[q[i]] for i in range(51)) in Pset for p in ps for q in ps)
ds=[('p',x,y)for x in range(51)for y in range(x+1)]+[('o',x)for x in range(51)]+[('r',x,y)for x in range(51)for y in range(51)if x!=y]+[('z',)]
def trans(d,p):
 if d[0]=='p':return ('p',max(p[d[1]],p[d[2]]),min(p[d[1]],p[d[2]]))
 return (d[0],)+tuple(p[x]for x in d[1:])
d2row={};bb=[];sz=[]
for d in ds:
 if d in d2row:continue
 orb=set(trans(d,p)for p in ps);n=len(orb)
 for e in orb:d2row[e]=len(bb)
 sz.append(n);bb.append(n*({'o':1,'z':48,'r':0,'p':14 if len(d)==3 and d[1]==d[2] else 4}[d[0]]))
PP=[[d2row['p',max(x,y),min(x,y)]for y in range(51)]for x in range(51)];OO=[d2row['o',x]for x in range(51)]
RR = {}
for x in range(51):
 for y in range(x):RR[x,y]=d2row['r',x,y];RR[y,x]=d2row['r',y,x]
def desc(x,U):
 row=Counter();L=nodes(51,U)
 if x<51:row[OO[x]]+=1
 else:row[d2row['z',]]+=1
 for i,y in enumerate(L):
  row[PP[y][y]]+=1
  for q in L[:i]:row[PP[y][q]]+=2
  if x<51:
   row[PP[y][x]]+=1;row[RR[x,y]]+=1;row[RR[y,x]]-=1
 return tuple(sorted((k,v)for k,v in row.items()if v))
def internal():
 for x in range(12):yield x,K[x]
 for x in range(48,51):yield x,K[x]
 for x0 in range(36):
  x=12+x0;N0=K[x]
  for P in product(*[[12+y for y in Y[x0]if axis(y)==j]for j in range(3)]):
   N=N0|sum(1<<y for y in P)
   if any(pc(N&K[y])>2-(N>>y&1)for y in range(51)if x!=y):continue
   if any(pc(K[y]&N)>1 for y in nodes(51,N)):continue
   if any(B[y][z]==0 and not((N0>>y&1)and(N0>>z&1))for y,z in combinations(nodes(51,N),2)):continue
   yield x,N
D=set(desc(x,v)for x,v in internal())
print('INT',len(D),flush=True)
for c in cols:D.add(desc(51,c))

price=dict([(1,-142532180),(2,-112202213),(3,38902658),(5,-101499887),(8,20550579),(9,20118826),(10,-36404542),(11,-32676308),(12,8955202),(13,8392510),(14,25100756),(15,24463946),(17,19503221),(18,37111293),(19,37993537),(21,39128050),(22,35168834),(26,17912065),(27,18899657),(28,14088954),(29,15005718),(33,-29346819),(35,-484679),(36,-4173969),(37,-13695933),(38,-4177889),(39,-13698546),(40,-16541523),(41,-18037254),(42,-10967975),(43,-10481989),(44,-15050165),(45,751785),(46,-15464498),(48,9327329),(49,10153380),(50,12451703),(51,10223988),(52,12037370),(53,11037192),(54,-1977610),(55,-2466209),(57,409106),(59,10429689),(60,3020037),(61,3429143),(62,7679264),(63,7199811),(64,338760),(68,-46297224),(69,-5857029),(72,10792748),(74,98113305),(75,-830480839),(166,335184),(170,338760),(191,23631262)])
vals=[sum(y*price.get(i,0)for i,y in col)for col in D];obj=sum(price.get(i,0)*b for i,b in enumerate(bb))
assert (len(cols),len(ps),len(D),len(bb),obj)==(238310,24,10090,192,-999888)
assert min(vals)>=0
print('VERIFIED 6723177 NO-PNN INFEASIBLE:',len(vals),'integer columns; minimum',min(vals),'target',obj)
