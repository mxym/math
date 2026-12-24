#!/usr/bin/env python3
# All old C8 embeddings and source phases over the entire rooted 99 coordinates.
# Uses only the standard library. This is a necessary board catalogue, not a graph enumeration.
import itertools,collections
C=itertools.combinations
P=range(4,14); pairs=list(C(P,2))
def canonseq(seq):
 mp={};r=[]
 for j in seq:
  if j//2 not in mp:mp[j//2]=(2*len(mp)+4,j%2)
  z,k=mp[j//2];r.append(z+(k^(j%2)))
 return tuple(r)
def order(s):return itertools.product(*((z,z[::-1])for z in s))
def cmin(s):return min(canonseq(sum(z,()))for z in order(s))
def hist(s):return tuple(sum(u.count(q)for u in s)for q in P)
S=collections.defaultdict(list);Pset=set()
for a in pairs:
 for b in pairs:
  for c in pairs:
   if c[0]//2==c[1]//2:continue
   z=(a,b,c);k=hist(z)
   if max(k)>2:continue
   S[k].append(z);Pset.add(cmin(z))
print('all positive shapes',sum(map(len,S.values())),'histograms',len(S),'positive orbits',len(Pset),'raw negative mates',sum(len(S[hist((a[:2],a[2:4],a[4:]))])for a in Pset),flush=True)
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
 # f near +0,2; -1,3
 A=[0,2]+list(gp);M0=[1,3]+list(gn);T=sorted(set(range(14))-set(A)-set(M0))
 Gp=nearR[gp[0]]|nearR[gp[1]]
 Gn=nearR[gn[0]]|nearR[gn[1]]
 cp=B(*gn);cn=B(*gp)
 return gp,gn,Gp,Gn,cp,cn,[(dm(M0,T,mt),dm(A,T,mt))for mt in itertools.combinations_with_replacement(T,2)]
PH=[]
for aa,bb in C(range(2,7),2):
 for i,j in itertools.product(range(2),repeat=2):
  gp=(2*aa+i,2*bb+j);PH.append(phase(gp,tuple(x^1 for x in gp)))
def old(p,n):
 fp=B(1,3)|B(*p[2])|sum(B(i,j)for i,row in zip([1,3],p)for j in row)
 fn=B(0,2)|B(*n[2])|sum(B(i,j)for i,row in zip([0,2],n)for j in row)
 return fp,fn
FP=(0,2);FN=(1,3)
def test(fp,fn,Q):
 gp,gn,Gp,Gn,cp,cn,msets=Q
 pos=tuple(sorted(FP+tuple(gp)));neg=tuple(sorted(FN+tuple(gn)))
 v=mask(C(neg,2));w=mask(C(pos,2))
 if v&fn or w&fp or (v&fp).bit_count()+(w&fn).bit_count()!=6:return
 gpos=(v&~fp)|(fn&~w);gneg=(w&~fn)|(fp&~v)
 if any((gpos&nearR[i])or(gneg&nearR[j]) for i,j in zip(gp,gn)):return
 if not (gpos&cp and gneg&cn):return
 if gpos.bit_count()!=6 or gneg.bit_count()!=6:return
 if any((gpos&nearR[k]).bit_count()+int((k^1)in gp)>2 for k in range(14)if k not in gp+gn):return
 yield v,w,gpos,gneg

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
 assert [len(grp[k])for k in [(1,1),(1,0),(0,1),(0,0)]]==[1,2,2,1]
 for k,l in itertools.product(itertools.permutations(grp[1,0]),itertools.permutations(grp[0,1])):
  yield (a,b,grp[1,1][0],*k,*l,grp[0,0][0])
CORE=set();MPs=collections.defaultdict(list)
for a in [0]:
 for b in range(8):
  if a==b or len(ends(a,b))!=1:continue
  for c,d in itertools.permutations(range(8),2):
   if [X[a][c],X[a][d],X[b][c],X[b][d]]!=[1,0,0,1] or len(ends(c,d,True))!=1:continue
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
def oldlab(gp,S):
 a,b=gp;k=a^1;l=b^1
 ff=list(inds(S))
 br=lambda z,t:z in R[t]
 c=[t for t in ff if br(k,t)and br(l,t)];a1=[t for t in ff if br(k,t)and not br(l,t)];b1=[t for t in ff if br(l,t)and not br(k,t)];u=[t for t in ff if not br(k,t) and not br(l,t)]
 assert len(c)==len(u)==1 and len(a1)==len(b1)==2
 return (a,b)+tuple(14+t for t in c+a1+b1+u)
@cache
def getcm(gp,gn,sp,sn):
 L=oldlab(gp,sp)+oldlab(gn,sn);k0=ALL
 for j in range(14):
  if j in gp+gn:continue
  a=[i for i in range(2,8)if (1<<(L[i]-14))&nearR[j]]
  b=[i for i in range(2,8)if (1<<(L[i+8]-14))&nearR[j]]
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
 assert sum(q.bit_count()for q in J)==6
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
freq=collections.Counter();raw=0;bp=0;jointn=0;FF=set();ox=collections.Counter();pp=collections.Counter()
for ind,ss in enumerate(sorted(Pset)):
 pos=(ss[:2],ss[2:4],ss[4:])
 for neg in S[hist(pos)]:
  fp,fn=old(pos,neg)
  if fp&fn:continue
  L,cm=getcm((0,2),(1,3),fp,fn)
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
    cg=validcouple(Lg,cg,5,10,jn,jp)
    if not cg:continue
    psh=tuple(inds(jp));nsh=tuple(inds(jn))
    ff=tuple((L.index(i),L.index(j)-8)for i in psh for j in nsh)
    gg=tuple((Lg.index(j),Lg.index(i)-8)for i in psh for j in nsh)
    a,b=sparse_edges(ff,cmo),sparse_edges(gg,cg)
    res=0
    for k in a.keys()&b.keys():res|=paired(L,Lg,a[k],b[k],jp,jn)
    if res:vvs.append((PH.index(q),GP|gpos<<14,GN|gneg<<14,res))

  for idx,ap,an,cs in vvs:
   gp=PH[idx][0]
   Hf={u for u in range(14)if u not in (0,1,2,3) and (nearR[u]&fp).bit_count()==2}
   Hg={u for u in range(14)if u//2 not in [j//2 for j in gp] and (nearR[u]&(ap>>14)).bit_count()==2}
   if max(len(Hf),len(Hg))>1:continue
   w=Hf&Hg
   ox[len(Hf),len(Hg),len(w)]+=1
   if w:
    Q=(0,2)+gp;N=tuple(k^1 for k in Q);q=next(iter(w))
    qp=ap>>14;qn=an>>14
    # q is outside every active D site and D is blind there: f and g signs are opposed at its four old neighbors.
    assert (nearR[q]&fp)==(nearR[q]&qn) and(nearR[q]&fn)==(nearR[q]&qp)
    near=tuple(k for k in range(14)if k//2!=q//2 and B(k,q)&(fp|fn))

    FFp=(5|fp<<14);FFn=10|fn<<14
    for Fh in itertools.permutations((0,2)):
     for Gh in itertools.permutations(gp):
      ext=[k for k in range(0,14,2) if k//2 not in [j//2 for j in Fh+Gh+(q,)]]
      assert len(ext)==2
      for ex in itertools.permutations(ext):
       for e1,e2 in itertools.product(range(2),repeat=2):
        o=Fh+Gh+(q,ex[0]+e1,ex[1]+e2);m={n:i for i,n in enumerate(v for z in o for v in (z,z^1))}
        def maps(v):return sum(1<<m[k] if k<14 else B(m[R[k-14][0]],m[R[k-14][1]])<<14 for k in inds(v))
        FF.add((maps(FFp),maps(FFn)))
D0=(0,2,4,6);D1=tuple(z^1 for z in D0)
DP=sum(1<<z for z in D0)|(mask(C(D1,2))<<14)
DN=sum(1<<z for z in D1)|(mask(C(D0,2))<<14)
store=[];zz=collections.Counter()
for (ap,an),(bp,bn) in C(sorted(FF),2):
 if (ap&bp).bit_count()!=3 or (an&bn).bit_count()!=3 or ap&bn or an&bp:continue
 # h=D-f; h'=D-f', also same seed with mutual product +6
 hp=(DP&~ap)|(an&~DN);hn=(DN&~an)|(ap&~DP)
 kp=(DP&~bp)|(bn&~DN);kn=(DN&~bn)|(bp&~DP)
 if(hp&kp).bit_count()!=3 or(hn&kn).bit_count()!=3 or hp&kn or hn&kp:continue
 WP=(ap&~bp)|(bn&~an);WN=(an&~bn)|(bp&~ap)
 if ((WP>>14)&nearR[8]).bit_count()!=4 or ((WN>>14)&nearR[8]).bit_count()!=4:continue
 # for high W, zero if any neighbor of q except its four positive and their four negative mates sees a W-signed point.
 # Those 6 inactive near-q seats include p=98 and q' (near label9), and 4 far p-parent sites (8,t) with t inactive (10..13);
 # in particular W is blind throughout the closed star of q' and p.
 if (WP|WN)>>14&nearR[9]:continue
 # Symmetric D high at p implies D,W share eight remote vertices if both splits have matched p,q seeds.
 if ((WP|WN)&(DP|DN)).bit_count()!=8:continue
 store.append((ap,an,bp,bn));zz[(((DP|DN)&WP).bit_count(),((DP|DN)&WN).bit_count())]+=1
print('fixed D,p plus one type2 partition and the candidate high W root q: physical D-split f arrays',len(FF),'pair count with second high020 not yet assumed outside near data',len(store),zz,flush=True)

def core_options(Ap,An):
 pa=tuple(inds(Ap&16383));na=tuple(inds(An&16383));L,cm=getcm(pa,na,Ap>>14,An>>14)
 return (L,list(inds(cm)))
def fcode(a,b):
 if a>b:a,b=b,a
 return 1<<(b*(b-1)//2+a)
def bil(A,B):
 return sum(fcode(i,j)for i in inds(A)for j in inds(B)if i<j or(A!=B and i!=j))
def unpack(edges,N):
 adj=[0]*99
 for a,b in C(N,2):
  if edges&fcode(a,b):adj[a]|=1<<b;adj[b]|=1<<a
 return adj
def dotdeg(AD,S,v):return (AD[v]&S).bit_count()
assert len(FF)==16 and len(store)==8 and ox[(1,1,1)]==12
# For every necessary double-high board, impose all four actual C8 support cores.
for lineno,(a,b,c,d) in enumerate(store):

 fields0=[(a,b),(c,d),((DP&~a)|(b&~DN),(DN&~b)|(a&~DP)),((DP&~c)|(d&~DN),(DN&~d)|(c&~DP))]
 wp=(a&~c)|(d&~b);wn=(b&~d)|(c&~a)
 sn=nearR[8]<<14 | 1<<9 | 1<<98
 na=sn&wp;nbb=sn&wn
 assert na.bit_count()==nbb.bit_count()==4
 vs=(1<<14)-1 | sn | (1<<98) | DP|DN|wp|wn
 for a1,b1 in fields0:vs|=a1|b1
 verts=tuple(inds(vs));eds=sum(fcode(i,j)for i,j in C(verts,2));known=0;yes=0
 for i,j in C(verts,2):
  if i<14 or j==98:
   known|=fcode(i,j)
   if j==98 and i<14 or j!=98 and ((j<14 and j==(i^1))or(j>=14 and j-14<len(R)and i in R[j-14])):yes|=fcode(i,j)
 for AA in [DP,DN,wp,wn]+[k for vv in fields0 for k in vv]: 
  no=bil(AA,AA);assert not no&yes;known|=no
 no=bil(sn&~(wp|wn),wp|wn)
 if no&yes:print('blind fails from basic incidence');continue
 known|=no
 fields=[]
 for ap,an in fields0:
  L,keys=core_options(ap,an)
  care=bil(ap,an);choices=[]
  for k in keys:
   ee=sum(fcode(i,j)for ii,i in enumerate(L[:8])for jj,j in enumerate(L[8:])if CC[k][ii]>>jj&1)
   if not((ee^yes)&known&care):choices.append(ee)
  fields.append((care,choices))
 # high w at q imposes a perfect matching among 4+4 active q neighbors
 pm=list(inds(na));pn=list(inds(nbb));care=bil(na,nbb);opt=[]
 for om in itertools.permutations(pn):
  yy=sum(fcode(i,j)for i,j in zip(pm,om))
  if not((yy^yes)&care&known):opt.append(yy)
 fields.append((care,opt))
 fields.sort(key=lambda a:len(a[1]));lev=collections.Counter()
 def visit(layer,m,y):
  if layer==len(fields):
   lev[5]+=1
   ad=unpack(y,verts);po=unpack(eds&(~m|y),verts)
   for i,j in C(verts,2):
    ne=(ad[i]&ad[j]).bit_count()
    if ne>2 or ne==2 and ad[i]>>j&1:lev[100+ne]+=1;return
   for plus,minus,near in [(DP,DN,16383),(wp,wn,sn)]:
    for aa,bb in [(plus,minus),(minus,plus)]:
     for i in inds(aa):
      for supp,k in [(bb,4),(bb&near,1 if near>>i&1 else 2)]:
       if dotdeg(ad,supp,i)>k or dotdeg(po,supp,i)<k:lev[20+k]+=1;return
   lev[6]+=1;return
  lev[layer]+=1;mask0,opts=fields[layer]
  for cc0 in opts:
   if not ((cc0^y)&mask0&m):visit(layer+1,m|mask0,y|cc0)
 visit(0,known,yes)
 assert [lev[k]for k in (0,1,2,4,5,6)]==[1,20,272,1,1,0] and lev[103]+lev[24]==1
 print('double high 020 trial board, remaining ordered four-core choices',lineno, [len(x[1]) for x in fields],sorted(lev.items()),flush=True)
