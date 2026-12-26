import itertools as it
from collections import Counter
L=range(3);H=list(it.product(L,L)); axis=[i for i,(x,y) in enumerate(H) if x==0 or y==0];corn=[i for i in range(9) if i not in axis];P=list(it.permutations(corn))
def fill(p):
 d=list(range(9))
 for j,k in zip(corn,p):d[j]=k
 return d
P=[fill(p) for p in P]
from itertools import product,combinations
def board(pi):
 N=[set() for _ in range(27)]
 def edge(i,j):N[i].add(j);N[j].add(i)
 for l in L:
  for i,j in combinations(range(9),2):
   if H[i][0]==H[j][0] or H[i][1]==H[j][1]:edge(9*l+i,9*l+j)
 for (l,m),h in zip(combinations(L,2),pi):
  for i,j in enumerate(P[h]):edge(9*l+i,9*m+j)
 if any(len(N[i]&N[j])>2-(j in N[i]) for i,j in combinations(range(27),2)):return
 return N
def canon(pi):
 def cv(t,f):
  i,j=H[t];return 3*(i if not f&1 or i==0 else 3-i)+(j if not f&2 or j==0 else 3-j)
 def inv(p):return [p.index(i) for i in range(9)]
 ps=[P[h] for h in pi];out=[]
 for f in range(4):
  a=[[cv(p[cv(v,f)],f) for v in range(9)] for p in ps]
  out.append(tuple(P.index(x) for x in a));out.append(tuple(P.index(x) for x in (a[1],a[0],inv(a[2]))))
 return min(out)
def positions(pi,N):
 U=list(range(27));pp=list(combinations(U,2))
 Q1={9*z+3*x for z,x in product(L,L)};R={9*z+y for z,y in product(L,L)};T={0,9,18}
 fulls=[{9*z+3*x for x in L} for z in (1,2)]+[T]
 sat=fulls+[{0,3,6},{0,1,2}]
 residual={(a,b):2-(b in N[a])-len(N[a]&N[b]) for a,b in pp};pack=[]
 for a0,a1,a2 in product(range(9),range(9,18),range(18,27)):
  A={a0,a1,a2};ts=(a0,a1,a2);pc=list(combinations(ts,2))
  if len(A&Q1)!=1 or len(A&R)!=1:continue
  if any(residual[a,b]==0 for a,b in pc):continue
  if any(len(N[h]&A)>2-(h in A) for h in U):continue
  s=next(iter(A&Q1))//9
  if any(b in N[a] and (a//9+b//9+s)%3 for a,b in pc):continue
  if any(b in N[a] and a not in F and b not in F and (len(A&F)+len(N[a]&F)+len(N[b]&F)==2) for F in sat for a,b in pc):continue
  pack.append(ts)
 rows=[(a,b,r) for (a,b),r in residual.items() if a//9!=b//9]
 return pack,rows
def solutions(pack,rows):
 # In a true exterior each triple names at most one site (distinct sites
 # have at most two common neighbours). Each retained zero-one occupancy
 # vector must supply the exact residual for every named pair.
 from collections import defaultdict
 bins=defaultdict(int)
 for j,ss in enumerate(pack):
  for pair in combinations(sorted(ss),2):bins[pair]|=1<<j
 rb=[(bins[(a,b)],r) for a,b,r in rows]
 n=len(pack);allm=(1<<n)-1
 def dfs(on,off):
  while True:
   old=(on,off);best=None
   for row,b in rb:
    k=b-(row&on).bit_count();s=row&(allm^(on|off));j=s.bit_count()
    if k<0 or k>j:return
    if not j:continue
    if not k:off|=s
    elif k==j:on|=s
    elif best is None or j<best[0]:best=(j,s,k)
   if (on,off)==old:break
  if on|off==allm:
   yield tuple(i for i in range(n) if on>>i&1)
   return
  j,s,k=best;ix=[i for i in range(n) if s>>i&1]
  for choose in combinations(ix,k):
   a=sum(1<<i for i in choose)
   yield from dfs(on|a,off|(s^a))
 yield from dfs(0,0)
def candidate_rows(pack,N):
 Q1={9*z+3*x for z,x in product(L,L)};C2={0,1,2};T={0,9,18}
 full=[{9*z+3*x for x in L} for z in (1,2)]+[T]
 tris=[set(t) for t in combinations(range(27),3) if all(b in N[a] for a,b in combinations(t,2))]
 def hits(a,t):return sum(x in t for x in a)
 req=[]
 for d in tris:
  barred=any(not d&F and not any(N[x]&F for x in d) for F in full)
  req.append((d,barred))
 bins=[[j for j,a in enumerate(pack) if a[0]==i] for i in range(3)]
 cnt=Counter();rows=[]
 for t in product(*bins):
  aa=[pack[i] for i in t];uni=set().union(*aa)
  if len(uni)!=9:continue
  cnt["distinct"]+=1
  if any(len(uni&F)!=1 for F in full):continue
  if any(len(uni&d)==2 or (not uni&d and barred) for d,barred in req):continue
  cnt["pay"]+=1;rows.append(t)
 return rows,cnt
def wide(pi,N,pack,r,s):
 NN=[A.copy() for A in N]+[set() for _ in range(6)];Q2={0,1,2,27,28,29,30,31,32}
 def edge(a,b):NN[a].add(b);NN[b].add(a)
 for j,k in enumerate(r+s):
  for a in pack[k]:edge(27+j,a)
 for row in (range(27,30),range(30,33)):
  for a,b in combinations(row,2):edge(a,b)
 for a in range(27,30):edge(a,a+3)
 U=list(range(33));du={(a,b):2-(b in NN[a])-len(NN[a]&NN[b]) for a,b in combinations(U,2)}
 if min(du.values())<0:return
 if any(len(NN[i]&Q2)!=1 for i in U if i not in Q2):return
 Q1={9*z+3*x for z,x in product(L,L)}
 Q1r=[{9*z+3*x for x in L} for z in L];Q2r=[{0,1,2},{27,28,29},{30,31,32}]
 sat=Q1r+Q2r+[{0,9,18}]
 full=[1,2,4,5,6];comp={1:0,2:0,4:1,5:1,6:2}
 def scol(i,Y,rr):return next(k for k,v in enumerate(rr) if (i in v or (i not in Y and NN[i]&v)))
 sig=[(scol(i,Q1,Q1r),scol(i,Q2,Q2r)) for i in U]
 tris=[set((x,y,z)) for x,y,z in combinations(U,3) if y in NN[x] and z in NN[x]&NN[y]]
 for tri in tris:
  if any(sum(sig[t][k] for t in tri)%3 for k in (0,1)):return
  far=[]
  for i,F in enumerate(sat):
   if tri&F:continue
   n=sum(len(NN[t]&F) for t in tri)
   if n==2:return
   if n==0 and i in full:far.append(comp[i])
  if len(set(far))>1:return
 used=set(r+s);ext=[]
 for j,aa in enumerate(pack):
  if j in used:continue
  a0=set(aa)
  for opt in ([None] if a0&Q2 else range(27,33)):
   A=a0|({opt} if opt is not None else set());si=(next(i for i,R in enumerate(Q1r) if R&A),next(i for i,R in enumerate(Q2r) if R&A))
   if any(len(NN[h]&A)>2-(h in A) for h in U):continue
   a2=sorted(A);pc=list(combinations(a2,2))
   if any(du[a,b]==0 for a,b in pc):continue
   if any(b in NN[a] and any((si[k]+sig[a][k]+sig[b][k])%3 for k in (0,1)) for a,b in pc):continue
   good=True
   for a,b in pc:
    if b not in NN[a]:continue
    tri={a,b}
    far=[]
    for i,F in enumerate(sat):
     if tri&F:continue
     d=len(NN[a]&F)+len(NN[b]&F)+len(A&F)
     if d==2:good=False;break
     if not d and i in full:far.append(comp[i])
    if not good or len(set(far))>1:good=False;break
   if good:ext.append(tuple(a2))
 return NN,du,ext,sig
def mixed(pi,N,pack):
 U=list(range(27));Q_all=set(range(9));Q1={9*z+3*x for z,x in product(L,L)};T={0,9,18}
 R1=[{9*z+3*x for x in L} for z in L];R2=[{3*x+y for y in L} for x in L]
 F=R1+R2+[T];fi={1:0,2:0,4:1,5:1,6:2}
 sig=[(i//9,next(k for k,R in enumerate(R2) if i in R or (i>=9 and N[i]&R))) for i in U]
 for e in combinations(U,3):
  a,b,c=e
  if b not in N[a] or c not in N[a]&N[b]:continue
  if any(sum(sig[x][k] for x in e)%3 for k in(0,1)):return -1,None
  far=[]
  for j,R in enumerate(F):
   if set(e)&R:continue
   d=sum(len(N[x]&R) for x in e)
   if d==2:return -1,None
   if not d and j in fi:far.append(fi[j])
  if len(set(far))>1:return -1,None
 out=[]
 for aa in pack:
  A=set(aa);si=(next(i for i,R in enumerate(R1) if R&A),aa[0]//3);good=True
  for a,b in combinations(aa,2):
   if b not in N[a]:continue
   if any((sig[a][k]+sig[b][k]+si[k])%3 for k in(0,1)):good=False;break
   far=[]
   for j,R in enumerate(F):
    if a in R or b in R:continue
    d=len(A&R)+len(N[a]&R)+len(N[b]&R)
    if d==2:good=False;break
    if not d and j in fi:far.append(fi[j])
   if not good or len(set(far))>1:good=False;break
  if good:out.append(aa)
 return 1,out
def close27(pi,N,pp,sol):
 ax=[set(a) for a in N]+[set(pp[i]) for i in sol];n=len(ax);assert n==99
 R1=[{9*z+3*x for x in L} for z in L];R2=[{3*x+y for y in L} for x in L];T={0,9,18};marks=R1+R2+[T];fi={1:0,2:0,4:1,5:1,6:2}
 def lab(i,R):
  return next(k for k,r in enumerate(R) if i in r or (all(i not in t for t in R) and ax[i]&r))
 sig=[(lab(i,R1),lab(i,R2)) for i in range(n)]
 caps=[[2-(j in ax[i])-len(ax[i]&ax[j]) for j in range(27)] for i in range(n)]
 near=[[len(ax[i]&r) for r in marks] for i in range(n)]
 def trival(t):
  if any(sum(sig[x][k] for x in t)%3 for k in (0,1)):return False
  far=[]
  for j,r in enumerate(marks):
   if any(x in r for x in t):continue
   d=sum(near[x][j] for x in t)
   if d==2:return False
   if not d and j in fi:far.append(fi[j])
  return len(set(far))<=1
 neigh=[set(ax[i]) for i in range(n)];known=[[False]*n for i in range(n)]
 for x in range(n):
  for u in ax[x]:neigh[u].add(x);known[x][u]=known[u][x]=True
 for x,y in combinations(range(27,n),2):
  sh=ax[x]&ax[y]
  if len(sh)>2:return False
  if len(sh)>1 or any(caps[x][h]==0 for h in ax[y]) or any(caps[y][h]==0 for h in ax[x]):continue
  if sh and not trival((x,y,next(iter(sh)))):continue
  neigh[x].add(y);neigh[y].add(x)
 tri=[(a,b,c) for a in range(n) for b in neigh[a] if a<b for c in neigh[a]&neigh[b] if b<c and trival((a,b,c)) and not any((ax[i]&ax[j])-{k} for i,j,k in ((a,b,c),(a,c,b),(b,c,a)))]
 while True:
  edges=[set() for i in range(n)]
  for a,b,c in tri:edges[a]|={b,c};edges[b]|={a,c};edges[c]|={a,b}
  if any(len(edges[x])<14 or not neigh[x].issuperset(edges[x]) for x in range(n)):return False
  if any(known[x][y] and y not in edges[x] for x,y in combinations(range(n),2)):return False
  # Need enough actual common neighbours (one if possibly adjacent, two if forced nonadj).
  if any(len(edges[x]&edges[y])<2-(y in edges[x]) for x,y in combinations(range(n),2)):return False
  return True

def main():
 counts=Counter()
 for pi in product(range(24),repeat=3):
  counts["raw"]+=1
  N=board(pi)
  if N is None:continue
  counts["core27"]+=1
  if canon(pi)!=pi:continue
  counts["reps"]+=1
  pack,wr=positions(pi,N)
  if next(solutions(pack,wr),None) is None:continue
  counts["real_inventory_reps"]+=1
  rr,c=candidate_rows(pack,N);pairs=[(r,s) for r,s in combinations(rr,2) if len(set(r+s))==6 and (set().union(*(pack[i] for i in r))&set().union(*(pack[i] for i in s)))=={0,1,2}]
  counts["six_candidates"]+=len(pairs)
  for r,s in pairs:
   w=wide(pi,N,pack,r,s)
   if w is None:continue
   counts["core33"]+=1
   NN,du,ext,sig=w
   rem=next(solutions(ext,[(a,b,l) for (a,b),l in du.items()]),None)
   assert rem is None,(pi,r,s,rem)
  code,pp=mixed(pi,N,pack)
  if pp is None:continue
  counts["named_middle"]+=1
  for sol in solutions(pp,wr):
   counts["middle_inventories"]+=1
   assert len(sol)==72 and not close27(pi,N,pp,sol),(pi,sol)
 print("PASS",dict(counts))
 assert (counts["raw"],counts["core27"],counts["reps"],counts["real_inventory_reps"],counts["middle_inventories"])==(13824,2176,388,21,36)
if __name__=="__main__":main()
