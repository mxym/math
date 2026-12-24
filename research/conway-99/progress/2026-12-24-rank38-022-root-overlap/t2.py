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
    if any((gpos&nearR[k]).bit_count()>2 for k in range(14)if k not in gp+gn):continue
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
def pcheck(a,b,fp,fn):
 i,ap,an=a;j,bp,bn=b
 if i==j:return False
 pp=ap&bp;nn=an&bn;pn=ap&bn;np=an&bp
 pc=pp.bit_count();nc=nn.bit_count();a0=pn.bit_count();a1=np.bit_count();z=pc+nc-a0-a1
 if abs(z)>8 or abs(z)==7 or z==-8:return False
 if z>=4:
  if a0 or a1 or (max(pc,nc)>3 if z<8 else pc!=4 or nc!=4):return False
 elif z<=-4:
  if pc or nc or max(a0,a1)>3:return False
 elif z>0:
  if a0>1 or a1>1:return False
 elif z<0:
  if pc>1 or nc>1:return False
 if z<=1: 
  if (pp&~fn).bit_count() > int(z>=-1) or (nn&~fp).bit_count()>int(z>=-1):return False
 if i//4==j//4 and (i^j) in (1,2) and z<1:return False
 # Native pair dot z=2 allowed (isotropic centered f shift).
 return True

def nativepass(verts,zmat):
 if len(verts)<5:return True
 def rd(u):
  G=[[zmat[i][j]for j in u]for i in u];rr=0;dt=1
  for c in range(len(u)):
   j=next((j for j in range(rr,len(u))if G[j][c]%7),None)
   if j is None:continue
   if j!=rr:G[j],G[rr]=G[rr],G[j];dt=-dt
   y=G[rr][c]%7;dt=dt*y%7;v=pow(y,-1,7)
   for j in range(rr+1,len(u)):
    h=G[j][c]*v%7
    if h:
     for k in range(c,len(u)):G[j][k]=(G[j][k]-h*G[rr][k])%7
   rr+=1
  return rr,dt%7
 if len(verts)>5 and rd(verts)[0]>5:return False
 for st in itertools.combinations(verts[:-1],4):
  r,d=rd(st+(verts[-1],))
  if r==5 and d not in (1,2,4):return False
 return True
def jointclique(vvs,fp,fn,cm):
 n=len(vvs);a0=[0]*n;a1=[0]*n;Z=[[0]*n for _ in range(n)]
 for i in range(n):
  p1,p2,p3,_=vvs[i]
  for j in range(i):
   q1,q2,q3,_=vvs[j]
   z=(p2&q2).bit_count()+(p3&q3).bit_count()-(p2&q3).bit_count()-(p3&q2).bit_count()-2;Z[i][j]=Z[j][i]=z%7
   if pcheck(vvs[i][:3],vvs[j][:3],fp,fn):
    a0[i]|=1<<j;a0[j]|=1<<i
    if abs(z+2)!=6 and z+2 not in (-5,-4):a1[i]|=1<<j;a1[j]|=1<<i
 @cache
 def check(V):
  return nativepass(V,Z)
 def get(P,adj):
  best=0
  def visit(P,k,V):
   nonlocal best
   if not P:best=max(best,k);return
   done=P;order=[];cols=[];c=0
   while done:
    c+=1;q=done
    while q:
     m=q&-q;u=m.bit_length()-1;order.append(u);cols.append(c);done^=m;q=(q^m)&~adj[u]
   for ix in range(len(order)-1,-1,-1):
    if k+cols[ix]<=best:return
    u=order[ix];bit=1<<u
    if check(V+(u,)):visit(P&adj[u],k+1,V+(u,))
    P^=bit
   best=max(best,k)
  visit(P,0,())
  return best
 @cache
 def cached(P):return len({vvs[i][0]for i in inds(P)}),get(P,a1),get(P,a0)
 adm=[(0,0,0)]*NC
 for c in inds(cm):
  Q=sum(1<<j for j,x in enumerate(vvs)if (x[3]>>c)&1)
  adm[c]=cached(Q)
 return adm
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
de=[[(i,j)for i,j in C(range(8),2) if len(ends(i,j,t))==1] for t in [False,True]]
allk=[];CT=[]
for perm in itertools.permutations(range(8)):
 near=[de[1][j]for j in perm];wf=[set(a)|{8+j for j in b}for a,b in zip(de[0],near)]
 if any(any(sum(X[i][j]for j in n)>1 for i in a)or any(sum(X[i][j]for i in a)>1 for j in n) for a,n in zip(de[0],near)):continue
 if any(len(w&z)>2 for w,z in C(wf,2)):continue
 H=[[int(i in way)for way in wf]for i in range(16)]
 T=[[2-X[i][j]-sum(x*y for x,y in zip(H[i],H[8+j]))for j in range(8)]for i in range(8)]
 if min(map(min,T))<0:continue
 allk.append(perm);CT.append(T)
assert len(allk)==1820
@cache
def reqH(a,b):
 i=de[0].index(tuple(sorted(a)));j=de[1].index(tuple(sorted(b)))
 return sum(1<<k for k,O in enumerate(allk) if O[i]==j)
@cache
def reqY(i,j,m):return sum(1<<k for k,T in enumerate(CT) if T[i][j]>=m)
@cache
def torb(perm,k):
 remap=[M.index(((v<<k)|(v>>(8-k)))%256) for v in M]
 ret=[-1]*8
 for i,j in enumerate(perm):
  a=tuple(sorted((s+k)%8 for s in de[0][i]));b=tuple(sorted(remap[s] for s in de[1][j]))
  ret[de[0].index(a)]=de[1].index(b)
 return tuple(ret)
idx={t:i for i,t in enumerate(allk)}
rootcaps=collections.defaultdict(dict)
def insertcore(L,cm,cost,res):
 hh=[]
 for p in P:
  a=tuple(i for i in range(2,8)if (nearR[p]<<14)&(1<<L[i]));b=tuple(i for i in range(2,8)if (nearR[p]<<14)&(1<<L[8+i]))
  assert len(a)==len(b);hh.append((a,b))
 hcnt=sum(len(a)==2 for a,b in hh)
 for k in inds(cm):
  sc=tuple(cost[k])
  for aa,bb in MPs[CC[k]]:
   pc=tuple(sorted(aa[:2]));nc=tuple(sorted(bb[:2]));dp=de[0].index(pc);mask=reqH(pc,nc);ys=collections.Counter()
   for a,b in hh:
    if len(a)==2:
     mask&=reqH(tuple(sorted(aa[t]for t in a)),tuple(sorted(bb[t]for t in b)))
    elif len(a)==1:ys[aa[a[0]],bb[b[0]]]+=1
   for (i,j),n0 in ys.items():mask&=reqY(i,j,n0)
   if hcnt>1:continue
   for i,O in enumerate(sc):
    key=(dp,i,hcnt);D=rootcaps[key]
    D[O]=D.get(O,0)|mask
import sys
freq=collections.Counter();raw=0;bp=0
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
  cost=jointclique(vvs,5|fp<<14,10|fn<<14,cm)
  insertcore(L,cm,cost,0)
  top=max(w[0]for w in cost);freq[top]+=1;raw+=sum(w[0]for w in cost)
  if top>bp:bp=top;print('new',bp,pos,neg,flush=True)
print('freq',sorted(freq.items()),'weighted degrees',raw,flush=True)

def fetch(O,r,k,hcnt):
 a=de[0][r][0];rot=(-a)%8;rc=tuple(sorted((j+rot)%8 for j in de[0][r]));ri=de[0].index(rc);ii=idx[torb(O,rot)]
 return max((w for w,m in rootcaps[ri,k,hcnt].items()if m&(1<<ii)),default=0)
histo=collections.Counter()
for O in allk:
 near=[de[1][j]for j in O];ts=[sum(X[i][j]for i in a for j in b)for a,b in zip(de[0],near)]
 A=[r for r,t0 in enumerate(ts) if t0==2]
 def kcap(k):
  q0=[fetch(O,r,k,0)for r in A];q1=[fetch(O,r,k,1)for r in A]
  return sum(q0)+sum(sorted([max(0,v-w)for v,w in zip(q1,q0)],reverse=True)[:2])
 histo[8-len(A),kcap(0),kcap(1),kcap(2)]+=1

h2tab=[[max(x[j]+x[0]for x in histo if x[0]==k)for j in range(1,4)]for k in range(9)]
print('Twice per-oriented-f prices, each row indexed by #type-one roots; rank-free / rank38 no018&no020 / rank38 unrestricted:',h2tab)
assert sum(freq.values())==2490 and len(Pset)==97 and sum(len(S[hist((a[:2],a[2:4],a[4:]))])for a in Pset)==3073
assert max(x[0]for x in h2tab)==42
assert max(x[1]for x in h2tab)==30
print('PASS: rank-free <=21*N016 selected overlaps and rank38 no018 & no020 <=15*N016; see also the last native no-missing-shell column.')
assert max(x[2] for x in h2tab)==32
