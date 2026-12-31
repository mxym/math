from frames import *
from collections import Counter
def bgroup(frame):
 sh,mt,bl=frame;I=tuple(range(7));gg=[]
 for sigma in permutations(range(3)):
  for g in product(T,repeat=3):
   # assign original D i to target u from first shore mapping.
   m=tuple(sh[sigma[0]].index(g[0][sh[0][i]]) for i in I)
   if any(m[mt[i]]!=mt[m[i]] for i in I):continue
   if any(sh[sigma[l]][m[i]]!=g[l][sh[l][i]] for l in [1,2] for i in I):continue
   targets=tuple(sum(1<<m[i] for i in I if w>>i&1) for w in bl);assert sorted(targets)==sorted(bl)
   blocks=sorted(set(bl));orig=[[i for i,v in enumerate(targets) if v==b] for b in blocks]
   for pp in product(*[list(permutations([i for i,v in enumerate(bl) if v==b])) for b in blocks]):
    perm=[None]*11
    for a,b in zip(orig,pp):
     for i,j in zip(a,b):perm[i]=j
    gg.append(tuple(perm))
 return list(set(gg))
def cycles(V): 
 a=V[0]
 for p in permutations(V[1:]):
  if p[0]<p[-1]:
   v=(a,)+p; yield tuple(tuple(sorted((v[i-1],v[i]))) for i in range(len(v)))
def parts(V,sizes):
 if not sizes:yield ();return
 for q in combinations(V,sizes[0]):
  for h in parts(tuple(sorted(set(V)-set(q))),sizes[1:]):
   if h and len(h[0])==sizes[0] and q[0]>h[0][0]:continue
   yield (q,)+h
def adjcode(es):
 return sum(1<<(j*(j-1)//2+i) for x,y in es for i,j in [sorted((x,y))])
def cc(f):
 gg=bgroup(f);g9=set(tuple(g[:9]) for g in gg);assert all(set(g)==set(range(9)) for g in g9)
 orig=adj(f);seen=set();r=[];counts=Counter()
 for sizes in [(9,),(6,3),(5,4),(3,3,3)]:
  for vv in parts(tuple(range(9)),sizes):
   for cc in product(*(cycles(w) for w in vv)):
    es=sum(cc,());counts['graphs']+=1
    w=adjcode(es)
    if w in seen:continue
    for g in g9:seen.add(adjcode((g[x],g[y]) for x,y in es))
    counts['orbit']+=1
    a=orig.copy();fix=tuple(sorted(tuple(sorted(e)) for e in es))+((9,10),)
    for x,y in fix:a[28+x,28+y]=a[28+y,28+x]=1
    need=2+12*np.eye(39,dtype=int)-a-a@a
    if need.min()<0:continue
    counts['codeg']+=1;r.append(fix)
 return counts,r
def dprow(f,fix):
 K=adj(f)
 for x,y in fix:K[28+x,28+y]=K[28+y,28+x]=1
 need=2+12*np.eye(39,dtype=int)-K-K@K
 pref=np.array([2,3,3,3,3,4,4]+[-2,-1,-1,-1,-1,0,0]*2+[1,1,1,1,1,1,2],dtype=int)
 assert ((27*np.eye(28,dtype=int)-9*K[:28,:28]+1)@pref==0).all() and pref.sum()==18
 V=[]
 for a,b,c,d in product(range(7),range(7),range(7),range(-1,7)):
  cent=[a,b,c].count(0)
  if cent>1:continue
  q=[a,b+7,c+14]+([d+21] if d>=0 else [])
  if sum(pref[q])!=2:continue
  if any(need[i,j]<1 for i,j in combinations(q,2)):continue
  av=[j for j in range(28,39) if all(need[i,j]>=1 for i in q)]
  for ls in combinations(av,1+cent+(d>=0)):
   if any(need[i,j]<1 for i,j in combinations(ls,2)):continue
   v=np.zeros(39,dtype=int);v[[*q,*ls]]=1
   if (2-v-K@v<0).any():continue
   V.append(v)
 return K,need,np.array(V,dtype=int)
def peel(n):
 f=load()[42];fix=cc(f)[1][n];K,M,V=dprow(f,fix);R=2-V-V@K;U=V@V.T
 E=(U<=1)&((R==0).astype(int)@V.T==0);E &= E.T.copy()
 N=(U<=2)&(U!=np.diag(U)[:,None]);N=U<=2;np.fill_diagonal(N,False);np.fill_diagonal(E,False)
 # self-nonsame status zero appears already; combine availability of all remaining signatures using exact root pair capacities.
 hist=[len(V)];left=np.ones(len(V),dtype=bool)
 a,b=np.triu_indices(39);needed=M[a,b]
 T=V[:,a]*V[:,b]
 for k in range(30):
  L=np.flatnonzero(left);ok=left.copy()
  cap=E[np.ix_(L,L)].astype('int64')@V[L]
  ok[L]=(cap>=R[L]).all(axis=1)
  for i in np.flatnonzero(left&ok):
   can=(E[i]|N[i])&left
   if np.any(T[can].sum(axis=0)<needed-T[i]):ok[i]=False
  left &=ok
  if left.sum()==hist[-1]:break
  hist.append(int(left.sum()))
 print('int-peel',n,hist,flush=True)
 return len(V),hist
