
from itertools import combinations,permutations
from collections import Counter
I=range(8);X=(53,77,83,106,154,166,169,212);T=tuple(sum((x>>j&1)<<i for i,x in enumerate(X)) for j in I)
def ks(m):return tuple(i for i in range(16) if m>>i&1)
def mask(v):return sum(1<<i for i in v)
def edges(X):return tuple((1<<i|1<<j)for i,j in combinations(I,2)if (X[i]&X[j]).bit_count()==1)
pe=edges(X);ne=edges(T);S=[]
for ap in combinations(I,3):
 for an in combinations(I,3):
  p=mask(ap);n=mask(an);dp=[(X[i]&n).bit_count()for i in ap];dm=[(T[j]&p).bit_count()for j in an]
  if sorted(dp)!=[2,2,3]or sorted(dm)!=[2,2,3]:continue
  a=ap[dp.index(3)];b=an[dm.index(3)];pb=p^(1<<a);nb=n^(1<<b)
  # y is negative double root of f (adjacent both pb); x is positive double root.
  y=[i for i in I if not n>>i&1 and T[i]&pb==pb];x=[i for i in I if not p>>i&1 and X[i]&nb==nb]
  if x and y and X[x[0]]>>y[0]&1:continue
  def leg(s,bank,core,ff,bb):return {e for e in bank if not e&core and (e&s[ff]).bit_count()==1 and (e&bb).bit_count()==1}
  nn=leg(X,ne,n,a,X[ks(pb)[0]]|X[ks(pb)[1]])
  pp=leg(T,pe,p,b,T[ks(nb)[0]]|T[ks(nb)[1]])
  S.append((len(x),len(y),pb,nb,p,n,a,b))
print('actual S',Counter((x,y)for x,y,*_ in S))
def Hboards():
 # Edge induced inside H-root contacts may only be matching; all outside H pair co-degrees checked.
 for perm in permutations(ne):
  words=tuple(zip(pe,perm));E=list(X)+list(T)
  if any(any((X[i]&n).bit_count()>1 for i in ks(p))or any((T[j]&p).bit_count()>1 for j in ks(n))for p,n in words):continue
  if any((p&q).bit_count()+(n&m).bit_count()>2 for (p,n),(q,m)in combinations(words,2)):continue
  if any(sum(bool(p>>i&1 and n>>j&1)for p,n in words)>2-(X[i]>>j&1)for i in I for j in I):continue
  g=[{i for i,(u,v)in enumerate(words)if k!=i and (p&u).bit_count()+(n&v).bit_count()==2}for k,(p,n)in enumerate(words)]
  left=set(I);bad=False
  while left:
   k=left.pop();U={k};fr={k}
   while fr:
    v=fr.pop();to=g[v]&left;left-=to;U|=to;fr|=to
   if sum(len(g[i])for i in U)!=2*len(U)-2:bad=True;break
  if not bad:yield dict(words)


from itertools import combinations_with_replacement as CR,product
from functools import cache
# Class m=2 or3: all signs have at most one exceptional arm. Sort by field and quotient overall sign swap.
profiles=lambda m: {min(tuple(sorted(ww)),tuple(sorted((z[1],z[0])for z in ww)))for w in range(m+1)for v in range(m+1)for ww in [tuple((int(k==w),int(k==v))for k in range(m))]}
C2=sorted(profiles(2));C3=sorted(profiles(3));allclasses=C2+C3
roles=[(c,s)for c in allclasses for s in set(c)]
def preds(c,own):return set((u,v,t)for cc in [c,tuple((b,a)for a,b in c)]for t,(u,v) in enumerate(cc)if (u,v)==own)
def match(d,J,biv,full,private,grid,mix):
 # For a flat direction, actual witness w has one H pair = biv and other pair d.
 jm=d&J
 if mix and jm:return False
 return True
@cache
def grids(rows,cols,ygrid):
 if min(rows+cols)<0 or sum(rows)!=sum(cols):return ()
 out=[]
 def dfs(i,u,bits):
  if i==5:
   if u==(0,0,0):out.append(bits)
   return
  for c in CR(range(3),rows[i]):
   d=tuple(c.count(k)for k in range(3))
   if any(w>z or w>y for w,z,y in zip(d,u,ygrid[3*i:3*i+3])):continue
   dfs(i+1,tuple(z-w for z,w in zip(u,d)),bits+sum(z<<(2*(3*i+k))for k,z in enumerate(d)))
 dfs(0,cols,0);return tuple(out)
@cache
def gridpass(rows,cols,Y,Hs,other):
 al=[]
 for m in other:
  R=tuple(a-int(m and i in Hs)for i,a in enumerate(rows))
  C0=tuple(a-int(m and i>0)for i,a in enumerate(cols))
  w=grids(R,C0,Y)
  if not w:return False
  al.append(w)
 if len(al)==1:return True
 # Each 2-bit digit sum at most 4; check physical capacities exactly; actual Y<=2.
 for u in al[0]:
  vgrid=tuple(Y[i]-(u>>(2*i)&3)for i in range(15))
  m=other[1]
  if grids(tuple(a-int(m and i in Hs)for i,a in enumerate(rows)),tuple(a-int(m and i>0)for i,a in enumerate(cols)),vgrid):return True
 return False
def samearm(m,other,domJ,domP,target,bb,a,fullJ,X0,locH,yg):
 # X0: 8 rows inside source private/old sign, entries on opposite sign. m=own mixed flag.
 # J: opposite sign includes fullJ and two biv; target lifts to one true H if own flat.
 opm=any(other);mT=m+sum(other)
 if mT>1:return False
 pp=ks(255^domP);bb0=(fullJ,)+ks(bb)
 # h private arm contacts J(t_j) and its cross to old-private vertices has the same degrees.
 rows=tuple((X0[i]&domJ).bit_count()for i in pp);cols=(1,2,2)
 hs=() if not opm else tuple(k for k,i in enumerate(pp)if target>>i&1)
 if not m:
  oldb=(target&domP).bit_count()
  if (opm and oldb)or (not opm and len(other)==2 and oldb!=2):return False
  # x outside own support so star reads old signed word target. Aggregate co-neighbor budget.
  if len(other)+1-mT>=2:
   if oldb==0 and not any(target>>i&1 and X0[i]>>fullJ&1 for i in pp):return False
 if opm and len(hs)!=2:return False
 return gridpass(rows,cols,tuple(yg[i][j]for i in pp for j in bb0),hs,other)
def classallow(D, grid=True):
 ids={v:k for k,v in D.items()}
 Y=[[2-(X[i]>>j&1)-sum(bool(p>>i&1 and n>>j&1)for p,n in D.items())for j in I]for i in I]
 Yt=list(zip(*Y))
 v=[];elig=[]
 for x,y,p,n,Jp,Jn,a,b in S:
  al=set()
  for h,(c,ss) in enumerate(roles):
   for flip in (0,1):
    own=ss[::-1]if flip else ss
    if own!=(x,y):continue
    ins=list(c);ins.remove(ss)
    ow=tuple(z[flip]for z in ins);ou=tuple(z[1-flip]for z in ins)
    # x=positive mixed, sign star pair n in J- with H other side = actual f+ pair.
    if not samearm(x,ow,Jn,Jp,(0 if x else ids[n]),n,a,b,X,None,Y):continue
    if not samearm(y,ou,Jp,Jn,(0 if y else D[p]),p,b,a,T,None,Yt):continue
    al.add(h)
  if roles.index((((0,0),(0,0),(1,1)),(1,1))) in al:elig.append((x,y,p,n,Jp,Jn,a,b,Y,D))
  prizes=[(1 if c==((0,0),(0,0))or c==((0,1),(1,0))else 2*int(ss==(0,0)))for h in al for c,ss in [roles[h]]if len(c)==2]
  v.append(max([0]+prizes))
 return elig,sum(v)


flatmats=((15,53,195,89,106,172,178,212),(15,53,195,89,114,156,170,228))
def enum36(ret):
 x,y,p,n,Jp,Jn,a,b,Y,D=ret
 ap=(a,)+ks(p);an=(b,)+tuple(next(j for j in ks(n)if not X[i]>>j&1)for i in ks(p))
 def choices(mid,m): 
  XX=T if mid else X;Ji=Jn if mid else Jp;Jo=Jp if mid else Jn
  jj=ap if mid else an
  yy=list(zip(*Y))if mid else Y;pp=ks(255^Ji)
  rows=tuple((XX[i]&Jo).bit_count()for i in pp)
  al=grids(rows,(1,2,2),tuple(yy[i][j]for i in pp for j in jj))
  out=[]
  for t in al:
   grid=tuple(t>>(2*i)&3 for i in range(15))
   cells=[tuple(pp[i]for i in range(5)for _ in range(grid[3*i+j]))for j in range(3)]
   mm=m if not mid else tuple(sum((r>>i&1)<<k for k,r in enumerate(m))for i in range(8))
   groups=[[k for k in range(5)if mm[3+k]>>j&1]for j in range(3)]
   assert sorted(sum(groups,[]))==list(range(5))
   for P in product(*[set(permutations(c))for c in cells]):
    v=[0]*5
    for ix,g in zip(P,groups):
     for i,j in zip(ix,g):v[j]=i
    out.append((tuple(v),grid))
  return out,tuple(yy[i][j]for i in pp for j in jj)
 def pairs(mid,m,k):
  aa,Y0=choices(mid,m);bb,Y1=choices(mid,k);assert Y1==Y0
  return [(u,w)for u,g in aa for w,h in bb if all(a+b<=t for a,b,t in zip(g,h,Y0))]
 def add(E,i,j):E[i]|=1<<j;E[j]|=1<<i
 def okay(E):return all((E[i]&E[j]).bit_count()<=2-((E[i]>>j)&1)for j in range(len(E))for i in range(j))
 hist=Counter()
 for m,k in product(flatmats,repeat=2):
  Pp=pairs(0,m,k);Pm=pairs(1,m,k)
  e=[v<<8 for v in X]+list(T)+[0]*20
  for b0,mat in ((16,m),(26,k)):
   p0=ap+tuple(range(b0,b0+5));p1=tuple(j+8 for j in an)+tuple(range(b0+5,b0+10))
   for i,r in enumerate(mat):
    for j in ks(r):add(e,p0[i],p1[j])
  for (cp,dp),(cn,dn) in product(Pp,Pm):
   E=e.copy()
   for off,v,z in ((16,cp,0),(21,cn,8),(26,dp,0),(31,dn,8)):
    for i,j in enumerate(v):add(E,off+i,z+j)
   hist['raw']+=1
   if not okay(E):continue
   hist['ready']+=1
   yield E,hist,(m,k),ap,an
 assert hist==Counter(raw=36864,ready=1768)
 print('coverage',hist,flush=True)

@cache
def dmats(m):
 mt=tuple(mask(i for i,t in enumerate(m)if t>>j&1)for j in I)
 pp=edges(m);nn=edges(mt);ans={}
 # Only the two predetermined unusual H words, positive biv pair plus opposite private,
 # and negative biv pair plus opposite private appear at these two points of the old host.
 for al in permutations(nn):
  D=tuple(zip(pp,al))
  b=next(v for u,v in D if u==6);a=next(u for u,v in D if v==6)
  if (a|b)&7:continue
  if any(any((m[i]&n).bit_count()>1 for i in ks(p))or any((mt[j]&p).bit_count()>1 for j in ks(n))for p,n in D):continue
  if any((p&q).bit_count()+(n&r).bit_count()>2 for (p,n),(q,r)in combinations(D,2)):continue
  Y=tuple(2-(m[i]>>j&1)-sum(bool(p>>i&1 and n>>j&1)for p,n in D)for i in I for j in I)
  if min(Y)<0:continue
  # Each occurrence is a physical 8x8 Y capacity.
  ans.setdefault((a,b),[]).append(Y)
 return {k:tuple(v)for k,v in ans.items()}
def pools(E,ap,an,mat,i):
 off=16+10*i;other=42-off
 po=tuple(ap)+tuple(range(off,off+5));mn=tuple(j+8 for j in an)+tuple(range(off+5,off+10))
 def w(k,V):return mask(h for h,t in enumerate(V)if E[k]>>t&1)
 req=[0]*64;aux=[]
 oldpriv=ks((65535^mask(ap)^mask(j+8 for j in an)))
 a=b=None
 for q in oldpriv:
  u=w(q,po);v=w(q,mn);assert u.bit_count()==v.bit_count()
  if u.bit_count()==2:
   if u==6:b=v
   elif v==6:a=u
   else:assert False
  if u.bit_count()==1:req[8*(u.bit_length()-1)+v.bit_length()-1]+=1
 Y=dmats(mat).get((a,b),())
 Y=tuple(tuple(z-q for q,z in zip(req,y)) for y in Y if all(z>=q for q,z in zip(req,y)))
 if not Y:return 0,(),()
 full=(1<<len(Y))-1;PP=[];NN=[]
 for s in (0,1):
  A=list(range(off+5*s,off+5*s+5));B=list(range(other+5*s,other+5*s+5))
  sig=[]
  for k in B:
   zj=w(k,mn if not s else po);assert zj.bit_count()==1;sig.append(zj.bit_length()-1)
  masks=[]
  for pe in permutations(range(5)):
   rr=Counter((8*(t+3)+sig[u] if not s else 8*sig[u]+t+3)for t,u in enumerate(pe))
   bits=mask(j for j,v in enumerate(Y)if all(v[k]>=a for k,a in rr.items()));masks.append((pe,bits))
  (NN if s else PP).extend(masks)
 return full,PP,NN
def ps(E,ap,an,ms):
 aa=[];bb=[]
 for i,m in enumerate(ms):
  full,P,N=pools(E,ap,an,m,i)
  if not full:return
  aa.append(dict(P));bb.append(dict(N))
 av=[]
 for s,A in enumerate((aa,bb)):
  opt=[]
  for p,v in A[0].items():
   if not v:continue
   inv=tuple(p.index(i)for i in range(5));w=A[1][inv]
   if not w:continue
   # Add these actual same-sign links; opposite-sign links add no common neighbors with old signed sites.
   ee=E.copy()
   for i,j in enumerate(p):
    x=16+5*s+i;y=26+5*s+j;ee[x]|=1<<y;ee[y]|=1<<x
   if any((ee[i]&ee[j]).bit_count()>2-((ee[i]>>j)&1) for j in range(16,36)for i in range(j)):continue
   opt.append((p,v,w))
  if not opt:return
  av.append(opt)
 for p,v,w in av[0]:
  for q,t,r in av[1]:
   if v&t and w&r:yield p,q

def Yopts(ret):
 D=ret[-1];Y=ret[-2];v=[(i,j)for i in I for j in I for _ in range(Y[i][j])];assert len(v)==64
 def mask0(z):return sum(1<<int(u)for u in z)
 ys0={ij:mask0(k for k,x in enumerate(v)if x==ij)for ij in set(v)}
 opts=[]
 for p,n in D.items():
  R=[2-(p>>i&1)-(X[i]&n).bit_count()for i in I];C0=[2-(n>>j&1)-(T[j]&p).bit_count()for j in I];assert sum(R)==sum(C0)==6
  RR=[(tuple(I0),mask0(I0))for I0 in []]; by=[]
  for i,t in enumerate(R):
   op=[]
   for S0 in combinations([k for k,(a,b)in enumerate(v)if i==a],t):
    cols=tuple(v[k][1]for k in S0);op.append((cols,mask0(S0)))
   by.append(op)
  order=sorted(I,key=lambda i:len(by[i]));vv=[]
  def rec(k,C,M):
   if k==8:vv.append(M);return
   for cj,b in by[order[k]]:
    cc=C.copy()
    for j in cj:cc[j]-=1
    if min(cc)>=0:rec(k+1,cc,M|b)
  rec(0,C0,0);opts.append((p|n<<8,vv))
 return ys0,opts

def hfboards(E,ret,ap,an,basis):
 Y,wo=basis;idsall=Y.copy();idx=[]
 for j in range(16,36):
  p=(E[j]&255).bit_length()-1;n=((E[j]>>8)&255).bit_length()-1
  assert (E[j]&65535).bit_count()==2 and p>=0 and n>=0
  a=idsall[p,n];q=a&-a
  if not q:return []
  idsall[p,n]^=q;idx.append(q)
 # Compress old 64 Y actual labels to h,k twenty ray indices via lookup per 8-bit chunk.
 per=[]
 for i in range(8):
  V=[0]*256
  for j,q in enumerate(idx):
   r=q>>(8*i)
   if 1<=r<256:
    for t in range(256):
     if t&r:V[t]|=1<<(16+j)
  per.append(dict((x,V[x])for x in range(256)))
 def small(m):return sum(tb[m>>(8*i)&255]for i,tb in enumerate(per))
 Jp=mask(ap);Jn=mask(j+8 for j in an);JJ=Jp|Jn
 fs=[]
 for off in (16,26):
  P=Jp|(31<<off);N=Jn|(31<<(off+5))
  H=mask(j for j in range(16)if not(JJ>>j&1)and(E[j]&P).bit_count()==2)
  assert H.bit_count()==2
  Z=mask(j for j in range(16)if not(JJ>>j&1)and not(E[j]&P));assert Z.bit_count()==2
  fs.append((P,N,H,Z))
 V=[]
 for base,words in wo:
  nh=(base&JJ).bit_count()
  opts=[]
  for w in {small(t)|base for t in words}:
   good=True;h=[]
   for P,N,H,Z in fs:
    a=(w&P).bit_count()
    if a!=(w&N).bit_count()or a>2 or a+2-nh>=4 or (a==2 and w&H):good=False;break
    h.append(a)
   if not good or sum(h)-nh>=4:continue
   if any((w&E[i]).bit_count()>2-(w>>i&1)for i in range(36)):continue
   if any((E[i]&E[j]).bit_count()>=2-(E[i]>>j&1)for i,j in combinations(ks64(w),2)):continue
   opts.append(w)
  if not opts:return []
  V.append(opts)
 return V
def ks64(w):
 while w:
  b=w&-w;w^=b;yield b.bit_length()-1
def addm(e,p,q):
 E=e.copy()
 for s,pm in enumerate((p,q)):
  for i,j in enumerate(pm):
   x=16+5*s+i;y=26+5*s+j;E[x]|=1<<y;E[y]|=1<<x
 return E

def solid(e,mp,F):
 bp=mask(mp);fs=[(255,255<<8), (mask(F[0])|(31<<16),mask(8+j for j in F[1])|(31<<21)),(mask(F[0])|(31<<26),mask(8+j for j in F[1])|(31<<31))]
 if any((e[i]&e[j]).bit_count()>2-((e[i]>>j)&1)for i,j in combinations(range(len(e)),2)):return 'codeg'
 for po,ne in fs:
  H=Z=0
  for i,v in enumerate(e):
   if (po|ne)>>i&1:continue
   h=(v&po).bit_count()
   if h!=(v&ne).bit_count()or h>2:return 'height'
   if h==2:H|=1<<i
   if h==0:Z|=1<<i
  hcnt=H.bit_count();zc=Z.bit_count()
  if hcnt>8 or zc>11 or any(e[i]&H for i in ks64(H)):return 'HZ'
  if sum((e[i]&Z).bit_count()for i in ks64(Z))>10:return 'Zedges'
  rem=Z
  while rem:
   q=rem&-rem;fr=bag=q
   while fr:
    v=fr&-fr;fr^=v;x=e[v.bit_length()-1]&Z&~bag;fr|=x;bag|=x
   if sum((e[i]&bag).bit_count()for i in ks64(bag))!=2*bag.bit_count()-2:return 'Zcycle'
   rem&=~bag
  for i,v in enumerate(e):
   if (po|ne)>>i&1:continue
   h=(v&po).bit_count();z=(v&Z).bit_count();hh=(v&H).bit_count()
   if not( z-hh-(8-hcnt)<=3*h-2<=z-hh+(11-zc)):return 'H2Z'
 return 'hold'
def psd(E,mode):
 n=len(E)
 G=[[(27*(i==j)-9*((E[i]>>j)&1)+1)if not mode else 11*(4*(i==j)+((E[i]>>j)&1))-2 for j in range(n)]for i in range(n)]
 den=1
 for k in range(n):
  p=G[k][k]
  if p<0:
   print('negative exact Bareiss pivot',k,p,den,flush=True);return False
  if not p:
   if any(G[i][k]for i in range(k+1,n)):
    print('zero diagonal with nonzero off diagonal',k,[G[i][k]for i in range(k+1,n)if G[i][k]],flush=True);return False
   continue
  for i in range(k+1,n):
   for j in range(k+1,i+1):
    v=(p*G[i][j]-G[i][k]*G[j][k]);assert v%den==0;G[i][j]=v//den
  den=p
 return True
def make44(E,v):
 H=list(E)+list(v)
 for j,w in enumerate(v):
  for i in ks64(w):H[i]|=1<<(36+j)
 return H
def auts():
 # The C8 incidence has distinct columns. For each image of the old positive cycle,
 # map columns by their transformed supports and test exactly.
 out=[]
 for perm in permutations(I):
  if set(mask(perm[j]for j in ks(t))for t in pe)!=set(pe):continue
  cols=tuple(mask(perm[j]for j in ks(t))for t in T)
  if set(cols)!=set(T):continue
  out.append((perm,tuple(T.index(x)for x in cols)))
 return tuple(out)
A=auts();print('auts',len(A),flush=True)
def orbit(E):
 a,b,p,n,Jp,Jn,jr,js,Y,D=E;act=lambda u,perm: mask(perm[j]for j in ks(u));out=[]
 for pi,pm in A:
  E1=tuple(sorted((act(u,pi),act(v,pm))for u,v in D.items()))
  out.append((act(Jp,pi),act(Jn,pm),E1))
 return set(out)

# Regenerate the two possible signed C8 matrices of a fully flat, J-ordered petal.
def flatcheck():
 mats=set()
 for m in (X,T):
  for ap in permutations(I,3):
   for an in permutations(I,3):
    if not all(((m[i]>>j)&1)==int(k!=l or k==0)for k,i in enumerate(ap)for l,j in enumerate(an)):continue
    pp=set(I)-set(ap);nn=set(I)-set(an)
    if any((m[i]&mask(an)).bit_count()!=1 for i in pp)or any(sum((m[i]>>j)&1 for i in ap)!=1 for j in nn):continue
    zz=[]
    for v in permutations(nn):
     ix=an+v;prefix=tuple(mask(k for k,j in enumerate(ix)if m[i]>>j&1) for i in ap)
     rem=tuple(sorted(mask(k for k,j in enumerate(ix)if m[i]>>j&1)for i in pp))
     zz.append(prefix+rem)
    mats.add(min(zz))
 assert mats==set(flatmats)
flatcheck()
def verify():
 replay=[classallow(D0)for D0 in Hboards()]
 assert len(replay)==1816 and max(pay for es,pay in replay)==27
 eligible=[u for es,pay in replay for u in es]
 print('PASS all 1816 necessary H boards, max twice pair-only root price 27',flush=True)
 keys={(r[4],r[5],tuple(sorted(r[-1].items())))for r in eligible}
 assert len(keys)==len(eligible)==8 and len(A)==8 and orbit(eligible[0])==keys
 ret=eligible[0];basis=Yopts(ret)
 stat=Counter();exts=0
 for idx,(e,h,ms,ap,an)in enumerate(enum36(ret)):
  for p,q in ps(e,ap,an,ms):
   E=addm(e,p,q);v=hfboards(E,ret,ap,an,basis)
   if not v:stat['singleH']+=1;continue
   stat['passed']+=1
   for t in product(*v):
    exts+=1;ed=make44(E,t);z=solid(ed,range(36,44),(ap,an))
    if z=='hold':
     for i in (0,1):
      if not psd(ed,i):z='PSD'+str(i);break
    stat[z]+=1
  if idx%300==0:print('36 boards',idx,dict(stat),flush=True)
 assert idx+1==1768 and exts==26 and stat==Counter(singleH=4214,passed=18,codeg=8,PSD0=18)
 print('PASS every survivor in the 8-root orbit; 4232 three-field completions, 4214 empty H word, 26 combined panels: 8 overfull pairs, 18 fail exact PSD')
verify()

