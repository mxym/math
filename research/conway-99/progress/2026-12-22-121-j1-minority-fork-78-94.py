"""
# The j=1 fork with two distinct minority crosses is impossible

Assumptions and notation are those of 869a1dbf: two equal-phase 121s at two edges of one triangle, disjoint dark cycles, j=1. Use 89ae58b9 (the two-gate saturation lemma) and 8a351e30 (single-wing matching, matched-edge extension and the signed projection at X). No rank or shell absence is used. No fields in an arbitrary graph are assumed to realize the station templates.

**Claim.** Neither core 78 nor its transpose 94 occurs. Thus every remaining j=1 case has a perfect matching between the three positive darks of C and the three positive darks of D, after orienting the majority sign as positive.

The C–D edges in 78 are 00,01,12,43,54. The only remaining C,D wing profiles from 869a1dbf are respectively (3,2,0,0), (2,2,0,1): in particular all three minority-sign C-pair witnesses are ordinary far stations and exactly two of the three minority D-pair witnesses are ordinary. The remaining D witness is an actual passive Y exception with two negative D neighbors and one positive D neighbor. We choose its omitted negative label explicitly; we never count this passive site as an extra far witness. The minority cross edges form a matching; the unique negative darks untouched by them are C3 and D5. Thus neither mark's ordinary negative witness can be an opposite dark, and every ordinary witness sees exactly two negative darks of its mark, no positive dark of that mark. An ordinary C witness may only see D5; an ordinary D witness may only see C3 (the opposite-sign joint quota is one and a height-two witness cannot touch a neutral station adjacent to a same-sign dark). In particular no C and D ordinary witnesses here coincide.

Exactly two C witnesses see D5, one per distinct empty matched Z gate; the remaining one sees neither D nor any other opposite dark, and uses both gates. Every pair of these witnesses has both its common neighbors already, one in the C cycle and one in D or Z. Consequently their X and Y parent pairs independently partition the six active signed seats (89ae58b9). Define W_C(a) using the two of C3,C4,C5 other than C(3+a). If the blind C witness is W_C(a), the two others are distinct common neighbors of C(3+a) and D5. Hence the X-parent pairs of C(3+a) and D5 must be disjoint. The two perfect matchings of the six X+ seats defined by the two marks' negative darks have no common edge. Each D pair is disjoint from exactly one C pair; this determines a uniquely from the two labeled matchings. At most one of the two ordinary D witnesses may touch C3: the two C witnesses that see D5 consume four of the total six far C−,D− joint incidences, and each D witness hitting C3 would cost two more.

**Complete parent chart.** Fix the C matching 01,23,45. Modulo the swaps within these pairs retain the six labeled D matchings (the absent-pair permutations), as in 8a351e30. Enumerate all three C witness pairs and both ordinary D witness pairs on X+: the C witness pairs form a perfect matching, and each ordinary witness pair contains exactly one X parent with the missing label of its own mark, by the four-parent rule in 2026-12-20-cost21-six-exceptional-dark-witnesses.md. All five pairs are distinct and different from the dark pairs, because each X pair already has the wing root as a common neighbor. For the two ordinary D witnesses, include the three possibilities of no C contact or one touching C3. The exceptional Y is Y(+,-) and has the two precise negative D neighbors indexed by the chosen omitted label. It is included as a Y atom only. On the twelve darks, six seats and five exterior witnesses require that every partial pair codegree is at most 2 minus adjacency, additionally accounting for the common root for two X seats. Enumerating just these necessary conditions yields 204 parent placements. The preliminary codegree graph omits edges not yet fixed; this can only weaken its rejection.

**First extension.** Subtract the six actual X+ atoms and the five exterior ordinary W from the 12-station ledger once. Split all remaining single or matched station columns by their incident X+ seats: one for a remaining X− seat; 1+x for an F station; one on Y_i or Z_k precisely when raw i or k, respectively, is positive. Maintain the physical old darkness, individual dark codegrees, raw gate profiles, at-most-one incidence of a dark pair on a private wing, the residual codegrees against each X+, and the three signed far projections as in 8a351e30. That note's two signed projection rows at each X seat change sign: the total y on F neighbors of an X+ seat equals *minus* the mismatch indicator of its Z neighbor; likewise r uses the Y mismatch. This follows by sign reversal of the exact A² signed-wing calculation at X− in that note and does not exchange the markings. There are no assumptions on opposite-sign incidence localization. For 196/204 placements, 50 integer prices give negative totals although every supported column has nonnegative price.

**Second extension.** For the eight remaining placements retain all five ordinary W as individual stations with their dark and X+ neighborhoods fixed. The three C witnesses share two distinct common neighbors pairwise, and cannot be adjacent. The two D witnesses cannot be adjacent either: each is an ordinary D pair witness, and the other itself touches a negative D dark. A C witness adjacent to D5 cannot touch any D witness, by the same rule for D. A D witness adjacent to C3 likewise cannot touch any C witness. Hence all uncertain W–W edges are between the single blind C witness and the two D witnesses, with at most four subsets (and fewer if a particular D witness sees C3). No assumption that the two D witnesses cannot both touch the blind C witness is needed. For each case add all 23-station codegrees and the signed far projection at the five W. For Y, the three C witnesses partition the six i=−1 seats and see no other Y. Their two empty matched (++ raw) passive Z gates each see two C witnesses, one of them the blind witness; that blind witness sees no further Z. The other two C witnesses can use other Z of opposite raw sign but no Z adjacent to a negative C dark. For a D witness its active Z seats have k=−1; on passive Y any contact with physical negative Y (raw i=+1) must be an empty matched (++ raw) gate. When the D witness is C-blind both its Y contacts are such gates. These are the ordinary witness rules for negative sign, from the same j=1 gate lemmas. Other possible incidences are not forbidden on the basis of an unknown extension.

The script tests each price against every surviving X/F single station and every allowed linked Y–Z station pair. Raw wings are paired only at matching ordered labels; the common-neighbor and adjacent-endpoint checks match 8a351e30. Its sole use of data from the old j=1 table is the explicitly stated template and the one profile certified there, not any relaxation outcome. Python integers are used throughout; no solver nor external file is required. The eight second-stage placements are numbered 7,34,36,43,61,113,139,161. Of their 32 edge subsets, 22 already overfill a codegree and the other ten are excluded by eight integral prices. Before this step, j=1 had eight cores/41 profiles; afterward only cores 107–112 with 39 profiles remain. This does not yet eliminate that family, the seven-type support or the full graph.
Independent complete standard-library replay passed the 204 true parent placements, 196 closed by fixed integer prices and all final 8×4 covered. Cores 78 and 94 are excluded, leaving six j1 cores/39 profiles.

"""
import itertools as I
from functools import lru_cache
from collections import Counter
import json
def model(j,eo=None):
 F=[]
 def poss(d,sg):return [2] if sg else ([abs(d)] if d else [0,2])
 for x,y,z in I.product((-1,0,1),repeat=3):
  for s,t in I.product((-1,0,1),repeat=2):
   if s*t or (s and not x==y==-s) or (t and not x==z==-t): continue
   l=-x-y-4*s;m=-x-z-4*t
   for a,b in I.product(poss(l,s),poss(m,t)):
    F.append((x,y,z,s,t,l,m,a,b))
 R=[]
 for typ,i,k in I.product(range(2),(-1,1),(-1,1)):
  # type0 Y_i; type1 R_{pi i}; s-dark at Y i, t-dark at R k
  l=(k-i)//2 if typ==0 else (i-k)//2
  for a in ([1,3] if l else [0,2]):R.append((typ,i,k,l,a))
 # Retain numbered coordinates for reproducibility; unused structural-shell rows are zero.
 n=len(F)+len(R);eq=[([0]*n,0) for _ in range(49)];le=[([0]*n,0) for _ in range(2)]
 for ind,(ax,ss,tt) in enumerate(I.product(range(2),(-1,1),(-1,1)),10):
  row=[0]*len(F)+[int((h,i,k)==(ax,ss,tt)) for h,i,k,L,a in R]
  eq[ind]=(row,j if ss!=tt else 6-j)
 return F,R,eq,le
@lru_cache(None)
def choose(sgn,n):return list(I.combinations(tuple(sgn),n))
def degrees(s,l,a):return [((a+l)//2,(a-l)//2)]
@lru_cache(None)
def masks(l,a,d):
 return [tuple(p+n) for p in choose(tuple(range(d,d+3)),(a+l)//2) for n in choose(tuple(range(d+3,d+6)),(a-l)//2)]

def exact(E,j,t,dual):
 F,R,eq,le=model(j,t)
 small=[[0]*12 for _ in range(12)]
 def link(i,k):small[i][k]=small[k][i]=1
 for off in (0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:link(off+i,off+3+k)
 assert all(sum(a)==2 for a in small) and sum(u*v for u,v in zip(small[0],small[1]))==1
 for i,k in E:link(i,6+k)
 assert all(small[i][k]==small[k][i] for i,k in I.product(range(12),repeat=2))
 cp={(i,k):2-small[i][k]-sum(a*b for a,b in zip(small[i],small[k])) for i,k in I.combinations(range(12),2)}
 if min(cp.values())<0:return 'core'
 fixed=[0]*(len(F)+len(R));a3=[]
 for h in range(12):
  sgn=1 if h%6<3 else -1;ct=6 if h<6 else 0;k=sum(small[h][ct:ct+3]);n=sum(small[h][ct+3:ct+6]);l=k-n
  v=(-sgn,-sgn,sgn-l,sgn,0,-2*sgn,l,2,k+n) if h<6 else (-sgn,sgn-l,-sgn,0,sgn,l,-2*sgn,k+n,2)
  assert v in F
  fixed[F.index(v)]+=1;a3.append(v[:3])
 args=[]
 def place(typ,u,v,cell):
  union=u+v
  if any(cp[tuple(sorted((h,k)))]==0 for h,k in I.combinations(union,2)):return
  if any(sum(small[i][k] for k in union)>1 for i in union):return # no two edges on same neighbor in row
  for sites,op in ((u,v),(v,u)):
   if not ('f'==typ and len(sites)==2 and (sites[0]%6<3)==(sites[1]%6<3)):continue
   sid=sites[0]%6<3
   if any(any(small[k][i] for i in range(sites[0]//6*6+(0 if sid else 3),sites[0]//6*6+(3 if sid else 6))) for k in op):return
  args.append((typ,cell,u,v))
 for i in range(6):
  for k in range(6):
   if (i<3)==(k<3):place('x',(i,),(k+6,),-1)
 for cell,(typ,i,k,l,a) in enumerate(R):
  active=i if typ==0 else k
  for dark in range((0 if active==1 else 3),(3 if active==1 else 6)):
   for pas in masks(l,a,6 if typ==0 else 0):
    place('y' if typ==0 else 'z',(dark,) if typ==0 else pas,pas if typ==0 else (dark+6,),len(F)+cell)
 for cell,(x,y,r,c,d,l,m,a,b) in enumerate(F):
  if c or d:continue
  for u in masks(l,a,0):
   for v in masks(m,b,6):place('f',u,v,cell)

 n=len(args);M=[];H=[];b=[];w=[]
 for rs,dst,rhs in [(eq,M,b),(le,H,w)]:
  for a,tgt in rs:
   dst.append([int(a[cell]) if cell>=0 else 0 for typ,cell,u,v in args]);rhs.append(int(tgt-sum(v*z for v,z in zip(a,fixed))))
 for h in range(12):
  for tt in 'xyz':
   M.append([int(ty==tt and h in u+v) for ty,cell,u,v in args]);b.append(2)
 for (h,k),need in cp.items():
  p=[int(h in u+v and k in u+v) for ty,cell,u,v in args];M.append(p);b.append(need)
  if need>=2:
   for tt in 'yz':
    v=[int(p[col] and arg[0]==tt) for col,arg in enumerate(args)]
    if any(v):H.append(v);w.append(1)
 for h in range(12):
  x,y,r=a3[h]
  for ax,tgt in enumerate((2*(y+r),2*x,2*x)):
   a=[0]*n
   for col,(tt,ce,u,v) in enumerate(args):
    if h not in u+v:continue
    if tt=='f':a[col]=2*F[ce][ax]
    if (tt,ax)==('z',1):a[col]=-R[ce-len(F)][1]
    if (tt,ax)==('y',2):a[col]=-R[ce-len(F)][2]
   M.append(a);b.append(tgt-2*sum(a3[k][ax]*small[h][k] for k in range(12)))
 for i,arg in enumerate(args):
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 return F,R,args,M,b,H,w

from collections import defaultdict
from itertools import *
P=range(3);sg6=range(6);Xs=range(6)
C=(3,12,48);univ=set(combinations(Xs,2))
def mm(v):return sum(1<<h for h in v)
def bit(v):return tuple(i for i in range(v.bit_length()) if v>>i&1)
def match(unused):
 if not unused:yield ();return
 i=unused[0]
 for j in unused[1:]:
  for rest in match([v for v in unused if v!=i and v!=j]):yield (mm((i,j)),)+rest
B={}
for D0 in match(list(Xs)):
 if set(C)&set(D0):continue
 for D in permutations(D0):
  key=tuple(next(j for j in P if D[j]&C[i]==0)for i in P);B.setdefault(key,D)
assert len(B)==6
def wpatterns(m,other,perfect):
 pat=[[]for a in P]
 for i in P:
  for e in univ:
   h=mm(e)
   if h in m+other or (h & m[i]).bit_count()!=1:continue
   pat[i].append(h)
 for w in product(*pat):
  if len(set(w))!=3:continue
  if perfect and len(set().union(*(set(bit(v)) for v in w)))<6:continue
  yield w
def parentsminus(E):
 # Ground six X+ slots seen by negative darks of both marks
 for _,D in B.items():
  for cw in wpatterns(C,D,True):
   # a is missing C label of the unique C-W which is D-blind.
   a=next(h for h in P if not C[h]&D[2])
   for special in P: # D negative missing label of its unique passive exceptional.
    gd=[i for i in P if i!=special]
    for dw in product(*[[h for h0 in univ if (h:=mm(h0)) not in C+D+cw and (h&D[i]).bit_count()==1]for i in gd]):
     if len(set(dw))<2:continue
     for k in (-1,0,1): # D-W k hits the C3 blind negative; at most one by U--=6.
      S=[0]*23
      def edge(i,j):S[i]|=1<<j;S[j]|=1<<i
      for off in (0,6):
       for i,j in permutations(P,2):edge(off+i,off+3+j)
      for i,j in E:edge(i,6+j)
      for h,m in list(enumerate(C,3))+list(enumerate(D,9))+list(enumerate(cw,18))+list(enumerate(dw,21)):
       for v in bit(m):edge(h,12+v)
      for i,j in permutations(P,2):edge(18+i,3+j)
      for i in P:
       if i!=a:edge(18+i,11)
      for idx,i in enumerate(gd):
       for j in P:
        if i!=j:edge(21+idx,9+j)
       if idx==k:edge(21+idx,3)
      if any((S[i]&S[j]).bit_count()+int(12<=i<j<18)+((S[i]>>j)&1)>2 for i,j in combinations(range(23),2)):continue
      yield D,cw,dw,a,special,k
E=((0,0),(0,1),(1,2),(4,3),(5,4));F,R,args,M,b,H,w=exact(E,1,0,None)
nx=sum(g=='x'for g,ce,u,v in args)
ids=list(range(10,18))+list(range(49,len(M)));M=[M[i]for i in ids];b=[b[i]for i in ids];H=H[2:-nx];w=w[2:-nx]
def sg(h):return 1 if h%6<3 else -1
def physical(p,cross,pr):
 D,CW,DW,a0,special,ks=p;deep=cross is not None
 S=[0]*(23 if deep else 18)
 def edge(i,j):S[i]|=1<<j;S[j]|=1<<i
 for off in(0,6):
  for i,j in permutations(P,2):edge(off+i,off+3+j)
 for h,k in E:edge(h,6+k)
 for h,mask in list(enumerate(C,3))+list(enumerate(D,9)):
  for v in bit(mask):edge(h,12+v)
 # Six negative X-ports and the five additional far stations represented by the witnesses.
 fi=[k for k,(g,ce,u,v)in enumerate(args)if g=='x'and u[0]>=3 and C[u[0]-3]&D[v[0]%3]]
 assert len(fi)==6
 picked=[]
 for i in P:
  u0=tuple(h+3 for h in P if h!=i);v0=(11,) if i!=a0 else ()
  h=next(h for h,(g,ce,u,v)in enumerate(args)if g=='f'and u==u0 and v==v0 and F[ce][:3]==(1,1,0 if v0 else -1))
  picked.append((h,CW[i]))
 for t,i in enumerate(h for h in P if h!=special):
  v0=tuple(9+h for h in P if h!=i);u0=(3,) if t==ks else ()
  h=next(h for h,(g,ce,u,v)in enumerate(args)if g=='f'and u==u0 and v==v0 and F[ce][:3]==(1,0 if u0 else -1,1))
  picked.append((h,DW[t]))
 fi+= [k for k,m in picked];oldw=[mm(args[k][2]+args[k][3])|(m<<12) for k,m in picked]
 used=set(C+D)|set(m for k,m in picked);wf={k for k,m in picked}
 def ca0(S,i,h):
  return 2-((S[i]>>h)&1)-(S[i]&S[h]).bit_count()-int(12<=h<18 and 12<=i<18)
 cap={(h,i):ca0(S,i,h)for i in range(18) for h in range(i)};assert min(cap.values())>=0
 if deep:
  for i,m in enumerate(oldw):
   for v in bit(m):edge(18+i,v)
  if ks in bit(cross):assert pr=='unreal';return
  for t in bit(cross):edge(18+a0,21+t)
 capfull={(h,i):ca0(S,i,h)for i in range(len(S))for h in range(i)}
 if min(capfull.values())<0:
  assert pr=='small';return
 assert isinstance(pr,list)
 rows=[];rhs=[]
 def add(k,r):rows.append(k);rhs.append(r)
 for i,row in enumerate(M):add(('O',i),b[i]-sum(row[k]for k in fi))
 xyz=[]
 for h in range(12):
  s=sg(h);d=sum(sg(k)for k in bit(S[h]&4095)if k//6!=h//6)
  xyz.append((-s,-s,s-d)if h<6 else(-s,s-d,-s))
 xyz.extend([(0,0,0)]*6);xyz.extend(F[args[k][1]][:3]for k,m in picked)
 for i in range(12,18):
  for g in 'xyzf':add(('t',i,g),(8-sum(m>>i&1 for m in oldw))if g=='f'else 1)
  for h in range(i):add(('p',i,h),cap[h,i]-sum((m>>i&1)*(m>>h&1)for m in oldw))
  for ax,wg in [(1,'z'),(2,'y')]:
   add(('projX',i,ax,wg),-sum(xyz[h][ax] for h in bit(S[i])if h<12)-sum(xyz[18+h][ax]for h,m in enumerate(oldw)if m>>i&1))
 if deep:
  for i in range(18,23):
   for t in 'xyzf':add(('t',i,t),8-(S[i]&4095).bit_count()-(S[i]>>18).bit_count() if t=='f'else(0 if t=='x'else 2))
   for h in range(i):add(('p',i,h),capfull[h,i])
   x,y,z=xyz[i]
   for ax,r0 in enumerate((2*(y+z),2*x,2*x)):add(('projW',i,ax),r0-2*sum(xyz[h][ax] for h in bit(S[i])))
 for wg,prof in zip('zy',((3,2,0,0),(2,2,0,1))):
  for c0 in range(4):add(('profile',wg,c0),prof[c0])
 eq=len(rows)
 for i,row in enumerate(H):add(('B',i),w[i]-sum(row[k]for k in fi))
 for k,(g,ce,u,v)in enumerate(args):
  if g=='x'and u[0]<3:add(('unit',k),1)
 assert all(0<=i<len(rows)and (i<eq or v>=0)for i,v in pr)
 assert sum(rhs[i]*v for i,v in pr)<0
 # Split stationary-column prices (function of the old atom alone) from incident-mask terms.
 old=[0]*len(args);terms=[]
 for i,v in pr:
  d=rows[i];ty=d[0]
  if ty=='O' or ty=='B': 
   rr=(M if ty=='O' else H)[d[1]]
   for k,a in enumerate(rr):old[k]+=v*a
  elif ty=='unit':old[d[1]]+=v
  elif ty=='profile':
   for k,(g,ce,u,u2)in enumerate(args):
    if g==d[1]:
     _,i0,k0,l,h=R[ce-len(F)]
     a=(i0==k0 and h==2 and d[2]==(0 if i0==1 else 1))or(i0!=k0 and h==3 and d[2]==(2 if l==1 else 3))
     old[k]+=v*a
  else:terms.append((d,v))
 def tight(mask):
  out=0
  for h,neighbors in enumerate(S):
   a=(mask&neighbors).bit_count()+(mask>>h&1)
   if a>2:return None
   if a==2:out|=1<<h
  return out
 banned=[0]*len(S)
 for (h,i),v in capfull.items():
  if v==0:banned[h]|=1<<i;banned[i]|=1<<h
 yz={'y':defaultdict(list),'z':defaultdict(list)}
 for k,(g,ce,u,v)in enumerate(args):
  raw=None
  if g=='x':
   if u[0]>=3:continue
   num=1
  elif g=='f':
   if k in wf:continue
   num=1+F[ce][0]
  else:
   _,i0,k0,l,h=R[ce-len(F)];raw=(i0,k0);num=int((i0 if g=='y' else k0)==1)
   if h==3 and not(g=='y' and l==-1 and tuple(t for t in v if t>=9)==tuple(9+j for j in P if j!=special)):continue
  for xp in combinations(range(6),num):
   mask=mm(xp)
   if g=='f'and num==2 and mask in used:continue
   mask=(mask<<12)|mm(u+v)
   opts=(0,)if not deep else range(32)
   for wm in opts:
    if deep:
     wC=wm&7;wD=(wm>>3)&3
     if g=='x'and wm:continue
     if g=='f' and (wC.bit_count()>1 or (wC and any(t>=3 for t in u))or(wD and any(t>=9 for t in v))):continue
     if g=='y':
      if wC.bit_count()!=int(i0==-1):continue
      if wD and any(t>=9 for t in v):continue
      if any((i0==1 or t!=ks)and not (i0==k0==1 and h==0) for t in bit(wD)):continue
     if g=='z':
      if k0==1:
       if i0==k0==1 and h==0:
        if wC.bit_count()!=2 or not ((wC>>a0)&1):continue
       elif wC:continue
      else:
       if wC>>a0&1 or(wC and any(t>=3 for t in u)):continue
      if wD and k0!=-1:continue
    m=mask|(wm<<18)
    if any(banned[h]&m for h in bit(m)):continue
    tm=tight(m)
    if tm is None:continue
    cost=old[k]
    for d,cf in terms:
     if not (m>>d[1]&1):continue
     key=d[0]
     if key=='p':cost+=cf*(m>>d[2]&1)
     elif key=='t':cost+=cf*(g==d[2])
     elif key=='projX':
      z0=F[ce][d[2]] if g=='f'else (int(raw[0]!=raw[1])if g==d[3]else 0);cost+=cf*z0
     elif key=='projW':
      ax=d[2];z0=2*F[ce][ax] if g=='f'else(-raw[0] if (g,ax)==('z',1)else(-raw[1]if(g,ax)==('y',2)else 0));cost+=cf*z0
    if g in 'xf':assert cost>=0
    else:yz[g][raw].append((cost,m,tm))
 for raw,YC in yz['y'].items():
  for a,m,t in YC:
   for d,n,r in yz['z'][raw]:
    if a+d<0:assert (m&n).bit_count()>1 or t&n or r&m
import base64,zlib
C1,C2=json.loads(zlib.decompress(base64.b85decode("c-o!4$+GM)vLpB}wT>_&o%6Rmt3~gtSN;EHMY;o^6zArv?#@ihqZ^|_B7Fql|Mg${KlaJ<e}4Wew@*KRy8p5I$?5!UpS=H+<&ReTeEo0xe2X8<cv<5E4G;AFK0ALq{*KT0{2luf{DD#S19czF9Iu!&{;u>n53l_~|64!hJe<?QJM%t8KZ~3P4`!UZ^-uG^`w2gdTt+;DACQ~Hx8!ri@shUi&_1R3%LgV8&dJ2($mXxHjI*^8Z?b~dTF*QvIAQBmN0UeU%ltZz8o$8?ew8i1bo=PPa*d0Y<0kCiZMZdYXZ!-~D}Mg$PxkA){Le`7Cx3X+b<N`v8!oZMCFXU_xSIYK_x@Z}(^d8J$o`dn%GJ+w-<#zZGwqj@IJ8flaS!$a^MmtKE#U{{;Ya(ldtA}aw~ca+&LZ<S>|a{iz;E5R&L7+BGY<CIH1oIai|QX{`!xKGC7pxw+`c{E=~uk$%hvtLebzajAFvlkTW7)4z2>Z7fscNktNUb&`KO)L-g5H8{SEP}TKY_`{5Jf_cCJtLqs3p^@v^?xU7qLu?!~Z1k1bOCeP@sOnVp;Guim#W-o9_(@^|f9*embhoaYSp)sGhs{N0<t|E^E*jkSMNN!Vf8-!jW*#zSX~`8AvSYFO*B0WFOh>tp$odxcoSF649j^>Ny3;r#cd*`E<d`>Sdk?R^mkyzV(QKBUW&&w?4|n>J_M#+=<q#DnENe|7`jwLhuR6tv!C4B~wDq8d3K+`F=cN!XuWMjYCQOSJGS_X@L;u-ZG0_9reJ?j=^@&5K88k>wUEJb&<*@u0{8?ccxRv8JQ3uY?=jGS82Kg(}!4DQsx2`)bA)>~)EU$|rV7-V2mRo$D?)UH@a~a8$MhjiaH*CXe<49XQ&%I&M_gdyfs{gAHpkpY@8T7mu`J^U#}*Y2#tXtsgpty<B6lAA5`CGYv0W`W<@-VwEj@?K&$x%rRf*hB=HzzR#X}6~@9+e6kgu-m%=VFx_^ycyM2PzNJ;Za$h5S_P$2=?BUiu(S+wdWf2Vz@1Ke<7{@F6(cW(Hb8K&^RwoU9j~6c9m$H|0e0<qUv+ko~X7|EyYv5K0=C;St{`tAX+Af2&Eh(Jdr*$}xy(lNFt;LT!d#%ys&qB}Qo88XYb{N}1TWbTh*8R6{gD|JZa3>huSh#!fUz;08X8|ylsQ#krp}>OC-K(A<#=gDhJJ0&|A9<{=wHemePshFZ@@s#rufM9nH6J4!XMgUW`^X$;v)6ZZBfo8NUkq0k<CR)ri~T(J$}YW!EiP+@EjHh?`);=yme<c_FXU!nc_XCRJIa6Iw!86;ZFkG+G`lIRZXYv@ZuXBqM%Ul9%J~6ded8`4<7?B8c3d;V2#1AsBkUi2jBuZ@!4bctV>;uZ{Ry)wo{E)nmQjfy(2cOs^6o`S%NwgKH{5l%ym@3=-aINSZ?R0v>lZQ`uD+Y#oD3!yF@c?1K4F4kpSQ7?lNPwvObhG_&n<8q75(I6WDPbp%+)chaZYD<du)2_Y5cam_TrTG(km^)oZ`&)%EOafce##F9BliF1LHyA!TiLzxbvT|t+>KHGkD!AEnap)!FcChVL4*l<L*0*D4yfT@3n@f20wl;yLfK$ZPWOflV`km#!HucuOj%-ZEk!q*j_U6#_i?f^~bd0z<AI<9=O=CO@42Wt&I;bezO_Q>R4JF6#PCres99!7Qe`DaN}i_t8A}+ymOmi9Pq5#!Y7<-8|SdEZJfgiv;8_)r!Ckq&R*K_v`4=YFdmCNWUzOfPlMg!!)M2?I##+ihUGPk{Jv_wo{o+7@7oR|mfx|}Ga_Q<8T*@%T~%0M+TTIzTi-!_{Ch-nf0lTKNv$-bu%ja)SAz+yVc7}{+l-`OhAo?6$tIElgp_V+PrAc+F^ra9gl)6p;fBA=skX(c$RaW_HUFH&kmp=8W2k6hq{26)gh$*ob(x_Ki$WVxVIu}C#DIN>^h0?FFHYvwId&i}cj<g&#FY+%0DDjoW<_>YGY{-TtALwV@c{2$!N(te(XlOYpx?1K;bgqxD<{PRXaB?lJM82xhzIuPPo{@jwx&1(M;#mgEJ`iF{Q<Gu{GMU;EC!!4kS9D)3WjXIKGOY+FUGAq*Lon`(t3<@olJ#S<g4c<#Mz)Y;NHLgtW`JhH5Q<I{*G1a4(@Dy_ngP;N6yt@FdG85<LTX&9zXx<=6zQmi!j5>`|aF&p(Ej%7Cs((qE04T$hEL78n%W1oPm2iMx4OF%{tD#$36*XkCi;JB#uKz66K%c&YQkF(PjUnO-z<Ne>Ubo^252%4R?Cs!i?SIf|EQj+^)PX{cC21)0E&e<~Ii4YDj3XkBkQ>5|l<yJC)(AM{+XhOeZ!Dp2Af;9+Z9)g_wzF_We;-LBEKkA+tiGG~%WVtg`G3H{Ldzo*RD(Ir#PyW5ofl{9<ytaHhv6MyVzlw_wt96I(jbp5s>>_lJXpP0p=#N>Gtw;F=oOw&9{!!<suj4b_hNun5g$5#+ogQaZj%sYXrmVXziBKx}jz*i9`WvoI{ThaWO*VT&F7MIF%peQamO#;w@56}uFE=v{w8c#P;6`vws)s(;VQ6f08rn%D#iI~iXxl6*Ub5f2npu}(J4WE!TDj`>|%`_hqSqzGX<?7u0l!47cSW4HgSmUdhUc1GsyyitiF5yK4&qn>G5krXZ(?_+XD1mt0!x3$PCvcK4_o{}Q@%VGK#HoND3F!ni5Mjf-Gx;A0%-Hdp4=P6@}ds*xTB#l<yP)*AoG@WW%f}M}l(lfly1TQTncsWA26JFP-Ci^E<?(V%o{481&96j61@&f)Nj`^Rz=0CIKR^b4mw$rgC_U&A70R=7~s*!GJ-~{4<0_Vd0HDXuqHQZUej^bH~Go3BG$mCVoHfW-{9aS@AuBvaBa3iZCo?Y%WYvg$G8QWt--f}!fWJU>w?ARs*QYF6ml-W=m@DzP&Bh8!PRc)#%*D~o_^59Neh0bM7uI5;0do_irx5O2w^4;E&c<xvSgYSuO<HQq1xgAbv+f0<%77j|fZl}`k3`KU6MYK*&RG8|igl3HG3Vjp4ZLh(Ii7HR3GEmKRBK~+Kc##h7WF&k>JFX&L)ZuKm6Ps)%e3kn(=6>-3z91*#NIu)}5nU&7qCgz2kIHKZGZCd^HBwHBI8|<AP>OtVd{k_^VQM_bzRU56@P!pGItgM$eu%74HX|Y0Klx!ik}Ds<+m16t#>k-9^TT+#6-L3_A}3QsT8J3R3P0-H<O=VJgb^<11kLec-k6gm;t{^MGl}ioC!QM`qisC2XpB!ec^MpPl*PSx7lwKAtWK~{=}P?zjw{V*+Y~I>W8yQS@2KUu(-|<!sD5@D^`#!uDe56PG*;%k-tBIAjWE=chB^)=f@&|1Oqy<-93%3=21&T7!fH@qwXwpmx$U0xh?BOv4Vv!mPJxAyW3eX+bDiOOyreDKvz}Cbvj*>48d@QKe&>!%SmrpN<7*c~3ICLnwiX2D5x661I;Q!@HXFMhaRX0??w>JXL$*~ek-Hub(8DZGnB};NClr~iy}?3bO>VQil-6dWT}FcYG|ZEokl0qK;e@;#hwN95)-7~ZBjlQDJX`f_<Fg&%b{;C!O|}m5V)-qyFE`Yv85{fx5>hwQMl(IfHPh>Dl(P)3>8LW{ZsE`#hI%4YIQBW7Lni2bjSlmS{>zDw(DYzJP*p0sR+(kAZG!O#LzZKVk=q^{Ow&8n(3s3JRDQ#Os%N9|vu=J*XZ$L=!IT<5l*!=Bmf~QBSG1&x*RiT95#WH<@o80YK&xu9W!IL{lo?A3MW20*D$S!;-;jX7U}hfhH61_B+t{$7ssX$#C+Y)=Fg&DPvZpyVmK)TmZb<1cs98x$9#gi}U|UgMJHKEuB#x58hbFe8*=*^jzR_;W1Ll=|=B&mCy3AqK8<wdtb3&!TO)Ctl*|QjTt!PG;6uk>H@G28WkAJh`UpAE|gI`!se{)MW)=g|CvzMG%*ns&Q2xlwPlg{ojDjF#)W<?Ae1wZ^A;v8md#)+3tq{J#{Tw~eoS=eCaeL7i5-H9-e^|$N?%NK#XTgUp_qL6J=VX)jRu+uWCEsToEDf%+wQX{yr6vAAQ7O>n#1hYqVf(3eDq*`PF!^U|JLM;fI#6pvZYKZBGpIM^v<QB2eBGMoZ*uerbSk;bTH=-#rMFHhYTR0JyDlDxqiL!{5(JAa9;!6JPt~Pb2{qDF}s1}D+gek1FgffJ%gX%uy^eVI9rY_ox#I*OAK3YE7J9QLb<P0V*_H98GwL~q}<3JWq83w9XAj3twMYGk_6zDWnRi?@cL%&Kx6_(+jwUo+cK&Fu@i2rWUB>%02pa>EhVRlwOP)WyrQt3LY)Q0Fig5mk8?<xYy-QKTYtN6SF7Z25&4~oN;P#x9^Dne402LQf-RfJKj?EgNh0sN_~3)!s;O<K9Pk*g0Iw^S|ax7ae`Nt9PcJjXK0PYnsRm-u0`@tXQeCm?66%&4@)Xpa3;W!5ak!ValndK(p0?NXW}6>ER$RP7e5UWFhJ^JRoy6|5?_RaNtoW+&6^WLX;-8-`zn^;rf~tiZB`saVSIHk&6cuHLa9G#|fKBddw2w30x%iXcb(ydr4fZicf(hof}0KE8s>r9Tz18$B>~0BQ~kf58Z>__r4_0hwdTuqUDU4ChAVo?#Ce!5uOH$lqpclY(txNa7kQY^)z<77(B4yv+1e07_#2K5V40k5W`%iyc*vs|mP<9fk}IEtL8MVwOi8mSIIr&#e|4wefN7xp<tO;7`M_qAvFDtqA<t7h#3HDq{#HGJ**-M^puiy@+HBxmINbjEPo{y*ZU$^;gvk`AWi)brjj}j?{)6LXWY)^{yljJ~P7^Kf(o5!i1eV5iGE(rEEzJmCQZMEvr_g{fDi~6$Q_hX;j_r*C%?lvUXiQix@CM7T!TZQA~hE%9sF~`qruJwl-gGeqpC3F6b1mj8;Ef^Ph@L1k!A0vU$-5UGe1JX5+*?SLG&W!G)OsUF<}+lbe0Q#}#G)hSDR@9~DL6<I{@rfXLc*qS2TL#LhJ0S4?<=)0pJ0WiDU=6F45QF&%I`pWjL&@(GXCcw-=+R_x#?8=myQ*a$7PaUa)$oji<NdAlEO=8{wakF)?yoW|!mx=9W|Cd_HUu@<&KGa;wQDTXR9g*gO!9EPx^7Svs82HrFSZ<<jOU%(F#ZW<7`lSnK$=2D3vh^qKbh8Mb|krg^T1!kaU6<oqxj7W4&LQ&K@&54jxz)KZ=dQzd13$drDDtJ}A-EJ#tDH&JMEyhZJDlPFHUaecV<I0xnj(A}?W`pTKWA#+Ui8=+!XYZRP?31zZQrVl$`5*Q1Zx;GA3w>G%K1D86Oh-j1RrWOtu<>O)tji+wG;pa^A62!J_D!5jNvyqd5+&E<0i2}7h&n|@yhU@z(WeBTE*8rhp{J<+c%3#eH<@e<1FzK8_Vt1|@uo(&Y5oH?MO|jF!!X!<pIkO4Yl-Jh13CS4koofMqYA-OUp0y|QB+wiV;mTpZCrt`-f<jcfjn~7kr63+fSd`L5uR&$)ljXNfKgABN*q;{IN+G}#U=c;F!d>o&*?=YZim;0!qy$T6ptOd6d$3xZWTAuc-M_L+jz5$gb?G+J^@!Hm=+)81c^BLu6-40T2ap%#@eI8n(bXv^2Cf@0|4HIR(Q$nBT%gc3e^!?KRxhmzbYd?u^B8aG+0OU!1h8Ys^!<hVt$>SZR7ymp5jA>pDAs@&&<w(eh>~kJRDuj24QWYJ#=>d63RBvtnO{xFqH5bU^m3Mc#Xk;x~aBUj%ut&<t~Rar(#Ex^AGH&5P-wNe)Fo>aXq7j>p9=yRXs1d#*tolHgg;tFnmRHS(X84+ei#*6V<DIEmZWctoqjpRL*uLMBR=+<_vTR1R*~zsKW=XTl^oy=fuTyBwImBSO(j%J9mNu>I)enpFByT!2_YfzkN{cN*PC#vtK?)*xM2-=YVfJb4kAUMB)8bxAH~bM(H{eOC2d?v|`--m@55o{lfip*7|E@TeipnMc3wdpq1o!u&np}nCi^dfDDA|!J9nXxmB;Gx|gMPn*sfH1G;KogQ=;Zb=!2*@B6*m$uPG?%lQPl@$~UONoc$rY#0x8BPG~rY@E_gbjl#d%Wm&BIu9NQPej6i1GfQ4jng4Y|I@!UI;V_1-3y~YcS`ugy_8`G_PQN|ecCU}XE?2)b#R&r;n~kp2CSD(BwDnUJzAXMJit!EoLa0AU&WpHrZ|J+r(!KEK<^K-3E$=sm7LdPhc{2bo!H|2^1(vPp+m?66MJH*>(ioSz87>2i?!Et8SD`A$aGWzFmdQwQjq{OgJUA`%9CBFcJM{Rz|=4>whGONw?1ADSl_)UYh`blM@3NJgA$)?iQp_wgSoYv&{U-~aCQT$%Cz{5i|_PLVhK2etIHSS+0OH7#{pIP#lmJa&i{DE#;S--W8=CF(FoxWPacIAI8?NoIxp5szj&f`b1PF(vk4(aIB6J7_nm>Sag12tdl>v4?>U)(ZR;0K(_1ht4K!g^5KRuxY>|Z0IuX#TROMntSfuVHZ_mPlZe^s5ITHn;$iDND7X=f5wG$&aX|j4UCo{3)t@7g<{j36y>IP`v_fkA&KS+_5=^eM>r+4hZJvr&vC?>#CWHfaEDCBLMIIq11;x@F$3y-xidP*GKx9r<I8gbi&$n73x_#|sN9@_zJBa1f3X~%1(#f&W&j;C-s5|Xy<c~P^m_>hy=cjRv{<ENawP)FUtN+(mLGikFxf_GS<IlxRgCDqiJzs0uj1TOkPUQ`Dfu9YU{N?|tF0^c+VkT_M?T;)}B<le`vwxl*u{EU;yjdok+6%-b4YRh%jBG(x)5I8KA?7<{pQ)jQpMqP5E8BVmTVbstMH=6hpaN}vGv(kyKR_H``bdoQ9uwVXQrxWdIUAiC>HvDKW{TXw%re6AJ7j_$`>_yK+z*8)<<3n3C?oU_A`lY$V37#x2oOR_Q^`bBj^+DU8f)RN@yAh4KL*?P*8G8^Ihh1+!B}S9`tVBKGv6IL(0GSNS+%vewQZqks8?I$6=|&jf#FwewQ*@AzH^d4#(5CpD(^bZiBhb1sxI{mQP2oMN9%j}X^wtFe4t9yVLcErC;5fkeQp>uAPEW*9)6wbYmx(m4C3d+iGkL=cqjJoyJ`YR6%{ZPdK%kz%*=_O1hZm2l$*}=H(fiNFwwcMZ#U(zT4bL8EvRoS<EBf8%?#Ep_&J90&n>ZZxlesC$!!>sQWvGSgx^*&$96->r{8$P4opW_8UAB(xe~_+ITa@ii#c<wEotan?gWbB)-Ch;H=3V(-Knc_ji-jn57^86_D%Fq>UCPj;_M4T!nG}MSh5m4}AEL4vfwWBGD$oQh_=}wmG(jPnKx_#cmn3O$NX*hqyoii6tRo5Q>0Ro}gbP%HUs33r&pQ7QPsmW;GnDuIbrV--5(aUKdjJYdvB(J+AV``{Ay8M8MR-95!ptTC9WQ4{NJlmR67grzoRdoc7m+BV;}EK9d&W-P`~w>>BBw~D$hT+5T*_F?%UMLm{tF>!0;k7HD(qDJgJHo|1pzzm0J4%KBVwQw*nFD#EGsYe1p!pymMWtCmM(~3DpmSLxqfNjY2D*&ZXXa`hz^EWW}QECNgb>Hi=Ue0aPT#!1upnhBYcXijQ<FuVk^)gspMybMMPW3OK1NHM8!^ogDYu!3#(;c<q@WoA&#oh2j6!ilOUnOvff3ilFd=cs&XZXi6YvB_51-|we`7hD`T{e;+Qa^$6CrfJ_=(3uXY;7N=Bo|=0CuNJT8JEi+JFXO^I?gHpF5JCE_juTVW{&E#+bz>@VCZV*CCd8D@=rl{f%N@&#WlXs-Ca@C~xaJwUB%cC}Uz%CC#OqSag(VY~sgn$ax%%8X9Y%Cm5+=$y)~&akUNGhmCULx|&aQDI;g*aZdy+W=tAppOgNkN|E_BjpLm0)lYc)rR(I7FLzOk<MVdBd{J~hg%V4z*wWI*Px0sP{!?!B;l^sfGK^HrIP63gOPPtp{j{IP}yEx46uvvSmF*uTg40u=tM+~cC{@kb6g>s!pNGWa8bgm%;|-uW;H{EO|4`Rgc0**>kX_4Qw2okEDR#GCZSsB=j^35$ad>$j8sO^l|eK*l7%z^b$<?Wi?+7X)}pqQiDf-LOi^@RGQ63DRJ>vGQ;#twz;%*dZe*1kD^a6LjRWSn6V-(;^w>JS@aS?7*=4LLMV#h{F4m8h!e3GZj8&hiLQf|jAYNS{M0ISe(YD5`D@$j`f-a)HGT~lEYIqgGzZ2oVgi~z-l`MivCXM7^@E9T6!qxDGK^5>cK%M}9liTD?f(cH`DYPe|L`1||iTEm#K6p7!je=;Az_~}U3ss<<lbXo425^4_)(*xF-W7w<qTZRW{Q;nV6c~NQ55Uq!1(qZ}{}{`)h$k6^_R>JlIx!_)=?yqgvm%}Lh_k2LibgLwo^{=$s8bx6tzV|6@DUD<FG`Tz*v6x>1Dz0<PDZ9-luu|n5Ss=me^88Q!Z@DPu%iBtXHLG0=JO(heRR|=8UoX7;;y#@Fl$!10tA5bWrC*gaBr?bz&{_8cv<^QAyrT;&iQtbjd%r*Q1N^v1>>009=6QED!Gb`l@zI7I##=C8;vN}nuuKC(+xY>{qN-iZv&#bKhDm`9L(Z+N7H%SuJd5qIn(6g9cR%`^_|stE{zrca8x0B)K$R{AD?)a{Q?mvb15Phiy&Y(pjAXWDD}3NAhB&GY%KIi8mW0+zJN`415AL7sUiL4VWmvUS+Geh>7k%^uzUgCG7o@jl~llBf!|cWz)^Y7u@WozL$!;h0zU80iR7|u@L)`ggYuwhCH9fyxvY<SOL~}S27?hY4%mP4hVm_|^RQkX7p`t}m)TzaQU`?B;#l^$q#hgd&?6~T-Pvm%<Sd})d!TKT{bw|%y+$#q-=xFFCcs$$B8x$Z=?DN0)h#B8V<^vGzL-}i@&yjFM|)h#nBrk?uQ^F`FyV)bR7Ca;lZ;4GVV%9`HPeHoEIe)b@A=k(u@b%7|GyKcFL1Oxn92bljdBUgB$X~MCkai3gA2?F0R@@l5PLF?2`WZW1n9>H4D!p+zMxbeu|7I;FX*Epdm*Nxd5zA0MMT}wm8q;x@KnbWCzgkkVtKt#kq-^&f)Kut(QZ#H6qv*h^dp#Oh7t)Y>4AzISN(~eD2nJ0$)`(xFhP{;5qrx=q&NLx;=qh$h{}V8Qi1Dw$>IxAObNTMfI=XZPaai*hAT0V$22$bwit>gg`(+K$-#b5J7RJSzEAj_DL4(`D_6#iVhV%Y5|g4RAR>(I?2jBm<z|DdTBeMG7msEE+;`L|oCo^J3}H?L7lHEv0o+>zrcAerw`tP#8M*$#JldS1Y>Km)x=2P7g~6g2E=u4B4O}6_5Z~&SBEF&WlDdXvpdh^RP=eao`IdpEWp!Zz0P~|c=sP9a@{aLXU9y&-ast`0L$U#kA;Q+9vl5AMN3+v0J;NC2HC7*koq86>SWsBYnIuopKAmI~u#b*F%(?jUU6Cv-Nyhn|SkEAD$&Hpn-02`bQbE-BZB$wd6;h|6En+`%{OpB%{uCzxMTjm{k=$A$?r=56dtGS5YFFH4=G(5iHAy~Nl~m-2s;P@q(xrD&@irHb@(-{oG5CvA!|6;*vM-CfKDR1vK^`^#sHo)&@UVM$`dnR!bY@&vmWq@(8VIm~=@7QCGnvNcR99Xk+q2cA<e6GAfy9Y+)F8ZLc7i&-rQQ^}lf7U8AU#1|li(%k{8NuDZdB((%|wug9zD823i!tS4epG;eDEfFl-C*M0k?DNoU1apgAUvQY7DaO@i7;u(e*KF@MD%YCPlrE95L}@9AmMBtVoLLx^RMBIKd>KAU@_S4ZO1O_jy}s5h2KaPvIqX>QMx7uAfy26O1=IZB3<4zK|?)lf^kv91sy__f!RO07p28f>`pv514LipeUpQhbYc(*40}cYBb^3xb$+l;+^&KzWPW+N$iYM!CMj4%VuU>AbwtiYyv~{PC$C3=_Pa_)s#41vt8B*C6Fu85EW9$sIB1AxW5-bJqegjwBV#Nr+2#@29w^BEk<b;73)rjF3##id=>4dr7%jb_9B4PTB?+}48_y_N3{h`q!R}bxbKECbmJB2cnP&J4pcpp16BbP?DgHPn&hN3VjPA9yHHOht(CmiifAmDeO^dSjK@Go37p{*hc0&OKusXfrd|>N|36|hHf6SBXri|g2gm{di7Gdo1Hvy0%lB$eNoRBZQTQsRyq{_R{FVADY)=WKz!<PdiG^C}Fh$`EuFkQ*e&u5Q#((7fGd&8U&mNT};S!kC{~`S63+uztU=zwdKiVt2ehrBYRp4AcOxS}$p4xn?^|6c8)ySo4fXAryS8HYc)mpid#;yKptVkDNrnfEt70LLLNp#_|+vp-%Zz`?tznoc#1W+!3swmmi@iG=#Nx=IOV}M7f3}BQWGtyh3?dB~kVc}rA*|RlLIz0h@(R^@EJdb7?J%#Hwad597XTCyakBB`BtH!b?bN)$%bk_;EW;qew&0=k*NnUF4yE!h>rU#h2u)#kN*aLk-9&JYUX}tATV~@WY{aMtY{;P-xRGPSa0nSGLTRJLgCuE|oT0yfvl#q%4t!(aiFfZwV2!Qs6Q2?K5deO&HZ8k#pu4w_^`s!xIJ5C%=b$SHxl*&>siyES&1wmV&Qz$DFEnshUkRda+AC&=uvOC8=WFX4kHQAy;5MTp6zyk9RLV!SPfdN|k;rD=Q@5VMO>}J$02?5h&2|}y$A7h(I3%t_t3a^*we!@mes+g((nTmBXpjif#8l{pbjW4SN9_)qDn}pz>Dy0>?d|6Somo5pgzB~F41DT~km094l`tIpd&}x`8Q7Gdu+7$<o;*?P?Md2_tsNkJI56$4gU;O|)PujhkN3jwGRu({+3dR#bGBp}$D+|k>I3Sil(>$zQ+sHa6RUB3AoNqA|O#)fqzEm2KhBr4VNlM?5yiD)^8~gu+{t7L1!M;~+MWEmE(4nUdg{bngwWab$eO5ml2k@p)XR#}7f(O0dhB$U-0F8pOsZnvhEiz(gPK!-4VoZ#fy+c(G?2|J-a+bIiH1)kk0a53Zkc$j67s)W;BRnLD9MQ|q*@-L%=<D=>nDF83g9G%nRM73Rfc!dvX0Wb0VgyL_R8w`tomowq*s1Wg8#QSqK9ADKS(pnGaEgeT7D!fahk<V0QYLC(PT+jwot+`x5p)@XXf>+P#|3plrj%-D6hiij&Io}U%`WOlhnCqULB558Sb-@&fp8s!^k!;dmB3sdfI+E3ZW+VjdMhN$f0h$85ees(9tbX0NK~C(qGOgJ=$1vj4B#z@wq$qLjS=z~5`Gy;qJ;|&H@(0yQ%R7n9Ssfvd|~Ci^t5Qqv*v^3ED%Cu6kbPZRXBuT(RxW`Gy;B00X)GGf3Z#OQVq&xz2GksIsu8`Q4t!_i2+c-SMV*qLNn0^Rb;}ymMXC(#BWY0TAuC~sx7B0(^+HT$JRlISjmlS<P3TE0JH*qTPv#apGx1j^ztlPO=qcvZ>CJnwrTAO&Y&&VL0S*tLwOx_)j$<G316BD$g?~TZic2d9jh+Pa4bi6J}^!v3yjW7G}{s+^Ba1=Cpa%Aki%4b-q?-%st1?m6c#O0)aycqgDH4ilND;|&(+26oI<Isq}JRNK8=r_2uiU#hV-21J+K%~_^k0w9+WPD*b0DclV1?YoUzao4<5k@W63A4CjS<{_>_N80V!RtJR6<fZh*^Jh^X)owXytz%F<abOYG1hueVsr!PRnQe-(9bSv_q4_HFWNhSXRRQh4WC5515f7udlU@y=@^3~t{w!h@}dGFmU~1^4Gk7H#38hy#gYJX(5wYXl%(p&6Bd2r?9^LTZ&xa#5LgfJ?^yW0r<mMG5rWS)6bO`NHi?q8sd?EnvuG0wTwGS60<YW41w+N0UUa3HcFKBQN^2LO!TPtG;%8!zue<^cxbB#ozYSY6pL_4J;1V9bxZ)@&rNE@hL1s&@HGDV0;!6QMUrMvhG6|T@p~4oq;k52N_UnkKcFr-V<{T@KoagtHj#}&O%_w0>sYb04a91CS^*ZGP#HxJ6+f+eS#QH<|DC|M9(G>B3b0nMI<xd+h17bbgM;)&Tw6<hzWuR+{0c?>w3S&l2H?sxr-NSS;JV2Drk6!iF<&Vncd7sdXwbR@)b5&st)n6+-wJ5ch=*b(E_B5OA;pev-zt*&`KA5McC$etJCo&HI2rFfzVqmGC*ggt6Cy}E`gk<%1DbCJVXJfN;wF9u2aP&9yVO@F2c@jefo$jqa&*t^K!M-I_JC?D@>ItzDp$0!1<gK)15Y<9;r~&I2yPLi*sRC`KZ@`b66a7<T+Ji$!T6;N+}s!vge>TyUq-yYJ&JOzrfoNK$P$cT-@zSSen`qCXJ{mAU4x5!iN`Of-C?Z2R7$*S|;QPoz^5UTkff-Hz5Jc!AUc~6?PsB{*nVM6q#jSDNLhZ;v6tXM~SFXx?S#N68Cbkq9s5`*c=BPsxy6F#vBYzhMk1q#T+>*PFGZC0e~h%?YXP_^PsDsJ@dJP6*=ll`IZrCSSbNN2+b&zey59(MwQyqsA3VTF(@KjBmjTulzsj*4w|$t8`COdy{cfASEX=OW5*z%gU~;8Y9#ao2Ibv3;v+86pcczODgXEjc!_xF@e*(n9j?Ko6l@Z#foo_iP<4}V4f3M+`zTq}`B%V3)vH1{cK+K&?hl_Ju>kskqOP%K>D<8}Qn#AFg1}h<SJxG=Yh2Vcwu==>cl4peXR>f3x&4{Oqp@6B#Q)p{FR6bU2SfvY=>wS05FS_orK}{V@cLacOTBFatAhIx*ms8<n();9x73xDN@SW|)bJ(jyjTZY+=Gi>ynrOm((w02ZY96)imFputFWDGG^qJcMZffSv5Mt4r?431e@*y2#`bn`da{uwNS?i_SiJHltS3V6c68AS;7_@&0G@Z#w>&FbM#?*%dko73%1)C{P<Zno{~`WzN$vfCv}3PU<iD`p3v0yTc1@6O5&%nocL@qgJYI<)raNPvrTO$lYKoy-Fo*)$XQO^WBl-seAnPZPy3sP2>=`UVx+euS^BuL(udYjF5DyF6gA}u4_{M&1G$s#0u+z$hDnPxUC6D2IR-0h4bY;;ZZ-Za!>3Sz>JMySg8IHJ{gX>OliW3qW)mkQ7vKbOBr_D#P7DHDy0@O1<iEUZHa^2Wc!E*wlZQ%@0JD?duancCmG>^rNS-Qb^p*TB2@h;{I9HURCRRCTYfRC!N88WubuC?tlx15)V9x?cY^P;t>7FN}~y`i|&T3VwW9@qR9+26&6Eo)7SIPKab&(gYG3b_oipgXd<Lx^ign7D~;L|i}EEmdSfwiiZXf3~Yqq!@#))CbKjGF$jqy;8&%Wj$0B!d*DKf0Et8BdK(FGeV(r5l1|C5>>3;Nfwmr!nrIua-Vx>#Meaq_Sj+wawNXP$tsd2>2@0gj7={DddSvFcLXon`*ko59W=45w+J~?7U42v<sJI&vR{*mk7pO$bT!{PA~>HWNmZ?Q*AeOU&LB^B2)PJ_7e|?4E2Ej0?nn&Ei;T~b4r_=C9h=)#PyuG=;MLV!fFa8bKPMR2Y&i`3ZP-Q#EXJV}9+B;7+*c(*xP3TDT-@wGty>Aa!==!dj(_2hCk2ihY;kArmdKd_es-ZDHiES$YbpJjVYL)0`v|4~fRf{>XOK%+a`=*ChBKN4h;eIrOTG^xC<%%QbcaZWE840vJtAEgU$z1UCvhb}VkT-Jg+sX#Y1;su%fi<8@QWfbch&fZD*W{yaOMXqTTn-%!K@;=$Xs%Mg{5CIOINUZO{5AGg9dWEl~>vSywvNbN}__(BC1ON9UN(_RCMARdwQxXcNt7KYnnWfUefB+=AKYxotX6Kl7y&E8_U#%2L#7x;N~%KgWwVBtyd`%YGU@URx<)jF2m3iq_6~$Auv=*={!HCe9=3oTMxC@Tvf0gish<iLx``e39QAQvo4J!7zg1QOp3-}4u*7HT7D?fGO(kdUni)WjmkO@$`zWCs%9n42y<q(DHp6rrqn~DG7%Zfz5WbK>-N@oXs{sx$6J(be%cUBil{_~d)=blnkzAOO>-~-<uFPKh5zK_%TC)7M&?Sru1b2cl=kdRP^JxOzrZ@;t{bxDL4E_nxDH#=srZb@ExtlJ>>3$S-*W7a<d`O<Ts`(|msIy-R4gQtgHZQlT-s-;SEw}EI5-FRJWjQI0zQoBx>A3Hpegup@zuTmnGo^U{1loWiMJP}$zmnb{KQIqk&>m>T1nm+)PR_`<;PB*J<%VH@n=`8)H&;+hirG?L1?S`e;5Nn;M^qo(E%Ql2sk1<zM91;LzeBGJ`;VibYm7FVE;5^g+LEv&rKF>5ZCejqgmY{vs0NT6VEYBLwV<~uC={@9aWs;i|}|4@N9f<W2n&vt)iw+Tthh-x;+6ND9m{@*8Y+H{;0T-8NHCohp<CJpf%q!DzfOUT+|^U6;2wGipEB6flgSi6r($syC!@GZZ?aXnPQpevbQ^8GG2F7QJ4ZZWxk<8S-8idnnW)1C`^V^W)2Jnb2Q<q(HMlVDMwI@hj1H(v>PT$#>acDG2-&qq_TKfN2T8N*+38rG=3+cz*QblW*n5v28G!WwGAq$4UXlSP!4>CVWH=FY^Yy#pJNf2xdF?(?J4?F34%w<F(Ax}VOrZ`kmQ_1EZ=N6X@(>pt(S_No@p-BCv$*oB=*4Uc8QZr8SNuUSue;!>NyX{94X0Ya(SysD%faPd4Mh%Y)Yq1R0oY^!hj}=rNYBgG?9`Hj{1H2GG`+%CQk*uv`Y8qRLJ->r*$w`btJ90Al7z^dIivMO?x35#>s;0<nU=1y{YxGdSTNVdM0$nAn7t1!_%&JLfR}IJK|kK0}(}XZNlbWo&=r^g&CIJ@G*U<i9aMX70O##GznrD9OcQ{8$`qoLMYz98qZ@v5-Ox4Ls4OIUZ{h)CW>tk%`Idyon4$rnCQK~%5JBGqQ-e@l#vXM-ZAlxbqRC?00kcqLxu`=lg-ML1TNa6z(W*9%f(gU5yDx%L0kt#wGd<mV41l@2@O%HvP2!!ip86`eTZsuy~H7=4tQ-Y9+?O!gF*og#e$6@6)$%Neiq1)PBFpG4b{<t^VzqP>NM2<iU!8fS;(4w&IoWpqo!x7{pTbL1{1bM<>au!wn-(!HHYHyHd!Gy5i=GU4rb{@77Y=j>_W8g7ZD;DxXA8Ft-oUyk&bq<F&1Y##iWp;Ss_^r49fZ+2VTl$<C!KcwkvEiX!eFE8EbNONQV9+g^9iURs<|tlnq0h+4XH0MGi?aq?^ZP_U@-NmAzgu^6kJ^hL}~uMe3a{LY!G%L%sNG79XaN`Zq;llDKZwI5gLJ8)As(fZ`p<ab-8ASHZ+&9yN5NR?Wm^$k`-ogQKcn<kJ5Yz4cC68@rsm&OW*=i7dnFHh9+1Ak)OMW_N%*fniiKn)cy?WQuzwaWP<RjS*{n;Nsi{Z>Lj9k}SQ%M9~rIIOI@?(@)0%0%%il#EX%Lr3`}U&hc1MGn*PaFO7yu02rD=O4UoDZ7v*Va-3l0EU^$Y4FI!xKUDn(?#v5VIP4ry+ekPy-gYlmqPM;S5hFpQvuxSf05T2(=o&bQxZ6k3-9CF!j9gWzoc)5Ihjh@$?mK&Q+zA16Ta#yY`b2|`qTDspH&-b$1hVG@&QSfau%ux5wM1a_XtzRHN+UFSdwF$@MwtS9Wfb27lLdXHPhT~OLk_0PNpBWqqn#ZC`RRTbjg95YlIvgvvqrS(<%cqt)Ft=1u!30wU+tK%1cB$B`Q*?cJ$?H&H2`=oJdFSzR*Jx3ql$>KmsI8)%W+*>nVHIJII9+H()je_*zoEDy$OPMK*WNjdI;vAlW)rd$qa8sSxA!~5uwFN0zBH$XN%U{ac^l2w5P`Y4*&pt1!VcCT(0Ot9KC_cg2&N3;#6Tc(E|=>gJT8yY}6In{<}loq1Q|Z*%2x(l}z)r3boo=sPwzr8<n#LW?NDm+F=5512w>lfgFhF=zyzNzxaVtfLS`-ta&HieD6QneZpH=3k?vjlQe*2J<f;q3QQR^>AhmoA<lpL&+BTs89@DBpG~uJ><w-OFa-?jjuERuRG%v$*T>-mrxmhp%-_Z+it%eJchn8KLr!kxvFlxlq;42<;0zm#MkxL95|;~_Mc&SELe5v*zd+U9!fx1Ua;-_li@y3G_ol9uID~8edvHDhFT|Nkz{3;O!cnzKsrAz&`$C)`fM}1w1AKWuEmGs;ff*WL$0;rZ3N8(48bh%6j)ofZ)uZY&j!Wc=9b&67@%%j3R!D<Noed*bJa4Hx5+=Y5yV$Ea)sj%ty!B_6d|N`AwF05ubZ{6+vp{i)T(_tR3xN+mPH@ZzFd{zN2hQWOV{!mK<meUQLmaiwhnGIE+)HaNT7}^;XYt$_0eoZW_wX7nZ|JS1su7j*ofqHA<xk#!)cYc@=jTfp;ukb+A-gNb9xKPQyIe#cvO8KpuU=Y2=7tp4+(8x?ci;%Nc{_r<U_HvJkEY<@*yb?(y<ULZy7l`V`F9OX9ndv7NnsmG3ws5^dpYPnaY_%*qqx9|20D%-wn2RspJEzAOf#hRkQClYt1kMfwwt<c>aqQ680*&_BSRO4FaCFOO7%TwkTu+Y&KE4d^9A3^OaGVv`h96J87IL087G)OjPp5TB|oQsmOw#xx1Tj*YODQ6k*D{t%<p?z=K5$b1(wfypx?7{dF5!6=JpXg@9QO)i$#J`6i=i~B197BbDrkak5xVK*<q=gM_V70xG^{pTFDMaB-tw}6TT0VbPd>1;g}=l*C+v^0+`8=Mfkx<dSA3xzJSMk>zgSX|7PFpF^2nlWo#&<4PZLDD2ySlezpc~b374+39sBM^J7ig)&K>PWX*0TCH-yBW>K!nRhtsuN(1pO(h#E-CO$YX0t_FMG#{9ALe91JHBD0k6gW(CV)f78mM%54=Wj!|azCW^Oids@-S3lQ%XUg;6Sop-h)|$W<Z6goE0MvUo{I8Y4nO#k?KJ3|Q4Gu?F6G~`x?gdYzV_+|<0TW{v(jZHG5aiXs`eb)nXqFMy0tlRi*uu)(QasX1-|e(=+mZ}CiJ3TCYZ*wlH+}cdMNgs4T>vhoI`B5god%h8sCjcrQRf|oP<-P@1hE3ksazXM1Hf5CCYSM^O__vWPb(<w}%=wtyN%Aa(d0n#(hJBk<*i@g&t2%Cz8u(0hjyi2g7Q8i7Dw1t-HsR-z?O$6#sDq>A4o>Dafb<^f8?R`SfeAiN8el!F=WPnz|i53|jBOQG)|B>nE@&n(%w4Zf9mdFJB7o_G9Aq{GGTh>FFvfWb@YO)Pg8~==!&h`(S+1+18i0ee(9DHO+aPGC}n<*!MZlm$E3dJOtalXZPX`-kI%%diOQazB~+#$<Vwp&Gq(QJE<iSbB6U`d{4FrS@sOg2>>B!L+Ify_!<zxq)bc_BsjAIbA%1&^W2oE+K_(#ob_wkl8=~DK|$yAj$3!>Z>?phu^-WK-#v6(w;l@<ib)lj<QeskR@{ZFKHpH_^&eYA9EU`5@4qYtC{7m6>s6D{9xMiin7J~7$k>@i6%M;S#_@LyluhnWh#{f<XaKwO_PdfEm<)w2##R|sP=I4{D!0Zwf!k1p_yXrUajX+{<w<QQra(hf1{U9kc-^QE?43KLAAj*(cK0qskISvUS9X1#C|TXtp|?!l%6%^(Sd@v`d8!*}=MK%@FcuVUHDO*X#+{GLs<?4DVV9sCo;&1JZRWz=Y?8BsSYM@3kPF+fVTc|gm7h-v*O>ZqvJx+9=Zg0Ew}mNxO~0W7F3Qj#lA-BJgCE8leWC`4$R*7O)L5o{YX@0hc3EGAQbV1!X*~3pWz^Yqn~&CHCr#_Jv%c5Bm{M&i09RC#wXNS`Ls@0##cX(J3{hq#+&E-*u!xKUHE(>@kmTSgReVg6-`f)<xM+k)i8M6gr+S@gW)i25Xvan1Ca1|ZqwNaQ<!|?)1UJutYl6#&6s$2|;5b<J9m%kQX@X@!I-?#VRe?K=(V(;^TZ%M0^<ObT1kQ{F8bbmKutR+v_Jx4~sJ7qw$YN%^dS*of1b_jk&lmv4M7D&MM21AnC)$(sW;?;-W~zHRD1~#~XiyXlFc_#W2<amqX|D{NfG+kB4`K$^L=nON+kl`j-w=)z7Nq~A<OCZmLJeRz%1h0Mfo4^zVQ<V<Q$#=!9l{IPj$&PnMK#9%O!YZWb8_1fY`{HBuoD|RhTX@_*EQVh0?mc>ytEzeC+;G&Sk4Is9|z5q_rAgJQliM*j`&q(D+FmFWZ^mB^9pJ>66d;mi;6HnX9EcYkKCWRKVsY-mx^>TR+VB?T{*(%#)#j>p!wn?iMYlj;<xY>{iGzRh<^TIiZFkc-@CG|Dwzuc^NLa{Hef~Ix$bx)(Xr-Vy`lP>OmUznLp#FG<}CoN2<bx3pYTpiH>qSXAKBV=Z!e1q=Qa<?EMqn~!hgTl;#p0AJI0T^xJeK*?tX<d0zx~;kGV3!Abum?Nf;Re*PaO6Jj7PbjO_}6WEsg94zAGJ6VH#(u`gv~20VW#BTLp{pqls?8uaDVpv)dsC9Nv6KNW){9_uY&e2a>u4#u2-k6lU?i%XO_Kmup!qA=Kix}~J6Jl{Ao=&MRn?l*}OX%&D1X!l(40?oH>{kNW!(?yh#3@~q3iNW9$cj`{IPAVeR|3fWxFr^a%02uxwyUkp#iJ)2tz2yW>I5DPEFRChydP(VJ)~`kz=TNf+qyZyOm@bveJFg8AdAR{>&Wz0&dTjGmL}I)sRZ0S9JT#=b8oKNI788a*5wkp0L4s{?!J4HGOa+DNRYkf9D5IsvkhMFVnbqe<b7fL5xKd!ILtf@fbU|hFqvShKdEOanY;Sb6HXg$qpz{5eQKMxurL9GS)aKidT_rWj0?*&c2_|KE3{F7FyZ_Ej;MfGR^^ME}q1ZSQnKULLYMJiR;9+u_`v2e`Q2UpIfJh`|qAM0@CxVtE(+H$x*?d-IxJ0Uf%mm9<!DTA_#Y)Ki?Nbd-we+8n3rKKb<*t#Vk{QKZ5P6b$0QM+*?-;L8Uq<d})aH+t<X5A6#QMB~?d03rZ^UWoKWX&ZtNH}@ZZJ2*??nB(5cnlgUXhx}wWrbgz6()ZouIFp-kiBpq{seCV^VjBEGDbZ{*Vk<&ky#zy$#S*8T+=3sfU~G*W$dP|1oD57RNYlUQ|s2p&-%<dy(6n?no-rcm5mqzphCEtsN4&-Ya~|H%hkgTAKPcG`Ch=f0<BXU8>#6s@PR<6x*^Y@676`ivPrxX||_cW5#5hM|8zCfSZNDw&IF%h75B-CVg>2J;KzR^l{H&uf38v`FbKl^0U9mzJdG1XO|JB>WrY;C6~z{`N>!)nNYD5=rPoIf8CEI;+Yr|>QYPLi@dM^?|wAOa<3;6{YTYc8?nS{l0dL9S}VO~|5kwdT|Jbe+W<l)5y<y&VJsR0w@&2Ix)fE^!0a4RpFwg!^l5yfbMG!WEQw;813`0o1Bz1PL_!L<u|W`+LXxtZUZ&v(J}nqR>;*N*Oy)!B2v#en<HTh;0)0~yG6t@I5F;daWlAtnftflq7)}&!NRJko4?rEBkTpRNpb$P>&<!1n#mXouEe>CPLx!tbqL?3XDmfU~Q7Q9~NSaTb!U(}%O;QA?cOXv|emD=+I{Wnw5FyA-fMv%8bahO{I;%IvEgI!!53Q~w_!OpnRC2R?#0PUf;;Dwt<1D>J_pyW-o|0%`{SzPJN#W3ZwoHmyo}#!iSFDxpp>UFXQOH{^0IE`z3y5GUZg?$J13ZfKxp>6;c*5awLBvH`E`<THYNmHC+m#Feuz8S8J9xea+6Pf$J~T=5T^Yz*S97UUd@L-QBC<S@@uZ_Fngvfn8lKDZAsc{q7M|D%d<#cz6k>4^UY;Un=Fs)h|II0D`p_4<Y$nlf=be#ccb0nZs&Y;ZzQ8FvN0X(RE^b+wbUy)MbW+&_z#}<0EO9jOU`oG}EXo4c3eYRZwXDyBH6{*+g?g<|3=;^}7Jk}iN<{_ZB8_r{zP1CWT@X6@w1UaTYXM5Og1{AG>_Cn5LPeFSsY(HccbUscc+m)p<rBx2D7ll<#s)&;q7j*gF+)MbeurTMbY#D<kh+_MG6^?xC>+GO&KoI%de%6?edm3gF?`8qA*OO}df<EA2E*hA67-D32!h5bNexXWYl}g2=PY*slMf1>q>U1alrbx*87*%D76p%ibk?Q8Vw{nIy_#IyiA=QIBz}bvEYJwPk}NqtR1q&ljT4yybj{)dU*H0kGQ3NwSlhI*(Nw!EFA4`)gvV1NPEnCEqy~F&LW<ZGfi+emU7eN;hKQkio;f5Sno*erx=I|&9bTNpX2T34pNq@J6t2Lr)sv>WH&vFGMrn5HXqBpgZF4CuYoWGWDQj{pckW_x&~7(1v4+VWvkpzh+fy(RlV75tB?xQf*kY(Na;$*2u@eWvT`mWwDm9j1+-g-$T|#W&V)Np4WPFQH8W7j6L%pkzcR1^#4pIh9{wn=<0zJfjbq=SXE&*UzaJJc9m!1_9=+7qV8XiS@Y5#uZBI@L@rpsD}47#y#XCh3x*jHsdjH1RF+SKJrk^rpZO4MsM{T)t^2c4ic`dg4@YPi$s{a32iw~IS%azUEETrR^IPdm{kt0gy8L$*uX7)cIkT+PIaA2d6K>b<UZF$0y|11lFZYS$65u-qTL0ycaM(-^F(?FPp}w<5v$pVoo>$~xRC%A+k;e`a=OVs|vI!)}kE@$pA@u0DW=YR;ijj3E4rw5`6-JN2e*1E)9QS0OLIjk+H8pB3VNHze#)JVE;YtN(IQvE^c5WphOluFvMhQ_O|tm96~p(|A)g<VvfH1NVjlUbO4?KfztgBLNi_?oUG5-ijsyRjAeR+u}gwp?H}GnsSk@IJs2>`%HciBO@xQ?^r8NjiY{}1mo~m6$7(zSh!Fv6$oy&sR`He&IhN`4AO$22+eW1p$RB%5W8W8@<twjcyW-!X=1NC&{}kRHA!O6dmdWE1d8)&5GaanNhi5=Y8Fky!XJo(LgV>NNuaprU=|uLrDDg4h88G4F_ZIbhDNFA%ngy%#m4d<oDMFbPh<3x$+kBFW1xHl|GXIUd*oBuC27?99GrzPRZ~>-W1{Scdk?>I0-oDOv72wAHI}Jt<@x5nkTsXCDlO=*2HGI4JV=AIMA5&4Bl|_@lC;ChNM&oKQTRj|QOuv4DpP7=xZR22Q(eeAFq{!hr6zP14Yiw)He%(7n%`Jis+A>5M16+|&j<z$pq80%8b{z%a#0&@?nyVtU!JPn2{}acim*DAYvO_v1D-jh?t${<Qv+1|6RZqsI!U%pe40sKsWj`zKBda#Sultv8t3CK@-PK~Gm0WbS0-tWz@YxgSITynEP$Wy0082AIqq8u!Ua-4E_KJ86$ky!#`$WH*i^V-x6V3WDk>LlSUKmbH8D&3M_L9r;82?;aMB4qCDHtt*1fKt-F%i<2}PKQLMFDV2N{)?ozVtvm`jJM=6V4?7JwhMbkNcH7bbym2Kw&>j;bJ3P+Mk!$bwnS&ro7YJDKKG^Jg$=@&8=gg+d$)bO;OTD=c`z6fnzc#cQ5uo*x0Y_2`w@J0#HD@dq8I{DuJEUnGM-H)?x`)t=u%Nr3r2dKmd%440PGS7i&8^&;YG>#J#@SyUHcujwAxjttAc_QcOnHK>uXvV@(TuTH?TT79uGQOn2(CnzxINn;eL8`c}+Th{znlvhSX5#KDV1fder{pLz!Y@0PJl%YTdHi9GRtp38y77?#3GK=49s3&K8q0Q;EQ9(xef}K8i>#EW*D#k>fV~rMQbm#gEUdfXIUUy++Uw%OEGNEDR4%oada%#S&0H<7-<CmbNk!_q`F#iM5>bC`ASH^(tGWE-(D?OEHlA3WdKB-jwK}rf1X?LUw8zc3t$XA}6h&y;Of?JADb4Zwnw|gP(!~Od{J39O9Yx_Ch`04x4(0{it{mjpCN1uZ@|C};lc|CjnduA1%_hx*8Pe3_;Cmvt%j~$oXH=Vzh@BjSszlX1I{&&bsKQF$2`Tu|3e(-)r;^1@8!k_c4b}qu>1LElSyKTjHm(x$$PT_OLKz$C9{LfqeezVh(<Nf{h4X<xGq|@go#JkRS9&Rxnj+Y*~$oZ^;UHY7<8K0vA_xB?Yxa)I>IDGb``}_ar;|AiD`wQIe{MUo-0z>;zwU(t?<RmQ8{+oM3yy?Rl%=oMshLR-A2?ghO?pc1Dj`RSz{bf;dkA7b)%CnqtK+InPZ7?<b?f45^L<$@2*be_2UZ%!rxMBY9FT?{~7#<wVp7Qx`*r@Nz0_Vr;@p~cu<Il}NG#(=rR7r6q!@!oRUqKg~{``m+{CKI8Y=6(*{&7!n(vi^olKV33kMZOJsDfKk4UA5<uM;k5b>J$_ng~%17{qkJ`Y!IULqG>-Zz#;XP-w!P<6n>Rh&^G=<XZx;Nx<<9gqkYE_FKiMZ@fk)-T@@L+^%RUuTc42wEbt%eqXEhXSLpItGKg-$1Q?G{$Blp&xYSBwPWF9KxXCotD<Q6eTnXLQMWxj8ew4{X{AUUMPN_LqS$Q)aa*bV!`OLJsTsF(YN9zbxMDt4eFVfPx%3FeKws_vl|H0UrQny|g)|DFa*%jsd@S-C*1P0B(4&?Te0~QPc1JB`M!k2BXti89;{Inw?4_%+9g70`T|jZg@<+sms-={;WRliM6o(L6yv#(rh*N}1$JX;@5Vau(=-1ae01&R4gR9(H{<V&8bNHxY{@Vfk!>aS7z;G=<3>U&AebH*I@{C}<Nx1lf0{^Fdh7qtwGDN)pFQochb=aM9ulnmmVW-Zv{5j$EI^lo%ng1Ur{_9u%@iTs%=zsIG{`{OY-#_a={+#oB#wUGzi|u&wfBZlH_y6_3{@4HTf7$C_<?*j=ni7oB>pjP0z5n@oSN|kR1LXJP_WtMdUHdY|=<pN2zaO{vKcDZ~yF!)w{C?ct|9rmdgfa<pr{CXp{%t@1e!X+sfH3544RmBbuX(-4PjV2$rz87$&3(`Q&;JHwXVCi")))
if __name__=='__main__':
 ps=list(parentsminus(E));assert len(ps)==204
 d1,ix=C1;d2,js=C2
 ls=[7,34,36,43,61,113,139,161]
 assert len(d1)==50 and len(ix)==204 and [i for i,q in enumerate(ix)if q<0]==ls
 assert {(i,k)for i,k,v in js}==set(product(ls,range(4)))and len(js)==32
 for i,p in enumerate(ps):
  if ix[i]>=0:physical(p,None,d1[ix[i]])
 for i,k,v in js:physical(ps[i],k,v if isinstance(v,str)else d2[v])
 print('PASS: all 204 minority-side parent placements; 196 by 50 integer prices; last 8 x 4 closed. Both cores 78 and 94 excluded.')
