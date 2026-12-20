#!/usr/bin/env python3
"""No-four-component-third-wing certificate; Python 3 standard library, no input.
Physical graph: three triple-edge dipoles and K4, each properly edge-coloured.
All enumeration counts are assertions, not inputs to the search."""
from itertools import combinations,combinations_with_replacement,permutations,product
from functools import lru_cache,reduce
from collections import Counter,defaultdict
from operator import xor
from math import comb

def xorall(xs):return reduce(xor,xs,0)
M=(((0,1),(2,3),(4,5),(6,7),(8,9)),((0,1),(2,3),(4,5),(6,9),(7,8)),((0,1),(2,3),(4,5),(6,8),(7,9)))
ED=[(i,j,h) for h,d in enumerate(M) for i,j in d]
ENDS=[(3*i+h,3*j+h) for i,j,h in ED]
def bitmask(xs):return sum(1<<i for i in xs)
PH=[bitmask(uv) for uv in ENDS]
def physical(v):return sum(e for k,e in enumerate(PH) if v>>k&1)
VTX=[bitmask(k for k,(v,w,h) in enumerate(ED) if u in (v,w)) for u in range(10)]
COMP=((0,1),(2,3),(4,5),(6,7,8,9))
CS=[sum(7<<(3*x) for x in cc) for cc in COMP]
AD=[set(range(3*(z//3),3*(z//3)+3))-{z} for z in range(30)]
for i,j in ENDS:AD[i].add(j);AD[j].add(i)
K=[[10 if i==j else 2-int(j in AD[i])-len(AD[i]&AD[j])-int(i%3==j%3) for j in range(30)] for i in range(30)]
assert min(map(min,K))==0
# All physically possible five-low-neighbour high words, possibly more than realizable.
def fivewords():
 W=[]
 for a,b,c in product(*(range(6*j,6*j+6) for j in range(3))):
  for d,e in combinations(range(18,30),2):
   v=(a,b,c,d,e);hh=tuple(sum(s%3==h for s in v) for h in range(3))
   if sorted(hh)==[1,2,2] and all(K[i][j] for i,j in combinations(v,2)):
    W.append((bitmask(v),hh.index(1)))
 assert len(W)==4032
 return W
W5=fivewords()
def addbits(x,y):
 v=0
 while x:
  p=x&-x;x^=p;v|=y<<(p.bit_length()-1)
 return v
@lru_cache(None)
def repeat(ds,par,n):
 p=bitmask(d for d in ds if d%2==par);c=1
 for _ in range(n):c=addbits(c,p)
 return c
def minpair(m,par):
 if m<3*par:return 1000
 q,r=divmod(m-3*par,6);d=par+2*q
 if d+2*bool(r)>5:return 1000
 return (6-r)*comb(d,2)+r*comb(d+2,2)
def classify():
 # Map each possible nonzero cycle mask to allowed odd-prism counts (unordered wings).
 candidate=[v for v in range(1<<15) if not any((v&s).bit_count()%2 for s in VTX)]
 assert len(candidate)==512
 physical_factors={bitmask(k for k,e in enumerate(ED) if e[2]!=h) for h in range(3)}
 keep={}
 for v in candidate:
  if v==0 or v in physical_factors:continue
  sel=physical(v);sites=[i for i in range(30) if sel>>i&1];m=v.bit_count()
  eta=[sum(K[i][j] for j in sites) for i in range(30)]
  pairtot=sum(K[i][j] for i,j in combinations(sites,2))
  A=[]
  for rx,ry in combinations_with_replacement((0,2,4),2):
   r=rx+ry
   if (r-2*m)%4 or (10-r)*minpair(m,0)+r*minpair(m,1)>pairtot:continue
   if any(eta[i]<(20-r if sel>>i&1 else r) for i in range(30)):continue
   A.append((rx,ry))
  if not A:continue
  dsets=[[set() for _ in range(3)] for _ in range(30)];glob=[set() for _ in range(3)]
  for w,h in W5:
   d=(w&sel).bit_count();glob[h].add(d);mask=w
   while mask:
    l=mask&-mask;mask^=l;dsets[l.bit_length()-1][h].add(d)
  @lru_cache(None)
  def local(i,r):
   quota=[1 if i%3==h else 2 for h in range(3)];total=0
   for o in product(*(range(t+1) for t in quota)):
    if sum(o)!=r:continue
    s=1
    for h in range(3):
     ds=tuple(sorted(dsets[i][h]));s=addbits(s,repeat(ds,1,o[h]));s=addbits(s,repeat(ds,0,quota[h]-o[h]))
    total|=s
   return total
  @lru_cache(None)
  def huepair(h,r):
   need=sum(2 if i%3==h else 4 for i in sites);dp={(0,0)}
   for t in range(20):
    p=int(t<2*r);dp={(n+d,s+comb(d,2)) for n,s in dp for d in glob[h] if d%2==p and n+d<=need and s+comb(d,2)<=pairtot}
   return bitmask(s for n,s in dp if n==need)
  for rx,ry in A:
   if any(not (addbits(local(i,rx),local(i,ry))>>eta[i]&1) for i in range(30)):continue
   s=1
   for h in range(3):s=addbits(s,huepair(h,rx+ry))
   if s>>pairtot&1:keep.setdefault(v,set()).add((rx,ry))
 assert len(keep)==366 and sum(map(len,keep.values()))==762
 return keep

def rank4_spaces(keep):
 # Ordered reduced numerically-smallest basis: next vector is the least in its
 # coset, and greater than every previous nonzero vector. Exactly one per space.
 S=sorted(keep);SS=set(S);out=[]
 def rec(cl,start):
  if len(cl)==16:out.append(tuple(sorted(cl[1:])));return
  for k in range(start,len(S)):
   v=S[k]
   if v<=max(cl):continue
   new=[v^x for x in cl]
   if min(new)==v and all(w in SS for w in new):rec(cl+new,k+1)
 rec([0],0);assert len(out)==len(set(out))==9420
 pidx={e:k for k,e in enumerate(ED)};maps=[]
 for perm in permutations(range(3)):
  for pa in permutations(range(6,10)):
   P=dict(zip(range(6,10),pa))
   for i,j in enumerate(perm):P.update({2*i:2*j,2*i+1:2*j+1})
   ch={h:next(t for u,v,t in ED if {u,v}=={P[x],P[y]}) for x,y,h in ED if x>=6}
   maps.append([1<<pidx[min(P[x],P[y]),max(P[x],P[y]),ch[h]] for x,y,h in ED])
 TR={v:tuple(sum(e for k,e in enumerate(g) if v>>k&1) for g in maps) for v in keep}
 assert all(all(keep[t]==keep[v] for t in ts) for v,ts in TR.items())
 red=[]; seen=set();u=set(out)
 for sp in sorted(out):
  if sp in seen:continue
  orbit={tuple(sorted(row)) for row in zip(*(TR[x] for x in sp))}
  assert orbit<=u;seen.update(orbit)
  B=[];V={0}
  for r in sp:
   if r not in V:B.append(r);V.update([r^z for z in V])
  assert len(B)==4;red.append(tuple(B))
 assert len(seen)==9420 and len(red)==78
 return red

def check(keep,R):
 # Five high sites are projected to five distinct contracted edges; the two
 # stations on one contracted edge cannot share a high neighbour (K=0).
 U=sorted({(bitmask(k for k,e in enumerate(PH) if w&e),h) for w,h in W5});assert len(U)==162
 assert all(v.bit_count()==5 for v,h in U)
 # Base-8 digits, one for each contracted edge and each high hue.
 stamp=[sum(1<<(3*k) for k in range(15) if v>>k&1)+(1<<(3*(15+h))) for v,h in U];target=2*sum(1<<(3*k) for k in range(18))
 pairs=[(i,j) for i,j in combinations(range(15),2) if any(K[x][y] for x in ENDS[i] for y in ENDS[j])]
 tally=[sum(K[x][y] for x in ENDS[i] for y in ENDS[j]) for i,j in pairs]
 observe=[tuple(int(v>>i&v>>j&1) for i,j in pairs) for v,h in U]
 def prism(ref):
  tri=defaultdict(list)
  for a,b,c in combinations_with_replacement(ref,3):
   if not (stamp[a]&stamp[b]&stamp[c]):tri[stamp[a]+stamp[b]+stamp[c]].append((a,b,c))
  return [p+q for v,row in tri.items() for p in row for q in tri.get(target-v,[]) if p[-1]<=q[0]]
 W=[w for w in combinations_with_replacement(range(16),5) if xorall(w)==0]
 assert len(W)==969
 wt=[[sum((v&u).bit_count()%2 for v in w) for u in range(1,16)] for w in W]
 allowed={tuple(sorted(ss)) for ss in keep.values()}
 bm={(A,k,r):bitmask(i for i in range(len(W)) if tuple(sorted((r,wt[i][k]))) in A) for A in allowed for k in range(15) for r in (0,2,4)}
 totals=Counter();hits=[]
 for B in R:
  av=[xorall(b for j,b in enumerate(B) if u>>j&1) for u in range(1,16)]
  blocks=[prism([i for i,(w,h) in enumerate(U) if sum(((w&v).bit_count()%2)<<j for j,v in enumerate(B))==t]) for t in range(16)]
  means=[[tuple(sum(observe[i][p] for i in row) for p in range(len(pairs))) for row in block] for block in blocks]
  mi=[[min((s[j] for s in q),default=0) for j in range(len(pairs))] for q in means];ma=[[max((s[j] for s in q),default=0) for j in range(len(pairs))] for q in means]
  for i,w in enumerate(W):
   # Swap the two high wings if needed.
   mask=-1<<i
   for k,v in enumerate(av):
    mask&=bm[tuple(sorted(keep[v])),k,wt[i][k]]
    if not mask:break
   while mask:
    l=mask&-mask;mask^=l;j=l.bit_length()-1;ww=w+W[j]
    totals['hist']+=1
    if any(not blocks[t] for t in ww):totals['empty']+=1;continue
    for p,(e,f) in enumerate(pairs):
     low=sum(mi[t][p] for t in ww);high=sum(ma[t][p] for t in ww)
     if not low<=tally[p]<=high:
      hits.append((B,w,W[j],(e,f),low,high,tally[p]));totals['pair']+=1;break
    else:raise AssertionError(('unexcluded profile',B,w,W[j]))
 assert dict(totals)=={'hist':4063,'empty':4057,'pair':6}
 for v in hits:print('final pair witness:',v)
 print('cycles 512 -> 366; admissible cycle/count pairs 762; four-spaces 9420 -> 78; histograms',dict(totals))

if __name__=='__main__':
 keep=classify();check(keep,rank4_spaces(keep))

