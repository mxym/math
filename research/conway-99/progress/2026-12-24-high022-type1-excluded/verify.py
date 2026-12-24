#!/usr/bin/env python3
# Conditional on a physical SRG(99,14,1,2) and its proved C8 016 support classification.
# No rank or missing-shell assumption. All enumerated conditions are necessary.
import itertools,collections
C=itertools.combinations
P=(3,5,6,7,8,9,10,11,12,13);pairs=list(C(P,2))
def canonseq(seq):
 mp={};r=[]
 for j in seq:
  if j in (3,5):r.append(j);continue
  if j//2 not in mp:mp[j//2]=(2*len(mp)+6,j%2)
  z,k=mp[j//2];r.append(z+(k^(j%2)))
 return tuple(r)
def cmin(s):return min(canonseq((*a,*b))for a in itertools.permutations(s[0])for b in itertools.permutations(s[1]))
def hist(s):return tuple(sum(u.count(q)for u in s)for q in P)
S=collections.defaultdict(list);Pset=set()
for a in pairs:
 for b in C(P,3):
  z=(a,b);h=hist(z)
  if max(h)>2:continue
  if 5 not in b and h[0]<2 and h[1]>=1:Pset.add(cmin(z))
  if 3 not in b and h[0]>=1 and h[1]<2:S[h].append(z)
def histneg(z):
 h=list(hist(z));h[0]+=1;h[1]-=1;return tuple(h)
print('t1 signed root: negative tables',sum(map(len,S.values())),'positive orbits',len(Pset),'paired tables',sum(len(S[histneg((a[:2],a[2:]))])for a in Pset),flush=True)
R=list(k for k in C(range(14),2)if k[0]//2!=k[1]//2); rb={k:1<<i for i,k in enumerate(R)}
def B(x,y):return rb[min(x,y),max(x,y)]
def mask(m):return sum(B(x,y)for x,y in m)
def histp(mask0,u):return sum(bool(mask0&B(j,u))for j in range(14)if j//2!=u//2)
nearR=[sum(B(j,u)for j in range(14)if j//2!=u//2)for u in range(14)]
def dm(SG,T,mt):
 ideal=mask(C(SG,2));a,b=mt
 z=[]
 if a//2!=b//2:z.append((ideal|B(a,b),1))
 for i,j in C(SG,2):
  for k,l in ((a,b),(b,a)) if a!=b else ((a,b),):
   z.append(((ideal^B(i,j))|B(i,k)|B(j,l),0))
 return z
def phase(gp,gn):
 # f near +0,2; -1,4; a single complete axis with both signs.
 A=[0,2]+list(gp);M0=[1,4]+list(gn);T=sorted(set(range(14))-set(A)-set(M0))
 Gp=nearR[gp[0]]|nearR[gp[1]]
 Gn=nearR[gn[0]]|nearR[gn[1]]
 cp=B(*gn);cn=B(*gp)
 return gp,gn,Gp,Gn,cp,cn,[(dm(M0,T,mt),dm(A,T,mt))for mt in itertools.combinations_with_replacement(T,2)]
PH=[]
for aa in range(3,7):
 for i in [0,1]:
  u=2*aa+i;PH.append(phase((u,5),(u^1,3)))
def old(p,n):
 fp=B(1,4)|sum(B(i,j)for i,row in zip([1,4],p)for j in row)
 fn=B(0,2)|sum(B(i,j)for i,row in zip([0,2],n)for j in row)
 return fp,fn
def test(fp,fn,Q):
 gp,gn,Gp,Gn,cp,cn,msets=Q
 if fp&cp or fn&cn:return
 mustp=cp if not cp&fn else 0;mustn=cn if not cn&fp else 0
 for AP,AM in msets:
  PS=[(v,t,(v&fp).bit_count())for v,t in AP if not(v&fn or (v&~fp)&Gp or (fp&~v)&Gn or mustp&~v or (cn&fp)&v)]
  if not PS:continue
  MS=[(v,t,(v&fn).bit_count())for v,t in AM if not(v&fp or (v&~fn)&Gn or (fn&~v)&Gp or mustn&~v or (cp&fn)&v)]
  for v,t,a in PS:
   for w,u,b in MS:
    if t+u>1 or a+b!=7:continue
    gpos=(v&~fp)|(fn&~w);gneg=(w&~fn)|(fp&~v)
    assert gpos.bit_count()==gneg.bit_count()==6
    if any((gpos&nearR[k]).bit_count()+int((k^1)in gp)>2 for k in range(14)if k not in gp+gn):continue
    yield v,w,gpos,gneg
 return
M=[53,77,83,106,154,166,169,212]
X=[[v>>i&1 for v in M]for i in range(8)]
def ends(i,j,rev=False):
 x=list(zip(*X)) if rev else X
 return [v for v in range(8) if x[i][v] and x[j][v]]
def spareR(a,b,c,d,rev):
 x=list(zip(*X)) if rev else X
 grp=collections.defaultdict(list)
 for i in range(8):
  if i in (a,b):continue
  grp[x[i][c],x[i][d]].append(i)
 assert [len(grp[k])for k in [(1,1),(1,0),(0,1),(0,0)]]==[1,2,3,0]
 for k,l in itertools.product(itertools.permutations(grp[1,0]),itertools.permutations(grp[0,1])):
  yield (a,b,grp[1,1][0],*k,*l)
CORE=set();MPs=collections.defaultdict(list)
for a in [0]:
 for b in range(8):
  if a==b or len(ends(a,b))!=1:continue
  for c,d in itertools.permutations(range(8),2):
   if [X[a][c],X[a][d],X[b][c],X[b][d]] !=[1,0,0,0] or len(ends(c,d,True))!=1:continue
   for aa,bb in itertools.product(spareR(a,b,c,d,False),spareR(c,d,a,b,True)):
    co=tuple(sum(X[i][j]<<k for k,j in enumerate(bb)) for i in aa);CORE.add(co);MPs[co].append((aa,bb))
print('C8 physical core matrices up to F+ transitivity',len(CORE),flush=True)
from functools import cache
CC=sorted(CORE);NC=len(CC);ALL=(1<<NC)-1
Cmat=[]
for c in CC:
 co=list(c)+[sum(((v>>j)&1)<<i for i,v in enumerate(c))for j in range(8)]
 Cmat.append(co)
@cache
def maskrule(i,J,relation,k):
 def fn(deg):return deg==k if relation==0 else deg>=k if relation==1 else deg<=k
 return sum((1<<m)for m,co in enumerate(Cmat)if fn((co[i]&J).bit_count()))
@cache
def defpair(t,i,j):
 return sum(1<<m for m,co in enumerate(Cmat) if (co[i+8*t]&co[j+8*t]).bit_count()==1)
@cache
def edges(ij,jj):
 i,k=ij;j,l=jj
 return sum(1<<m for m,co in enumerate(Cmat) if (co[i]&((1<<j)|(1<<l))).bit_count()<=1 and (co[k]&((1<<j)|(1<<l))).bit_count()<=1 and (co[j+8]&((1<<i)|(1<<k))).bit_count()<=1 and (co[l+8]&((1<<i)|(1<<k))).bit_count()<=1)
def inds(q):
 while q:
  z=q&-q;yield z.bit_length()-1;q-=z
@cache
def oldlab(gp,gn,S):
 a,b=gp;k,l=gn
 ff=list(inds(S))
 br=lambda z,t:z in R[t]
 c=[t for t in ff if br(k,t)and br(l,t)];a1=[t for t in ff if br(k,t)and not br(l,t)];b1=[t for t in ff if br(l,t)and not br(k,t)];u=[t for t in ff if not br(k,t) and not br(l,t)]
 assert len(c)==1 and len(u)==0 and len(a1)==2 and len(b1)==3
 return (a,b)+tuple(14+t for t in c+a1+b1+u)
@cache
def getcm(gp,gn,sp,sn):
 L=oldlab(gp,gn,sp)+oldlab(gn,gp,sn);k0=ALL
 for j in range(14):
  if j in gp+gn:continue
  a=[i for i in range(8)if Nbb[j]&(1<<L[i])]
  b=[i for i in range(8)if Nbb[j]&(1<<L[i+8])]
  if len(a)!=2:continue
  if len(b)!=2:return L,0
  k0&=defpair(0,*a)&defpair(1,*b)&edges(tuple(a),tuple(b))
 return L,k0
nb=lambda v: ((1<<(v^1))|(nearR[v]<<14)) if v<14 else sum(1<<t for t in R[v-14])
Nbb=[nb(v) for v in range(98)]
def validcouple(A,cm,GP,GN,jp,jn):
 # host bitsets of g near +- and J defined on host
 jmask=jp|jn
 J=[sum((1<<i)for i in range(8)if (1<<A[i+8*sd])&jmask)for sd in (0,1)]
 assert sum(q.bit_count()for q in J)==5
 for i,la in enumerate(A):
  om=J[1-i//8];ng=GN if i<8 else GP
  if (1<<la)&jmask:
   # g opposite sign:  opposite-neighbors in J + near G same original f sign <=4
   other=(GP if i<8 else GN)&Nbb[la]
   if other: cm&=maskrule(i,om,2,4-other.bit_count())
  else:
   cm&=maskrule(i,om,2,2)
   # private: g-old opposite sign neighbors from its near positions demanded
   lo=(ng&Nbb[la]).bit_count()
   if lo: cm&=maskrule(i,om,1,lo) if lo==1 else maskrule(i,om,0,lo)
  if not cm:return 0
 return cm
@cache
def edgeflag(i,j):
 return sum(1<<m for m,c in enumerate(CC)if c[i]>>j&1)
@cache
def sparse_edges(Jpairs,cm):
 # group masks by on/off states of  edges between the J vertices
 K={0:cm}
 for t,(i,j) in enumerate(Jpairs):
  f=edgeflag(i,j);Q={}
  for z,m in K.items():
   if m&f:Q[z|(1<<t)]=m&f
   if m&~f:Q[z]=m&~f
  K=Q
 return K

@cache
def ipair(L):
 h={}
 for t in [98]+list(range(14)):
  if t in L:continue
  st = (1<<14)-1 if t==98 else Nbb[t]
  for sd in (0,1):
   ix=tuple(i for i in range(8)if (1<<L[i+8*sd])&st)
   if len(ix)==2:
    assert (sd,ix)not in h
    h[sd,ix]=t
 return h
@cache
def hkind(k,jp,jn):
 JJ=(jp,jn);results=[];old=set()
 for q in range(16):
  sd=q//8
  if JJ[sd]>>(q%8)&1:continue
  z=Cmat[k][q]&JJ[1-sd]
  if z.bit_count()!=2:continue
  key=(sd,z)
  if key in old:return None
  old.add(key);results.append((sd,q,tuple(inds(z))))
 return tuple(results)
@cache
def possdef(s,allowed,need):
 if need&~allowed or need.bit_count()>2:return 0
 full=0
 for i,j in C(list(inds(allowed)),2):
  if not need&~((1<<i)|(1<<j)):full|=defpair(s,i,j)
 return full
def passold(A,T,k,jA,jT):
 z=hkind(k,*jT);know=ipair(A);m=ALL
 if z is None:return 0
 for s,index,ij in z:
  d=s;pid=tuple(sorted(A.index(T[k1+(1-s)*8])-8*d for k1 in ij));u=T[index]
  assert all(0<=a<8 for a in pid)
  if (s,pid)in know and know[s,pid]!=u:return 0
  m&=defpair(s,*pid)
  if not m:return 0
  # On the other shore every neighbor is private to A, and near incidences fixed.
  # Root u is private to T and cannot coincide with any member of A.
  o=1-s;need=0;allowed=255^jA[o]
  for i in (0,1):
   if Nbb[u]&(1<<A[8*o+i]):need|=1<<i
   else:allowed&=~(1<<i)
  m&=possdef(o,allowed,need)
  if not m:return 0
 return m
def paired(A,B,F,G,jp,jn):
 jA=tuple(sum(1<<i for i in range(8)if z&(1<<A[8*s+i]))for s,z in enumerate([jp,jn]))
 jB=tuple(sum(1<<i for i in range(8)if z&(1<<B[8*s+i]))for s,z in enumerate([jn,jp]))
 flags=0;G2={}
 for j in inds(G):
  mask=passold(A,B,j,jA,jB)&F
  if mask:G2[mask]=G2.get(mask,0)|(1<<j)
 for allowF,whichG in G2.items():
  for i in inds(allowF&~flags):
   if passold(B,A,i,jB,jA)&whichG:flags|=1<<i
 return flags
import sys

def rootfields(L,G,kf,kg):
 s=L[:8],L[8:],G[:8],G[8:];ab,an,bp,bn=map(set,s)
 dplus=(ab-bn)|(bp-an);dminus=(an-bp)|(bn-ab)
 V=tuple(range(14))+(98,)+tuple(sorted((ab|an|bp|bn)-set(range(14))))
 n=len(V);ix={v:i for i,v in enumerate(V)}
 sh=lambda ww:sum(1<<ix[x]for x in ww)
 Pd=sh(dplus);Nd=sh(dminus);bb=[sh(h)for h in s]
 edge=[0]*n;know=[0]*n
 def edit(i,j,ed):
  if (know[i]>>j)&1:return ((edge[i]>>j)&1)==ed
  know[i]|=1<<j;know[j]|=1<<i
  if ed:edge[i]|=1<<j;edge[j]|=1<<i
  return True
 for i,j in C(range(n),2):
  u,v=V[i],V[j]
  if i<15:
   ok=v==98 or (u!=98 and ((v<14 and v==(u^1))or (v>=14 and u in R[v-14])))
   edit(i,j,bool(ok))
  if(V[i]in dplus and V[j]in dplus)or(V[i]in dminus and V[j]in dminus):
   if not edit(i,j,0):return
 for A,k in [(L,kf),(G,kg)]:
  for i,j in C(range(16),2):
   if not edit(ix[A[i]],ix[A[j]],bool(i<8<=j and CC[k][i]>>(j-8)&1)):return
 # Invariant: every unknown edge inside V joins opposite D signs and different private owners.
 for i,j in C(range(n),2):
  if not ((know[i]>>j)&1):
   assert ((Pd>>i)&1 and(Nd>>j)&1)or((Nd>>i)&1 and(Pd>>j)&1)
 def cs(i):
  for j in range(i,n):
   bpp=Pd if Nd>>j&1 else Nd if Pd>>j&1 else 0
   if any((edge[j]&edge[k]).bit_count()>2-(edge[j]>>k&1)for k in range(n)if k!=j):return
   if not bpp:continue
   nn=bpp&~know[j];rem=4-(bpp&edge[j]).bit_count()
   if rem<0 or nn.bit_count()<rem:return
   if not nn:continue
   v=tuple(inds(nn));know[j]|=nn
   for h in v:know[h]|=1<<j
   for yes in C(v,rem):
    added=sum(1<<h for h in yes);edge[j]|=added
    for h in yes:edge[h]|=1<<j
    if all((edge[h]&edge[k]).bit_count()<=2-(edge[h]>>k&1)for h in (j,)+yes for k in range(n)if h!=k):
     yield from cs(j+1)
    for h in yes:edge[h]^=1<<j
    edge[j]^=added
   for h in v:know[h]^=1<<j
   know[j]^=nn
   return
  yield V,tuple(edge),tuple(bb)+(Pd,Nd)
 yield from cs(0)
def edgeloop(fp,fn,L,Lg,pr,jn,cmo,cg):
 jA=tuple(sum(1<<i for i in range(8)if z&(1<<L[8*sd+i]))for sd,z in enumerate([pr,jn]))
 jB=tuple(sum(1<<i for i in range(8)if z&(1<<Lg[8*sd+i]))for sd,z in enumerate([jn,pr]))
 psh=tuple(inds(pr));nsh=tuple(inds(jn))
 ff=tuple((L.index(i),L.index(j)-8)for i in psh for j in nsh);gg=tuple((Lg.index(j),Lg.index(i)-8)for i in psh for j in nsh)
 a,b=sparse_edges(ff,cmo),sparse_edges(gg,cg)
 for k in a.keys()&b.keys():
  for kg in inds(b[k]):
   m=passold(L,Lg,kg,jA,jB)&a[k]
   for kf in inds(m):
    if passold(Lg,L,kf,jB,jA)&(1<<kg):
     yield kf,kg

from time import monotonic
cnt=collections.Counter();cases={};tt=monotonic()
for ind,ss in enumerate(sorted(Pset)):
 pos=(ss[:2],ss[2:])
 for neg in S[histneg(pos)]:
  fp,fn=old(pos,neg)
  if fp&fn:continue
  L,cm=getcm((0,2),(1,4),fp,fn)
  if not cm:continue
  vvs=[]
  for q in PH:
   gp,gn=q[:2];GP=sum(1<<u for u in gp);GN=sum(1<<u for u in gn)
   for v,w,gpos,gneg in test(fp,fn,q):
    jp=(fp&~v)<<14;jn=(fn&~w)<<14
    cmo=validcouple(L,cm,GP,GN,jp,jn)
    if not cmo:continue
    Lg,cg=getcm(gp,gn,gpos,gneg)
    if not cg:continue
    cg=validcouple(Lg,cg,5,18,jn,jp)
    if not cg:continue

    for kf,kg in edgeloop(fp,fn,L,Lg,jp,jn,cmo,cg):
     cnt['pair']+=1
     for V,ad,ssg in rootfields(L,Lg,kf,kg):
      cnt['glue']+=1;cases[V,ad,ssg]=1
 if ind%5==0:print('root',ind,cnt,len(cases),round(monotonic()-tt,1),flush=True)
print('all old source pairs',cnt,len(cases),flush=True)
DP=sum(1<<x for x in (0,2,4,6))+sum(B(i,j)<<14 for i,j in C((1,3,5,7),2))
DN=sum(1<<x for x in (1,3,5,7))+sum(B(i,j)<<14 for i,j in C((0,2,4,6),2))
@cache
def farcache(mS,n):
 far=collections.defaultdict(list)
 for bits in range(1<<(n-15)):
  t=tuple((bits&x).bit_count()for x in mS)
  if max(t[:4])<=2 and max(t[4:])<=4:far[t].append(bits<<15)
 return far
def price33(V,ad,sh,board_id):
 n=len(V); rem=V[15:]; assert len(rem)==19
 alphabet=[(i,j)for i in range(n)for j in range(i,n)];key={t:i for i,t in enumerate(alphabet)}
 b=[14-ad[i].bit_count() if i==j else 2-(ad[i]>>j&1)-(ad[i]&ad[j]).bit_count()for i,j in alphabet];assert min(b)>=0
 # Group far subsets by the six signed shore heights; all 2^18 subsets are considered.
 far=farcache(tuple(x>>15 for x in sh),n)
 cols=[];cc=[];gname=[]
 for k,par in enumerate(R):
  if k+14 in rem:continue
  nn=len(gname);gname.append(par);proto=sum(1<<i for i in par);bias=tuple((proto&x).bit_count()for x in sh);labels=[]
  for hf,hg,hd in itertools.product(range(3),range(3),range(5)):
   dlt=tuple(x-y for x,y in zip((hf,hf,hg,hg,hd,hd),bias))
   for z0 in far[dlt]:
    z=proto|z0
    if any((ad[i]&z).bit_count()>2-(z>>i&1)for i in range(n)):continue
    ii=tuple(inds(z));rr=[key[i,j]for i in ii for j in ii if i<=j]
    if any(not b[h]for h in rr):continue
    cols.append(rr+[len(b)+nn]);labels.append(z)
  cc.append(labels)
  assert labels
 price={int(j):int(w)for j,w in PRICES[board_id].items()}
 assert all(0<=j<len(b) for j in price)
 low=[None]*len(gname)
 for rr in cols:
  g=rr[-1]-len(b);c=sum(price.get(r,0)for r in rr[:-1]);low[g]=c if low[g]is None else min(low[g],c)
 assert None not in low
 val=sum(w*b[j]for j,w in price.items())-sum(low);assert val<0
 return -val,len(cols)
import base64,zlib,json
PRICES=json.loads(zlib.decompress(base64.b85decode("c-rljOKJo$3`FnJ>j_A*<j-6s<Rl??&vdJ*nJgxRKwt>kv}IdAm)@dZ-?y;Xt}ps=d1T6NTsGgXw{Npt8V=>yM$c_`tZ^KVyq)V<RC24DIn-BrYYZ4&^JXBA&PfBlCfSE6T+DdWGT0ownZp%r*vhV&W<SmGmY#mDc!gVLazhPosNs9aVFU$;TT<Is26yV!=|WX}Xc{3xqosZVmrzI%Mwh*bTY+#MP`21h9^#{^z(b-#wHQc0^2ITkW3t{17|Xt=pn&)TAo?mG3Wx%tfG8jeh<^lx=WrjJBZq_{hKJjLs<~|`c2Dg){+>t#q**vV(GZ}aM1v#H2%ynXogQoEbcGyPdKwwEHh&3(1c5j~u$(qiddM9RU#317JT+q`*<tIxFhDu~EjboGCaCfq51kyGKrqS)54(yE08TRK!R}(r2Z*dzK>Pp*c^)zfhytR3C?E=m0^+HFc>4rRHr(R")))
assert cnt=={'pair':288,'glue':40} and len(PRICES)==len(cases)==40
ms=[];cs=[]
for i,k in enumerate(sorted(cases)):
 m,c=price33(*k,i);ms.append(m);cs.append(c)
print('PASS all 40 physical t=1 high-four 022 mother boards, margins',collections.Counter(ms),'min/max columns',min(cs),max(cs))
