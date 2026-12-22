# Balanced angle-12 minimum-field census and opposite-sign aligned repeats

Research progress, 2026-12-22. Zhang, Yongxian.

These are two scoped results. For minimum true020 absolute angle12, the balanced 6+6 case gives at most 1220 eligible 28-vertex local cores and 2–6 common squares. Neither those cores nor the whole angle are excluded. For opposing sign alignments on a repeated dark opposite-edge pair, the common-cap triple-shared-exterior subcase is impossible; the remaining equal-cap equality and unequal-cap cases stay open.

# Global balanced angle twelve between two minimum 020 fields

On the last rank-38 seven-type face (in particular no 228), a true 020 signed field has independent shores of ten joined quartically. It is minimum if any two sites on either shore have a common opposing neighbor. For two distinct minimum fields of absolute ordinary dot product 12, align their signs so the product is positive. They share six positive and six negative sites and **between two and six actual alternating squares**. The 28-site union belongs to at most 1,220 necessary types. This is not an existence statement and does not exclude balanced pairs.

The companion `conway99-seven-020-min-r12-unbalanced.{md,py}` excludes the 4+8 and 5+7 alternatives, even when no square is presumed. The difference is a true ordinary 016: a neutral field of norm 16 cannot have a double (shift to absolute charge one of norm at most 11), and the 016 support has the fixed bipartite eight-by-eight form K in the script. Thus no opposite signs overlap. Label the twelve agreeing sites H, leaving four f-private positives, four f-private negatives, four g-private positives and four g-private negatives. In the 016 field, H is outside its signed support, and h=d_X=d_Y on H. Outside the ordinary 016 there are eight height-two sites, one for every deficiency pair on each shore. They form an independent set; the eleven height-zero sites form a forest with five edges. See [independent height two](https://github.com/mxym/math/blob/498f04129aefbe50781c8a2d1261e4c7864321ec/research/conway-99/progress/2026-12-20-independent-height-two/README.md) and its cited ordinary 016 support classification. All comparisons before the independent-set refinement use only incidence and host degree/codegree upper bounds.

**Coverage, not sampling.** Regenerate minimum twenty-site cores by making a cubic graph from pairs of codegree two and matching all 45 pair multiplicities by ten size-four blocks (all other codegrees one). Consider all choices of 6+6 common sites, and all 4+4 splits on each 016 shore. The common induced graph is the same in both fields. Every doubled pair in one field must have a common witness in H if it would otherwise leave none in the opposite field. For a site in H its degree in H is 4−h, and h≤2. The eight height-two sites give a matching of the two deficiency eight-cycles, with two-site host bounds on and off the support. No extra 020 adjacency can be chosen freely on the 28 sites: the two marked twenty-site graphs and the full 016 support together specify every pair (same-sign 016 entries have independent shores). The private 016 block bipartitions under all compatible row/column permutations are enumerated, not identified merely by their degree sequences.

The program first runs without a common square and then with at least one. It canonically labels color classes by exhaustive refinement and individualization; under a fixed common H it tries **all** shore-preserving isomorphisms, including permutations of repeated columns. The only extra quotients after full embedding are simultaneously negating and interchanging the two fields.

| Coverage step | no common square | common square |
|---|---:|---:|
|marked single-core representatives|28|2,816|
|distinct common H types|7|578|
|H-compatible trials|204|17,378|
|host-cap pass before filling cross-private edges|11|3,346|
|after those edges|0|4,899|
|extendible to gross 016 height-two matching|0|4,735|
|canonical colored 28-site cores|0|1,221|
|after checking physical height-two independence|0|1,220|

The counts of these 1,220 by the number of literal shared squares are 28 (two), 1,110 (three), 63 (four), 14 (five), and 5 (six). The final tally just counts pairs of common positive sites with two common negative neighbors in H; counting either shore gives the same squares. None of these local configurations has been shown to extend to a 99-vertex graph.

**Reproduce:** `python3 conway99-seven-020-min-r12-balanced.py`, no dependencies. An optional output argument records all 1,221 canonical adjacency matrices *before* the last independent-set cut as sorted tuples of 28 little-endian uint32 values, 136,752 bytes, SHA256 `1ba7b91706216cb545c2229e88ad7e1aa86b6b171600cd3425a989323ffa20f2`. No artifact output is necessary for verification.

## Standalone integer replay

```python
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
  if yes!=WANT_SQUARE:return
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
 if a!=4:continue
 ww=[]
 for u,v in vv:
  ux=bm(u);uy=bm(v);vx=255^ux;vy=255^uy; su=sum(pc(row[i]&uy)for i in u)
  reqN=[bm(t)for t in combinations(u,2)if not(row[t[0]]&row[t[1]]&uy)]+[bm(t)<<8 for t in combinations(bits(vy),2)if not(K[t[0]]&K[t[1]]&vx)]
  reqP=[bm(t)for t in combinations(bits(vx),2)if not(row[t[0]]&row[t[1]]&vy)]+[bm(t)<<8 for t in combinations(v,2)if not(K[t[0]]&K[t[1]]&ux)]
  for mm in match:
   N=[m for m in mm if m&~(ux|(vy<<8))==0];P=[m for m in mm if m&~(vx|(uy<<8))==0]
   if len(N)<4*a-su-6 or len(P)<4*(8-a)-su-6:continue
   if not all(any(x&m==x for m in N)for x in reqN)or not all(any(x&m==x for m in P)for x in reqP):continue
   ww.append((u,v));break
 if ww:FF[key]=ww
 else:del FF[key]
allow={k for a,k,s in FF if a==4}
print('remaining w splits',sum(len(v)for (a,_,s),v in FF.items()if a==4),flush=True)
# mod single anchor automorphisms via canon full four-part core
from functools import lru_cache
def single_catalog():
 single=defaultdict(set)
 for ii,core in enumerate(ALL):
  for fl in range(2):
   G=subgraph(core,list(range(10,20))+list(range(10))) if fl else core
   r=6;s=6;a=4;b=4
   for P in combinations(range(10),r):
    for N in combinations(range(10,20),s):
     if not hinfo(G,P,N):continue
     U=tuple(i for i in range(10)if i not in P); V=tuple(i for i in range(10,20)if i not in N)
     pat=bkey(tuple(sorted(sum(1<<j for j,y in enumerate(V)if G[x]>>y&1)for x in U)),b)
     if pat not in allow:continue
     cand=canon(G,[list(P),list(N),list(U),list(V)])
     single[pat].add(cand)
 print('6+6 single anchor exceptional representatives',sum(map(len,single.values())),list((k,len(v))for k,v in single.items()),flush=True)
 
 return single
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
 for no,(h,ls) in enumerate(L.items()):
  if no%50==0:print('H class',no,len(L),COUNT,flush=True)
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
      CAPS.add(tuple(F))
      if limit and COUNT['28']>=limit:return COUNT
     IC+=1
  if IC and IC%500==0:print('parts',IC,COUNT,flush=True)
 return COUNT
parts=[list(range(6)),list(range(6,12)),list(range(12,16)),list(range(16,20)),list(range(20,24)),list(range(24,28))]
for WANT_SQUARE in (False,True):
 CAPS=set();single=single_catalog()
 cc=further(6,6,single,0);print('shape',WANT_SQUARE,cc,flush=True)
 if not WANT_SQUARE:
  assert sum(map(len,single.values()))==28 and cc=={'H':204,'p0':11} and not CAPS
 else:
  assert sum(map(len,single.values()))==2816 and cc=={'H':17378,'p0':3346,'28raw':4899,'28':4735}
  CR={min(canon(F,[parts[j]for j in pm])for pm in [(0,1,2,3,4,5),(0,1,4,5,2,3),(1,0,3,2,5,4),(1,0,5,4,3,2)]) for F in CAPS}
  print('reduced',len(CR))
  import hashlib,struct,sys
  raw=b''.join(struct.pack('<28I',*F)for F in sorted(CR));print('output sha',hashlib.sha256(raw).hexdigest())
  assert len(CR)==1221
  if len(sys.argv)>1:open(sys.argv[1],'wb').write(raw)
print('PASS all +12 minimum pairs are balanced and share an actual square; 1221 necessary cores, not constructions.')
P=tuple(range(12,16))+tuple(range(24,28))
stat=Counter();hshape=Counter();sq=Counter(); overlap=Counter(); full=Counter();ctrl=[]
for E in CR:
 H=range(12);he=[pc(E[i]&bm(P))for i in H];h2=bm(i for i,h in enumerate(he)if h==2);h0=bm(i for i,h in enumerate(he)if not h)
 if any((E[i]&h2) for i in H if h2>>i&1):stat['h2adj']+=1;continue
 # h0∼h0 forms a forest with 5 edges
 v={i for i in H if h0>>i&1};t=0
 while v:
  x=next(iter(v));S=[x];v.remove(x);m=0;L=1
  while S:
   p=S.pop();n=set(i for i in range(12)if h0>>i&1 and E[p]>>i&1)
   m+=len(n);a=n&v;S.extend(a);v-=a;L+=len(a)
  if m//2>=L:t=1;break
 if t:stat['zcycle']+=1;continue
 ec=sum(pc(E[i]&h0) for i in H if h0>>i&1)//2
 if ec>5:stat['zsup']+=1;continue
 tab=[pc((E[i]&E[j])&((63)<<6))for i,j in combinations(range(6),2)]
 n=tab.count(2);e=sum(pc(E[i]&((63)<<6))for i in range(6));sh=tuple(sorted([tuple(sorted(he[:6])),tuple(sorted(he[6:]))]))
 sq[n]+=1;hshape[e,sh]+=1
 full[n,e]+=1;ctrl.append(E)

assert stat=={'h2adj':1} and sq=={2:28,3:1110,4:63,5:14,6:5}
print('PASS: further height-two independence leaves',len(ctrl),'and every candidate has 2 through 6 common alternating squares:',dict(sorted(sq.items())))

```

Independently executed the complete standard-library program with optional output; 1221 canonical 28-site matrices before the final independent-height2 cut, size 136752, SHA256 1ba7b91706216cb545c2229e88ad7e1aa86b6b171600cd3425a989323ffa20f2. The final 1220 and histogram 2:28,3:1110,4:63,5:14,6:5 both reproduced exactly. The no-common-square branch was empty. This is a necessary local census, not a proof that its 1220 objects have actual ambient extensions.

# Opposite alignment: common-cap triple forbidden; necessary equality if it survives

This is a partial structural result, not an exclusion of all opposite-alignment parallels. Orient two marked dark cycles on physical edges ab and ed so both have a positive and b negative. In the first mark a,e,x are the positive darks and b,d,y are the negatives; b,d see x and a,e see y. In the second a,d,X are positive and b,e,Y are negative; b,e see X and a,d see Y. The four changing vertices x,y,X,Y are all distinct by the induced cycles. Each changing vertex is outside the other mark's active wings (it sees two of its darks, one of either color), and is neutral in both its orientations. A cross adjacency between old and new changing vertices makes each endpoint a three-dark W in the other field. Thus the changing cross edges form a matching. If the caps coincide, none are present, since each changing vertex of its own field misses its cap yet in the other would be passive at that cap.

The following constraints use the [six-witness theorem](https://github.com/mxym/math/blob/858e3c5b43a30b1bde78b431c5cec939b103e317/research/conway-99/progress/2026-12-20-cost21-six-exceptional-dark-witnesses.md). In particular any external W for a same-sign pair is neutral with two positives in one orientation, so all its nonnegative neighbors miss those positives. Both changing sites of the other marking are neutral there and see a shared positive in this orientation. Hence a W from either marking cannot touch either changing site of the other marking.

Among the four crossing pairs ae,bd,ad,be of shared darks, one prescribed changing connector lies on each, and its other common neighbor is an external W for a same-color pair in the one marking where that pair has equal signs. Such a witness, if passive, must see a *third shared* dark: by the published lemma its opposite dark must see the remaining same-color dark in its own cycle, which here is the changing dark; the other changing dark misses it as the antipodal vertex. More generally there is at most one site seeing three shared darks. Such a site must cap ab or ed. Two distinct caps seeing three would cover one column of crossing pairs (both a- and b-pairs to one of e,d) and one row (one of a,b to both e,d). The crossing pair in that row and column already has its changing connector, leaving at most one common neighbor for the two distinct caps, impossible. A single site cannot see four darks of a true 121.

**Distinct primary triangles with the same negative cap r.** Their primary edges p,q and u,v are different mate axes in its star. All eight darks are outside these two axes and miss r. If a site w sees three shared darks, relabel and reflect both fields as needed to obtain w adjacent to a,b,e. Here w is the old W for a,e and the new W for b,e; in both cases it sees an opposite dark so is passive, hence in N(r). For the old W the opposite b touches the remaining x and indicated a, not e: the two active parents of w see x and e. For the new W the opposite a touches the remaining Y and indicated b, not e: the two new active parents see Y and e. Thus in either mark one of these parents sees e, and the two must coincide because the edge w–e has only one cap. The common active parent is exterior to r; it already sees one old and one new active primary endpoint in N(r). Its adjacency to w is a third neighbor in N(r), impossible for an exterior vertex. All triples of shared darks are equivalent under swapping the physical edges, exchanging the two marks, and simultaneous reversal. This proves the claimed subcase exclusion without a solver.

**Consequences in the surviving equal-cap branch.** No passive point can see a crossing pair of shared darks, by the preceding results. All four crossing W's are therefore ordinary and exterior to r, and are distinct. At a, the three core neighbors b,y,Y, the two parents in N(r), the union of the old and new active parents (8−k_a), and the ordinary W's for ae and ad are all distinct. In particular these W's see two shared darks so are not active in either mark. Thus k_a≥1; similarly at b,d,e. Each of the four cross-primary root pairs already shares r, leaving precisely four common active sites in total (exterior to r and with r-labels one endpoint from each primary edge). Each common active site can touch one shared dark at most. Hence k_a=k_b=k_d=k_e=1, all four common active sites see one shared dark, and every displayed degree budget is an equality. The degree-14 neighborhood of each shared dark is exhausted. This also forces the caps of ab and ed to be in N(r): their caps are not core, not active, and cannot be the two crossing W's without being a forbidden 3-shared witness. Thus each shared dark's two r-parents are its common-edge cap and one additional private seat. These four private seats are all distinct, since a crossing pair cannot share an r-parent and ab or ed cannot have a second cap. Of the ten r-seats outside primary axes, these use two common and four private, leaving four seats initially blind to all shared darks.

Each field has four more W's involving exactly one shared and one changing dark. At a, for instance, the old W for a,x cannot coincide with the old W for ae; it cannot coincide with the new W for ad because the latter misses x. In the exact degree ledger it must be a new-only active parent or an r-parent. If passive it must see both old changed sites x,y: its third opposite dark cannot be shared, since that would put a crossing pair at an r-parent (the common-edge partner b is not even allowed because a,x already have b as their in-cycle witness). Likewise at every other shared dark. Since the two changed sites have distinct two-seat r-labels, they share at most one seat. Consequently at most one of each field's four changed-pair W's is passive and at least three are active in the other mark. These conditions are necessary only; the remaining equal-cap branch and different-cap configurations are unresolved.

