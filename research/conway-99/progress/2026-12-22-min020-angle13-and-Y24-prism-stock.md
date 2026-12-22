# Minimum-020 angle 13 and rank-42 prism inventory

Research progress, 2026-12-22. Zhang, Yongxian.

Two separate progress results, not an exclusion of the final rank38 face or the M51/Y24 rank42 branch. In the clean 020 geometry an aligned pair at product 13 with one minimal field forces the other to have 17–20 alternating squares (b=2..5); hence two minimal lines cannot have this angle. The independent standard-library replay enumerated both orientations in full, 3780→504 with b counts 108/252/108/36. In the M51/Y24 palette, the 339/450 aggregate identity was independently reproduced by 190 exact original site Fourier rows; every non-grid prism has a true 339 inverse field and at most three prisms can charge such a field. The derived 9/10 reuse limits for defect flags do not imply a whole high-W exclusion.

# A minimum 020 participating in a co-square angle 13 forces b≥2 in its partner

On the final rank-38 seven-type face (in fact just the stated clean true020 and independent Fano geometry), orient two distinct ±020 fields f,g by agreeing on an alternating physical square. Each has 10 positive/10 negative sites, 4-regular bipartite induced support. For a field h write b(h) for the number of unordered pairs on the positive shore with no neighbor in the negative shore. It is also this number on the negative shore: both catalogs have 45 pairs, 60 opposite common-neighbor flags, and the same number of four-cycles. Thus h contains 15+b(h) physical squares; minimum means b=0. Claim: if f·g=13, b(f)=0, then 2≤b(g)≤5. In particular two minimum fields never realize angle +13 after aligning on a common square. This does not impose b(g)≥2 unless a minimum f is involved or exclude another angle.

1. By the station shift/floor (prior note common-eight-fano-high) the difference w=f−g is a true014 unit field, 7 positive X+7 negative Y. Its two shores are independent and induce the complementary incidence matrix of the order-2 projective plane: any two vertices on one shore have exactly two common neighbors on the other. Outside there are exactly 15 blind and 70 h=1 sites; blinds independent. There is no opposite overlap between f,g; the 13 signed common sites induce H (same signs) with degrees 3 or4 and shore sizes6,7. Reverse f,g simultaneously if needed so the 6-shore P is positive. The 7-shore N is all h1 and the 6-shore has three blind and three h1: if its edge count exceeded 21 then N contains a blind of degree4 but P contains ≤2 nonblinds. Thus H has 21 edges. In X choose four f-exclusive positives Xr, and the three remaining Xn are g-exclusive negatives. In Y choose four g-exclusive positives Yr, and the three remaining Yn are f-exclusive negatives. Each site of N meets exactly one Xr and one Yr; this gives e(Xr,Yr)=7 by summing degree 4 in f over Xr (total degree 16 minus its edges to Yn). Each of the 3 nonblind P sites meets one Xn and one Yn. The blind P sites meet no w support. This describes all 27 sites of H∪supp(w), not just guaranteed edges: same shores of f,g are independent, opposite signed degrees in f,g and w are actual, and the displayed contacts exhaust all H→w links.

2. Fixed Fano matrix in Python: X_i joined to all Y except i,i+1,i+3 mod7. It is the unique complement of the 2-(7,3,1) design (fix a line and the cross pairs; equivalently the nonzero F2^3). Among all 35×35 ways to select Xr,Yr, exactly 28 have e=7. Every one has Xr×Yn the 4×3 complete array minus 3 disjoint edges. In any minimum anchor f, name its positive and negative shores in ordered orientation. Use all eight minimum cores generated from the cubic-double-codegree enumeration of the previous note; the companion script includes the original exhaustive core generator (not a fixed list). For each of both shore orientations test all ways to select Xr size 4 from 10 anchor positives, and N size 7 among anchor negatives with exactly one Xr neighbor. The unselected negatives are Yn. P consists of the 6 unselected positives. The requirement for P→Yn contacts is the multiset 0,0,0,1,1,1. Keep only a Fano-compatible 4×3 block. Over all eight cores exactly one ordered representative remains in each orientation, both of the same underlying core. This is a classification of necessary anchors and is not by itself a prohibition of angle13.

3. Labels for the exact 27-site replay: Xr four, Xn three, Yn three, Yr four, P six, N seven in this order. Preserve all anchor labels. Enumerate every labeled order for Xr and Yn realizing the template; order the other three Xn and sort the columns of Yr, taking the least resulting tuple, which removes only relabelings of the added vertices (old vertices are not permuted). This gives exactly one possible Fano adjacency for each surviving anchor label pattern. All f edges and w edges are now known. For the three nonblind sites of P, choose their missing Xn contact with multiplicities 4−deg_Yr(x)=deg_Yn(x) for x in Xn. For the seven N sites choose their missing Yr contact with multiplicities 4−deg_Xn(y)=deg_Xr(y). These marginals are forced by degree 4 in g. Every geometric completion occurs in these finite assignments. Require for every two of the 27 vertices at most 1 common neighbor if adjacent, at most 2 otherwise; an initial partial test merely removes impossible supersets. This costs no hidden outside assumptions. Counts in each orientation: 3,780 assignments after the preliminary test, 504 pass full 27-site codegree test, of which exactly 108,252,108,36 give b(g)=2,3,4,5 respectively. Thus none can have b(g)=0 or 1. No assertion that any of the surviving marked subgraphs extend to an actual SRG.
 
Run: python3 conway99-seven-020-min-r13-cost2.py (standard library only).

## Minimum 020 replay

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

```

# Rank 42, no-Fano M51/Y24: single-station harmonic bridge and primary-star odd angular accounting

Retain the existing notation W for ordinary/native raw123, F=W−99, E for the number of positively marked genuine 123, t for ordinary 444 per phase. This is a reduction, not an exclusion.

**One exact averaged station identity.** Let D be the number of occurrences of the value −2 among all native charge-three norm-39 fields. Let P be the number of +1 positions in positive-charge norm-50 fields, averaged over the eight nonzero signed phases of this shell (use the actual full count divided by eight, not signed Fourier coefficients). Then
[
2P=3D-36W-18t+19584.
]
A raw charge-four field with squared norm 50 cannot have a +2: subtraction of its station gives a charge-three field of cost at most 29. A coordinate below −2 is excluded by adding its station and folding (−3 at x gives cost 36 at charge −4). Hence at most three positive flags: its excess mass is 6, one −2 or +1 costing 2. A 339 field has total excess 6; if it has a −2 then there are at most two +1 positions and no +2; the required neighbor sum 2 at that double forces both positives to touch it, excluding a second double by the remaining excess. Thus 12W+6t−6528 ≤ D ≤ 4728−6W−8t, e.g. t=0,W=624 forces 960≤D≤984. Let G count the negative edges of genuine 123s whose unique cap is zero in that 123. Such an edge yz gives the 339 field f+D_y+D_z, with its −2 at the cap and positive edge yz. Conversely a 339 with −2 and a positive edge yz recovers f by subtracting D_y+D_z, since its two positive vertices both neighbor the double, making that double the unique cap. The charge-one cost23 inverse is genuine (the cap coordinate becomes zero and both y,z are −1; a station D_v would require the two adjacent y,z to have v as their cap, but would give +3 there). The baseline +2 fields and triangular D_T are not double-negative. Therefore G≤D≤G+[2(F−261−3t)−E], and G=F+E minus the genuine-123 PNN triangle count, which can be tested jointly with the native triple angle chart.

**Replay below.** Uses the published rank42-one-fano-rich source solely for its rank-free minimum and the rank42 graph-lattice Fourier identity; the exact ordinary M51/Y24 inventory table is copied from the 342 by 50 ordinary reduction. Units here are aggregate site flags, not average per site. Each atom counts all 99 stations; for a nonnative norm it averages over all eight signed phases. Replace summation by an unweighted field in each actual grade, so the G part of the Fourier equation has factor 8 when the discriminant norm is nonzero and C only sees the native component. The integral station translate and its inverse are bijections. The centered evaluation is 9k+a and station-projection multiplier 36 (the diagonal of the graph projector is 4/9). Sums of zeroth, first, second powers of k give 99,−11a,t per field. 3 transported 232 fields per signed phase each have one −2 in Y24; the native +3 positions at 123 are exactly the 99 D_x. Exact row-space division, not LP. The companion mixed harmonic rows are NOT needed. 

```python
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from math import isqrt,gcd,lcm
import sympy as sm
from pathlib import Path
import sys,types
p=Path(sys.argv[1])
sys.path.insert(0,str(p/'user/unpublished-neighbor-sieve/shared-norm-18'))
stub=types.ModuleType('flint');stub.fmpq_mat=None;sys.modules['flint']=stub
S={};exec((p/'hoff-source.py').read_text().split('def main():')[0],S);S['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,37)}
x,y=sm.symbols("x y");stock={}
for ln in """(0, 0) 1
(0, 22) 3*x/4 + 3*y/4 + 2
(0, 26) 3*x/2 - y/2 + 347
(0, 28) 12*x + 6*y + 124
(0, 30) 27*x/4 - 5*y/4 + 4782
(0, 32) 3*x - y + 15535
(0, 34) -9*x/2 + 15*y/2 + 50461
(0, 36) 156034 - 32*y
(0, 38) 15*x/2 - 5*y/2 + 466498
(0, 40) -12*x + 12*y + 1320304
(0, 42) -324*x - 268*y + 3654610
(1, 23) x
(1, 25) x/2 + y/2 + 1
(1, 29) -x - 6*y + 750
(1, 31) 13*x/2 + 9*y/2 + 2843
(1, 33) 10982 - 9*y
(1, 35) 12*x + 10*y + 37855
(1, 37) 18*x + 70*y + 125464
(1, 39) 29*x/2 + 23*y/2 + 388469
(1, 41) 19*x/2 - 53*y/2 + 1145297
(1, 43) 16*x + 148*y + 3175637
(2, 22) 51
(2, 30) 3*x/4 + 5*y/4 - 7
(2, 32) 4
(2, 34) 3*x/2 + 3*y/2 + 662
(2, 36) 14*x + 24*y + 1761
(2, 38) 31*x/4 + 41*y/4 + 18768
(2, 40) -6*x - 18*y + 70792
(2, 42) -49*x/2 - 89*y/2 + 241148
(2, 44) -5*x - 17*y + 752782
(2, 46) -21*x/2 - 51*y/2 + 2196407
(3, 33) 2 - y/2
(3, 35) 3
(3, 39) 3*x - 6*y + 534
(3, 41) 3*x/2 - y + 2299
(3, 43) -9*x + 3*y + 9822
(3, 45) -21*x + 4*y + 37922
(3, 47) 3*x/2 + 31*y/2 + 131059
(3, 49) -18*x + 6*y + 417486
(3, 51) 1246984 - 4*y
(3, 53) -42*x + 202*y + 3494483
(4, 44) y
(4, 46) 2*x + 6*y + 428
(4, 48) x + 5*y + 1569
(4, 50) -9*x - 7*y + 5628
(4, 52) -20*x - 21*y + 19426
(4, 54) -17*x/4 + 57*y/4 + 62728
(4, 56) -18*x - 4*y + 195314
(4, 58) -21*x/2 - 41*y/2 + 582463
(4, 60) -45*x - 116*y + 1644070
""".strip().splitlines():
 k,z=ln.split(') ',1);k=tuple(map(int,k[1:].split(',')));r=sm.sympify(z);stock[k]=(F(r.coeff(x)),F(r.coeff(y)),F(r.subs({x:0,y:0})))
def tr(z,i):
 a,t,k=z;aa=a+i;r=(aa+4)//9;return aa-9*r,t+23*i*i+2*i*(7*k+2*a)-22*aa*r+99*r*r,k+3*i+r
def valid(z):
 a,t,k=z
 if not S['basic'](a,t)or (9*k+a)**2>4*(9*t-11*a*a) or t-k*k<abs(-11*a-k):return False
 if a<0:a,k=-a,-k
 if (a,t)==(3,35)and abs(k)>1:return False
 if (a,t)==(2,32)and k not in(-2,-1,0,1):return False
 return True
def orbit(z):
 u=[tr(z,i)for i in range(-5,6)]
 if not all(valid(j)for j in u):return
 return min([*u,*[(-a,t,-k)for a,t,k in u]],key=lambda w:(9*w[1]-11*w[0]**2,w))
K={};by=defaultdict(dict)
for a,t in stock:
 for k in range(-8,9):
  o=orbit((a,t,k))
  if o is not None:by[a,t][k]=K.setdefault(o,len(K))
n=len(K);X=n;Y=n+1;ONE=n+2
eqs=[]
def eq(q):
 z=[q.get(i,0)for i in range(n+3)];de=lcm(*(F(v).denominator for v in z));z=[int(de*v)for v in z];g=gcd(*z)
 if g:eqs.append([v//g for v in z])
def term(q,j,c):
 q[j]+=c
for (a,t),(u,v,c)in stock.items():
 for s,g in [(0,99),(1,-11*a),(2,t)]:
  row=Counter()
  for k,j in by[a,t].items():row[j]+=k**s
  for j,z in [(X,u),(Y,v),(ONE,c)]:row[j]-=g*z
  eq(row)
# physical station-plane Jensen implications otherwise implicit
# total on shell232 per averaged phase => three transported -2; and 335 unit. native123 station exceptions.
for at,k,q in [((2,32),-2,3),((1,23),3,99)]:
 assert k in by[at];eq({by[at][k]:1,ONE:-q})

def check(label):
 vec=Counter({by[4,50][1]:2,by[3,39][-2]:-3,X:36,Y:18,ONE:-19584})
 R,piv=sm.Matrix(eqs).to_DM().rref();R=R.to_Matrix()
 for i,j in enumerate(piv):
  if vec[j]:
   a0=vec[j]
   for k in range(n+3):vec[k]-=a0*R[i,k]
 print(label,'target?',not any(vec.values()),'rows',len(eqs),flush=True)
 if label=='original Fourier':assert not any(vec.values())
check('station')
from original_site_populations import hp,fourier
for de in range(0,18,2):
 for fr in fourier(42,de):
  z=Counter()
  for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
   for a,t in [(0,2*h),(3,2*h+11)]:
    if (a,t)not in by or sec=='C' and (9*t-11*a*a)%7:continue
    fac=8 if (9*t-11*a*a)%7 else 1
    for k,j in by[a,t].items():z[j]+=m*(1+int(a!=0))*fac*hp(de,9*k+a,72*h,44)
  eq(z)
check('original Fourier')

```

**A second, independent hand constraint.** For a fixed p with primary edges pq and ps not lying on one triangle, pick a line on each and choose signs m(s)=n(q)=+1/2. The four genuine fields are (D_p+D_q)/2 ± m and (D_p+D_s)/2 ± n. Their mutual products, in ++,+−,−+,−− order, are 29/4+d,15/4−d,15/4−d,1/4+d, d=m·n. Because both fields are +1 at p, −12 is forbidden, leaving only −5,2,9. Thus d=7/4 or −21/4. Same edge has mutually orthogonal different lines; edges on one triangle have absolute dot 0,7 by the earlier root system. Scaling centers by 2/√7 gives norm8, and absolute dot 1 or3 across the seven distinct incident triangles at p.

For odd angle3 the only −5 pair is f_−,g_−. The field h=f_−+g_−−D_p is charge1 norm23, with h(p)=−1 and h(q)=h(s)=+1. It is genuine, not a station. From h,p and the unordered {q,s} there is at most one such pair of unoriented lines: orient the signs to m_i+n_i=w=h−(D_q+D_s)/2. Then ||w||²=35/2 and m_i·w=35/4. A second decomposition either repeats a line and hence both, or m_i and m_j are distinct pq lines and orthogonal; m_i·n_j=m_i·w=35/4 is forbidden on pq and ps. Consequently the number of these unordered angle3 pairs is at most Σ_h Σ_{h(p)=−1} binom(d_P(p),2)=21F+4E. Indeed d_P(p)=2 or3 at a negative station according as it is isolated or a matching endpoint in the negative shore; exactly 2+2e(P_h) of the seventeen negatives are such endpoints. Same-vertex bound holds with that vertex's own inventory. For this heavy pair on the other 12 neighbors at p, the f_− and g_− negative sets of size six intersect in at most one, since their intersection consists of negative neighbors of the negative station p in h.

Every actual 9-angle difference for fields whose different primary edges share p, irrespective of adjacency q~s, cannot be a difference of overlapping Hoffman cocliques. The existing 028 difference proof would give a common high-neighbor h=c−f=d−g. Both high cocliques avoid the positives of the corresponding f or g, so h(p)=h(q)=h(s)=−1, contrary to the negative matching. Thus these 9 differences must be residual signed-unit fields or genuine double-pivot 028 differences. No whole Y24 exclusion is claimed.

The independent arithmetic output is `station target? False rows 140` and `original Fourier target? True rows 190`. The script's source directory is the earlier public rank42-one-fano-rich package with hoff-source.py and the user/unpublished-neighbor-sieve/shared-norm-18 original_site_populations.py helper. The station-only subsystem does not suffice; the 190-row original-Fourier check is the certificate.

# M51/Y24: capped-edge budget, triangular prisms, and root-exchange flags

Work in the no-Fano rank-42 palette with 51 Hoffman cocliques and 24 ordinary 335s. A field of charge a has sum −11a and satisfies Ah=−4h−2a. Write D_x=(3I−A)e_x, D_S=Σ D_x. D_x·h=7h(x)+2a. Native integer half-sums used below remain native, since 2 is invertible in the residue field. Native nonzero neutral norm 14 is unavailable. Native raw charge-one norm-23 fields are the 99 station columns plus the signed-unit genuine 123s. Use the independently verified station-harmonic identity in conway99-dec22-Y24-station-339-450-primary-stars.md.

## 1. Price paid by positive triangle caps

Let t=0,…,4 denote ordinary 444 per signed phase, W the native raw123 count, F=W−99 the genuine count, E the number of genuine 123s with a positive edge, and R=2(F−261−3t)−E the excess of native 339 stock over three disjoint baseline families. These families are the +2 family, the 231 triangle fields D_T, and f+D_x+D_y from a negative edge xy of a genuine 123 (with exactly one positive edge in its image, and inverse at this edge). Count PNN as actual (f,negative edge with positive triangle cap) flags. Each genuine f has one or two negative matching edges, totalling F+E. Its cap cannot be negative. If G=F+E−PNN, exactly G baseline 339s have a negative double; the other two baseline families never do. A 339 with a negative double has exactly one such site. For its ordinary total D the one-station inequality gives 12W+6t−6528 ≤ D ≤ G+R. Consequently
    PNN ≤ 5709−9W−12t.
For example t=0,W=624 gives ≤93, not a statement that this endpoint is realized.

## 2. Exact bridge from prism pairs to true 339s

By a prism we mean an unordered pair of disjoint triangles with three joining edges (necessarily a matching); S is its six-vertex set. Its three vertical edges A,B,C have distinct outside caps a,b,c: each outside site sees at most one vertex on either triangle. For a nonmatched cross pair, its two required common neighbors already lie inside S (the partners of its two endpoints). Therefore a,b,c are exactly the outside stations incident twice with S. On S, D_S=0; outside, D_S is the negative of the contact count. Thus w=−1−D_S is a signed-unit charge-three field with positive set P={a,b,c} and 36 negatives, hence a genuine 339. If P is a triangle, S∪P is exactly the 3×3 rook grid. Every exterior vertex then sees precisely one of its nine vertices: all allowed common neighbors of every pair are already in the grid, and its 9(14−4)=90 boundary edges cover the 90 remaining vertices. Conversely every full grid gives this triangle of caps.

If yz is an edge in P, f=w−D_y−D_z has charge one and cost 39+36−2(13+13)=23. Its values at y,z are −1. If f=D_x, x must be the common neighbor of y,z, and w=D_{xyz} is the triangle case. Otherwise f is signed-unit. The third positive of w cannot see exactly one of y,z, since in f its value would be +2. Thus if not a grid, P is independent or has exactly one edge. In the latter case the unique common neighbor of y,z must have w-value −1 for f to be unit, so it has f-value +1: this w has charged a PNN flag with unique inverse. In the independent case w is a unit, not a triangular or negative-edge image, and lies in the R residual stock.

Given non-grid w, every inverse S is a whole connected component of its negative induced graph: each point of S sees exactly one positive and hence d_N=2+d_P=3, all spent on its three neighbors inside S. Each such component has one pair of triangles. Distinct inverse cores are disjoint and nonadjacent. Each zero z of w has exactly one neighbor in each inverse core, by w=−1−D_S. If there are ≥4 inverse cores, z cannot see two different positives: the core neighbors of z cannot be endpoints of an edge capped by either of these positives, since that positive and each of its endpoints already have their unique common neighbor in the opposite endpoint. The remaining positive would have ≥4 common neighbors with z, impossible. Choose isolated p∈P and the other two caps q,s. At p there are d_N(p)=10 negative neighbors, eight consumed by four inverse cores. The nonadjacent pairs (p,q) and (p,s) each need two common neighbors. None is positive, zero, or in those cores. Both residual negative neighbors of p would therefore serve both pairs. Together with p,q,s as their common neighbors this contradicts the codegree bound two. Hence at most three inverse prisms per non-grid w, and the TOTAL of distinct non-grid prisms is at most 3(R+PNN).

## 3. Price of a PNN-free primary exchange

A marked 123 pair f,f'=D_A−f is an unordered exchange on primary edge A=pq with triangle cap r. Put m=(f−f')/2. For each of the triangle vertices p,q,r let U,V,K respectively be its 12 private neighbors outside the triangle. Each of U,V,K is a matching internally (a vertex has one other neighbor on the incident line through its anchor), and between any two there is a perfect matching (common-neighbor constraints with the other anchor). The remaining 60 sites touch none of p,q,r. On U,V respectively, six sites are f-negative, the other six f'-negative; the remaining four positive sites of f and f' are disjoint sets X,Y, far from p,q (possibly in K). On X the sign pair is (+,−); on Y (−,+). The cap r is negative in both.

Each x∈X has 2 or 3 neighbors in Y, since for it as an f'-negative vertex d_P'=2+d_N' and d_N'∈{0,1}; likewise each y∈Y, so there are the same number j of degree-three points per side. The cap r has ρ≤1 neighbors in each of X,Y, by applying the same equation at r and the private-neighbor description of r. Let d be total monochromatic f-negative matching edges internal to U or V (the complementary six-six split gives equal total for f'); let c be count of f-negative edges in the U–V perfect matching (again equal for f'). An element y∈Y with three X-neighbors has one f-negative neighbor: either r (ρ of them), or an f-negative U/V private point v. In the latter case v has one positive primary neighbor, and its negative edge at y gives it three positive neighbors, including two in X. Thus the cap of vy belongs to X, since their X-neighbor sets total 3+2>4. Every internal matching negative edge has cap p or q. Partitioning the two negative edges of f gives d+c+j=2. Consequently both fields have at least d+j−ρ PNN each. A completely PNN-free exchange therefore has d=0, j=ρ, c=2−j. Either j=ρ=0 or j=ρ=1. In the former case X–Y is C8 or 2C4; in the latter its two degree-three vertices x0,y0 are the K-neighbors of r, and do not see each other (else one is positive cap of the other's edge to r). The other three vertex pairs form a matching. Hence ≥E/2−PNN exchanges are completely free if this is positive.

U∪V decomposes into alternating cycles of length a multiple of four. A 4-cycle together with p,q makes a triangular prism. With d=0, call it defective if its two U–V matching edges are negative-negative for opposite signs. A defective 4-cycle cannot complete a grid: the two f-negative vertical endpoints each see two X, and no shared X (cap would be positive), so together cover all four; the opposite pair likewise covers Y. In a completed grid through pqr the remaining two K sites are adjacent. For j=0 neither is in X or Y. For j=1 the only possible X,Y in K are x0,y0, nonadjacent; the sum of m on the grid is zero (the grid indicator has A1_grid=1+3·1_grid, m⊥1 and Am=−4m), and the existing two same/opposite U–V pairs contribute net zero. Hence the K-pair contributes zero and neither is in X,Y. The X,Y are therefore all outside the grid and have already used their unique contact on U/V. At the K-cap of the f-negative vertical, the only nonzero m-neighbors are its two endpoints (both −1/2), contrary to Am=0 at this zero cap. This proves the non-grid assertion. A partition into six 4-cycles gives at least two non-grid prisms in either case: j=0 has two defects, j=1 has one, but at most four of six would be full grids since their K-matched pairs must avoid x0,y0 and their distinct mates. Different grids through pqr cannot share one exterior point: each exterior point of such a grid already uses one contact to pqr; the other six grid sites form a connected prism, so overlap forces equality. There is no such general lower bound when defects lie in long cycles.

## 4. A fixed non-grid prism can carry at most 9 or 10 defect flags

Fix its primary vertical A and orient m so that both B endpoints have the same sign and the two C endpoints the opposite; m has absolute value 1/2 there. Its B,C caps b,c are zero in both f and f': each is far from p,q (an additional contact with the prism would violate the pair-of-triangles rule), and cannot be a negative third in a negative triangle or its positive cap. Set u=D_B−D_C, v=D_b−D_c. All centers on A are mutually orthogonal, norm 14, and can be signed so u·m=14. They have v·m=0. Directly ||u||²=84, |u·v|=28, ||v||²=42 or 56 for nonadjacent or adjacent b,c. Thus Bessel after projecting off v gives at most four centers if b,c nonadjacent, five if adjacent.

For any four such centers z=u−Σm_i is native integral, neutral of squared norm 28, since each m_i≡D_A/2 modulo integral native fields. Its values at b,c are −2,+2 (up to reversing u). If these sites are nonadjacent then subtracting the negative double by adding its D column yields a charge-one norm-23 field with +2, neither signed-unit nor a station column. Thus at most THREE when b,c do not see each other. In the adjacent case the same operation gives a genuine 123 with a positive edge bc (adding the double's D column yields +1 at both). Five centers in the adjacent case would saturate projected Bessel exactly, since ||u−proj_v u||²=70. Their sum must equal u±v/2. Doubling modulo 2 gives D_A≡D_b+D_c, so (D_A−D_b−D_c)/2 would be an integral native nonzero neutral field of norm (36+36−16)/4=14, forbidden (no edge joins A to either b or c). Thus at most FOUR. Adding the three possible vertical orientations yields at most 9 defect flags for independent caps, 10 for the one-edge cap type. These are bounds for actual defective flags, not all non-grid incidences. Distinct switches and distinct primary edges may reuse the same prism. The local station/flag inequalities do not alone exclude Y24 or its high-W endpoint.
