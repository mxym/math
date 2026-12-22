# Unbalanced angle12 minima, repeated dark edges, and clean high-neighbor budget

Research progress, 2026-12-22. Zhang, Yongxian.

Three separate scoped necessary conditions, not a proof of nonexistence. The angle12 calculation excludes only common-shore 4+8 and 5+7 for two minimum 020s; balanced 6+6 is still open. The repeated opposite-edge argument covers repetitions with the aligned relative sign and distinct main triangles. For the rank-42 M51/Y24 branch the clean high budget is necessary but can fail to improve any overall bound if the relevant clean type is absent.

# On a common square two minimum 020s at inner product 12 must have six positive and six negative common sites

On the final rank-38 seven-type face use the usual ordinary016 support (the unique C8 deficiency type), and independent shores for every true020. The calculation is purely physical under these premises; it does not forbid the balanced case or nonminimum 020 fields. The complete pure-Python verifier imports no external numerical solver. The exact final linear contradiction is a fixed integer vector.

Let f and g be distinct true020 lines, oriented so a common physical square has the same alternating signs, and suppose both b=0 (each shore-pair in either 020 has one or two common opposing neighbors). At positive aligned product 12, w=f−g has norm16 and is unit ordinary016, with X and Y of size eight each. It has no double because the charge-one station shift would have norm 16+23−28=11<21. The complementary C8 support type is encoded by the eight physical 4-subsets K=(53,77,83,106,154,166,169,212), the ordinary016 theorem; every same-side pair of X or Y has one or two common opposing sites, and those with just one form a physical 8-cycle. Exactly eight outside h2 vertices match these deficiency edges bijectively on both shores (14-sided ambient incidence implies the known ordinary016 profile: eight height2, 64 height1 and eleven blind; no height3). These inputs are the same canonical K and height classification used in seven-020-six-overlap-cores.py and earlier ordinary016 work. Let H be the twelve equal sites. Every site in H has opposite degree 4−h in H and h=0,1,2. Give H's smaller shore size p the positive sign by flipping both fields; n=12−p. Degree sums imply p≥4. Each field has a=10−p exclusive positives, b=10−n exclusive negatives, so a+b=8. In w these are Xr of size a and Yn of size b for f, the complementary Yr and Xn for g.

The p=4,n=8 case cannot occur. Its H edge count must be 16, since four positive stations have degree at most4 and eight negative stations have degree at least2. Every negative has height 2, so all eight h2 sites of w belong to the H negatives. Each sees two Xr, since its two X contacts cannot be negative sites of g. Thus the eight deficiency edges on X are all contained in Xr, although they cover eight different X sites and |Xr|=6. Equivalently the split would violate minimum private-pair incidence. No computational solve is needed for 4+8.

For p=5,n=7 we enumerate without assuming an ambient completion:
1. Iterate the 8×8 C8-type support over 5-element Xr and 3-element Yn. A pair within Xr which has its two possible common neighbors used in Y cannot find a common f-negative outside; thus it must have a common one in Yn or have deficient X codegree. Check likewise in each of the other three subsets relative to its own field. Exactly 176 label choices survive, before the h2 restriction. Enumerate possible bijections of the eight deficient X pairs onto the eight deficient Y pairs: the two-by-two link of each h2 has max degree1, two h2s share at most two supports, and a cross-shore pair x,y in 016 admits ≤2−Axy such h2s. This leaves 1820 necessary matchings (no assertion of sufficiency). For split (Xr,Yn), any needed external common neighbor for a currently unmet pair in Xr or Yr can only be one of the matched h2s with both X contacts in Xr and both Y contacts in Yr; for unmet pairs in Yn or Xn the complementary rule holds. Furthermore ∑_N h=4a−edges(Xr,Yn) forces at least that value minus seven such h2s, and ∑_P h=4b−edges(Xr,Yn) similarly minus five in P. The 1820 matchings leave sixteen labeled splits in total. All choices of both proper shore subsets are tested; only necessary restrictions are used.
2. Independently generate the eight physical 10×10 minimum cores as in seven-020-minimal-eight. In both orientations choose H+ of size5 and H− of size7. Check H minimum degree2 and contains a physical square; a pair in H with no common H neighbor cannot have two common neighbors already in one field as the other minimum field also requires a neighbor, disjoint from the first field's exclusive seats. Keep the private-block types supported in step 1, canonizing by exact integer individualization/refinement, preserving all four labeled classes. This leaves 92 distinct marked single cores. Join every compatible pair via all actual isomorphisms of their H bipartitions. The verifier tries every permutation of the five positives, and then every permutation between equal-neighborhood classes on the seven negatives. For the complementary private blocks also enumerate relabelings to the C8 matrix of step 1, with all permutations of columns and all row matches of the same ordered adjacency pattern. This specifies the entire graph of 28 sites: adjacencies within f,g and w support are known, and every pair of the 28 lies inside at least one of the three supports. Distinct uncolored labels already fixed to one side of the source word are not discarded. There are 466 H-join tests compatible with a private 016 split, 47 pass the ambient common-neighbor cap (at most one common if adjacent, two otherwise) before inserting the rest of the 016 edges, only one after complete insertion. Its existing h2 pairs also extend to a matching on both depletion cycles. The labels of this sole 28-site survivor are pinned in the verifier; it is not assumed to be an actual graph.
3. On that skeleton every exterior vertex y (71 in all) has zero f and g value. Its 16 support contacts thus meet h in each X,Y (h≤2) and its other twelve contacts must balance signed f and hence also g. Generate every such 28-bit contact mask. Reject any pair i,j in y's contacts whose ambient common-neighbor budget is exhausted, or any i for which contacts(y)∩N(i) already exceeds 2−1[i∈contacts(y)]. All 881 remaining masks are an exhaustive superset. For their unknown nonnegative multiplicities, impose the 28 outside degree counts, all 378 unordered pair common-neighbor residuals of this concrete core, population 71, and remaining height counts 8,58,5 at heights 0,1,2. The supplied fixed integer linear combination has minimum coefficient 0 on all 881 masks and RHS −14. No actual outside completion exists.

Conclusion: H must be 6+6 in the as-yet-open two-minimum +12 case. This does not prove that all +12 pairs are impossible, or that any +12 pair is forced. Shared sources: 8 minimum support cores proof/verify in conway99-seven-020-minimal-eight; ordinary C8 support in prior norm16-packing/collision9 and its coordinate encoding public in the 016 six-overlap certificates. Run the companion 348-line standard-library verifier from any directory.

## Standalone independent replay

```python
# Standard-library Conway 020 r12 minimum-field 5+7 verification, including source core generators.
from itertools import combinations,permutations
from collections import Counter,defaultdict
V=range(10)
pc=int.bit_count
def canon(gg,colors=None,cert=False):
 n=len(gg); V=range(n)
 def go(P):
  while True:
   PP=[]
   for cl in P:
    B=defaultdict(list)
    for i in cl:B[tuple(pc(gg[i]&sum(1<<v for v in C))for C in P)].append(i)
    PP.extend(B[k]for k in sorted(B))
   if len(P)==len(PP):break
   P=PP
  if len(P)==n:
   order=[c[0]for c in P];return tuple(sum(1<<j for j,v in enumerate(order)if gg[i]>>v&1)for i in order)
  k=min((len(c),i)for i,c in enumerate(P) if len(c)>1)[1];c=P[k]
  return min(go(P[:k]+[[v],[x for x in c if x!=v]]+P[k+1:])for v in c)
 return go([list(V)]if colors is None else colors)
def cubics():
 gg=[0]*10;seen=[set()for i in range(11)];out=set()
 def go(i):
  if i==10:out.add(canon(gg));return
  slots=[j for j in range(i+1,10) if pc(gg[j])<3]
  for Ns in combinations(slots,3-pc(gg[i])):
   for j in Ns:gg[i]|=1<<j;gg[j]|=1<<i
   if i==0:good=Ns==(1,2,3)
   elif i in (1,2,3,4,5,6): 
    # Orbits under relabelings fixing every processed vertex pointwise: just the ordered col pattern of remaining incidence, not a full unlabeled cubic canonicalization.
    lab=tuple(gg[l]&((1<<(i+1))-1)for l in range(i+1))+tuple(sorted(gg[l]&((1<<(i+1))-1)for l in range(i+1,10)))
    good=lab not in seen[i];seen[i].add(lab)
   else:good=True
   if good:go(i+1)
   for j in Ns:gg[i]^=1<<j;gg[j]^=1<<i
 # last canonical only after fixing initial choices, use coarse D^3 rooted WL hash grouping? raw loops few.
 go(0);return sorted(out)
def cores(D):
 E=[(i,j) for i in V for j in V if i<j];inds={e:i for i,e in enumerate(E)};weights=[1+((D[i]>>j)&1) for i,j in E]
 lists=[];bits=[];bs=[];Inc=[[]for _ in E]
 for X in combinations(V,4):
  B=sum(1<<i for i in X);ss=[inds[x]for x in combinations(X,2)]
  if sum(weights[j]-1 for j in ss)!=3:continue
  k=len(bs);bs.append(B);bits.append(sum(1<<j for j in ss));lists.append(ss)
  for j in ss:Inc[j].append(k)
 onc=sum(1<<j for j in range(45)if weights[j]==1);tw=((1<<45)-1)^onc
 options=[sum(1<<j for j in v)for v in Inc]
 CM=[sum(1<<j for j,H in enumerate(bs)if 1<=pc(H&B)<=2) for B in bs]
 def gen(avail,single,double,sel):
  if not(single|double):yield tuple(sorted(bs[j]for j in sel));return
  rr=single|double;best=None;sc=1000
  while rr:
   y=rr&-rr;rr-=y;i=y.bit_length()-1;opts=avail&options[i];q=pc(opts)-(1 if y&double else 0)
   if q<=0:return
   if q<sc:best=opts;sc=q
  opts=best
  while opts:
   y=opts&-opts;opts-=y;avail^=y;k=y.bit_length()-1;touch=bits[k];old=single&touch
   if touch&~(single|double):continue
   aa=avail&CM[k]
   while old:
    v=old&-old;old-=v;aa&=~options[v.bit_length()-1]
   yield from gen(aa,(single&~touch)|(double&touch),double&~touch,sel+[k])
 yield from gen((1<<len(bs))-1,onc,tw,[])
def det(M):
 import fractions
 A=[list(map(fractions.Fraction,r))for r in M];d=1
 for j in range(len(A)):
  if not A[j][j]:
   kk=next((i for i in range(j+1,len(A))if A[i][j]),None)
   if kk is None:return 0
   A[kk],A[j]=A[j],A[kk];d*=-1
  t=A[j][j];d*=t
  for i in range(j+1,len(A)):
   w=A[i][j]/t
   for k in range(j+1,len(A)):A[i][k]-=w*A[j][k]
 return int(d)
def allcores():
 import math
 res=[]
 for i,D in enumerate(cubics()):
  dd=det([[1+3*(i==j)+((D[i]>>j)&1) for j in V]for i in V]);out=set(cores(D)) if math.isqrt(dd)**2==dd else set()
  can=set()
  for sol in out:
   gg=[(sum(1<<j for j,z in enumerate(sol)if z>>k&1)<<10)for k in V]+list(sol);c=canon(gg,[list(V),list(range(10,20))])
   can.add(c)
  res+=list(can);print('core',i,dd,len(out),len(can),flush=True)
 return res
from itertools import combinations,permutations
from collections import Counter,defaultdict
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): ALL=allcores()
pc=int.bit_count
def subgraph(G,x):
 return tuple(sum(1<<j for j,b in enumerate(x)if G[a]>>b&1) for a in x)
def bm(L):return sum(1<<x for x in L)
def bits(L):return tuple(i for i in range(L.bit_length())if L>>i&1)
def bkey(rs,n): # canonical transpose with target smaller dimension n
 return min(tuple(sorted(sum(((v>>a)&1)<<i for i,a in enumerate(pm))for v in rs)) for pm in permutations(range(n)))
from functools import lru_cache
bkey=lru_cache(None)(bkey)
def hinfo(G,p,n,top=2):
 P=bm(p);N=bm(n);Z=P+N
 if any(pc(G[i]&Z)<4-top for i in p+n):return
 for side,T in [(p,N),(n,P)]:
  yes=False
  for i,j in combinations(side,2):
   k=G[i]&G[j]; m=pc(k&T)
   if pc(k)>1 and not m:return
   yes|=bool(m==2)
  if not yes:return
 return True
def collect(GGcores,R,alphas=range(3,8)):
 out=defaultdict(list);tab=Counter()
 for r in alphas:
  s=R-r;pr=r;nr=s
  if r>s or s>10:continue
  for ii,core in enumerate(GGcores):
   for fl in range(2):
    if fl and r==s:continue
    G=subgraph(core,list(range(10,20))+list(range(10))) if fl else core
    for P in combinations(range(10),r):
     for N in combinations(range(10,20),s):
      if not hinfo(G,P,N):continue
      t=tuple(sorted((pc(G[i]&bm(N))for i in P)))
      u=tuple(sorted((pc(G[i]&bm(P))for i in N)))
      h=subgraph(G,P+N)
      hc=canon(h,[list(range(r)),list(range(r,r+s))])
      U=tuple(i for i in range(10) if i not in P); V=tuple(i for i in range(10,20) if i not in N)
      pat=tuple(sorted(sum(1<<j for j,y in enumerate(V) if G[x]>>y&1) for x in U))
      tab[r,s]+=1;out[(r,hc)].append((ii,fl,P,N,U,V,bkey(pat,len(V))))
 print('H types splits',Counter(r for r,h in out),'total',tab,flush=True)
 return out
K=(53,77,83,106,154,166,169,212)
def fpatterns():
 out=defaultdict(list)
 for a in (4,5,6):
  b=8-a
  for U in combinations(range(8),a):
   for V in combinations(range(8),b):
    # Xr = U, Yn= V
    us=tuple(i for i in range(8)if i not in U);vs=tuple(i for i in range(8)if i not in V)
    fu=bkey(tuple(sorted(sum(1<<j for j,z in enumerate(V)if K[z]>>i&1)for i in U)),b)
    gu=bkey(tuple(sorted(sum(1<<j for j,z in enumerate(us)if K[i]>>z&1)for i in vs)),b)
    out[(a,fu,gu)].append((U,V))
 return out

F=fpatterns()
row=tuple(sum(((v>>i)&1)<<j for j,v in enumerate(K))for i in range(8))
def check(V,X,Q):return all(bool(V[i]&V[j]&bm(Q))or pc(V[i]&V[j])<2 for i,j in combinations(X,2))
FF={}
for k,w in F.items():
 a=k[0];ww=[]
 for U,V in w:
  V0=tuple(i for i in range(8)if i not in V);U0=tuple(i for i in range(8)if i not in U)
  if check(row,U,V)and check(K,V,U)and check(row,U0,V0)and check(K,V0,U0):ww.append((U,V))
 if ww:FF[k]=ww
allow={i for a,i,j in FF if a==5}
pc=int.bit_count; bit8=lambda x:tuple(i for i in range(8)if x>>i&1)
from itertools import permutations
dx=[(i,j)for i,j in combinations(range(8),2)if pc(row[i]&row[j])==1]
dy=[(i,j)for i,j in combinations(range(8),2)if pc(K[i]&K[j])==1]
assert len(dx)==len(dy)==8
def good(a,b):
 x,y=a;i,j=b;return all(pc(M&bm(S))<=1 for M,S in [(row[x],b),(row[y],b),(K[i],a),(K[j],a)])
def mask(a,b):return bm(a)+(bm(b)<<8)
# λ/μ cap for XY residual (≤1 at edge, 2 other); and for pair of H2s (≤2 common)
match=[]
for pp in permutations(dy):
 if not all(good(x,y)for x,y in zip(dx,pp)):continue
 masks=[mask(x,y)for x,y in zip(dx,pp)]
 if any(pc(x&y)>2 for x,y in combinations(masks,2)):continue
 if any(sum((z>>i&1)&(z>>(j+8)&1)for z in masks)>2-(row[i]>>j&1) for i in range(8)for j in range(8)):continue
 match.append(masks)
print('h2 match',len(match))
for key, vv in list(FF.items()):
 a=key[0];
 if a!=5:continue
 ww=[]
 for u,v in vv:
  ux=bm(u);uy=bm(v);vx=255^ux;vy=255^uy; su=sum(pc(row[i]&uy)for i in u)
  reqN=[bm(t)for t in combinations(u,2)if not(row[t[0]]&row[t[1]]&uy)]+[bm(t)<<8 for t in combinations(bits(vy),2)if not(K[t[0]]&K[t[1]]&vx)]
  reqP=[bm(t)for t in combinations(bits(vx),2)if not(row[t[0]]&row[t[1]]&vy)]+[bm(t)<<8 for t in combinations(v,2)if not(K[t[0]]&K[t[1]]&ux)]
  for mm in match:
   N=[m for m in mm if m&~(ux|(vy<<8))==0];P=[m for m in mm if m&~(vx|(uy<<8))==0]
   if len(N)<4*a-su-7 or len(P)<4*(8-a)-su-5:continue
   if not all(any(x&m==x for m in N)for x in reqN)or not all(any(x&m==x for m in P)for x in reqP):continue
   ww.append((u,v));break
 if ww:FF[key]=ww
 else:del FF[key]
allow={k for a,k,s in FF if a==5}
print('remaining w splits',sum(len(v)for (a,_,s),v in FF.items()if a==5),flush=True)
# mod single anchor automorphisms via canon full four-part core
from functools import lru_cache
single=defaultdict(set)
for ii,core in enumerate(ALL):
 for fl in range(2):
  G=subgraph(core,list(range(10,20))+list(range(10))) if fl else core
  r=5;s=7;a=5;b=3
  for P in combinations(range(10),r):
   for N in combinations(range(10,20),s):
    if not hinfo(G,P,N):continue
    U=tuple(i for i in range(10)if i not in P); V=tuple(i for i in range(10,20)if i not in N)
    pat=bkey(tuple(sorted(sum(1<<j for j,y in enumerate(V)if G[x]>>y&1)for x in U)),b)
    if pat not in allow:continue
    cand=canon(G,[list(P),list(N),list(U),list(V)])
    single[pat].add(cand)
print('5+7 single anchor exceptional representatives',sum(map(len,single.values())),list((k,len(v))for k,v in single.items()),flush=True)
def hall16(E,r,n):
 a=10-r;b=10-n;X=list(range(12,12+a))+list(range(20+a,28));Y=list(range(12+a,20))+list(range(20,20+a))
 def m(I):return sum(1<<i for i in I)
 dx=[q for q in combinations(X,2)if pc(E[q[0]]&E[q[1]]&m(Y))==1]
 dy=[q for q in combinations(Y,2)if pc(E[q[0]]&E[q[1]]&m(X))==1]
 picks={bm(q):bm(t) for v in range(12) for q in [tuple(i for i in X if E[v]>>i&1)]for t in [tuple(i for i in Y if E[v]>>i&1)]if len(q)==2}
 if len(picks)!=sum(pc(E[v]&m(X))==2 for v in range(12)):return False
 fixed=list(x|y for x,y in picks.items())
 P=[bm(x)for x in dx if bm(x)not in picks]; Q=[bm(y)for y in dy if bm(y)not in picks.values()]
 def opt(x,y):
  mask=x|y
  return all(pc(E[i]&mask)<=2-((mask>>i)&1)for i in range(28)),mask
 opts={x:[(y,z)for y in Q for ok,z in [opt(x,y)]if ok and all(pc(k&z)<=2 for k in fixed)]for x in P}
 def rec(old,rs,qq):
  if not rs:return True
  X=min(rs,key=lambda x:sum(y in qq for y,z in opts[x]))
  for y,z in opts[X]:
   if y not in qq or any(pc(k&z)>2 for k in old):continue
   # pair of support sites already full may not have third station
   if any(pc(E[i]&E[j])+sum(bool(k>>i&1 and k>>j&1)for k in old)>=2-(E[i]>>j&1) for i,j in combinations(bits(z),2)):continue
   if rec(old+[z],rs-{X},qq-{y}):return True
  return False
 return rec([],set(P),set(Q))
import collections,time,sys
def wmatch(pat,tar):
 # maps ordered physical row and col to sorted original Fano labels on this block, physical row first; local col rows row pattern
 a=len(pat);b=len(tar[0]) if False else (8-a)
 for v in permutations(range(b)):
  rows=tuple(sum((pat[i]>>j&1)<<v[j] for j in range(b))for i in range(a))
  D={k:tuple(i for i,r in enumerate(tar)if r==k)for k in set(rows)}
  TK=tuple((k,tuple(i for i,r in enumerate(rows)if r==k))for k in set(rows))
  if any(len(ids)!=len(D[k])for k,ids in TK):continue
  for ps in product(*(permutations(D[k])for k,vs in TK)):
   uu=[0]*a
   for (k,z),q in zip(TK,ps):
    for i,j in zip(z,q):uu[i]=j
   yield tuple(uu),v
from itertools import product
def fano16match(pf,pg):
 a=len(pf);bb=8-a;out=set()
 for U,V in FF.get((a,bkey(tuple(sorted(pf)),bb),bkey(tuple(sorted(pg)),bb)),[]):
  U0=tuple(i for i in range(8)if i not in U);V0=tuple(i for i in range(8)if i not in V)
  t1=tuple(sum(1<<j for j,z in enumerate(V) if K[z]>>u&1)for u in U)
  t2=tuple(sum(1<<j for j,z in enumerate(U0) if K[v]>>z&1)for v in V0)
  # f Xr,U versus Yn,V / g Yr,V0 versus Xn,U0
  for u,v in wmatch(pf,t1):
   for z,w in wmatch(pg,t2):
    pos=tuple(sum(1<<i for i,j in enumerate(z)if K[V0[j]]>>U[ui]&1)for ui in u)
    neg=tuple(sum(1<<i for i,j in enumerate(w)if K[V[vi]]>>U0[j]&1)for vi in v)
    out.add((pos,neg))
 return sorted(out)
fano16match=lru_cache(None)(fano16match)
def histom(E,G,p,n):
 # per positive permutation rooted codegree invariants, counts; map second G vertex to first E
 masks=[(E[j]&((1<<p)-1))for j in range(p,p+n)]
 for pm in permutations(range(p)):
  if any(pc(G[i]&((1<<(n+p))-1))!=pc(E[ip]&((1<<(n+p))-1)) for i,ip in enumerate(pm)):continue
  dg=[sum((G[j]>>i&1)<<ip for i,ip in enumerate(pm))for j in range(p,n+p)]
  if sorted(dg)!=sorted(masks):continue
  blocks=[(tuple(p+j for j,x in enumerate(dg) if x==k),tuple(p+j for j,x in enumerate(masks)if x==k))for k in set(dg)]
  for perms in product(*(permutations(z)for k,z in blocks)):
   rr=list(pm)+[0]*n
   for (xx,yy),q in zip(blocks,perms):
    for i,j in zip(xx,q):rr[i]=j
   yield rr
def further(r,n,single,limit=0):
 a=10-r;b=10-n
 L=defaultdict(list)
 for pat,ss in single.items():
  for T in ss:
   H=tuple(v&((1<<(r+n))-1)for v in T[:r+n]);hc=canon(H,[list(range(r)),list(range(r,r+n))]);L[hc].append(T)
 def pat(T):return tuple((z>>(12+a))&((1<<b)-1)for z in T[12:12+a])
 def fails(E,upto=28):
  return any(pc((m)&(n))>2-(m>>j&1) for i,m in enumerate(E[:upto])for j,n in enumerate(E[i+1:upto],i+1))
 COUNT=Counter();IC=0
 for h,ls in L.items():
  for ie,T in enumerate(ls):
   for G in ls[:ie+1]:
    ws=fano16match(pat(T),pat(G))
    if not ws:continue
    for mp in histom(T,G,r,n):
     COUNT['H']+=1
     m=mp+list(range(20,28));E=list(T)+[0]*8
     for i in range(20):
      for j in range(i):
       if G[i]>>j&1:E[m[i]]|=1<<m[j];E[m[j]]|=1<<m[i]
     if fails(E):continue
     COUNT['p0']+=1
     for ps,ns in ws:
      F=E.copy()
      for i,v in enumerate(ps):
       for j in bits(v):F[12+i]|=1<<(20+j);F[20+j]|=1<<(12+i)
      for i,v in enumerate(ns):
       for j in bits(v):F[12+a+i]|=1<<(20+a+j);F[20+a+j]|=1<<(12+a+i)
      if fails(F):continue
      COUNT['28raw']+=1
      if not hall16(F,r,n):continue
      COUNT['28']+=1
      if COUNT['28']==1:print('first control',r,tuple(F),flush=True)
      ACT.append(tuple(F))
      if limit and COUNT['28']>=limit:return COUNT
     IC+=1
  if IC and IC%500==0:print('parts',IC,COUNT,flush=True)
 return COUNT
ACT=[]
cc=further(5,7,single,0); print('zip',cc); assert cc=={'H':466,'p0':47,'28raw':1,'28':1} and len(ACT)==1

from itertools import product
E=(134483456,67636480,2752,1376,928,5316632,25264140,18894868,8405018,4227093,2101259,1056775,18482304,21366816,10879360,13238848,3932256,61440,134307841,67211266,167843872,100746368,100704800,167821632,201339072,15728640,23592962,26476545)
r=5;a=5
parts=[list(range(5)),list(range(5,12)),list(range(12,17)),list(range(17,20)),list(range(20,25)),list(range(25,28))]
rev=[parts[k]for k in (0,1,4,5,2,3)]
assert canon(ACT[0],parts) in {canon(E,parts),canon(E,rev)}
U=range(28);F=tuple([1]*5+[-1]*7+[1]*5+[-1]*3+[0]*8);G=F[:12]+tuple([0]*8+[1]*5+[-1]*3)
P=[j for j in U if F[j]-G[j]==1];N=[j for j in U if F[j]-G[j]==-1]
cost={(i,j):2-(E[i]>>j&1)-pc(E[i]&E[j])for i,j in combinations(U,2)}
adj0=[sum(1<<j for j in U if j!=i and not cost[tuple(sorted((i,j)))])for i in U]
Y=[6,6,2,2,6,-5,-5,-1,6,6,-1,-5,1,1,4,4,2,2,4,4,1,1,6,6,4,-5,2,2,-6,-6,-4,0,-1,-1,-5,2,2,-5,-1,0,-6,-2,-6,0,-5,-6,-2,-6,0,-2,-6,0,-2,-2,-6,-4,-6,0,-1,-1,-5,2,2,-5,-1,-6,0,-2,-6,0,-5,-2,-6,0,-6,-2,-6,0,-2,-6,-2,6,-6,3,3,-1,6,6,-1,3,-4,-4,-6,-6,-4,-1,2,2,0,0,-2,-6,-6,-2,-2,-2,-6,3,3,-1,6,6,-1,3,0,0,-2,-6,-6,-5,-2,-2,-4,-4,-6,-6,-4,2,2,2,-1,-1,-5,2,2,-5,-1,0,0,-6,-6,0,-5,-2,-2,0,0,-6,-6,0,-2,-2,-2,-6,6,-6,-6,6,-6,-1,-6,1,5,-6,6,-6,3,-6,0,-6,6,0,-6,2,2,-6,-6,-6,6,2,-1,-1,1,-6,-1,6,3,-6,0,0,2,-6,0,2,2,-6,-6,-6,-6,6,-6,-4,-6,2,-4,-6,6,6,-1,-6,1,5,-6,3,-6,3,-4,-6,-1,-6,-6,-6,0,-6,-3,-6,-6,-6,-6,-4,-6,-6,-6,-6,-6,3,-6,-6,-6,-4,-6,-6,-3,-6,-6,-6,-6,-6,0,-6,-6,-6,-6,-6,-1,-1,1,5,-1,6,3,-6,-4,-4,-2,2,-4,6,-6,6,-1,-1,1,5,-1,6,-6,3,0,0,2,6,0,2,2,-6,-6,-6,-6,-6,-1,-3,-3,6,-6,-1,-5,-6,6,-6,-6,-6,-6,-6,-1,-3,-3,-6,6,-6,-5,3,6,-6,-6,-6,-6,-4,-6,-6,1,-6,-6,-6,-2,-6,4,-6,-6,-4,-6,-6,-3,-3,-6,-6,-6,-6,-6,-6,-2,-4,-4,-6,5,-2,-6,2,-6,-6,-6,-6,-6,6,6,-6,-6,-6,6,-1,-1,-6,-6,-6,4,-6,-6,1,-6,-6,-6,-6,-6,-6,-6,1,-6,-6,-6,-6,-6,-6,6,-1,-1,-6,-6,-6,6,-1,-1,-6,-6,1,-6,-6,-6,1,-6,-6,3,-4,-4,-6,-6,-6,-6,6,4,6]
be=[14-pc(x)for x in E]+list(cost.values())+[71,8,58,5]
assert len(Y)==len(be) and sum(x*y for x,y in zip(be,Y))==-14
rpair={ij:28+i for i,ij in enumerate(cost)};idx=28+len(cost)
sc=0;mi=9999
for h in [0,1,2]:
 for p0 in combinations(P,h):
  for n0 in combinations(N,h):
   z=bm(p0+n0);ts=p0+n0
   if any(z&adj0[i]for i in ts):continue
   fsum=sum(F[i]for i in ts)
   bad=0
   for i in ts:bad|=adj0[i]
   for l in range(4096):
    if bad&l or (pc(l&31)-pc(l&4064))!=-fsum:continue
    m=z|l;v=bits(m)
    if any(adj0[i]&m for i in bits(l)):continue
    if any(pc(m&E[i])>2-((m>>i)&1)for i in U):continue
    sc+=1;v=sorted(v);value=sum(Y[i]for i in v)+sum(Y[rpair[t]] for t in combinations(v,2))+Y[idx]+Y[idx+1+h]
    mi=min(mi,value)
assert sc==881 and mi==0
print('PASS exact external 881 columns min',mi,'RHS -14. Rank-free conditioned on clean 020 and ordinary C8-type 016; 4+8 and 5+7 eliminated only.')
```

Independent full run: 1820 height-2 matchings, 16 surviving labeled splits, 92 marked single-core representatives, 466 H joins → 47 preliminary → 1 exact 28-site core, all 881 outside contact columns coefficient at least 0 with RHS -14. Thus no unbalanced minimum pair as claimed. Balanced 6+6 remains open.

# Oriented parallel edges in the 121 dark opposite-edge graph

Assume the last seven-type case of rank 38 without 018/026 (also absent: 024/228/230). The parts of this argument using the uniqueness of the isolated positive triple refer to the previously proved uniqueness in that case. All other geometric conclusions below hold for two fields having the specified configuration, regardless of rank.

Form a multigraph on the 693 physical edges. Each marked dark six-cycle contributes three edges, each joining one opposite pair of physical edges. Distinct marked cycles are counted once (the two primary reflections give the same cycle). At least 234 marked cycles give at least 702 multiedges: some component has more edges than vertices, equivalently its nonempty 2-core has a vertex of degree at least three. This is an obstruction target, not a contradiction. An unlabelled opposite pair permits two possible relative sign alignments; the following lemma treats repetitions of ONE alignment, not both with no qualification.

Let ab,ed be two opposite edges and normalize the shared dark signs to a,e positive and b,d negative. Any realization has a third positive x in N(b)∩N(d) and a third negative y in N(a)∩N(e). Each has only two choices. By the positive-triple uniqueness, also applied to the reflected field, distinct realizations of this sign alignment must change BOTH choices. Thus there are at most two, and if two exist write their third sites x,y versus X,Y. The four connector sites are distinct and mutually nonadjacent: x,X have their two common neighbors b,d, so cannot be adjacent; likewise y,Y. Each of (x,y),(X,Y) is opposite on its own induced cycle. X,y and x,Y cannot be adjacent because an extra witness for a pair of same-sign darks does not see the third dark of that same sign (or use the fact that all six extra witnesses are distinct). Each exchanged dark in either field is the ordinary, rather than passive, external witness W of a pair in the other: it sees exactly those two darks. The remaining two potential cross-sign shared-root adjacencies are forbidden as chords in the corresponding cycles. Hence every station of EACH primary triangle misses ALL eight sites.

The witness properties just used are from [Six exceptional dark witnesses](https://github.com/mxym/math/blob/858e3c5b43a30b1bde78b431c5cec939b103e317/research/conway-99/progress/2026-12-20-cost21-six-exceptional-dark-witnesses.md). In particular the ordinary W of a two-same-sign pair has two active parents in each primary wing. In each wing exactly one parent sees the remaining same-sign dark; hence these provide the two common neighbors of W with that remaining dark.

Suppose the primary triangles differ. Write their primary edges P=pq and Q=uv, and their caps r and t. An old primary endpoint, say p, is adjacent to twelve exclusive wing sites each seeing a dark, and its two triangle mates. Since the new triangle is blind to all old darks, any new triangle site adjacent to p must lie in the old triangle. Conversely the same holds in the other direction. If an active endpoint belonged to both triangles the two triangles must coincide: its two mates in each would coincide. Thus the four endpoints are different, P and Q are anticomplete, and there are no cross-endpoint-to-cap adjacencies; the caps alone may coincide. (For example if the new cap is the old active p, both new active endpoints are neighbors of p blind to the old cycle, forcing the same triangle.) This paragraph does NOT address distinct primary edges in one physical triangle.

The common neighbors of y and X, one in each active wing of each mark, are old active parents of the old negative dark y and new active parents of the new positive dark X. The two common neighbors of x and Y are the reverse. These are four different common active sites. Across the four p/q versus u/v root pairs, each nonedge has two common neighbors. If the caps are distinct all eight are different common active sites; if the caps are equal, the common cap supplies one slot in each of the four pairs and the remaining four are the four just described. For distinct caps the other four common active parents must see a shared dark and their two centered signs agree: a common active site must see exactly one dark from each field; the other possible distinct-dark label pairs x,X or y,Y have already exhausted their two common slots at b,d or a,e. Thus for centered z=f−D_P/2,z′=g−D_Q/2 one has z·z′=4+(4−4)/4=4 for distinct caps, or 4−4/4=3 for equal caps. The dark-to-foreign-active cross terms vanish. In both cases D_P·D_Q=8 and the mixed center-to-primary terms vanish. Therefore f·g=6 or 5 respectively, and H=f−g has norm 30 or 32. It is signed unit: all positive sites occurring in either field are either common darks, the changed dark positives (neutral in the other), or the corresponding primary endpoints (neutral in the other).

More is true: each signed shore of H induces a single path on four vertices, and all other sites in that shore are isolated. On the positive side, the only possible non-g-negative sites are p,q and x. Apart from b,d, the g-neutral x sees no g-negative site because it is an ordinary W for two g-negatives and has no positive g-neighbor (all primaries blind to x). The vertices b,d cancelled, so x is isolated. The g-negative sites are independent. Each p/q has zero g-positive neighbors and is g-neutral, so has exactly two g-negative neighbors. For distinct caps there is one common active g-negative site in its wing among the two mixed-label contacts (one is g-negative, the other g-neutral), and the other g-negative neighbor must be a common active site with unchanged label, hence f-negative as well; for equal caps the other g-negative is precisely the shared cap. Thus exactly one additional H-positive neighbor survives at each p/q, and they are the two distinct common active sites of y and X. The negative side is symmetric, with two leaves the common active sites of x and Y.

Write K for the positive four-vertex path. Its station sum D_K has charge four, norm 74, and H·D_K=28. Thus D_K−H has charge four and norm 48 for different caps or 50 for the common cap. The two path leaves have coordinate +1 (station sum 2 minus H=1). With different caps these use the entire excess above the absolute sum 44, and the result is a signed-unit 448. With the same cap the cap itself sees exactly the two primary endpoints in K, since a third positive leaf shares a host edge with one of them and the p-to-cap edge already has its triangle mate. Thus the cap has coordinate −2 and together with the two +1 leaves exhausts the excess at norm 50; all other coordinates are 0 or −1. The negative side gives the same conclusions after flipping H. These are exact, reversible local constraints, not a census excluding all repeated opposite edges or all branching 2-cores.


The two single-path shores also permit recovering the original primary edges as their middle edges. Reversing both centered directions gives a second difference line, not four distinct shifted fields: the two lines have two corresponding shift outputs of the indicated kind. These are constraints on repetitions, not an exclusion of them or of the 2-core branching.

# M51/Y24: a positive shore determines its 123, and clean high neighbors over a fixed edge

Use the no-Fano rank42 M51/Y24 conventions. A genuine charge-one norm-23 field f has positive shore P of size six, negative shore N of size 17 and s=e(P) equal to zero or one. The negative edges are a matching of size 1+s. Here a field is called *clean* precisely when no negative edge has a positive vertex as its common neighbor (PNN count zero). This definition does not require its switched partner to be clean. Distinct genuine fields have scalar products at most 9.

**The positive shore determines the field.** Each negative station v has d_P(v)=2+d_N(v); hence 2+2s negative sites have three positive neighbors and the rest have two. By the SRG common-neighbor counts the pair budget of P is Σ_{v∉P} binom(d_P(v),2)=2·15−s. No contribution inside P was omitted because it is a matching of size at most one. The actual N consumes 17+2(2+2s)=21+4s. For another genuine field on P its negatives N' would satisfy 6+|N∩N'|≤9. At least 14 new negative sites outside N are then required, each with d_P≥2, but the remaining entire pair budget is only 9−5s. This proves uniqueness for all genuine 123s, not just marked ones.

**Even-subset reflection.** Let f be marked and let B be any of its two negative edges whose cap b is zero in f. Let g_i be its distinct high neighbors with the SAME primary B, so c_i=f+g_i=−1_{C_i}. Each g_i is −1 on P since high C_i avoids P (and g_i is signed-unit). The switched partner of g_i cannot also be high with f: for g and D_B−g, the sum of the two alleged coclique indicators would be 2f+D_B. At every x∈P, once B's cap is zero, x sees exactly one B endpoint: both endpoints see three P points and the two triples are disjoint, because the common neighbor is not positive. Therefore (2f+D_B)(x)=1, impossible for two nonpositive indicators. Thus the g_i come from different B-exchanges; the centered choices m_i=g_i−D_B/2 are mutually orthogonal, of squared norm 14, and f·m_i=−12−(−10)/2=−7. Every even subset I gives a native integral charge-one field f_I=f+Σ_{i∈I}m_i of squared norm 23, since each m_i is a half-integral translate by the same D_B/2. Both B endpoints retain value −1, and b retains f(b)=0. This is not a station column: that would require its center at their unique common neighbor b and its value there +3. All such even-subset fields are thus genuine.

**A budget of two clean high neighbors for each eligible fixed B.** Assume from now on that the selected g_i themselves are clean. Each x∈P is a private neighbor of exactly one endpoint of B as above. In the private set around that endpoint, let x* be its unique mate, which forms a triangle with x and the endpoint. No x* lies in P: otherwise x,x* are both negative in g_i and their triangle cap is its B-positive, violating cleanliness. The six mates are distinct. They all have f(x*)=0: they are outside P and adjacent to an endpoint of the f-negative edge B, so they cannot be extra negatives at this matched endpoint. At x*, also g_i(x*)=0: negative would make a PNN triangle with x, positive would give it a positive edge to a B endpoint beyond its sole primary edge B. Therefore m_i(x*)=+1/2, and m_i(x)=−1/2. Every two-element I produces a field positive on the SAME six mates P* and zero on P. Different pairs give distinct fields by orthogonality, contradicting positive-shore uniqueness if three or more g_i are present. Hence at most two clean high neighbors on B. If f_ij arises, then f_ij−f is a native signed-unit 028: no shared nonzero of opposite sign, since each is zero on the other's entire positive shore, and ||f_ij−f||²=28. Its negative shore contains the primary edge of f, so it is not a difference of two actual Hoffman cocliques. This charges a residual 028, although different sources need not charge distinct ones.

**Counting all high flags, with scope.** Partition the genuinely marked fields into B_bad dirty fields and E−B_bad clean fields; B_bad≤PNN. A clean marked f has two zero-capped negative edges. In the previous clean-primary lemma j equals ρ, the number (0 or 1) of f-negatives adjacent to the common cap r of its primary edge. This applies even when its mate is dirty: every field has PNN≥d+j−ρ and both f and its mate share the same j,ρ. If ρ=1, the negative edge through r cannot be primary for a *clean* high g: the primary endpoints of f are then both negative in g, with their cap r positive. Thus on a clean marked f the number of clean marked high neighbors is ≤4−2ρ. Let J1 count these f with ρ=1. The directed number of high edges with both ends clean marked is ≤4(E−B_bad)−2J1. All other vertices have their established degree bounds 4 (dirty marked) and 6 (unmarked). In particular for H1 the total high degree contributed by marked fields,
    H1 ≤ 4E−max(0,2J1−4B_bad−6(F−E)).
This is a necessary degree budget, not itself an improvement when J1 can be zero. No claim that every high pair or every marked exchange is clean.
