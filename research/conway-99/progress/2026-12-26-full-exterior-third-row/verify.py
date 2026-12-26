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
 Q1={9*z+3*x for z,x in product(L,L)};R={9*z+y for z,y in product(L,L)};T={0,1,2}
 fulls=[{9*z+3*x for x in L} for z in (1,2)]+[T]
 sat=fulls+[{0,3,6}]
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
def outer_mark(pi,N,pack):
 full=[{9*z,9*z+3,9*z+6} for z in (1,2)]+[{0,1,2}];sat=full+[{0,3,6}]
 for tri in combinations(range(27),3):
  a,b,c=tri
  if b not in N[a] or c not in N[a]&N[b]:continue
  t=set(tri)
  if any(not t&r and sum(len(N[x]&r) for x in t)==2 for r in sat):return False
  if any(t&F==set() and all(not N[x]&F for x in t) for F in full[:2]) and not t&full[2] and all(not N[x]&full[2] for x in t):return False
 return True
def prismbank(pi,N,pack):
 T={0,1,2};satx=[{9*z,9*z+3,9*z+6} for z in L];XZ=set.union(*satx)
 far=[sorted(9*z+i for i in range(9) if i//3!=0) for z in (1,2)]
 bins=[[j for j,w in enumerate(pack) if w[0] in T and w[1]==a and w[2] in far[1]] for a in far[0]]
 need=[[2-(h in a)-len(N[h]&set(a)) for h in range(27)] for a in pack]
 sg=[next(iter(set(w)&XZ))//9 for w in pack]
 triples=[]
 for t in it.product(*bins):
  if len({pack[i][2] for i in t})!=6:continue
  groups=[[i for i in t if pack[i][0]==a] for a in sorted(T)]
  if any(len(g)!=2 for g in groups):continue
  accepted=False
  for a,b in product(range(2),repeat=2):
   s=[groups[0][0],groups[1][a],groups[2][b],groups[0][1],groups[1][1-a],groups[2][1-b]]
   if (sum(sg[i] for i in s[:3])%3 or sum(sg[i] for i in s[3:])%3):continue
   adj=[[j for j in range(6) if i!=j and (i//3==j//3 or i%3==j%3)] for i in range(6)]
   aa=[set(pack[i]) for i in s]
   if any(len(aa[i]&aa[j])+len(set(adj[i])&set(adj[j]))>2-(j in adj[i]) for i,j in combinations(range(6),2)):continue
   if any(sum(h in aa[j] for j in adj[i])>need[s[i]][h] for i in range(6) for h in set.union(*[aa[j] for j in adj[i]])):continue
   # On this prism together with the 27, test all actual triangles for the full lines.
   good=True
   marks=[{9*z,9*z+3,9*z+6} for z in L]+[{0,1,2}];fi={1:0,2:0,3:1}
   nold=[set(v) for v in N]+[set(v) for v in aa]
   for i in range(6):
    for u in aa[i]:nold[u].add(27+i)
    nold[27+i].update(27+j for j in adj[i])
   for i in range(27,33):
    for a,b in combinations(nold[i],2):
     if b not in nold[a]:continue
     tri0={i,a,b}
     labels=[v//9 if v<27 else sg[s[v-27]] for v in tri0]
     if sum(labels)%3:good=False;break
     far=[]
     for j,F in enumerate(marks):
      if F&tri0:continue
      ncr=sum(len(nold[v]&F) for v in tri0)
      if ncr==2:good=False;break
      if not ncr and j in fi:far.append(fi[j])
     if not good or len(set(far))>1:good=False;break
    if not good:break
   if good:triples.append((sum(1<<i for i in t),tuple(s)))

 return triples
def allcovers(pc,rest):
 if not rest:
  yield ();return
 bit=rest&-rest
 for bits,s in pc:
  if bits&bit and not bits&~rest:
   for tail in allcovers(pc,rest^bits):yield (s,)+tail
def psdrank(mat):
 n=len(mat);div=1;rank=0
 for i in range(n):
  row=mat[i];pivot=row[i]
  if pivot<0:return -1
  if pivot==0:
   if any(row[i+1:]):return -1
   continue
  rank+=1
  for j in range(i+1,n):
   r=mat[j];v=row[j]
   for k in range(j,n):
    z=pivot*r[k]-v*row[k]
    assert z%div==0
    r[k]=z//div
  div=pivot
 return rank

def exclude(N,pack,cols):
 inds=sum((list(s) for s in cols),[]);assert len(set(inds))==len(inds)==24
 G=[set(a) for a in N]+[set() for _ in range(24)]
 for t,u in enumerate(inds,27):
  for i in pack[u]:G[t].add(i);G[i].add(t)
 for q in range(4):
  for i,j in combinations(range(6),2):
   if i//3==j//3 or i%3==j%3:
    a=27+6*q+i;b=27+6*q+j;G[a].add(b);G[b].add(a)
 if any(len(G[i]&G[j])>2-(j in G[i]) for i,j in combinations(range(51),2)):return 'cap'
 n=51
 A=[[int(j in G[i]) for j in range(n)] for i in range(n)]
 for diag,k,off,rk in ((27,-9,1,44),(44,11,-2,54)):
  r=psdrank([[diag*(i==j)+k*A[i][j]+off for j in range(n)] for i in range(n)])
  if r<0:return 'indefinite'+str(k)
  if r>rk:return 'rank'+str(k)
 return 'open'
def main():
 counts=Counter()
 for pi in product(range(24),repeat=3):
  counts['raw']+=1;N=board(pi)
  if N is None:continue
  counts['valid']+=1
  if canon(pi)!=pi:continue
  counts['canonical']+=1
  pack,rows=positions(pi,N)
  if next(solutions(pack,rows),None) is None:continue
  counts['inventory_shapes']+=1
  if not outer_mark(pi,N,pack):counts['old_forbidden']+=1;continue
  bank=prismbank(pi,N,pack);sets=set()
  counts['oriented_six']+=len(bank)
  for sol in solutions(pack,rows):
   assert len(sol)==72
   bits=sum(1<<i for i in sol if pack[i][0] in (0,1,2))
   assert bits.bit_count()==24
   sets.add(bits);counts['inventories']+=1
  counts['distinct_near']+=len(sets);ct=Counter()
  for bits in sets:
   pc=[x for x in bank if not x[0]&~bits]
   for cols in allcovers(pc,bits):
    r=exclude(N,pack,cols);ct[r]+=1
  print(pi,len(bank),len(sets),dict(ct),flush=True)
  counts.update(ct)
 print('TOTAL',dict(counts),flush=True)
 assert [counts[k] for k in ('raw','valid','canonical','inventory_shapes','inventories','distinct_near','oriented_six','indefinite-9','indefinite11','open')]==[13824,2176,388,21,49584,177,266,634,646,0]
if __name__=='__main__':main()
