"""Exact conditional-vertex extension on the first-stage residual census."""
from pathlib import Path
import base64,gzip,hashlib,json,sys
s=Path(__file__).with_name('double3_price.py').read_bytes()
assert hashlib.sha256(s).hexdigest()=='acc3f07e59c7ede1ecd7ec2d60078612cef8e4361bdb044d817fb91066c9447d'
exec(s.decode().split('def shell(')[0])
def shell(x,y,boards,wantlp=True):
 aa,bb,cc,dd=y
 y=(aa,bb,cc,dd)
 p,u,m,n=x;S=bm(x);SY=bm(y);priv=[i for i in V if i not in x];priv2=[i for i in V if i not in y]
 ll={**dict(zip(y,x)),**dict(zip(priv2,range(16,28)))};V28=range(28);ALL=(1<<28)-1
 gmask=lambda w:bm(ll[i]for i in members(w))
 gfull=gmask(F)
 seed=[0]*28
 for i,j in combinations(V,2):
  if ed(i,j):
   for a,b in ((i,j),(ll[i],ll[j])):
    seed[a]|=1<<b;seed[b]|=1<<a
 pairs=list(combinations(V28,2))
 cols=sorted(set(w|gmask(h) for w in ext for h in ext if w&S==gmask(h)&S))
 wext=len(cols);allb=(1<<len(cols))-1
 def fg(ips):return sum(1<<k for k,w in enumerate(cols)if ips(w))
 P=[fg(lambda w:bit(w,i)) for i in V28]
 high=[fg(lambda w:(w&ms).bit_count()==4) for ms in (F,gfull)]
 def u(ls):
  s=0
  for l in ls:s|=l
  return s
 def ge23(ls):
  a=b=c=0
  for t in ls:
   c|=b&t;b|=a&t;a|=t
  return b,c
 rows=[allb]+P+[P[i]&P[j] for i,j in pairs]+high
 for fmask,gmask0 in [(F,F),(gfull,gfull)]:
  rows.append(fg(lambda w:(w&fmask).bit_count()==0))
 hist=Counter();seps=[];remain=[]
 for seq in boards:
  G=seed[:]
  for i,w in zip(priv,seq):
   G[i]|=gmask(w&~SY)
   for j in priv2:
    if bit(w,j):G[ll[j]]|=1<<i
  active=allb;rhs=[71]+[14-v.bit_count() for v in G]+[2-bit(G[i],j)-(G[i]&G[j]).bit_count()for i,j in pairs]
  for k,ms in enumerate((F,gfull)):
   rhs.append(8-sum((G[i]&ms).bit_count()==4 for i in V28 if not bit(ms,i)))
  for k,ms in enumerate((F,gfull)):
   # number of exterior blind vertices: 83 outside, 80 cross-edges per shore minus twice H2; total unique external nonblind = 80−8=72, so 11 zero
   rhs.append(11-sum(not(G[i]&ms) for i in V28 if not bit(ms,i)))
  if min(rhs)<0:hist['neg']+=1;continue
  for i in V28:
   s,t=ge23(P[j]for j in V28 if bit(G[i],j))
   active&=~(t|(s&P[i]))
   for h,ms in enumerate((F,gfull)):
    if not bit(ms,i) and (G[i]&ms).bit_count()==4:active&=~(high[h]&P[i])
  active&=~u(rr for rr,r in zip(rows,rhs)if r==0)
  if any(r>0 and not(rr&active)for rr,r in zip(rows,rhs)):
   hist['empty']+=1;continue
  act=[i for i in range(wext)if bit(active,i)]
  yield G,F,gfull,[cols[i]for i in act]


Wp=[w for w in ext if w.bit_count()==4];M=[tuple(members(w))for w in Wp]
pos=sorted(set(y[:2]for y in M));neg=sorted(set(y[2:]for y in M));E=[(q,r)for q in range(8)for r in range(8,16)];emap={qr:1<<i for i,qr in enumerate(E)}
sl=[[(neg.index(g[2:]),g,sum(emap[i,j]for i in g[:2]for j in g[2:]if ed(i,j)))for g in M if g[:2]==a]for a in pos]
Ncase=Counter();codes=[]
def go(k,used,Eseen,L):
 if k==8:
  Ncase[(sum(ed(i,j)for g in L for i in g[:2]for j in g[2:]),sum(1 for g in L if ed((N[g[0]]&N[g[1]]).bit_length()-1,(N[g[2]]&N[g[3]]).bit_length()-1)))]+=1
  codes.append(tuple(bm(g)for g in L));return
 for j,g,e in sl[k]:
  if not bit(used,j) and not(e&Eseen):go(k+1,used|1<<j,Eseen|e,L+[g])
go(0,0,0,[])

assert len(codes)==1820
def deck_counts(c):
 from collections import Counter
 h=Counter(c);h[0]=11
 for p in range(8):
  for q in range(8,16):
   z=(1<<p)|(1<<q);h[z]=2-ed(p,q)-sum((v&z)==z for v in c)
 assert min(h.values())>=0 and sum(h.values())==83
 return h
def deckres(G,msk,perm,cands):
 # each perm entry is the actual index of an original field site
 ix={a:k for k,a in enumerate(perm)}
 ks=tuple(perm)
 def mapped(w):
  return sum(bit(w,i)<<k for k,i in enumerate(ks))
 fixed=Counter(mapped(v)for j,v in enumerate(G)if not bit(msk,j))
 remain=99-len(G)
 access=Counter(mapped(t)for t in cands)
 seen=set(fixed)&set(Wp)
 compatible=[]
 for c in codes:
  if not seen<=set(c):continue
  h0=Dset[c];h={v:h0[v]-fixed.get(v,0)for v in h0}
  if min(h.values())<0 or any(n and not access.get(v) for v,n in h.items()):continue
  assert sum(h.values())==remain
  compatible.append(h)
 return compatible
Dset={c:deck_counts(c) for c in codes}
def maps(x,y,which):
 a,b,c,d=y
 ov=(a,b,d,c) if which=='Z' else y
 pv=[i for i in V if i not in ov]
 ll={**dict(zip(ov,x)),**dict(zip(pv,range(16,28)))}
 return list(V),[ll[i]for i in V]


def matrix_exact(g):
 n=len(g)
 for sc,c,diag in ((11,-2,42),(-9,1,28)):
  A=[[diag if i==j else c+sc*bit(g[i],j)for j in range(n)]for i in range(n)]
  last=1
  for k in range(n):
   v=A[k][k];row=A[k]
   if v<0:return False
   if v==0:
    if any(row[k+1:]):return False
    continue
   for i in range(k+1,n):
    B=A[i];t0=row[i]
    for j in range(i,n):B[j]=(v*B[j]-t0*row[j])//last
   last=v
 return True

matrix_ok=matrix_exact
def socket(G,cs,Fm,Gm,mp,mq,fd,gd,p,u,outmax=100000):
 n=len(G);reverse=lambda w,m:sum(bit(w,j)<<i for j,i in enumerate(m));S=Fm&Gm
 FF=[reverse(w,mp)for w,k in sorted(fd.items())for rep in range(k)if bit(reverse(w,mp),p)]
 GG=[reverse(w,mq)for w,k in sorted(gd.items())for rep in range(k)if bit(reverse(w,mq),p)]
 assert len(FF)==len(GG)==14-G[p].bit_count()
 gs=Counter(GG);m=len(FF);Gdom=set(cs)
 vs=range(n);eold=G[p];rhs=[[2-bit(G[i],j)-(G[i]&G[j]).bit_count()if i!=j else 14-G[i].bit_count()for j in vs]for i in vs]
 dmd=[sum(1<<i for i in vs if v&(1<<i)) for v in cs[:0]]
 out=[];stats=Counter()
 def match(W):
  g=[G[i]|sum(bit(w,i)<<(n+j)for j,w in enumerate(W))for i in vs]+list(W)
  if any((g[i]&g[j]).bit_count()>2-bit(g[i],j) for i in range(len(g))for j in range(i)):return
  if any((g[i]&g[p]).bit_count()!=1 for i in vs if bit(eold,i)):return
  L=[i for i,w in enumerate(W)if not (w&eold)]
  def gnext(L,E):
   if not L:
    g0=g[:]
    for a,b in E:g0[n+a]|=1<<(n+b);g0[n+b]|=1<<(n+a)
    for a in range(n,len(g0)):
     if (g0[a]&g0[p]).bit_count()!=1:return
    if any((g0[i]&g0[j]).bit_count()>2-bit(g0[i],j) for i in range(len(g0))for j in range(i)):return
    stats['raw']+=1
    # narrow by real equidistance. Any matrix rejection must be exacted before using.
    if not matrix_ok(g0):return
    out.append((tuple(W),tuple(E)));return
   a=L[0]
   for k,b in enumerate(L[1:],1):
    if (W[a]&W[b]).bit_count()>1 or any((W[a]&ms).bit_count()==(W[b]&ms).bit_count()==4 for ms in (Fm,Gm)):continue
    gnext(L[1:k]+L[k+1:],E+[(a,b)])
  gnext(L,[])
 def rec(k,W):
  if k==m:
   stats['match']+=1;match(W);return
  f=FF[k]
  for g,c in list(gs.items()):
   if c==0 or (f&S)!=(g&S):continue
   w=f|g
   if k and FF[k-1]==f and w<W[-1]:continue
   if w not in Gdom or any((w & t).bit_count()>2 for t in W):continue
   edges=[i for i in vs if bit(w,i)]
   if any(rhs[i][j]<1 for i in edges for j in edges if j<=i):continue
   for i in edges:
    for j in edges:
     if j<=i:rhs[i][j]-=1
   gs[g]-=1;rec(k+1,W+[w]);gs[g]+=1
   for i in edges:
    for j in edges:
     if j<=i:rhs[i][j]+=1
 rec(0,[])
 return out,stats

def gram_screen(G,masks):
 n=len(G);nvs=list(range(n))
 for scalar,constant,diag in ((11,-2,42),(-9,1,28)):
  def ent(i,j):return diag if i==j else constant+scalar*bit(G[i],j)
  B=[];dep=[];C=[];D=1
  for i in nvs:
   vs=[ent(i,j)for j in B]
   u=[sum(a*b for a,b in zip(r,vs))for r in C]
   for j in dep:
    if D*ent(i,j)!=sum(ent(j,k)*v for k,v in zip(B,u)):return []
   det=D*diag-sum(a*b for a,b in zip(vs,u))
   if det<0:return []
   if det==0:dep.append(i);continue
   C=[[(det*z+u[k]*u[l])//D for l,z in enumerate(cc)]+[-u[k]]for k,cc in enumerate(C)]+[[-v for v in u]+[D]]
   B.append(i);D=det
  rowsums=[sum(r) for r in C];K=D*diag-constant**2*sum(rowsums)
  aa=[0]*n;pair2=[[0]*n for _ in nvs]
  for k,i in enumerate(B):
   aa[i]=-2*constant*scalar*rowsums[k]-scalar**2*C[k][k]
   for l,j in enumerate(B):pair2[i][j]=-2*scalar**2*C[k][l]
  ac=[]
  for j in dep:
   raw=[ent(j,k)for k in B]
   v=[sum(a*b for a,b in zip(raw,r))for r in C]
   cc0=constant*(D-sum(v));c0=[0]*n
   for i,z in zip(B,v):c0[i]=-scalar*z
   c0[j]=scalar*D;ac.append((cc0,c0))
  pm=bm(B);memo={0:K}
  def q(s):
   if s in memo:return memo[s]
   lo=s&-s;i=lo.bit_length()-1;rr=s^lo;z=q(rr)+aa[i]
   ww=rr;tabs=pair2[i]
   while ww:
    m=ww&-ww;z+=tabs[m.bit_length()-1];ww^=m
   memo[s]=z;return z
  stay=[]
  for w in masks:
   if q(w&pm)<0:continue
   if ac:
    ii=[i for i in nvs if bit(w,i)]
    if any(c+sum(r[i]for i in ii)for c,r in ac):continue
   stay.append(w)
  masks=stay
 return masks

def starG(G,sp):
 n=len(G);W,E=sp
 g=[G[i]|sum(bit(w,i)<<(n+j)for j,w in enumerate(W))for i in range(n)]+list(W)
 for a,b in E:g[n+a]|=1<<(n+b);g[n+b]|=1<<(n+a)
 return g
def singlecheck(G0,g,mp,mq,fd,gd,cs,Fm,Gm,p,cert,sets=None):
 o=len(G0);n=len(g);old=(1<<o)-1;ky=lambda w,m:sum(bit(w,i)<<j for j,i in enumerate(m))
 f=Counter(fd);h=Counter(gd)
 for i in range(o,n):f[ky(g[i]&old,mp)]-=1;h[ky(g[i]&old,mq)]-=1
 if min(f.values())<0 or min(h.values())<0:return "negative",0
 pe=g[p]&~old; P=[i for i in range(o,n)if bit(pe,i)]
 X=[[sum(1<<i for i in v)for v in combinations(P,k)]for k in range(3)]
 need=[];forbid=[0]*n
 for i,gi in enumerate(g):
  for j in range(i):
   r=2-bit(gi,j)-(gi&g[j]).bit_count()
   if r<0:return "over",0
   if r==0:forbid[i]|=1<<j;forbid[j]|=1<<i
   else:need.append((i,j))
 F2=sum(1<<i for i in range(n) if not bit(Fm,i)and(g[i]&Fm).bit_count()==4)
 G2=sum(1<<i for i in range(n) if not bit(Gm,i)and(g[i]&Gm).bit_count()==4)
 can=[]
 for w in cs:
  if bit(w,p)or f[ky(w,mp)]==0 or h[ky(w,mq)]==0:continue
  k=2-(g[p]&w).bit_count()
  if not 0<=k<=2:continue
  for t in X[k]:
   v=w|t
   if (w&Fm).bit_count()==4 and v&F2 or (w&Gm).bit_count()==4 and v&G2:continue
   q=v
   while q:
    b=q&-q;q-=b;i=b.bit_length()-1
    if q&forbid[i]:break
   else:
    if all((b&v).bit_count()<=2-bit(v,i)for i,b in enumerate(g)):can.append(v)
 def allcovered(cs):
  row=[0]*n
  for v in cs:
   q=v
   while q:
    b=q&-q;q-=b;row[b.bit_length()-1]|=v
  return all(bit(row[i],j)for i,j in need)
 if not allcovered(can):return 'noRow',0
 can=gram_screen(g,can)
 if not allcovered(can):return 'noGramRow',len(can)
 if cert is None:return "alive",len(can)
 assert cert and all(type(i)is int and type(a)is int and a for i,a in cert)
 assert len(set(i for i,a in cert))==len(cert)
 f0=f;h0=h
 if sets is not None:
  f0={v:k for v,k in f.items()if v in sets[0]};h0={v:k for v,k in h.items()if v in sets[1]}
 pairs=list(combinations(range(n),2));rhs=[99-n]+[14-w.bit_count()for w in g]+[2-bit(g[i],j)-(g[i]&g[j]).bit_count()for i,j in pairs]+list(f0.values())+list(h0.values())
 assert all(0<=i<len(rhs)for i,a in cert) and sum(a*rhs[i]for i,a in cert)<0
 y=dict(cert); offset=1+n+len(pairs);fk={v:y.get(offset+i,0)for i,v in enumerate(f0)};hk={v:y.get(offset+len(f0)+i,0)for i,v in enumerate(h0)}
 # Each allowed unit of mass is >=0 on every actual outer station; matching RHS is strictly negative.
 ie={pr:y.get(1+n+i,0)for i,pr in enumerate(pairs)}
 for w in can:
  su=[i for i in range(n)if bit(w,i)]
  val=y.get(0,0)+sum(y.get(1+i,0) for i in su)+sum(ie[ij]for ij in combinations(su,2))+fk.get(ky(w,mp),0)+hk.get(ky(w,mq),0)
  assert val>=0
 return 'intPrice',len(cert)

def group_replay(z,input_groups):
 x,y,s,p0,volume,rest,stats,proof=z
 x,y,s=map(tuple,(x,y,s));G,Fm,Gm,cs=next(shell(x,y,[s]));mp,mq=maps(x,y,'B');fs,gs=deckres(G,Fm,mp,cs),deckres(G,Gm,mq,cs)
 ky=lambda w,mp:sum(bit(w,i)<<j for j,i in enumerate(mp))
 def bins(ids,D,k):
  aa={}
  for i in ids:
   key=tuple(sorted((w,z)for w,z in D[i].items()if z and bit(w,k)));aa.setdefault(key,[]).append(i)
  return list(aa.values())
 def broad(D):
  k={w for d in D for w in d};mx={w:max(d.get(w,0)for d in D)for w in k};ex={w for w in k if all(d.get(w,0)==mx[w] for d in D)};return mx,ex
 unseen=[];hh=Counter()
 def visit(I,J,t):
  if t is None:
   assert len(I)==len(J)==1;unseen.append((I[0],J[0]));hh['rem']+=1;return
  tag=t[0]
  if tag in ('f','g'):
   n=t[1];ll=I if tag=='f'else J;assert 0<n<len(ll)and len(t)==4
   if tag=='f':visit(I[:n],J,t[2]);visit(I[n:],J,t[3])
   else:visit(I,J[:n],t[2]);visit(I,J[n:],t[3])
   return
  if tag=='split':
   p=t[1];assert p in x;aa=bins(I,fs,mp.index(p));bb=bins(J,gs,mq.index(p));assert len(t[2])==len(aa)*len(bb)
   for z,(ia,jb)in zip(t[2],product(aa,bb)):visit(ia,jb,z)
   return
  f,E=broad([fs[i]for i in I]);h,H=broad([gs[j]for j in J])
  if tag=='s':
   p=t[1];assert p in x and len(bins(I,fs,mp.index(p)))==len(bins(J,gs,mq.index(p)))==1
   ss,_=socket(G,cs,Fm,Gm,mp,mq,f,h,p,x[x.index(p)^1]);assert len(ss)==len(t[2])
   for sp,(k,v) in zip(ss,t[2]):
    q,u=singlecheck(G,starG(G,sp),mp,mq,f,h,cs,Fm,Gm,p,v if k=='intPrice'else None,(E,H));assert q==k and q!='alive'
    if k!='intPrice':assert u==v
   hh['s35']+=1;return
  assert tag=='28'and len(t)==2
  vv=t[1];assert len(vv)==len({a for a,b in vv})and all(type(i)is int and type(a)is int and a for i,a in vv)
  ii=dict(vv);n=len(G);prs=list(combinations(range(n),2))
  d1={k:v for k,v in f.items()if k in E};d2={k:v for k,v in h.items()if k in H}
  rhs=[99-n]+[14-w.bit_count()for w in G]+[2-bit(G[i],j)-(G[i]&G[j]).bit_count() for i,j in prs]+list(d1.values())+list(d2.values())
  assert all(0<=i<len(rhs)for i,a in vv)and sum(rhs[i]*a for i,a in vv)<0
  oi=1+n+len(prs);d1={v:ii.get(oi+i,0)for i,v in enumerate(d1)};d2={v:ii.get(oi+len(d1)+i,0)for i,v in enumerate(d2)}
  px={p:ii.get(1+n+i,0)for i,p in enumerate(prs)}
  for w in cs:
   a=ky(w,mp);b=ky(w,mq)
   if not f.get(a,0) or not h.get(b,0):continue
   su=[i for i in range(n)if bit(w,i)]
   assert ii.get(0,0)+sum(ii.get(1+i,0)for i in su)+sum(px[ij]for ij in combinations(su,2))+d1.get(a,0)+d2.get(b,0)>=0
  hh['28']+=1
 A=bins(range(len(fs)),fs,mp.index(p0));B=bins(range(len(gs)),gs,mq.index(p0))
 assert [tuple(r[:2])for r in proof]==[tuple(r[:2])for r in input_groups]
 assert len(proof)==len({tuple(r[:2])for r in proof});assert volume==sum(len(A[i])*len(B[j])for i,j,_ in proof)
 for i,j,t in proof:visit(A[i],B[j],t)
 assert list(map(tuple,rest))==unseen and hh==stats;return volume,rest,dict(hh)

def full(z):
 x,y,s,p=z[:4];G,Fm,Gm,cs=next(shell(x,y,[s]));mp,mq=maps(x,y,'B')
 fs=deckres(G,Fm,mp,cs);gs=deckres(G,Gm,mq,cs)
 def count(D,j):return len({tuple(sorted((w,c)for w,c in d.items() if c and bit(w,j)))for d in D})
 A=count(fs,mp.index(p));B=count(gs,mq.index(p));v,rr,h=group_replay(z,list(product(range(A),range(B))))
 assert v==len(fs)*len(gs);return v,rr,h
if __name__=="__main__":
 ap=Path(sys.argv[1]);base=Path(sys.argv[2]);M=[(x,y,s)for x,y,ss in json.loads(ap.read_text())for s in ss]
 assert len(M)==114;remaining=0;tot=0;volume=0
 for i,mark in enumerate(M):
  b=(base/f"{i:03d}.gz").read_bytes();z=json.loads(gzip.decompress(b));assert tuple(z[:3])==mark
  v,rr,h=full(z);remaining+=len(rr);volume+=v;tot+=1
  print(i,v,len(rr),h,hashlib.sha256(b).hexdigest(),flush=True)
 assert volume==142589 and tot==114
 print('PASS 114 boards / 142589 profiles; total unresolved profiles =',remaining)
