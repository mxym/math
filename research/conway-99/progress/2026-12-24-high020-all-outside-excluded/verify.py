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
freq=collections.Counter();patterns=collections.defaultdict(set);n0=0;nn=0
pairs4=list(C(range(4),2));pidx={q:i for i,q in enumerate(pairs4)}
def imb(p):return [pidx[tuple(sorted((p[i],p[j])))] for i,j in pairs4]
def maskold(f,p):
 return sum(1<<(6*i+j)for i in range(6)for j in range(6)if f&(1<<(6*p[i]+p[j])))
I6=list(itertools.permutations(range(6)))
oldB=set()
for pi in I6:
 for ro in I6:
  if any(u==v for u,v in zip(pi,ro)):continue
  a=sum((1<<(6*i+t))|(1<<(6*i+s))for i,(t,s)in enumerate(zip(pi,ro)));oldB.add(a)
F0=set()
def ok(f):
 rows=[{j for j in range(6)if f&(1<<(6*i+j))}for i in range(6)]
 cols=[{i for i in range(6)if f&(1<<(6*i+j))}for j in range(6)]
 for li in [rows,cols]:
  for r,ng in enumerate(li):
   for j in pairs4[r]:
    if all(j in pairs4[x]for x in ng):return False
  for x,y in C(range(6),2):
   if len(set(pairs4[x])&set(pairs4[y]))+len(li[x]&li[y])>2:return False
 return True
F0={v for v in oldB if ok(v)}
au=[imb(q)for q in itertools.permutations(range(4))]
left=set(F0);reps=[]
while left:
 a=left.pop();orb={maskold(a,p)for p in au};left-=orb
 reps.append(min(orb))
parts=[imb(p) for p in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]]

D3=35738666145
real=collections.defaultdict(set);OR=collections.Counter();only3={D3} # immediate entire 56 catalogue, not a prescribed shortlist
sub=collections.defaultdict(set);mm=collections.defaultdict(set);summary=collections.Counter()
def edgecap(A):
 return sum(1<<n for n in range(36)if A>>n&1)
def ca(x,y):
 return sum(1<<(6*i+j)for i in range(6)for j in range(6)if ((x>>i^y>>j)&1)==0)
@cache
def fits(x,y,k):
 return tuple(f for f in F0 if k==f&ca(x,y))
def makeold(L,G,kf,kg,V):
 # all known edges incident to a site in J are already specified within the two old C8s.
 n=len(V);ix={x:i for i,x in enumerate(V)};ad=[0]*n;kn=[0]*n
 for u,v in C(V,2):
  if min(u,v)<14 or max(u,v)==98:
   i,j=sorted((u,v))
   en=(j==98 and i<14 or j!=98 and ((j<14 and (i^1)==j)or(j>=14 and i in R[j-14])))
   a,b=ix[u],ix[v];kn[a]|=1<<b;kn[b]|=1<<a
   if en:ad[a]|=1<<b;ad[b]|=1<<a
 for A,k in ((L,kf),(G,kg)):
  for z,t in C(range(16),2):
   i=ix[A[z]];j=ix[A[t]];e=(z<8<=t and (CC[k][z]>>(t-8)&1))
   if kn[i]>>j&1:
    if e!=bool(ad[i]>>j&1):return None
   else:
    kn[i]|=1<<j;kn[j]|=1<<i
    if e:ad[i]|=1<<j;ad[j]|=1<<i
 return tuple(ad),tuple(kn)
@cache
def compatible(local_tuple, f, ixr,ixc):
 if local_tuple is None:return False
 ad0,kn=local_tuple;ad=list(ad0);kl=list(kn);n=len(ad)
 # within 6 D near-remote signed shores there are also no edges (D independent)
 for ii in (ixr,ixc):
  for a,b in C(ii,2):
   if ad[a]>>b&1:return False
   kl[a]|=1<<b;kl[b]|=1<<a
 for r,i in enumerate(ixr):
  for c,j in enumerate(ixc):
   edge=f>>(6*r+c)&1
   if kl[i]>>j&1 and (ad[i]>>j&1)!=edge:return False
   kl[i]|=1<<j;kl[j]|=1<<i
   if edge:ad[i]|=1<<j;ad[j]|=1<<i
 for i,j in C(range(n),2):
  cnt=(ad[i]&ad[j]).bit_count()
  if cnt>2-(ad[i]>>j&1):return False
 # Every rooted principal submatrix has A+4I>=0 and 27I-9A+J>=0.
 for d,an,mj in ((4,1,0),(27,-9,1)):
  mat=[[d*int(i==j)+an*int(bool(ad[i]&(1<<j)))+mj for j in range(n)]for i in range(n)]
  z=1
  for i in range(n):
   piv=mat[i][i]
   if piv<0:return False
   if not piv:
    if any(mat[i][j] for j in range(i+1,n)):return False
    continue
   for j in range(i+1,n):
    a=mat[i][j]
    for k in range(j,n):
     vv=(piv*mat[j][k]-a*mat[i][k])//z
     mat[j][k]=vv
   z=piv
 return tuple(ad)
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
    perms=[(A0+B0,tuple(y^1 for y in A0+B0))for A0 in itertools.permutations((0,2))for B0 in itertools.permutations(gp)]
    for k in a.keys()&b.keys():
     jA=tuple(sum(1<<i for i in range(8)if z&(1<<L[8*sd+i]))for sd,z in enumerate([jp,jn]))
     jB=tuple(sum(1<<i for i in range(8)if z&(1<<Lg[8*sd+i]))for sd,z in enumerate([jn,jp]))
     T=[]
     for kg in inds(b[k]):
      fm=passold(L,Lg,kg,jA,jB)&a[k]
      if not fm:continue
      for kf in inds(fm):
       if passold(Lg,L,kf,jB,jA)&(1<<kg):
        T.append((kf,kg))
     if not T:continue
     nn+=1
     V=tuple(sorted(set(range(14))|{98}|set(L)|set(Lg)));data={(a0,b0):makeold(L,Lg,a0,b0,V) for a0,b0 in T}
     for Qe,Me in perms:
      rf=[14+B(Me[z],Me[zz]).bit_length()-1 for z,zz in C(range(4),2)]
      cf=[14+B(Qe[z],Qe[zz]).bit_length()-1 for z,zz in C(range(4),2)]
      x=sum(1<<i for i,u in enumerate(rf)if u in L[:8]);y=sum(1<<i for i,u in enumerate(cf)if u in L[8:])
      assert x.bit_count()==y.bit_count()==3
      assert x&1 and y&1 and not (x|y)&32
      def block(A,k):
       rm=[(i,A.index(u))for i,u in enumerate(rf)if u in A[:8]]
       nec=[(i,A.index(u)-8)for i,u in enumerate(cf)if u in A[8:]]
       return sum(1<<(6*i+j)for i,a1 in rm for j,b1 in nec if(CC[k][a1]>>b1)&1)
      fc={kf:block(L,kf)for kf in set(t[0]for t in T)}
      gc={kg:block(Lg,kg)for kg in set(t[1]for t in T)}
      for kf,kg in T:
       val=fc[kf]|gc[kg];rpr=fits(x,y,val)
       for f0 in rpr:
        m1=compatible(data[kf,kg],f0,tuple(map(V.index,rf)),tuple(map(V.index,cf)))
        if not m1:continue
        # standard signed Q=(0,2,4,6), preserve the designated two-axis partition.
        rd=tuple(u for u in range(0,14,2)if u//2 not in [j//2 for j in Qe])
        oo=Qe+rd
        m={n:i for i,n in enumerate(v for z in oo for v in (z,z^1))}
        m.update({h+14:14+B(m[i],m[j]).bit_length()-1 for h,(i,j) in enumerate(R)})
        m[98]=98
        AP=sum(1<<m[t] for t in L[:8]);AN=sum(1<<m[t] for t in L[8:])
        # encode the 12 outside-D old-f bits and colored J incidence to all D-plus/J.
        ek=tuple((min(m[u],m[v]),max(m[u],m[v])) for ii,u in enumerate(V)for jj,v in enumerate(V)if ii<jj and u>=14 and v>=14 and u!=98 and v!=98 and(m1[ii]>>jj&1))
        real[AP,AN].add(tuple(sorted(ek)));OR[nn]+=1
      patterns[x,y].update(fc[kf]|gc[kg]for kf,kg in T)



print('all rooted single 020 splits, C8 witnesses',len(real),collections.Counter(map(len,real.values())),len(OR),flush=True)
XS=[]
for ab,opts in real.items():
 for ed in opts:XS.append((ab,ed))
print('all accepted before B3 relabel',len(XS),flush=True)

def maps(pr,ang):
 o=ang+pr;m={n:i for i,n in enumerate(x for z in o for x in (z,z^1))}
 m.update({14+h:14+B(m[i],m[j]).bit_length()-1 for h,(i,j)in enumerate(R)})
 return m
gp=[maps(tuple(k+a for k,a in zip(r,p)),ang0+ang1)for r in itertools.permutations((8,10,12))for p in itertools.product(range(2),repeat=3)for ang0 in itertools.permutations((0,2))for ang1 in itertools.permutations((4,6))]
def mmab(ab,mp):return tuple(sum(1<<mp[i]for i in inds(b))for b in ab)
def mmed(e,mp):return tuple(sorted((min(mp[i],mp[j]),max(mp[i],mp[j]))for i,j in e))
# Fix the first source under the whole stabilizer, but retain *all* transformed positions of the second.
Aset=set();YY=collections.defaultdict(set)
for ab,e in XS:
 orb={(mmab(ab,mp),mmed(e,mp))for mp in gp}
 Aset.add(min(orb))
 pass

DP=sum(1<<x for x in (0,2,4,6))+sum(B(i,j)<<14 for i,j in C((1,3,5,7),2))
DN=sum(1<<x for x in (1,3,5,7))+sum(B(i,j)<<14 for i,j in C((0,2,4,6),2))
@cache
def farcache(mS,n):
 far=collections.defaultdict(list)
 for bits in range(1<<(n-15)):
  t=tuple((bits&x).bit_count()for x in mS)
  if max(t)<=2:far[t].append(bits<<15)
 return far
def price33(ab,ed,board_id):
 ap,an=ab;gp=(DP&~ap)|(an&~DN);gn=(DN&~an)|(ap&~DP)
 rem=tuple(inds((ap|an|gp|gn)&~16383));V=tuple(range(14))+(98,)+rem;ix={v:i for i,v in enumerate(V)};n=len(V)
 def vv(g):return sum(1<<ix[i]for i in inds(g))
 sh=[vv(g)for g in (ap,an,gp,gn,DP,DN)];ad=[0]*n
 e=list(ed)+[(u,u^1)for u in range(0,14,2)]+[(i,98)for i in range(14)]+[(i,v)for v in rem for i in R[v-14]]
 for u,v in e:
  i,j=ix[u],ix[v];ad[i]|=1<<j;ad[j]|=1<<i
 alphabet=[(i,j)for i in range(n)for j in range(i,n)];key={t:i for i,t in enumerate(alphabet)}
 b=[14-ad[i].bit_count() if i==j else 2-(ad[i]>>j&1)-(ad[i]&ad[j]).bit_count()for i,j in alphabet];assert min(b)>=0
 # Group far subsets by the six signed shore heights; all 2^18 subsets are considered.
 far=farcache(tuple(x>>15 for x in sh),n)
 cols=[];cc=[];gname=[]
 for k,par in enumerate(R):
  if k+14 in rem:continue
  nn=len(gname);gname.append(par);proto=sum(1<<i for i in par);bias=tuple((proto&x).bit_count()for x in sh);labels=[]
  for hf,hg,hd in itertools.product(range(3),repeat=3):
   dlt=tuple(x-y for x,y in zip((hf,hf,hg,hg,hd,hd),bias))
   for z0 in far[dlt]:
    z=proto|z0
    if any((ad[i]&z).bit_count()>2-(z>>i&1)for i in range(n)):continue
    ii=tuple(inds(z));rr=[key[i,j]for i in ii for j in ii if i<=j]
    if any(not b[h]for h in rr):continue
    cols.append(rr+[len(b)+nn]);labels.append(z)
  cc.append(labels)
  assert labels
 # Reconstruct every singleton/overlap residual, apply the saved sparse row weights.
 price={int(j):int(w)for j,w in PRICES[board_id].items()};assert all(0<=j<len(b)for j in price)
 low=[None]*len(gname); 
 for rr in cols:
  y=rr[-1]-len(b);c=sum(price.get(r,0)for r in rr[:-1]);low[y]=c if low[y]is None else min(low[y],c)
 assert None not in low
 val=sum(w*b[j]for j,w in price.items())-sum(low)
 assert val<0
 return 'pay',val,len(cols)
import base64,zlib,json
PRICES=json.loads(zlib.decompress(base64.b85decode("c-rk-S#s<+4!n!M--{3daO<l~%t<=t?rj1IlA=_q#dfzl#$QrZNnC+MCcyg7pKmd~{qZ~e@7JGil>AP{m$82t;&$?Tklb#6y@?dNiS+)BHTeDl{d%LKm%?@ty;Qq|5bP>`wWmT&_U>k%iQhlJH%=+owM4!0R_w}~U8DWZb;GbW3`;2DM(088hW#etr)0fJin!X)C3|Z*;0qg`6nt)z(+8@}S*o=ZH#8lC-w@d^ZJAo{k@0S1>ov0V8U;^^zuG2eH^tYVw`KVyM{jP!K1|z1TlH1&$F_*aB9lK>@FUUjDeO0GwDv<jlVJ-V7{i%iQpwnUY<p{}U4w1EaG9IdjSycmA8)iaVyu@&ezz~*mOc%MKCz|Kv82`qX#*kKl{liKXC|lST9-ZV9ZU5c*kJ8(3)B2DZ}TnR1?()k54jrw+TsmPMmBJ6&f2cYt`f2@dV7PW&ED_3Y;GRAJ=rhQ7$)p$Z(`kc;((iDS0_D$>WkH(D`Nch-~hIKI}^ogD-QZ9hA8VB06-2i4mtp?z!wcbLe2of@;N}rwHh)V0Z{;E0~otyXZ%t=2^S|ktgy>wOm@?O>n0#x0HH>blWkr0>9LKy+Rcj5O{VDm=%(pceF`+p&RvroKehvikC{7eVw^U<?J&OKN@E(sTP8FOVeLcV<nGWq%zxq7%3*gzfN*^;>xg(}3<={3#J*L4(=9I>#2b8sGH?sNlF9_E<j_b4($XgcJPg)~dgvo?EpZLa)xoG^@wPLsW-sEbpkriROnk9+tki1a7t6WKZ-UoX4S3pDamUgv8=f{<Nt;wYjmnED4O^|V9n3y`fcRZtf7R+w=QD!r#l#+*kHo`#Nbb+)$gl?ZjF@+Xwlgj@nb31>-BAP=-0?>cd^<tlkJAy}zk>*vso$V?cQosSlk-at*{w&Ii4PwGifm56c|ro3U_9W55Ldth6c2m=`Cmx**tGx@Ais8<T`!35zkp+R02)u9F}5FO{ll!kf>~ej)GubsS6%;&yqF4f{Kxolwq+>p&2BDZ8=VmcUpe8Gz1m3Bx}EPGY4HyU{-;Rr$(S#PIx=Bp|5)2&_mNVUAlYN%S$rls#FUyBs&cZ&M17CT8Cj^j4^VL%5_P<~`15h|rl@yoB@VlHAXt49#>yWt@njQ^9@l}hTm;X_<cA~lK@ADep{X3W;t8b~aU&1!DrYn;4M!AyvbLbf(;L1&moFwNX%ROf@>w`d;0OWSAlTOd;aI28xIq9{2=${}!8+th;0&^GhYe&RfDjPk{jd?dDW2gT<N|GVlF>=TAPcgPg$=6`AT5R}31A33Ip^<tT;W0(^q_ZQS!Z-_q}6M>2$H8(b}u)>b#|hqHy_=Epr@Alcqbi|(psGu=rB4%R8~|_Wl$c=H-)^;X_sZ#Pp+qz2G$OufNN9cuXTLvZ;O)$FCCu<j_&ZQ^0-zueeJgV*wDAQqN?`Hv(*tT(2ueQX0WfQ<P+uj(EOq;w!?3QNb%ShL|iOk9S9tW1Lh<!yM(#b;?<by<mtS2F;WJ3nzH_sWF_?y*T|CT%AGq-lRTmi0M9EfBS#Vv@HwM&wS{whru4Zu%@B(Z;Pq@#?F-HeDkoVaUfB^muhs2g8ai!gyEtV5p2z8neZ8W;lvf|@uRUMG7!mvvY8V$Id!dB!^w1s=Xh*ps`yAK=1Hr*x(v!8}17{k1yMwXB18||pQ4QKC%d_3y?rlIn9l9;?xz#aeL_2lmw!u61k~$*}Fk#%N-7qw(jdrhWJIZ%e`^Z9&tTDF-d&xuN-U!0N^Dv$fq!)Jov>qKniJlaB4-3-|xbXwiX$zA+UXwYB*GqZriI$T*F_#0~TEpi_IJ_&IE-E)y&7QK@S4GyLaB!XPKeGQjiT@w9_VsG*YJacx^;wNJVc7)uk6HQh(!HDkYV_|7iWOCK-^~n~S#Jm*+=wzVIq>MWKdM<;`(*GAgF%_6r9<D}Yx`7@?_{fAGKhP!>H{M-y<Y<?#AcJ)P1OeiIkjax38EMn3PcMS(yqzBXp_$<Wwf>;#-JY1zDNd7p`8p9Kf~1?$mS9nA=~Hby+UYoCaoaG?xz{vlp3ezy)JFbnh|S%N4QyAb=1#@D>w`eOh_1R*q%!eYgk@NARQ?VH<h#4YrA{U+s!@&ZY=J`0{1QL3cp7!dGE%mWP`4b1j5yp)fBGYxTaDMkamOU4u+u)uh;j<#CA>ioF~SlKh!DV%02#U&f&7V9<jql2GSS6M|AiQRFoJMC6yVNix&h0+DSaC-)tm0?z9%NnXZ){z2>CIWF{-6BUBjlDLP`cCV;G3lwwr-CM45{Dt-VaJG2QPO_RZbYcFS+*G1~wCysh~U`U|0I~HX-47OGot$`25wj1o(+jb-VieN(xF!jcK$Yg%pA!xK#94w*-tF~QYIAv~DRsd?_oB^m^itcE{(D0BF3^oX2ly%rJC|Iep8uqkLW?NY7YF{EfumhlGUHu#rnY-)(sC~h86i}0=9%P(+(nOJ?jsSHMP)Fmi!;;3A_DgmMbJPre7D^9xWB^fd0BUeTve)v26|rd2k%zxE@?eXdA!{CiQ8QNLftPM5k8d&(Q_Zus8LDK4Do?)gfU2-VsLfg+JfI4NXXs*}oUi8&t7OJ1>4cL`D|nsQ6hB21dzLfIAmzC!FgY!ImlcBopeF%(c8KHsmIzEjm{Q15s0kB$(kr-`Qj`gVOowGZg_m8b$_z`JLEnHU)>T!Q;<<Je{0)MB+#Ty_j<>JA2b|}Lz@EH=9;ggYMk*GC0~X0FNSvj$CFajftNJ(DC`&<n==!^7UF#&j^(Jk*RPrqy?nK)Hp1_F6Lyn(^BwqpgyK}96<`d@mOwRS>n9K1T#Yr;t!Gq_oC2z0Jbo``jzh%ny#nUmbrEH&1hJHbE_NwPkOSpn1b)Dpl0#^$|*fB<kV}$v^-;gi_e`}vgcZvk|MkXZRUo4>fvxIb9eUAghJOPAA30!e_itwxq;-;SFa3w}248QaSlu4Nzd#2QdqI#!`&5S32aAs0z2t>m|h6A^FM$NHgDz-V>Z5CgfN7E3BYPj&|Z^_miK>~Cl5B4V8TrIrG$`S;mvM@&u^8B#dD|LQW2m3k*Lk8($aIQ|d^ou#yOm6!m9zP@4n36FJD0a~3deLQ|`z@APV5ACqang%}qoK_VX4yF#IIGLXp$gHGbG90$v!H%BnjKA}J2874jWfPlTYH>U0tSUVsM+p7WI>i}gh+8r7UYfnbgg4_dj&Q-DN1NRcJkO|`<}kh%-T9xOA{4IJH?oFT0Umaxkx`8Oa?}5V3Z7mLV%hiLnDnh(2tN_ibpMZwb^G!BwKN#2x8POI3yJ)OEyjU+eIa6E&@>Ee%MdrK6`=-YZ?e}<cTf#wI=RDn=I_N>&ld&D~roUF{Eo?6f&5mf{~cwtazg$1wi)CngDcio}qFQ3!`wPUjX3{P&Xh`eh``RgUFO`AXC19Oc}_O9hvfsObOfub**Yps|b}LCkb-$_fAj3Cl#^sOo9Lu!N5>cU(wHMx{gdpZ71l-P7cMPEh7~c9pVJX+3bc#Qml1`<HssE6M&3SGh>Ib;sHDE)Fs)BqpP`&W3)SyujwxKKgo8DNx-iPyb4R2D|%6|IDlmU7rEGUO)1cn{Ul=7l+`J-Y%VH0HOzpl2ysbE?u#9;f{RIYFBDIcV^#)c(S%vX=Q>*DCGX|uy~955B@-nhb{HeTSaSGktwov2lnQx@U-`94?rG(A6jBqwv&+%>bm((3&d2?{o^vH2GL>&=(x=tgy+&vGCn~r9XZ6-DmHUC><DuUq>#0|X$NwiC1asw^qIfzB9Jlo>@KQLp4LL84?+zFrPZgiE6heJ!?Wi9z?0+aM$G_zutv1g6qRcn9KwU8(oAM3nj;mXSQTmulKL+SEwsbTp#K!(`9M!<kA1`vhNlQD2UpL#feetP;ZW^+-G)`^;C&cymv|u>3y>GM^DPC-JI!7X-BD+6DBZof*CvQ3Dx%+8oCbi4*m}OPX;l@+p#3WKT)NreZ|NaGz0Ln4")))
assert len(Aset)==len(PRICES)==398
margins=[];counts=[]
for ii,(ab,ed)in enumerate(sorted(Aset)):
 u,v,c=price33(ab,ed,ii);assert u=='pay';margins.append(-v);counts.append(c)
print('PASS 398/398 all rooted 020 mother orbits; exact deficits',sorted(collections.Counter(margins).items()),'column counts',min(counts),max(counts),flush=True)
