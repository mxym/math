# At most 140 true angle-13 pairs involving a minimal 020 on the final palette

Research progress, 2026-12-22. Zhang, Yongxian.

This strengthens the [previous b(g)≥2 result](https://github.com/mxym/math/blob/498f04129aefbe50781c8a2d1261e4c7864321ec/research/conway-99/progress/2026-12-22-min020-angle13-and-Y24-prism-stock.md). It is an upper bound for real unordered pairs, not an exclusion of all high-angle pairs or the final palette.

# Every Fano line pays at most 70 minimum-field r13 pairs, hence 140 on the final face

Use the definitions and type hypotheses of conway99-seven-020-min-r13-cost2.md. In all 504 admitted local extensions the three physical blinds of P have one common neighbor t in N. Every outside h1 has exactly three blind neighbors, so t reconstructs these three physical blinds B as a set. Every pair of them has exactly two common neighbors in the host; the second, different from t, is a site of N in the 504 cases. The resulting three sites are different. Thus t reconstructs four distinguished h1 vertices of N, independent of a labeling of B: call them t and d1,d2,d3. The unordered Fano line and t alone determine them physically, even if the Fano shores are provisionally oriented.

For an oriented Fano field w, record for each of t,d1,d2,d3 the ordered pair of its unique contacts in X and Y. The new (complete, stdlib) script reads these four ordered pairs off every one of the 504 completed local graphs for each anchor orientation; treats the three d's as unordered; and transports each signature and its two four-sets Xr,Yr to a fixed labeled Fano matrix under every Fano isomorphism. Such an isomorphism is enumerated by trying all 7! choices on the first shore; the destination of every column, if it exists, is then unique from its four-point neighborhood. There are 78 distinct local signatures in each orientation. On a fixed labeled Fano the total is 2,184, and each independently recovers precisely one candidate pair (Xr,Yr). There are 1,512 signatures touching 4 different X and 3 different Y parents; 672 touch 4 different X and 4 different Y.

Fix w,t and the thus-recovered split. The f support already includes the seven specified private signed contacts (4 positive and 3 negative), the three positive blinds B, and the four negative sites just recovered in N. It has six nonfixed slots, all h1. Any other allowed positive slot contacts Xn and Yn, and any allowed negative slot contacts Xr and Yr; these possibilities are disjoint, so two candidates can have no opposite-sign overlap. Their difference has neutral norm at most 12, strictly below the universal nonzero neutral floor 14. Therefore at most one f exists. Its g=f−w is determined. The same observation also proves uniqueness for a candidate not assumed minimum, once its role, B, four negative witnesses and split are fixed.

Finally a second pair with w reversed, same actual t, can occur only if both shores touch four different parents, since in each viable signature X is completely covered. Then reversal transposes the split, because all parent contacts of the four witnesses are positive-private for the corresponding field. The candidate minimum f′ would therefore share 14 specified signed sites and the no-opposite-slot rule with the original nonminimum g. By the very same neutral floor it equals g, contradicting b(g)≥2. Thus the price 1 holds per *unoriented* Fano line and t, rather than twice that. Each Fano line has 70 actual h1 possible t (and 15 blind). On the final seven-type face G014≤4 counts directed fields, so there are ≤2 unoriented such lines, hence at most 140 unordered pairs of physical 020 lines with b(f)=0 and common-square-aligned product 13. There is no second orientation from a different root square: no opposite overlaps occur and simultaneous negation is fixed by making the 6-site smaller common shore positive. The common 13-site graph, unique in this computation up to the 6/7 bipartition, contains exactly six distinct physical C4s (count codegree-two pairs on its six-shore). If incidence with squares is desired, the bound is therefore 840 square-marked unordered pairs. Nothing here counts angles 7,9,10,12, or angle 13 between two nonminimum fields.

Run: python3 conway99-seven-020-min-r13-global140.py (standalone, includes the earlier eight-minimal-core and r13 inventories).

## Standalone standard-library replay

```python
# Conway SRG(99,14,1,2): r=13 from an alternating minimum 020. Pure Python 3.10+.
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
import contextlib,io 
with contextlib.redirect_stdout(io.StringIO()): ALL=allcores()
seven=range(7)
A=[set(seven)-{i,(i+1)%7,(i+3)%7}for i in seven]
FM={}
def key4(R):
 return min(tuple(sorted(sum(((v>>a)&1)<<i for i,a in enumerate(pm))for v in R)) for pm in permutations(range(3)))
for xx in combinations(seven,4):
 for yy in combinations(seven,4):
  ny=sorted(set(seven)-set(yy))
  if sum(len(A[i]&set(yy)) for i in xx)==7:
   rr=[sum(1<<k for k,j in enumerate(ny)if j in A[i]) for i in xx]
   FM.setdefault(key4(rr),[]).append((xx,yy))
print('Fano decomps',[(k,len(l))for k,l in FM.items()])
def subgraph(G,x):
 return tuple(sum(1<<j for j,b in enumerate(x)if G[a]>>b&1) for a in x)
patterns=Counter(); SH=defaultdict(list); tot=Counter()
for k,GG in enumerate(ALL):
 for flip in range(2):
  G=subgraph(GG,list(range(10,20))+list(range(10)))if flip else GG
  for xp in combinations(range(10),4):
   X=sum(1<<i for i in xp);rp=[i for i in range(10)if not X>>i&1]; po=[i for i in range(10,20) if pc(G[i]&X)==1]
   for dn in combinations(po,7):
    D=sum(1<<i for i in dn);yn=[j for j in range(10,20)if not D>>j&1]; Y=sum(1<<i for i in yn)
    if sorted(pc(G[i]&Y)for i in rp)!=[0,0,0,1,1,1]:continue
    kk=key4([sum(1<<j for j,y in enumerate(yn)if G[x]>>y&1)for x in xp])
    if kk not in FM:continue
    tot[k,flip]+=1
    H=subgraph(G,rp+list(dn)); hc=canon(H,[list(range(6)),list(range(6,13))])
    SH[hc].append((k,flip,xp,yn,rp,dn));patterns[k,flip,hc]+=1
print('counts',tot, 'types',len(SH),'single',sum(tot.values()))
def pattfan():
 res=set()
 for opts in FM.values():
  for xx,yy in opts:
   xn=sorted(set(seven)-set(xx));yn=sorted(set(seven)-set(yy))
   for sx in permutations(xx):
    for sy in permutations(yn):
     for sn in [xn]:
      # canon permute outside XN,YR to avoid duplicate, preserving fixed order on anchor XR and YN
      out=[]
      for ax in permutations(xn):
       L=list(sx)+list(ax)
       rows=tuple(sum(1<<j for j,b in enumerate(sy) if b in A[i])for i in L)
       cols=sorted(sum(1<<j for j,i in enumerate(L) if v in A[i])for v in yy)
       out.append((rows,tuple(cols)))
      res.add(min(out))
 return sorted(res)
FANS=pattfan()
from itertools import product
from functools import lru_cache
@lru_cache(None)
def assign(od):
 if not sum(od):return [()]
 return [(i,)+j for i,v in enumerate(od)if v for j in assign(od[:i]+(v-1,)+od[i+1:])]
def impossible(E):
 return any(pc(m&n)>2-((m>>j)&1) for i,m in enumerate(E) for j,n in enumerate(E)if i<j)
def gl(G,xp,yn,rp,dn,diag=False):
 # Order full graph: known XR4,then XN3; known YN3 then YR4; H = common positive P6 then negative D7.
 marks=[sum(1<<j for j,b in enumerate(yn)if G[x]>>b&1)for x in xp]
 H=rp+list(dn)
 base=[0]*27
 def edge(E,i,j):
  E[i]|=1<<j;E[j]|=1<<i
 h1=[14+i for i,v in enumerate(rp) if any(G[v]>>y&1 for y in yn)]
 for j,old in enumerate(H):
  for k,i in enumerate(xp):
   if G[i]>>old&1:edge(base,k,14+j)
  for k,i in enumerate(yn):
   if G[i]>>old&1:edge(base,7+k,14+j)
  for k,v in enumerate(H[:j]):
   if G[v]>>old&1:edge(base,14+k,14+j)
 counts=Counter()
 for rows,cols in FANS:
  if tuple(marks)!=rows[:4]:continue
  bp=base.copy()
  for j,row in enumerate(rows):
   for i in range(3):
    if row>>i&1:edge(bp,j,7+i)
  for i,col in enumerate(cols):
   for j in seven:
    if col>>j&1:edge(bp,j,10+i)
  counts['fans']+=1
  if impossible(bp):continue
  od=tuple(pc(v)for v in rows[4:]); od2=tuple(pc(v&15)for v in cols)
  for part in assign(od):
   bb=bp.copy()
   for j,k in enumerate(part):edge(bb,h1[j],4+k)
   if impossible(bb):continue
   for sec in assign(od2):
    bo=bb.copy()
    for j,k in enumerate(sec):edge(bo,20+j,10+k)
    counts['glued']+=1
    if impossible(bo):continue
    counts['core']+=1
    if diag:yield bo
 yield counts
def nonmeet(E,L,R):
 return [(i,j)for i,j in combinations(L,2) if (E[i]&E[j]&sum(1<<z for z in R))==0]
for _,zs in SH.items():
 for k,fl,xp,yn,rp,dn in zs:
  G=subgraph(ALL[k],list(range(10,20))+list(range(10))) if fl else ALL[k]
  s=Counter();cover=Counter(); counts=Counter()
  for E in gl(G,xp,yn,rp,dn,diag=True):
   if isinstance(E,Counter):continue
   gp=[10,11,12,13]+list(range(14,20));gn=[4,5,6]+list(range(20,27))
   ps=nonmeet(E,gp,gn);ns=nonmeet(E,gn,gp)
   assert len(ps)==len(ns)
   s[len(ps)]+=1
   cover[(sum(i>=14 for i,j in ps),sum(i>=20 for i,j in ns),len(ps))]+=1
   ty=tuple(sorted((E[i]&((1<<14)-1)).bit_count()for i in range(14,20)));counts[ty]+=1
  assert s=={2:108,3:252,4:108,5:36}
  countsfull=list(gl(G,xp,yn,rp,dn)); assert countsfull==[{'fans':1,'glued':3780,'core':504}]
  print('bG',fl,s,countsfull)

assert len(ALL)==8 and list(map(len, FM.values()))==[28] and list(FM)==[(3,5,6,7)]
assert len(tot)==2 and sum(tot.values())==2 and len({k for k,fl in tot})==1 and len(SH)==1
print('PASS r=13, one minimum requires opposite b>=2')

def eachfull(E):
 # per fixed literal w, use (t-parent pair, unordered multiset of 3 double-pair parent pairs) to bound the number of admissible Fano splits.
 B=[v for v in range(14,20) if E[v]&((1<<14)-1)==0]
 Bmask=sum(1<<j for j in B)
 tt=[j for j in range(20,27)if pc(E[j]&Bmask)==3]
 dd=[j for j in range(20,27)if pc(E[j]&Bmask)==2]
 assert len(tt)==1 and len(dd)==3
 def key(j):
  xx=E[j]&127; yy=(E[j]>>7)&127
  assert pc(xx)==pc(yy)==1
  return xx.bit_length()-1, yy.bit_length()-1
 return (key(tt[0]),tuple(sorted(key(j)for j in dd)))
def autos(G):
 A=[(G[j+7]&127)for j in range(7)]
 for p in permutations(range(7)):
  b=[sum(((a>>i)&1)<<p[i]for i in range(7))for a in A]
  if set(b)==set(A):
   q=[A.index(v)for v in b]; yield p,tuple(q)
SIG=defaultdict(set)
for _,zs in SH.items():
 for k,fl,xp,yn,rp,dn in zs:
  G=subgraph(ALL[k],list(range(10,20))+list(range(10))) if fl else ALL[k]
  v0=None; sig=set()
  for E in gl(G,xp,yn,rp,dn,diag=True):
   if isinstance(E,Counter): continue
   if v0 is None:v0=E
   sig.add(eachfull(E))
  # canon labelling against universal A known: find isometry between Fano(v0) and Fano A used in global 28 partitions 
  Vals=[v0[i+7]&127 for i in range(7)]; tar=[sum((i in A[j])<<j for j in range(7))for i in range(7)]
  for p in permutations(range(7)):
   bb=[sum((a>>i&1)<<p[i]for i in range(7))for a in Vals]
   if set(bb)!=set(tar):continue
   q=tuple(tar.index(v)for v in bb)
   H=(tuple(sorted(p[:4])),tuple(sorted(q[3:])))
   for tp,ds in sig:
    S=(p[tp[0]],q[tp[1]]),tuple(sorted((p[i],q[j])for i,j in ds))
    SIG[S].add(H)
  print('pre-sigs',fl,len(sig),flush=True)
C=Counter(map(len,SIG.values()));print('fixed signature price',C,flush=True)
print('types by numbers distinct axes',Counter((len(set([t[0]]+[i for i,j in D])),len(set([t[1]]+[j for i,j in D])),len(J))for (t,D),J in SIG.items()))

assert Counter(map(len,SIG.values()))=={1:2184}
assert Counter((len(set([t[0]]+[i for i,j in D])),len(set([t[1]]+[j for i,j in D])))for (t,D) in SIG)=={(4,3):1512,(4,4):672}
for Hkey in SH:assert sum(pc(Hkey[i]&Hkey[j])==2 for i,j in combinations(range(6),2))==6
print('PASS one unordered r13 pair per Fano line and actual triple witness; exactly six common squares')
```

Independent full replay produced 78 local signatures in each orientation, 2184 labeled signatures each of price1, counts1512 and672 in the two parent types, and exactly six common physical squares; PASS. Thus at most840 square-marked incidences of these pairs, not1400 or a bound on every high angle.
