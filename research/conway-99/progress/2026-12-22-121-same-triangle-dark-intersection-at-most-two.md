# Same-triangle 121 dark intersection at most two

Research progress, 2026-12-22. Zhang, Yongxian.

On the final seven-family domain (the five stated genuine types absent), distinct primary edges on the same physical triangle cannot have more than two common dark vertices. This proof does NOT establish the same conclusion for different triangles. The earlier different-axis proof remains the weaker universal no018 cap of three. The solver-free exact replay below was independently run in full, including two integer 84-row positive controls from distinct-axis instances. The distinct-site codegree test explicitly skips self-comparison; no claim is made that those survival controls extend to an SRG.

# Distinct 121 edges of a single triangle have at most two common dark sites on the live seven-type domain

Suppose a hypothetical SRG(99,14,1,2) has none of the signed-unit types 018, 024, 026, 228, 230. Let two true charge-one, cost-21 markings have distinct positive main edges of the same graph triangle. Then their two (unoriented) dark six-cycles share at most two vertices. No Seidel rank is used. This is not an exclusion of five edges at one vertex or of any graph. In particular it does NOT prove the same bound for edges in different triangles.

**Replay.** Run `OPENBLAS_NUM_THREADS=1 python verify.py` with Python 3.11+ and NumPy. No solver, file, network access or sign choices are required; do not disable assertions. Embedded integer duals are treated as untrusted suggestions, checked against freshly generated exact rows. Two explicit distinct-axis 84-row integer witnesses are independently checked as survival controls; the verifier includes the explicit `y!=e` guard in the distinct-site codegree bound. The witnesses are feasible in this necessary projection, not 99-graphs.

**Sources and hypothesis.** Use the earlier hand reduction to common-active star matching coordinates, reproduced below. At public main 858e3c5b43a30b1bde78b431c5cec939b103e317 see research/conway-99/progress/2026-12-20-cost21-six-exceptional-dark-witnesses.md (blob bc38f38a6eebc3b36411224e3a9caa6a8b3ef753), 2026-12-20-unit-26-37-transport.md and unpublished-neighbor-sieve/short-shell-moments.md. Only the basic 121 geometry, not the six exceptional witness classification, is required.

Let D=3I−A. For integral charge-q h, Ah=−4h−2q·1, sum h=−11q, and ⟨h,d_z⟩=7h(z)+2q, norm(d_z)=23 (squared norm throughout). Unit 121 has five positives with precisely one edge and sixteen independent negatives. At a negative site there are two positive neighbors. A neutral has at most two positive neighbors; equality forces every neighbor outside the negative shore to have zero positive neighbors (two-walk count 10−2=2(2+2)). The reflected field f′=d_c+d_u−f keeps the main edge cu. Its isolated positives and those of f form a bipartite induced C6 (perfect-matching complement). Each exclusive wing of c or u sees exactly one dark with opposite centered sign.

**All rays, all placements.** Write x=f−f′. The graph is c, 14 tips of N(c) in seven mate pairs, and 84 positions corresponding bijectively to nonmate tip pairs. Tip pairs joined by a mate have common neighbor c only; nonmates have the unique second neighbor at their designated exterior position. For main edge c–u, x vanishes at c,u,mate(u), has opposite signs on the two tips in each of the other axes, and has exterior ±2 at its six darks. These are two triples, each matching the six tip axes of its color, because each of the twelve active tips sees exactly one dark. The exterior wings (u,t) have opposite sign to t, as follows from the neighborhood sum at t; other exterior entries are zero. Thus there are 2^5·15² oriented-up-to-reflection choices for each u. Relabeling the six axes and swapping tip sides normalizes the first field to one of three ordered-pair-of-matchings types (common edges 3/1/0). The stabilizers have 96/16/12 elements, explicitly permuted on all 99 sites, allowing whole-color interchange. For the other edge c–v in the same triangle v is the mate of u. Each canonical ray is checked distinct, the entire 7200 is explicitly generated, and representative orbit sizes are accumulated; no assumption that the full symmetry is present in the 99-graph is made, only canonical relabeling of the initial star.

Source counts by intersection 3/4/6 are respectively (4,5,2), (17,10,2), (16,5,1); the five-intersection cannot be realized by two perfect matchings on a common set. Their unreduced sizes are respectively (160,60,4), (144,38,2), (136,27,1). Total 62 relative templates. Enumerate BOTH six possible dark perfect-matching complements independently, including all possible metalabeling phases. Source normalization never divides by abstract symmetry without processing the actual vertex permutation.

**Integer deductions.** Enumerate the 3^5 combinations of f,g,d_c,d_u,d_v with coefficients in {−1,0,1}; this is a subset of valid fields, not a completeness assumption about small vectors. Sign-normalize charges, retain norms ≤44. The neutral nonzero minimum is 14, charge-one minimum ≥21, charge-two minimum is 22 and charge two norm24 is impossible. Unit absences are used as raw only when pure: neutral norm ≤24 and charge2≤30 are pure by the site translations and short-shell bounds; at (0,26) only signed-unit fields are banned. For a nonunit coordinate z add ±d_z reducing its absolute value; the new cost and charge follow the equations above. When a translated field must be unit, every old double outside z must be joined to z if necessary; if neither value of its adjacency leaves a unit coordinate, reject. A signed-unit neutral field of norm 14,16,20,22 here has two independent shores: a positive shore edge ij would give h−d_i−d_j of charge −2 and cost t+36−28=t+8 (for t=14 this gives charge−2, norm22 with distinguished values −1 at i,j, incompatible with sign and nonnegative mass minimum; at t=16 use universal absence of 224; at 20/22 use no228/no230, respectively). Reflect at other sign. The neighbor identity d_N=d_P+4h+2q forces, for example, neutral nonzero positive/negative sites to see respectively 0/4 positives and negative sites of 222 to see no positives. For 121 use its special degree facts above. Equality walk-count propagation does not assume that computed neighbor lower bounds capture all neighbors: any already certain lower witness suffices.

One may then maintain symmetric lower and upper neighbor bitsets. A neighborhood has size14; distinct sites i,j have exactly 2−A_ij common neighbors. Impose interval intersection, cardinality saturation and the above signed-neighbor bounds. At each open dark/dark edge branch present/absent. Every physical completion follows at least one branch. For a completely decided dark union, enumerate the allowed subset of dark neighbors of EACH of the 84 exterior stations e. The union of this set and the already mandated neighbors of e must induce maximum degree ≤1 by λ=1. For a DIFFERENT core site y the forced-common count is ≤2−[e~y]; for y=e this test must be skipped. In each field e lying on an active wing/dark has respectively 1/2 dark neighbors of opposite sign. The exact sum of signs on u-wing neighbors follows −4x(e) minus the two parent signs and the signed dark contributions; the total number of u-wing neighbors equals 2 minus the indicator that e has a parent in u's axis (use SRG codegree with tip u).

Choose one surviving mask per station. For dark d the 14 parent-tip codegrees and two field-weighted sums give linear equations. For different darks d,d′ the number of station masks containing both equals 2−[d~d′]−#common parents. Row bounds over per-station mask domains remove impossible choices, never a feasible assignment. For remaining systems use 0≤v≤1, Mv=b; any integral row λ with λ·b>Σ_j max(0,(Mᵀλ)_j) is an exact contradiction. The replay performs those multiplications with Python integers. No infeasibility of floating point optimization is accepted.

**Output.** The 62 templates yield 1/6/6 undischarged relative templates after basic propagation and then 2/12/14 fully specified dark-union adjacency branches, 28 in total. Of these 11 fail a direct integer interval row and 17 a validated integer dual. For the positive control 2 separate nine-dark tables have explicit binary mask vectors satisfying every equation and test. The third table of that different-axis control has its own interval-dual rejection. This is an obstruction to coexisting cycles on same-triangle edges, not a full proof even in the seven-type domain.

## Standalone verifier (Python 3 + NumPy)

```python
# 99 = c,14 tips,84 distinct off-axis pairs. Pure Python source and controls.
import itertools as it,collections,sys
U=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}
def match(t):
 if not t:yield ();return
 for j in range(1,len(t)):
  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p
def make(u,flags,m,n):
 # flags[h]=sign at tip 2h. Zero on active axis.
 H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14
 for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]
 c[1:15]=s
 pin=lambda a,b:PI[min(a,b),max(a,b)]
 for t in U:
  if t//2!=H:c[pin(u,t)]=-s[t]
 for k,M in ((1,m),(-1,n)):
  for a,b in M:
   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)
   c[pin(ta,tb)]=-2*k
 return tuple(c)
def fields(u):
 J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15
 for sgn in it.product((1,-1),repeat=5):
  flags=[0]*7
  for h,s in zip(J,(1,)+sgn):flags[h]=s
  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)
def first(t):
 flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]
 return make(0,flags,m,n),(0,flags,m,n)
def gram(c,d):return sum(a*b for a,b in zip(c,d))
def near_checks(x,u):
 assert len(x)==99 and gram(x,x)==48 and sum(x)==0 and x[0]==x[1+u]==x[1+(u^1)]==0
 assert all(x[1+t]+x[1+(t^1)]==0 for t in U)
 assert all(sum(x[i]for e,i in PI.items()if t in e)==-3*x[1+t]for t in U)
 d=[e for e,i in PI.items()if abs(x[i])==2];assert len(d)==6
 assert sorted(a for e in d for a in e)==[t for t in U if t//2!=u//2]
 for e in d:assert x[PI[e]]==-2*x[1+e[0]]==-2*x[1+e[1]]
def controls():
 for t in range(3):near_checks(first(t)[0],0)
 for u in [0,1,2]:
  xs=set();ct=collections.Counter()
  for x,(v,s,m,n)in fields(u):
   near_checks(x,u);assert x not in xs;xs.add(x);ct[len(set(m)&set(n))]+=1
  assert len(xs)==7200 and ct=={3:480,1:2880,0:3840},ct
  print('orientation',u,'canonical rays',len(xs),'per-first-type',sorted(ct.items()))

import numpy as np,random


TT=np.array(S)
def to(x): return np.array(x,dtype=np.int16)
def delta(t):
 a=np.zeros(99,dtype=np.int16);a[t+1]=3;a[0]=-1;a[1+(t^1)]=-1
 a[15:]=-((TT[:,0]==t)|(TT[:,1]==t)).astype(np.int16)
 return a
dc=np.array([3]+[-1]*14+[0]*84,dtype=np.int16);du=[delta(t)for t in U]
def stabilizer(t):
 x,data=first(t);m,n=data[-2:];a,b=map(lambda z:frozenset(tuple(sorted(e))for e in z),(m,n));P=[];Umap=[]
 for pp0 in it.permutations(range(1,7)):
  pp=(0,)+pp0
  am,bm=[frozenset(tuple(sorted((pp[i],pp[j])))for i,j in d)for d in (a,b)]
  for switch in (0,1):
   if (am,bm)!=( (b,a) if switch else(a,b)):continue
   tip=[2*pp[i//2]+((i&1)^int(switch and i>=2))for i in U]
   pr=[0]+[1+v for v in tip]+[PI[tuple(sorted((tip[i],tip[j])))]for i,j in S]
   P.append(np.argsort(pr));Umap.append(tip)
   assert tuple(to(x)[P[-1]]*(1 if not switch else -1))==x
 return P,Umap

def forcedDark(X,Y):
 n=99
 # Known star edges and nonedges; outside unspecified. Packed mandated edges among first 15 and others.
 ne=[0]*99;fixed=[0]*99
 for i in range(15):
  nb=([j+1 for j in U] if i==0 else [0,1+((i-1)^1)]+[PI[e]for e in S if i-1 in e])
  for j in nb:ne[i]|=1<<j;ne[j]|=1<<i
  fixed[i]=(1<<99)-1
 for i in range(15,99):fixed[i]=(1<<15)-1
 def msk(x):return sum(1<<int(i)for i in np.flatnonzero(x))
 def opt(x):
  a=list(map(int,np.flatnonzero(x==2)));b=list(map(int,np.flatnonzero(x==-2)))
  out=[]
  for p in it.permutations(b):
   out.append([(i,j,int(j!=p[k]))for k,i in enumerate(a)for j in b]+[(i,j,0)for c in(a,b)for i,j in it.combinations(c,2)])
  return out
 return ne,fixed,opt(X),opt(Y)

STATS=collections.Counter()
def refine(ne,fx,anti,forced,allv,marks,X,Y,u,v):
 N=99;mask=(1<<N)-1;L=list(ne);H=[(mask^(1<<i)) &~(fx[i]^ne[i])for i in range(N)]
 for i,j in anti:H[i]&=~(1<<j);H[j]&=~(1<<i)
 def each(m):
  while m:
   t=m&-m;yield t.bit_length()-1;m^=t
 def set1(i,v):
  if L[i]>>v&1:return
  L[i]|=1<<v;L[v]|=1<<i
 def set0(i,v):
  if not H[i]>>v&1:return
  H[i]&=~(1<<v);H[v]&=~(1<<i)
 def dom(i,p,l,h):
  v=L[i]&p;w=H[i]&p
  a,b=v.bit_count(),w.bit_count()
  if a>h or b<l:raise ValueError
  if a==h:
   for j in each(w^v):set0(i,j)
  elif b==l:
   for j in each(w^v):set1(i,j)
 def step():
  if any(a&~b for a,b in zip(L,H)):raise ValueError
  for i in range(N):dom(i,mask,14,14)
  for P,T,h,q,typ in marks:
   # signed-neighbor identity n_negative=n_positive+4h(i)+2q
   for i in range(N):
    lo,hi=(0,14);v=int(h[i]);off=4*v+2*q
    if typ==1:
     if v<0:lo=hi=2
     elif v==0:hi=2
     else:hi=1
    if typ==0 and v:lo=hi=0 if v>0 else 4
    if typ==2 and v<0:lo=hi=0
    lo=max(lo,(L[i]&P).bit_count(),(L[i]&T).bit_count()-off)
    hi=min(hi,(H[i]&P).bit_count(),(H[i]&T).bit_count()-off)
    if lo>hi:raise ValueError
    dom(i,P,lo,hi);dom(i,T,lo+off,hi+off)
   if typ==1:
    hit=sum(1<<j for j in range(N)if not(T>>j&1)and L[j]&P)
    for i in range(N):
     if h[i]:continue
     if (L[i]&P).bit_count()==2:
      for j in each(H[i]&hit):set0(i,j)
     elif L[i]&hit:dom(i,P,0,1)
  # Use all 99 known neighborhoods, including future zero witnesses
  for i in range(N):
   for j in range(i):
    actual=L[i]&L[j];cnt=actual.bit_count();joint=H[i]&H[j];mx=joint.bit_count()
    if cnt>2 or mx<1:raise ValueError
    if cnt==2:set0(i,j)
    if mx==1:set1(i,j)
    cap=2-((L[i]>>j)&1);lb=2-((H[i]>>j)&1)
    if cnt>cap or mx<lb:raise ValueError
    if cnt==cap:
     for z in each((H[j]&L[i])&~actual):set0(j,z)
     for z in each((H[i]&L[j])&~actual):set0(i,z)
    if mx==lb:
     for z in each(joint&~L[i]):set1(i,z)
     for z in each(joint&~L[j]):set1(j,z)
  if any(a&~b for a,b in zip(L,H)):raise ValueError
 try:
  for i,j in forced:set1(i,j)
  for n in range(8):
   t=sum(v.bit_count()for v in L)-sum(v.bit_count()for v in H);step()
   if t==sum(v.bit_count()for v in L)-sum(v.bit_count()for v in H):break
  global PREPASS
  PREPASS+=1
  def recur():
   nonlocal L,H
   for n in range(10):
    if any(l&~h for l,h in zip(L,H)):return 0
    vv=sum(v.bit_count()for v in L)-sum(v.bit_count()for v in H)
    try:step()
    except ValueError:return 0
    if vv==sum(v.bit_count()for v in L)-sum(v.bit_count()for v in H):break
   ds=allv[15:]
   undec=[(a,b)for a,b in it.combinations(ds,2)if (H[a]^L[a])>>b&1]
   if undec:
    a,b=undec[0];ll,hh=L[:],H[:]
    set0(a,b);v0=recur();L,H=ll[:],hh[:];set1(a,b);v1=recur();L,H=ll,hh
    return v0+v1
   return coretest(L,H,ds,X,Y,u,v)
  return recur()
 except ValueError:return 0

def coretest(L,H,ds,X,Y,u,v):
 STATS["entry"]+=1


 # Build exact 9-dark adjacencies and integer-feasible local masks first.
 alls=[]
 def bs(ii):return sum(1<<int(a)for a in ii)
 def ids(m):
  while m:
   q=m&-m;yield q.bit_length()-1;m^=q
 rawmask=bs(ds);dual=(X,Y);jroot=(u,v)
 dm=[bs(np.flatnonzero(abs(x)==2))for x in dual];ps=[bs(np.flatnonzero(x==2))for x in dual];ns=[p^d for p,d in zip(ps,dm)]
 wing=[bs(PI[e]for e in S if r in e)for r in jroot];wp=[bs(PI[e]for e in S if r in e and x[PI[e]]>0)for r,x in zip(jroot,dual)]
 for e0,par in enumerate(S):
  e=15+e0;va=[]
  can=(H[e]&rawmask)^(L[e]&rawmask);m=can;old=L[e]&rawmask
  while True:
   mm=m|old
   key=list(ids(mm));nk=mm|L[e];ok=True
   # N(e) is 7K2; its two old parents and all forced stations are included.
   for y in ids(nk):
    if (L[y]&nk).bit_count()>1:ok=False;break
   if ok:
    for y in ds:
     if y!=e and (L[y]&nk).bit_count()>2-int(y in key):ok=False;break
   if ok:
    for j,(x,R)in enumerate(zip(dual,jroot)):
     xp=int(x[e]);a=(mm&ps[j]).bit_count();b=(mm&ns[j]).bit_count()
     if xp and (a+b!=abs(xp) or (a if xp>0 else b)):ok=False;break
     pos=(2-int(R//2 in (par[0]//2,par[1]//2))-4*xp-int(x[1+par[0]])-int(x[1+par[1]])-2*(a-b))
     total=2-int(R//2 in (par[0]//2,par[1]//2))
     if pos%2:ok=False;break
     pos//=2
     for h,needed in ((wp[j],pos),(wing[j]^wp[j],total-pos)):
      if not ((nk&h).bit_count()<=needed<=(H[e]&h&(~rawmask|mm)).bit_count()):ok=False;break
     if not ok:break
   if ok:va.append(mm)
   if not m:break
   m=(m-1)&can
  if not va:STATS["empty_station"]+=1;return 0
  alls.append(va)
 # Exact cheapest consistency on resource rows follows. Numeric feasibility only if requested separately.
 row=[];rhs=[]
 def add(co,va):row.append(co);rhs.append(va)
 cols=[(e,m)for e,vx in enumerate(alls)for m in vx]
 for e in range(84):add([(k,1)for k,(i,m)in enumerate(cols)if i==e],1)
 for d in ds:
  for t in U:add([(k,1)for k,(i,m)in enumerate(cols)if (m>>d&1)and t in S[i]],2-int(t//2 in [a//2 for a in S[d-15]]))
  for x in dual:add([(k,int(x[15+i]))for k,(i,m)in enumerate(cols)if (m>>d&1)and x[15+i]],-4*int(x[d])-sum(int(x[1+t])for t in S[d-15]))
 for a,b in it.combinations(ds,2):add([(k,1)for k,(i,m)in enumerate(cols)if (m>>a&1)and(m>>b&1)],2-(L[a]>>b&1)-len(set(S[a-15])&set(S[b-15])))
 # Exact singleton-domain presolve and elementary row min/max. Classify anything surviving separately.
 oo=[list(range(sum(map(len,alls[:i])),sum(map(len,alls[:i+1]))))for i in range(84)]
 for rd in range(8):
  changed=0
  for relation,b in zip(row,rhs):
   rr=dict(relation);bounds=[(min(rr.get(k,0)for k in ix),max(rr.get(k,0)for k in ix))for ix in oo];m0=sum(a for a,b in bounds);m1=sum(b for a,b in bounds)
   if not m0<=b<=m1:STATS["integer_row"]+=1;return 0
   for i,(a,c)in enumerate(bounds):
    if a==c:continue
    ix0=[k for k in oo[i] if m0-a+rr.get(k,0)<=b<=m1-c+rr.get(k,0)]
    if not ix0:STATS["empty_reduced_station"]+=1;return 0
    changed+=len(oo[i])-len(ix0);oo[i]=ix0
  if not changed:break
 keyid=__import__('hashlib').sha256((bytes(int(i)+2 for i in X)+bytes(int(i)+2 for i in Y)+bytes(int(L[a]>>b&1) for a,b in it.combinations(ds,2)))).hexdigest()
 act=set(k for ix in oo for k in ix);idx={v:k for k,v in enumerate(sorted(act))}
 if keyid in CONTROL:
  witness=CONTROL[keyid];assert len(witness)==84; chosen=set()
  for e,mask in enumerate(witness):
   mm=sum(1<<d for j,d in enumerate(ds)if (mask>>j)&1)
   assert mm in alls[e]
   k=next(k for k in oo[e]if cols[k]==(e,mm));chosen.add(k)
  assert all(sum(z for k,z in rr if k in chosen)==b for rr,b in zip(row,rhs))
  STATS['positive_control']+=1
  return 1
 if keyid not in DUAL:STATS['unresolved']+=1;return 1
 dual=DUAL[keyid]
 assert all(0<=int(i)<len(rhs) for i in dual)
 left=sum(z*int(rhs[int(i)])for i,z in dual.items());totals=[0]*len(idx)
 for i,z in dual.items():
  for k,m in row[int(i)]:
   if k in idx:totals[idx[k]]+=z*m
 upper=sum(max(0,val)for val in totals)
 assert left>upper,(keyid,left,upper)
 STATS["integer_dual"]+=1
 return 0
def local(X,u,Y,v):
 ne0,fix0,o1,o2=forcedDark(X,Y)
 def bm(x):return sum(1<<int(i)for i in np.flatnonzero(x))
 DD=sorted(set(map(int,np.flatnonzero((abs(X)==2)|(abs(Y)==2)))));allv=list(range(15))+DD
 L=len(allv);Cne=[0]*99
 for Xj in [X,Y]:
  for s in (-1,1):
   xx=bm(Xj*s>0)
   for i in DD:
    if Xj[i]*s>0:Cne[i]|=xx
 ff=[(dc+du[u]+X)//2,(dc+du[v]+Y)//2]
 base=np.array([ff[0],ff[1],dc,du[u],du[v]])
 # A small full nearest-vector list in the known five-generator span.
 K=list(it.product((-1,0,1),repeat=5));Z=np.asarray(K,dtype=np.int16);W=Z@base
 no=np.einsum('ij,ij->i',W,W);qq=Z.sum(1)
 anti=set();forcedset=set();low121=[];count=0;marks=[];marked=set()
 for h,t,q in zip(W,no,qq):
  q=int(q);t=int(t)
  if (q==0 and t==0) or q<0 or t>44:continue
  if q==0 and (t<14 or t in (18,24))or q==1 and t<21 or q==2 and (t<22 or t in(24,28,30)):return 0
  isunit=max(abs(h))<=1
  if q==0 and t==26 and isunit:return 0
  # translation by ANY station; raw shell at 0,18/24 pure, raw2,28/30 pure.
  for j in np.flatnonzero(abs(h)>=2):
   val=int(h[j]);sg=(1 if val<0 else -1);q2=q+sg;t2=t+23+2*sg*(7*val+2*q)
   if t2<11*abs(q2) or (not q2 and (0<t2<14 or t2 in(18,24))) or (abs(q2)==1 and t2<21) or (abs(q2)==2 and (t2<22 or t2 in(24,28,30))):return 0
   pure=(abs(q2)==0 and t2<=24 or abs(q2)==1 and t2==21 or abs(q2)==2 and t2<=30)
   if pure:
    if abs(val+3*sg)>1:return 0
    for z in np.flatnonzero(abs(h)>=2):
     if z==j:continue
     ok=[e for e in (0,1)if abs(int(h[z])-sg*e)<=1]
     if not ok:return 0
     (forcedset if ok==[1]else anti).add(tuple(sorted((int(z),int(j)))))
  mx=bm(h==-1);px=bm(h==1)
  if q==0 and t in(14,16,20,22) or q==1 and t==21 or q==2 and t==22:
   for mask in ([mx,px]if q==0 else [mx]):
    members=[i for i in range(99)if mask>>i&1]
    if any(ne0[i]&mask for i in members):return 0
    for i,j in it.combinations(members,2):anti.add((i,j))
   if q==1 and t==21:low121.append(px)
   key=(px,mx,q)
   if key not in marked:marks.append((px,mx,h,q,q));marked.add(key)
  if q and t==11*q and not (np.all(h<=0)and np.all(h>=-1)):return 0
 if anti&forcedset:return 0
 for i,j in anti:
  if ne0[i]>>j&1:return 0
 for i,j in forcedset:
  if fix0[i]>>j&1 and not(ne0[i]>>j&1):return 0
  ne0[i]|=1<<j;ne0[j]|=1<<i
 for aa,bb in it.product(o1,o2):
  if any(((min(i,j),max(i,j))in anti and k)or ((min(i,j),max(i,j))in forcedset and not k)for i,j,k in aa+bb):continue
  ne=ne0.copy();fx=fix0.copy()
  ok=True
  for i,j,k in aa+bb:
   if k and Cne[i]>>j&1 or (fx[i]>>j&1 and (ne[i]>>j&1)!=k):ok=False;break
   fx[i]|=1<<j;fx[j]|=1<<i
   if k:ne[i]|=1<<j;ne[j]|=1<<i
  if not ok:continue
  if any((ne[i]&ne[j]).bit_count()>2-(ne[i]>>j&1) for i,j in it.combinations(allv,2)):continue
  if any(sum((ne[i]&ss).bit_count() for i in range(99)if ss>>i&1)>2 for ss in low121):continue
  assert all(not(ne[i]&~(fx[i]|sum(1<<v for a,v in forcedset if a==i)|sum(1<<a for a,v in forcedset if v==i)))for i in allv)
  for i,j in forcedset:fx[i]|=1<<j;fx[j]|=1<<i
  count+=refine(ne,fx,anti,forcedset,allv,marks,X,Y,u,v)
 return count
def full(firstidx):
 vec=[];met=[];which={}
 for u in [1]:
  for y,m in fields(u):
   v=np.asarray(y,dtype=np.int8);which[u,v.tobytes()]=len(vec);vec.append(v);met.append(u)
 Y=np.array(vec,dtype=np.int8);M=np.array(met);del vec
 seen=np.zeros(len(M),dtype=bool);pp,ut=stabilizer(firstidx);xx=np.array(first(firstidx)[0],dtype=np.int16)
 R=[];res=collections.Counter();acc=collections.Counter()
 for i in range(len(M)):
  if seen[i]:continue
  u=int(M[i]);y=Y[i];orbit=set()
  for pr,um in zip(pp,ut):
   v=um[u];p0=2*int(v//2==0);w=y[pr]*y[pr[1+p0]];orbit.add(which[v,w.tobytes()])
  ids=sorted(orbit);seen[ids]=True
  hh=int(np.sum((abs(xx)==2)&(abs(y)==2)))
  if hh<3:continue
  global PREPASS
  PREPASS=0;ok=local(xx,0,np.asarray(y,dtype=np.int16),u)
  if PREPASS:STATS["prepass_templates"]+=1
  assert ok==0,(firstidx,i,hh,ok)
  tag=(int(u==1),hh,int(bool(ok)))
  res[tag]+=1;acc[tag]+=len(ids);R.append(i)
 assert len(R)==[11,29,22][firstidx] and STATS['prepass_templates']==[1,6,6][firstidx]
 print('PASS',firstidx,'census',sorted(res.items()),'weighted',sorted(acc.items()),'stages',sorted(STATS.items()));STATS.clear()
 # Complete 7200 mates exhausted as raw rays (symmetric sizes are credited only once).
 print('orbits',firstidx,len(pp),len(Y),len(R),'rank2 [same-axis, shared-dark, passing] multiplicities unweighted',sorted(res.items()),'weighted',sorted(acc.items()),flush=True)
DUAL={"46b7e42de5f618b7d4234407cb409cf74de7e69e080ceb955d36be6429832682":{"0":75,"1":50,"2":75,"3":50,"4":75,"5":100,"6":75,"7":50,"8":75,"9":-50,"10":75,"11":-100,"12":100,"14":100,"16":100,"17":50,"18":100,"20":100,"21":-100,"22":-100,"23":100,"24":100,"35":100,"60":100,"67":100,"69":100,"77":-100,"78":100,"80":100,"81":100,"83":100,"87":100,"89":100,"91":-100,"93":100,"95":50,"98":100,"99":100,"100":-100,"101":-100,"102":100,"103":-75,"104":100,"105":-75,"106":-75,"107":75,"108":-75,"109":25,"110":-75,"111":75,"112":-75,"113":-75,"114":-100,"115":-75,"116":100,"117":100,"119":-100,"121":-100,"123":100,"125":-100,"127":100,"132":25,"133":-100,"139":100,"143":-50,"146":100,"147":100,"148":-75,"149":-38,"150":25,"151":-25,"152":25,"153":-25,"154":100,"155":100,"156":25,"157":-25,"158":100,"159":-75,"160":-25,"161":25,"162":100,"163":88,"164":-100,"177":100,"178":50,"179":100,"180":-100,"181":50,"187":-50,"191":100,"193":100,"194":50,"195":100,"196":50,"197":-100,"203":-50,"207":100,"208":100,"210":100,"211":100,"212":-100,"213":50,"222":100,"224":100,"226":-25,"227":-100,"228":100,"231":-50,"232":-50,"236":100,"237":50,"238":100,"240":50,"241":50,"244":-50,"248":50,"249":-100,"250":100,"252":-50,"254":50,"256":-50,"257":100,"261":-100},"1b708672c16c1809fd7d379f8d6a4ef5d6c7827a189f387ad3964350135dbce2":{"0":100,"2":100,"4":100,"5":50,"6":100,"8":100,"9":-100,"10":100,"11":-100,"12":75,"13":50,"14":75,"15":50,"16":75,"17":100,"18":75,"19":50,"20":75,"21":-50,"22":-100,"23":75,"24":100,"35":100,"60":100,"67":100,"69":100,"77":-100,"79":100,"80":100,"81":100,"82":100,"87":100,"89":100,"91":-100,"93":100,"95":50,"98":100,"99":100,"100":-100,"101":-100,"102":100,"103":-75,"104":100,"105":-75,"106":-75,"107":75,"108":-75,"109":25,"110":-75,"111":75,"112":-75,"113":-75,"114":-75,"115":-100,"116":100,"117":100,"119":-100,"121":-100,"123":100,"125":-100,"127":100,"132":-100,"133":25,"139":100,"143":-50,"146":100,"147":100,"148":-38,"149":-75,"150":25,"151":-25,"152":25,"153":-25,"154":100,"155":100,"156":25,"157":-25,"158":100,"159":-75,"160":25,"161":-25,"162":88,"163":100,"165":-100,"176":100,"178":100,"179":50,"180":-100,"181":50,"187":-50,"191":100,"193":100,"194":100,"195":100,"196":50,"197":-100,"203":-50,"207":100,"208":100,"210":100,"211":50,"212":50,"213":-100,"222":100,"225":100,"226":-100,"227":-25,"228":100,"231":-50,"232":-50,"236":100,"237":50,"238":100,"240":50,"241":50,"244":-50,"248":50,"249":-100,"250":100,"251":-50,"254":50,"255":-50,"257":100,"261":-100},"a4e9c1329e72574057a2fc71ea6cb06c868d0c3533d9f4b412c9c08e55c1b16a":{"0":-2,"1":2,"2":-2,"3":2,"4":-2,"5":2,"6":-2,"7":2,"8":-2,"9":2,"10":-2,"11":-2,"12":-2,"13":2,"14":-2,"15":2,"16":-2,"17":2,"18":-2,"19":2,"20":-2,"21":2,"22":-2,"23":-2,"24":2,"35":2,"39":2,"55":-2,"58":2,"60":2,"69":2,"79":2,"80":2,"81":2,"84":2,"87":2,"89":-2,"91":-2,"93":2,"95":-2,"99":2,"100":-1,"101":-1,"102":1,"103":2,"104":1,"105":-1,"106":1,"107":-1,"108":1,"109":-1,"110":1,"111":-1,"112":1,"113":-1,"114":-2,"115":2,"116":-1,"117":-1,"118":2,"119":2,"120":1,"121":-1,"122":1,"123":-1,"124":1,"125":-1,"126":1,"127":-1,"128":-1,"129":1,"130":2,"131":-2,"132":-2,"145":2,"147":-2,"151":-2,"153":2,"155":2,"157":-2,"159":-2,"162":2,"163":2,"164":2,"165":2,"166":-1,"167":1,"168":-1,"169":1,"170":2,"171":-1,"172":-1,"173":1,"174":-1,"175":-1,"176":-1,"177":-1,"178":-1,"179":-1,"181":-2,"192":2,"194":-2,"196":-2,"197":2,"209":2,"211":2,"212":2,"213":-2,"224":2,"226":2,"228":-2,"229":-2,"232":2,"236":-2,"237":2,"238":-2,"239":2,"240":2,"241":-2,"243":2,"244":-2,"245":2,"246":2,"248":-2,"254":2,"263":-2},"dc07bbca583ce1a5c5d72464971eef0c143da08577fcea2d4d383fd85268c7cc":{"1":-100,"3":-100,"4":100,"8":100,"9":92,"10":100,"11":100,"13":-100,"15":-100,"18":100,"20":100,"21":100,"22":92,"23":100,"24":100,"26":-83,"28":-83,"35":100,"44":-83,"46":-83,"60":100,"67":-50,"68":100,"69":100,"78":100,"79":100,"80":100,"83":100,"84":8,"87":100,"89":100,"91":-100,"93":-100,"94":-8,"97":-8,"98":-100,"99":-92,"100":100,"101":100,"102":100,"103":-25,"104":100,"105":-25,"106":-75,"107":25,"108":-75,"109":25,"110":-25,"111":-25,"112":-25,"113":-25,"114":-100,"115":-100,"116":-100,"117":-100,"118":8,"119":-42,"120":8,"121":-42,"122":-25,"123":100,"124":-25,"125":100,"126":-33,"127":-25,"128":-25,"129":-33,"130":33,"131":33,"132":92,"133":100,"143":100,"146":100,"147":100,"148":100,"149":92,"154":100,"158":100,"162":100,"163":100,"164":92,"165":-25,"172":100,"177":100,"178":100,"179":-25,"180":50,"181":92,"192":100,"194":50,"195":100,"196":-8,"197":100,"198":42,"199":-42,"200":42,"201":-42,"202":42,"203":-92,"204":42,"205":-92,"206":-42,"207":100,"208":-42,"209":100,"210":100,"211":100,"212":100,"214":42,"215":-42,"216":42,"217":-42,"218":42,"219":-92,"220":42,"221":-92,"222":100,"223":-42,"224":100,"225":-42,"226":100,"227":92,"229":33,"236":100,"241":100,"242":100,"243":17,"246":17,"247":17,"248":17,"252":-100,"253":-100,"256":-100,"257":-100,"259":-100,"260":-100,"261":-100,"262":-100,"263":-100},"f97bec6e946db24abcf94600d7e8a588f882aff84d17cf8e49f3d053f6c62ff6":{"1":-100,"3":-100,"6":100,"8":100,"9":100,"10":100,"11":92,"12":-75,"13":-100,"14":-75,"15":-100,"16":100,"18":-75,"20":92,"21":100,"22":100,"23":100,"24":100,"26":-83,"28":-83,"35":100,"44":-83,"46":-83,"60":100,"67":-50,"68":100,"69":100,"78":100,"79":100,"80":100,"83":100,"84":8,"87":100,"89":100,"91":-100,"93":-100,"95":-8,"96":-8,"98":-100,"99":-92,"100":100,"101":100,"102":100,"103":-25,"104":100,"105":-25,"106":-75,"107":25,"108":-75,"109":25,"110":-25,"111":-25,"112":-25,"113":-25,"114":-100,"115":-100,"116":-100,"117":-100,"118":8,"119":-42,"120":8,"121":-42,"122":-25,"123":100,"124":-25,"125":100,"126":-25,"127":-33,"128":-33,"129":-25,"130":33,"131":33,"132":92,"133":100,"138":100,"143":100,"146":100,"147":25,"148":100,"149":92,"158":100,"162":100,"163":100,"164":92,"165":100,"177":100,"178":100,"179":25,"180":50,"181":92,"188":100,"192":100,"194":50,"195":100,"196":-8,"197":100,"198":42,"199":-42,"200":42,"201":-42,"202":42,"203":-92,"204":42,"205":-92,"206":-42,"207":100,"208":-42,"209":100,"210":100,"211":100,"212":100,"214":42,"215":-42,"216":42,"217":-42,"218":42,"219":-92,"220":42,"221":-92,"222":100,"223":-42,"224":100,"225":-42,"226":100,"227":92,"229":33,"236":100,"241":100,"242":100,"244":17,"245":17,"247":17,"248":17,"252":-100,"253":-100,"256":-100,"257":-100,"259":-100,"260":-100,"261":-100,"262":-100,"263":-100},"61c1ce5b77de177c29341bc3028777fedc513e06219e7947edc50a6e38aeeeaf":{"1":-88,"3":-88,"4":100,"5":-25,"7":-25,"8":100,"9":46,"10":100,"11":46,"12":-100,"13":-79,"14":-100,"15":-79,"16":-100,"17":-17,"18":100,"19":-17,"20":100,"21":100,"22":100,"23":100,"24":100,"26":-92,"28":-92,"35":100,"44":-92,"46":-92,"60":100,"67":-8,"69":100,"70":100,"76":100,"79":100,"80":100,"83":100,"84":-100,"85":-100,"86":-17,"87":100,"88":-17,"89":100,"90":17,"91":-100,"92":17,"93":-100,"94":-17,"95":-17,"96":-17,"97":-17,"98":71,"99":17,"100":100,"101":100,"102":100,"103":-4,"104":100,"105":-4,"106":-96,"107":4,"108":-96,"109":4,"110":-4,"111":-4,"112":-4,"113":-4,"114":-100,"115":-100,"116":-100,"117":-100,"118":12,"119":-100,"120":12,"121":-100,"122":-21,"123":100,"124":-21,"125":100,"126":-46,"127":-46,"128":-46,"129":-46,"130":100,"131":46,"132":100,"133":100,"138":100,"142":100,"146":100,"147":100,"148":54,"149":100,"160":-33,"161":100,"162":100,"164":54,"165":54,"172":100,"175":100,"178":100,"179":-46,"180":50,"181":100,"192":100,"193":-33,"194":50,"195":100,"196":25,"197":100,"198":46,"199":-46,"200":46,"201":-46,"202":46,"203":-100,"204":46,"205":-100,"206":-46,"207":100,"208":-46,"209":100,"210":100,"211":100,"212":100,"213":-29,"214":46,"215":-46,"216":46,"217":-46,"218":46,"219":-54,"220":46,"221":-54,"222":100,"223":-46,"224":100,"225":-46,"226":100,"227":100,"229":33,"236":100,"241":100,"242":100,"243":33,"244":33,"245":33,"246":33,"247":8,"248":8,"252":-100,"253":-100,"256":-100,"257":-100,"259":-100,"260":-100,"261":-100,"262":-100,"263":-100},"fe8387c796b8d7dd7a649a662ad5ad62655e998eaf68997f94c3ad8121a43937":{"1":-50,"3":-50,"5":17,"6":100,"7":17,"8":100,"9":100,"10":100,"11":100,"12":-100,"13":-83,"14":-100,"15":-83,"16":100,"17":-17,"18":-100,"19":-17,"20":100,"21":100,"22":100,"23":100,"24":100,"26":-100,"28":-100,"35":100,"44":-100,"46":-100,"60":100,"69":100,"70":100,"76":100,"79":100,"80":100,"83":100,"84":8,"85":-100,"86":-17,"87":100,"88":-17,"89":100,"90":17,"91":-100,"92":17,"93":-100,"94":-17,"95":-17,"96":-17,"97":-17,"98":-92,"99":17,"100":100,"101":100,"102":100,"104":100,"106":-100,"108":-100,"114":-100,"115":-100,"116":-8,"117":-100,"118":17,"119":-100,"120":17,"121":-100,"122":-17,"123":100,"124":-17,"125":100,"126":-50,"127":-50,"128":-50,"129":-50,"130":-42,"131":50,"132":100,"133":100,"142":100,"143":-33,"146":100,"147":100,"148":67,"149":100,"154":100,"161":100,"162":100,"164":67,"165":100,"174":-33,"175":100,"178":100,"180":50,"181":100,"188":100,"192":100,"194":50,"195":100,"196":-17,"197":100,"198":50,"199":-50,"200":50,"201":-50,"202":50,"203":-100,"204":50,"205":-100,"206":-50,"207":100,"208":-50,"209":100,"210":100,"211":100,"212":100,"213":-17,"214":50,"215":-50,"216":50,"217":-50,"218":50,"219":-67,"220":50,"221":-67,"222":100,"223":-50,"224":100,"225":-50,"226":100,"227":100,"229":33,"236":100,"241":100,"242":100,"243":33,"244":33,"245":33,"246":33,"252":-100,"253":-100,"256":-100,"257":-100,"259":-100,"260":-100,"261":-100,"262":-100,"263":-100},"5490dfed885dc478edc0034c0f86ed8505def653cd2bcc0b63bd88fbbda791b3":{"0":-25,"1":-100,"2":-25,"3":-100,"4":-25,"5":50,"6":-25,"7":50,"8":-25,"9":50,"10":-25,"11":50,"12":-100,"13":-100,"14":-100,"15":-100,"16":-100,"17":50,"18":-100,"19":50,"20":-100,"21":50,"22":-100,"23":50,"24":100,"25":100,"35":100,"37":100,"41":-100,"49":100,"60":100,"62":-50,"64":-50,"69":100,"72":-50,"74":-50,"79":100,"80":100,"84":-100,"85":75,"86":-25,"87":100,"88":-25,"89":100,"90":25,"91":-25,"92":25,"93":-25,"94":25,"95":-25,"96":25,"97":-25,"98":75,"99":100,"100":75,"101":-100,"102":-25,"103":100,"104":100,"105":-25,"106":25,"107":-25,"108":25,"109":-25,"110":25,"111":-25,"112":25,"113":-25,"114":100,"115":75,"116":100,"117":-100,"118":100,"120":100,"130":75,"131":50,"132":-75,"133":-25,"134":100,"135":-25,"136":-25,"137":25,"138":25,"139":100,"140":25,"141":-25,"142":25,"143":-25,"144":25,"145":-25,"146":100,"147":-100,"148":-100,"149":100,"153":100,"162":50,"165":100,"167":50,"171":100,"173":100,"175":100,"177":-100,"178":100,"180":100,"181":-75,"182":25,"183":-25,"184":25,"185":-25,"186":100,"187":100,"188":25,"189":-25,"190":25,"191":-25,"192":25,"193":-25,"194":100,"195":100,"196":62,"197":100,"198":-50,"199":50,"200":-50,"201":-50,"202":-100,"203":50,"204":100,"205":-50,"206":-100,"207":50,"208":100,"209":-50,"210":-13,"211":-50,"212":100,"215":100,"219":-100,"221":-100,"223":-100,"225":100,"227":100,"228":-100,"233":-50,"234":50,"237":-50,"241":50,"243":100,"246":50,"249":50,"250":-50,"251":-100,"252":50,"253":-50,"255":100,"258":-50,"259":100,"261":50,"262":-50,"263":100},"9501ea61467f4f6dc4b52f4e0196f0b82e7e699d9eb3d8270d7073ad6a85f3d5":{"0":-4,"1":2,"2":-4,"3":2,"4":-4,"5":2,"6":-4,"7":2,"8":-4,"9":-4,"10":-4,"11":-4,"12":-4,"13":2,"14":-4,"15":2,"16":-4,"17":2,"18":-4,"19":2,"20":-4,"21":-4,"22":-4,"23":-4,"24":4,"26":-2,"28":-2,"37":4,"44":-2,"46":-2,"55":4,"57":4,"60":4,"77":-4,"79":4,"80":4,"81":4,"82":4,"84":4,"87":4,"89":4,"91":-4,"93":4,"95":2,"99":4,"100":4,"101":4,"102":4,"103":-2,"104":-4,"105":2,"106":4,"107":-2,"108":-4,"109":2,"110":-2,"111":2,"112":-2,"113":-2,"114":-2,"115":-2,"116":-3,"117":4,"118":1,"119":-1,"120":4,"121":4,"122":1,"123":-1,"124":1,"125":-1,"126":1,"127":-1,"128":-1,"129":1,"130":4,"131":1,"132":-1,"133":-3,"134":1,"135":-1,"136":1,"137":4,"138":1,"139":-1,"140":1,"141":-1,"142":4,"143":-1,"144":1,"145":-1,"146":-4,"147":4,"149":4,"151":-4,"153":-4,"155":4,"157":-4,"159":4,"162":4,"164":4,"165":-4,"176":4,"179":2,"180":-4,"181":3,"182":1,"183":-1,"184":1,"185":-1,"186":1,"187":-1,"188":1,"189":-1,"190":-1,"191":4,"192":-1,"193":4,"194":3,"195":4,"196":3,"197":-4,"198":1,"199":-1,"200":1,"201":-1,"202":1,"203":-1,"204":1,"205":-1,"206":-1,"207":4,"208":4,"209":-1,"210":4,"211":3,"212":-4,"213":4,"222":4,"225":4,"226":2,"228":4,"229":-2,"230":-2,"236":2,"237":2,"238":4,"240":2,"241":2,"243":-4,"244":-2,"245":4,"247":-2,"248":2,"249":-2,"250":2,"251":-2,"253":4,"261":-4},"2f468499c368f6aad2b4c5d913f4f2d6fead04628a398d11c32e30cb8c4573c8":{"0":-1,"1":2,"2":-1,"3":2,"4":-1,"5":2,"6":-1,"7":2,"8":-1,"9":2,"10":-1,"11":-4,"12":-1,"13":2,"14":-1,"15":2,"16":-1,"17":2,"18":-1,"19":2,"20":-1,"21":2,"22":-4,"23":-1,"24":4,"26":-2,"28":-2,"37":4,"44":-2,"46":-2,"55":-4,"57":4,"58":4,"60":4,"77":4,"79":4,"80":4,"81":4,"84":4,"85":4,"87":4,"89":-4,"91":-4,"93":4,"95":-4,"100":4,"101":4,"102":4,"103":-2,"104":-4,"105":2,"106":4,"107":-2,"108":-4,"109":2,"110":-2,"111":2,"112":-2,"113":-2,"114":1,"115":1,"116":-4,"117":-3,"118":1,"119":-1,"120":1,"121":-1,"122":1,"123":-1,"124":1,"125":-1,"126":4,"127":4,"128":1,"129":-1,"130":-4,"131":4,"132":-4,"133":-3,"145":4,"146":2,"147":-4,"148":4,"149":4,"151":-4,"153":4,"155":4,"157":-4,"159":-4,"164":-3,"165":-4,"166":1,"167":-1,"168":1,"169":-1,"170":1,"171":-1,"172":1,"173":-1,"174":4,"175":4,"176":-1,"177":1,"178":4,"179":-4,"180":-3,"181":-4,"192":4,"194":-4,"195":2,"196":-4,"197":3,"198":1,"199":-1,"200":1,"201":-1,"202":1,"203":-1,"204":1,"205":-1,"206":-1,"207":4,"208":-1,"209":4,"210":3,"211":4,"212":3,"213":-4,"214":1,"215":-1,"216":1,"217":-1,"218":1,"219":-1,"220":1,"221":-1,"222":-1,"223":4,"224":4,"225":-1,"226":4,"227":3,"228":4,"229":-2,"232":-2,"236":2,"238":4,"239":2,"241":2,"242":2,"243":4,"244":-2,"245":-4,"246":2,"247":-2,"250":2,"254":-2,"258":4,"260":-2,"263":-4},"31c5c8764aa121067a9573a69ab288e6750417c7d696b90fc20240b79b9024d7":{"0":-2,"1":2,"2":-2,"3":2,"4":-2,"5":2,"6":-2,"7":2,"8":-2,"9":2,"10":-2,"11":-2,"12":-2,"13":2,"14":-2,"15":2,"16":-2,"17":2,"18":-2,"19":2,"20":-2,"21":2,"22":-2,"23":-2,"24":2,"37":2,"39":-2,"42":2,"57":2,"60":2,"67":2,"79":2,"80":2,"81":2,"87":-2,"89":2,"91":-2,"93":2,"95":-2,"98":2,"99":2,"100":-1,"101":-1,"102":1,"103":-1,"104":1,"105":-1,"106":2,"107":2,"108":1,"109":-1,"110":1,"111":-1,"112":1,"113":-1,"114":-2,"115":2,"116":-2,"129":2,"131":-2,"132":2,"133":2,"134":-1,"135":1,"136":2,"137":-1,"138":-1,"139":1,"140":-1,"141":1,"142":-1,"143":-1,"144":-1,"145":-1,"146":-1,"147":-1,"149":2,"151":2,"153":-2,"155":2,"157":-2,"159":-2,"162":2,"164":-1,"165":-1,"166":1,"167":-1,"168":1,"169":-1,"170":1,"171":2,"172":1,"173":-1,"174":1,"175":-1,"176":-1,"177":1,"178":2,"179":-2,"181":-2,"192":2,"194":-2,"196":-2,"197":2,"209":2,"211":2,"212":2,"213":-2,"224":2,"226":2,"228":-2,"230":2,"232":-2,"236":2,"237":2,"238":-2,"239":-2,"240":2,"241":-2,"245":2,"249":2,"250":2,"254":-2,"258":2,"260":-2,"263":-2},"6a4a480b3c58357bda046ecc8510ea5044b46bb79c563fc90c009f0aeba2ff7f":{"1":-1,"3":1,"5":-1,"7":1,"8":4,"9":4,"10":4,"11":4,"12":-2,"13":-3,"14":-2,"15":-1,"16":-2,"17":-3,"18":-2,"19":-1,"20":4,"21":4,"22":4,"23":4,"24":4,"26":-4,"28":-4,"37":4,"44":-4,"46":-4,"56":4,"57":4,"60":4,"78":4,"79":4,"80":4,"83":4,"84":-4,"85":-4,"86":1,"87":4,"88":1,"89":-4,"90":1,"91":-2,"92":1,"93":4,"94":-1,"95":-1,"96":-1,"97":-1,"98":1,"99":1,"100":4,"101":4,"102":4,"104":-4,"106":4,"108":-4,"114":-4,"115":-4,"116":2,"117":2,"127":4,"130":4,"132":4,"133":4,"142":4,"146":4,"147":4,"148":-4,"149":-4,"150":1,"151":-2,"152":1,"153":4,"154":1,"155":4,"156":1,"157":-4,"158":-1,"159":-1,"160":-1,"161":-1,"162":1,"163":1,"164":2,"165":4,"177":4,"178":4,"179":2,"180":2,"181":4,"192":4,"194":2,"195":4,"196":-1,"197":4,"198":2,"199":-2,"200":2,"201":-4,"202":2,"203":-2,"204":2,"205":-4,"206":-2,"207":4,"208":-2,"209":4,"210":4,"211":4,"212":4,"213":-1,"214":2,"215":-2,"216":2,"217":-2,"218":2,"219":-2,"220":2,"221":-2,"222":4,"223":-2,"224":4,"225":-2,"226":4,"227":4,"228":2,"234":-2,"235":-2,"238":2,"241":4,"242":4,"243":4,"247":-4,"248":-4,"252":-4,"253":-4,"256":-2,"257":-2,"258":4,"259":-4,"260":-4,"261":-4,"262":-4,"263":-4},"74e76fdcf9a857c5dad7e4ae5abe9734e761e01fe56e8e2470d95184f413d832":{"1":-1,"3":1,"5":-1,"7":1,"8":4,"9":4,"10":4,"11":4,"12":-2,"13":-3,"14":4,"15":-1,"16":-2,"17":-3,"18":4,"19":-1,"20":4,"21":4,"22":4,"23":4,"24":4,"26":-4,"28":-4,"37":4,"44":-4,"46":-4,"56":4,"57":4,"60":4,"78":4,"79":4,"80":4,"83":4,"84":-4,"85":-4,"86":1,"87":4,"88":1,"89":4,"90":1,"91":-2,"92":1,"93":-4,"94":-1,"95":-1,"96":-1,"97":-1,"98":1,"99":1,"100":4,"101":4,"102":4,"104":-4,"106":4,"108":-4,"114":-4,"115":-4,"116":2,"117":4,"120":4,"127":4,"130":4,"131":2,"132":4,"133":4,"142":4,"146":4,"147":4,"148":-4,"149":-4,"150":1,"151":-2,"152":1,"153":-4,"154":1,"155":4,"156":1,"157":4,"158":-1,"159":-1,"160":-1,"161":-1,"162":1,"163":1,"164":2,"165":-2,"172":4,"177":4,"178":4,"179":-4,"180":2,"181":4,"192":4,"194":2,"195":4,"196":-1,"197":4,"198":2,"199":-2,"200":2,"201":-4,"202":2,"203":-2,"204":2,"205":-4,"206":-2,"207":4,"208":-2,"209":4,"210":4,"211":4,"212":4,"213":-1,"214":2,"215":-2,"216":2,"217":-2,"218":2,"219":-2,"220":2,"221":-2,"222":4,"223":-2,"224":4,"225":-2,"226":4,"227":4,"228":2,"234":-2,"235":-2,"238":2,"241":4,"242":4,"247":-4,"248":-4,"252":-4,"253":-4,"256":-2,"257":-2,"259":-4,"260":-4,"261":-4,"262":-4,"263":-4},"c8861d07999a1e17b6e4f31abb3436e5a23a9462400a5d65b879bc2cda796468":{"0":-2,"1":-1,"2":4,"3":1,"4":-2,"5":-1,"6":4,"7":1,"8":4,"9":4,"10":4,"11":4,"13":-3,"15":-1,"17":-3,"19":-1,"20":4,"21":4,"22":4,"23":4,"24":4,"26":-4,"28":-4,"37":4,"44":-4,"46":-4,"56":4,"57":4,"60":4,"78":4,"79":4,"80":4,"83":4,"84":-4,"85":-4,"86":1,"87":4,"88":1,"89":4,"90":1,"91":-2,"92":1,"93":-4,"94":-1,"95":-1,"96":-1,"97":-1,"98":1,"99":1,"100":4,"101":4,"102":4,"104":-4,"106":4,"108":-4,"114":-4,"115":-4,"116":4,"117":4,"127":4,"130":2,"131":4,"132":4,"133":4,"136":4,"142":4,"146":2,"147":4,"148":-4,"149":-4,"150":1,"151":-2,"152":1,"153":-4,"154":1,"155":4,"156":1,"157":4,"158":-1,"159":-1,"160":-1,"161":-1,"162":1,"163":1,"164":2,"165":2,"177":4,"178":4,"179":2,"180":-2,"181":4,"188":4,"192":4,"194":-4,"195":4,"196":-1,"197":4,"198":2,"199":-2,"200":2,"201":-4,"202":2,"203":-2,"204":2,"205":-4,"206":-2,"207":4,"208":-2,"209":4,"210":4,"211":4,"212":4,"213":-1,"214":2,"215":-2,"216":2,"217":-2,"218":2,"219":-2,"220":2,"221":-2,"222":4,"223":-2,"224":4,"225":-2,"226":4,"227":4,"228":2,"234":-2,"235":-2,"238":2,"241":4,"242":4,"247":-4,"248":-4,"252":-4,"253":-4,"256":-2,"257":-2,"259":-4,"260":-4,"261":-4,"262":-4,"263":-4},"91e249b2a9d64015dbaf0df0a86d1fb9af063da2a07eaadf264aeea062597b95":{"1":-3,"5":-3,"8":4,"9":4,"10":4,"11":4,"12":-4,"13":-4,"14":-4,"15":-1,"16":-4,"17":-4,"18":-4,"19":-1,"20":4,"21":4,"22":4,"23":4,"24":4,"26":-4,"28":-4,"37":4,"44":-4,"46":-4,"57":4,"58":4,"60":4,"76":4,"79":4,"80":4,"83":4,"84":-4,"85":-4,"86":1,"87":4,"88":1,"89":-4,"90":1,"91":-1,"92":1,"93":4,"94":-1,"95":-1,"96":-1,"97":-1,"98":1,"99":1,"100":4,"101":4,"102":4,"104":-4,"106":4,"108":-4,"114":-4,"115":-4,"116":4,"117":4,"126":4,"130":4,"131":4,"132":3,"133":4,"145":4,"146":4,"148":-4,"149":-4,"150":1,"151":-1,"152":1,"153":4,"154":1,"155":4,"156":1,"157":-4,"158":-1,"159":-1,"160":-1,"161":-1,"162":1,"163":1,"164":3,"175":4,"178":4,"179":-4,"180":2,"181":4,"192":4,"194":2,"195":4,"197":4,"198":2,"199":-2,"200":2,"201":-4,"202":2,"203":-2,"204":2,"205":-4,"206":-2,"207":4,"208":-2,"209":4,"210":4,"211":4,"212":4,"214":2,"215":-2,"216":2,"217":-3,"218":2,"219":-2,"220":2,"221":-3,"222":4,"223":-2,"224":4,"225":-2,"226":4,"227":4,"228":2,"234":-2,"235":-2,"238":2,"241":4,"242":4,"243":4,"247":-4,"248":-4,"252":-4,"253":-4,"256":-2,"257":-2,"258":4,"259":-4,"260":-4,"261":-4,"262":-4,"263":-4},"36101eefbfac79ffc1b61f1f7892fe659fe1c541a964ab78e27c4a1030e636ea":{"1":-4,"3":-1,"5":-4,"7":-1,"8":4,"9":4,"10":4,"11":4,"12":-4,"13":-3,"14":4,"16":-4,"17":-3,"18":4,"20":4,"21":4,"22":4,"23":4,"24":4,"26":-4,"28":-4,"37":4,"44":-4,"46":-4,"57":4,"58":4,"60":4,"76":4,"79":4,"80":4,"83":4,"84":-4,"85":-4,"86":1,"87":4,"88":1,"89":4,"90":1,"91":-1,"92":1,"93":-4,"94":-1,"95":-1,"96":-1,"97":-1,"98":1,"99":1,"100":4,"101":4,"102":4,"104":-4,"106":4,"108":-4,"114":-4,"115":-4,"116":4,"117":3,"126":4,"130":4,"131":4,"132":4,"136":4,"145":4,"146":4,"147":-4,"148":-4,"149":-4,"150":1,"151":-1,"152":1,"153":-4,"154":1,"155":4,"156":1,"157":4,"158":-1,"159":-1,"160":-1,"161":-1,"162":1,"163":1,"164":4,"172":4,"175":4,"178":4,"179":-4,"180":2,"181":3,"192":4,"194":2,"195":4,"197":4,"198":2,"199":-2,"200":2,"201":-3,"202":2,"203":-2,"204":2,"205":-3,"206":-2,"207":4,"208":-2,"209":4,"210":4,"211":4,"212":4,"214":2,"215":-2,"216":2,"217":-4,"218":2,"219":-2,"220":2,"221":-4,"222":4,"223":-2,"224":4,"225":-2,"226":4,"227":4,"228":2,"234":-2,"235":-2,"238":2,"241":4,"242":4,"247":-4,"248":-4,"252":-4,"253":-4,"256":-2,"257":-2,"259":-4,"260":-4,"261":-4,"262":-4,"263":-4},"10f21c6e5f53cd3d6d4320533006e913c511d6be37577c2ffcef5e5a69e80bdb":{"1":-4,"2":4,"3":-1,"5":-4,"6":4,"7":-1,"8":4,"9":4,"10":4,"11":4,"12":-2,"13":-3,"14":-2,"16":-2,"17":-3,"18":-2,"20":4,"21":4,"22":4,"23":4,"24":4,"26":-4,"28":-4,"37":4,"44":-4,"46":-4,"57":4,"58":4,"60":4,"76":4,"79":4,"80":4,"83":4,"84":-4,"85":-4,"86":1,"87":4,"88":1,"89":4,"90":1,"91":-1,"92":1,"93":-4,"94":-1,"95":-1,"96":-1,"97":-1,"98":1,"99":1,"100":4,"101":4,"102":4,"104":-4,"106":4,"108":-4,"114":-4,"115":-4,"116":4,"117":3,"120":4,"126":4,"130":4,"131":4,"132":4,"133":4,"145":4,"146":4,"147":2,"148":-4,"149":-4,"150":1,"151":-1,"152":1,"153":-4,"154":1,"155":4,"156":1,"157":4,"158":-1,"159":-1,"160":-1,"161":-1,"162":1,"163":1,"164":4,"165":2,"175":4,"178":4,"180":2,"181":3,"188":4,"192":4,"194":2,"195":4,"197":4,"198":2,"199":-2,"200":2,"201":-3,"202":2,"203":-2,"204":2,"205":-3,"206":-2,"207":4,"208":-2,"209":4,"210":4,"211":4,"212":4,"214":2,"215":-2,"216":2,"217":-4,"218":2,"219":-2,"220":2,"221":-4,"222":4,"223":-2,"224":4,"225":-2,"226":4,"227":4,"228":2,"234":-2,"235":-2,"238":2,"241":4,"242":4,"247":-4,"248":-4,"252":-4,"253":-4,"256":-2,"257":-2,"259":-4,"260":-4,"261":-4,"262":-4,"263":-4},"54cbbf784d3bed13c29a326cab4b7ef445169aec052d1543175f847075d97eaa":{"0":-100,"1":-14,"2":100,"3":-14,"4":82,"5":-100,"6":100,"7":-14,"8":32,"9":-14,"10":32,"11":-14,"12":-14,"16":100,"24":100,"25":-14,"26":-100,"27":-11,"28":7,"29":-14,"30":-61,"31":-14,"32":-61,"33":-14,"37":100,"46":-14,"57":100,"60":100,"62":-7,"64":-7,"66":100,"68":-7,"70":-7,"72":-21,"74":-21,"79":100,"80":100,"84":-100,"85":100,"86":-36,"87":-50,"88":-36,"89":-50,"90":36,"91":36,"92":50,"93":-50,"94":-29,"95":-50,"96":-29,"97":-50,"98":57,"99":100,"100":100,"102":-39,"106":-36,"107":100,"108":-68,"114":-100,"115":-100,"116":-36,"117":-50,"118":-100,"119":100,"120":-36,"121":-50,"122":36,"123":36,"124":50,"125":-50,"126":-29,"127":-50,"128":-29,"129":-50,"130":100,"131":57,"132":-100,"134":100,"138":100,"139":-36,"140":-68,"146":-68,"147":-100,"150":-4,"152":-71,"154":-86,"155":-86,"156":100,"158":100,"160":-100,"162":-4,"163":-100,"164":-100,"165":18,"166":100,"167":18,"168":-18,"169":18,"170":-75,"171":100,"172":-75,"173":18,"174":-18,"175":18,"176":-18,"177":18,"178":96,"179":-18,"180":100,"181":18,"182":-100,"183":18,"184":-18,"185":18,"186":100,"187":-75,"188":-75,"189":18,"190":-18,"191":18,"192":-18,"193":18,"194":-18,"195":96,"196":18,"198":100,"200":100,"204":-25,"206":-14,"208":100,"210":100,"211":89,"212":-36,"213":-50,"214":-36,"215":-50,"216":-43,"217":-50,"218":36,"219":36,"220":50,"221":-50,"222":-43,"223":100,"224":-43,"225":100,"226":100,"227":100,"228":43,"229":100,"230":36,"231":100,"232":93,"233":93,"234":14,"235":-36,"236":36,"238":-43,"239":-100,"240":-50,"242":43,"243":43,"244":100,"245":93,"246":93,"247":14,"248":-36,"249":-43,"250":-50,"251":-100,"253":43,"254":-36,"255":-36,"256":-14,"257":100,"258":100,"259":-36,"260":100,"261":-36,"262":100,"263":7}}
CONTROL={"0a8328ade56e5d1e1088ce4146a2adbcc8053ef88752dca7ee3dee7716a24c64":[128,256,18,4,128,256,80,4,8,32,72,33,256,0,0,16,65,64,256,160,0,148,14,40,136,64,260,16,2,1,34,64,48,1,0,160,0,36,0,282,193,0,3,80,32,0,265,0,352,70,0,128,386,0,0,8,8,289,64,2,24,0,0,0,1,20,130,17,4,137,256,0,5,0,36,0,0,2,0,324,144,2,0,8],"62c2423373180d107d9e5ef23fb1710780eb14499b0cbc76cd9f155802ed0a9b":[128,256,130,32,16,256,8,4,72,33,80,4,256,8,96,0,65,132,304,148,0,2,0,8,24,64,260,16,2,64,160,1,34,1,32,2,17,36,256,19,0,192,0,192,0,320,4,0,0,128,265,2,386,137,0,8,32,324,0,16,136,0,0,0,36,0,18,0,1,0,0,0,5,0,65,0,266,0,0,289,144,70,14,56]}
PREPASS=0
if __name__=='__main__':
 controls()
 for t in range(3):full(t)
 x,_=first(2);y,_=next(it.islice(fields(2),9004%7200,None))
 ok=local(to(x),0,to(y),2);assert ok==2 and STATS['positive_control']==2 and not STATS['unresolved'],(ok,STATS)
 print('PASS: distinct-axis two integer 84-station controls; same-axis all 62 sources closed.')

```

## Complete replay output

```text
orientation 0 canonical rays 7200 per-first-type [(0, 3840), (1, 2880), (3, 480)]
orientation 1 canonical rays 7200 per-first-type [(0, 3840), (1, 2880), (3, 480)]
orientation 2 canonical rays 7200 per-first-type [(0, 3840), (1, 2880), (3, 480)]
PASS 0 census [((1, 3, 0), 4), ((1, 4, 0), 5), ((1, 6, 0), 2)] weighted [((1, 3, 0), 160), ((1, 4, 0), 60), ((1, 6, 0), 4)] stages [('entry', 2), ('integer_dual', 1), ('integer_row', 1), ('prepass_templates', 1)]
orbits 0 96 7200 11 rank2 [same-axis, shared-dark, passing] multiplicities unweighted [((1, 3, 0), 4), ((1, 4, 0), 5), ((1, 6, 0), 2)] weighted [((1, 3, 0), 160), ((1, 4, 0), 60), ((1, 6, 0), 4)]
PASS 1 census [((1, 3, 0), 17), ((1, 4, 0), 10), ((1, 6, 0), 2)] weighted [((1, 3, 0), 144), ((1, 4, 0), 38), ((1, 6, 0), 2)] stages [('entry', 12), ('integer_dual', 7), ('integer_row', 5), ('prepass_templates', 6)]
orbits 1 16 7200 29 rank2 [same-axis, shared-dark, passing] multiplicities unweighted [((1, 3, 0), 17), ((1, 4, 0), 10), ((1, 6, 0), 2)] weighted [((1, 3, 0), 144), ((1, 4, 0), 38), ((1, 6, 0), 2)]
PASS 2 census [((1, 3, 0), 16), ((1, 4, 0), 5), ((1, 6, 0), 1)] weighted [((1, 3, 0), 136), ((1, 4, 0), 27), ((1, 6, 0), 1)] stages [('entry', 14), ('integer_dual', 9), ('integer_row', 5), ('prepass_templates', 6)]
orbits 2 12 7200 22 rank2 [same-axis, shared-dark, passing] multiplicities unweighted [((1, 3, 0), 16), ((1, 4, 0), 5), ((1, 6, 0), 1)] weighted [((1, 3, 0), 136), ((1, 4, 0), 27), ((1, 6, 0), 1)]
PASS: distinct-axis two integer 84-station controls; same-axis all 62 sources closed.

```
