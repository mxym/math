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


def fieldLP(G,cs):
 from scipy.sparse import csr_matrix
 from scipy.optimize import linprog
 import numpy as np
 n=len(G);prs=list(combinations(range(n),2));I={p:1+n+j for j,p in enumerate(prs)};X=[];Y=[]
 for j,t in enumerate(cs):
  l=[i for i in range(n)if bit(t,i)]
  u=[0]+[1+i for i in l]+[I[a]for a in combinations(l,2)]
  X+=u;Y.extend([j]*len(u))
 M=csr_matrix((np.ones(len(X)),(X,Y)),shape=(1+n+len(prs),len(cs)))
 rhs=[99-n]+[14-w.bit_count()for w in G]+[2-bit(G[i],j)-(G[i]&G[j]).bit_count()for i,j in prs]
 return M,rhs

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
def singlecheck(G0,g,mp,mq,fd,gd,cs,Fm,Gm,p,needLP=False,sets=None):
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
 if needLP:
  from scipy.optimize import linprog
  from scipy.sparse import csr_matrix,vstack,hstack,eye
  import numpy as np
  M,R=fieldLP(g,can);X=[];Y=[]
  for ixparam,(ff,m) in enumerate(((f,mp),(h,mq))):
   if sets is not None:ff={v:k for v,k in ff.items() if v in sets[ixparam]}
   ix={v:i for i,v in enumerate(ff)}
   e=[(j,ix[v])for j,w in enumerate(can)if (v:=ky(w,m))in ix];X.append(csr_matrix((np.ones(len(e)),([i for j,i in e],[j for j,i in e])),shape=(len(ff),len(can))));Y.extend(ff.values())
  M=vstack([M]+X,format="csr");R+=Y;E=eye(len(R),format="csr");M0=hstack((M,E,-E),format="csr")
  res=linprog(np.r_[np.zeros(len(can)),np.ones(2*len(R))],A_eq=M0,b_eq=R,bounds=(0,None),method='highs-ds')
  if res.success and res.fun>0:
   for sc in (1,8,48,240,10080,1000000,1000000000):
    yy=np.rint(-res.eqlin.marginals*sc).astype(np.int64);w=M.T@yy;yy[0]+=max(0,-int(w.min()))
    if int(yy@R)<0:return 'intPrice',[(i,int(a)) for i,a in enumerate(yy)if a]
 return 'alive',len(can)

def groupstar(data):
 x,y,s=data;x,y,s=tuple(x),tuple(y),tuple(s);G,Fm,Gm,cs=next(shell(x,y,[s]));mp,mq=maps(x,y,'Z')
 fs=deckres(G,Fm,mp,cs);gs=deckres(G,Gm,mq,cs);Q=[]
 def bins(pr,site):
  a={}
  for j,d in enumerate(pr):
   key=tuple(sorted((w,c)for w,c in d.items()if bit(w,site)and c))
   a.setdefault(key,[]).append(j)
  return a
 for p in x:
  a=bins(fs,mp.index(p));b=bins(gs,mq.index(p));Q.append((len(a)*len(b),p,a,b))
 size,p,a,b=min(Q,key=lambda z:z[:2]);u=x[x.index(p)^1]
 def maxes(D):
  ks=set(z for dd in D for z in dd);mx={k:max(dd.get(k,0)for dd in D)for k in ks};ex={k for k in ks if all(dd.get(k,0)==mx[k]for dd in D)};return mx,ex
 full=0;open0=[];cnt=Counter();cost=[]
 for kk,ids in enumerate(a.values()):
  f,es=maxes([fs[k]for k in ids])
  for ll,jds in enumerate(b.values()):
   h,et=maxes([gs[k]for k in jds]);allS,_=socket(G,cs,Fm,Gm,mp,mq,f,h,p,u);status=[]
   for sp in allS:
    tag,z=singlecheck(G,starG(G,sp),mp,mq,f,h,cs,Fm,Gm,p,True,sets=(es,et));cnt[tag]+=1
    if tag=='alive':open0.append([kk,ll,len(allS),len(ids)*len(jds)]);break
    status.append([tag,z])
   else:cost.append([kk,ll,status]);full+=len(ids)*len(jds)
 return x,y,s,size,len(fs)*len(gs),full,open0,dict(cnt),p,cost


def broad(D):
 keys=set(w for d in D for w in d);m={w:max(d.get(w,0)for d in D)for w in keys};s={w for w in keys if all(d.get(w,0)==m[w]for d in D)};return m,s
def linear28(G,cs,mp,mq,f,h,E,X):
 from scipy.optimize import linprog
 from scipy.sparse import csr_matrix,vstack,hstack,eye
 import numpy as np
 ky=lambda w,m:sum(bit(w,i)<<j for j,i in enumerate(m))
 can=[w for w in cs if f.get(ky(w,mp),0)>0 and h.get(ky(w,mq),0)>0]
 M,r=fieldLP(G,can); C=[];rhs=list(r)
 for d,st,m in ((f,E,mp),(h,X,mq)):
  ordered={k:v for k,v in d.items()if k in st}
  ix={w:i for i,w in enumerate(ordered)}
  entries=[(j,ix[u])for j,w in enumerate(can)if (u:=ky(w,m))in ix]
  C.append(csr_matrix((np.ones(len(entries)),([i for j,i in entries],[j for j,i in entries])),shape=(len(ordered),len(can))))
  rhs.extend(ordered.values())
 M=vstack([M]+C,format="csr");q=len(rhs);I=eye(q,format="csr");T=hstack((M,I,-I),format="csr")
 res=linprog(np.r_[np.zeros(len(can)),np.ones(q*2)],A_eq=T,b_eq=rhs,bounds=(0,None),method="highs")
 if res.success and res.fun>0:
  for s in (1,6,30,420,2520,100000,1000000000):
   y=np.rint(-res.eqlin.marginals*s).astype(np.int64);v=M.T@y;y[0]+=max(0,-int(v.min(initial=0)))
   if int(y@rhs)<0:return [(i,int(z))for i,z in enumerate(y)if z]
 return None
def rec_proc(row):
 x,y,s=row;x,y,s=tuple(x),tuple(y),tuple(s);G,Fm,Gm,cs=next(shell(x,y,[s]));mp,mq=maps(x,y,'B')
 fs,gs=deckres(G,Fm,mp,cs),deckres(G,Gm,mq,cs);H=Counter();rest=[]
 def cl(ids,D,k):
  A={}
  for ii in ids:
   key=tuple(sorted((w,v)for w,v in D[ii].items()if v and bit(w,k)));A.setdefault(key,[]).append(ii)
  return list(A.values())
 def branch(I,J,rs):
  f,X=broad([fs[t]for t in I]);h,Y=broad([gs[t]for t in J])
  z=linear28(G,cs,mp,mq,f,h,X,Y)
  if z:H['28']+=1;return ['28',z]
  if not rs:
   Q=[]
   for p in x:
    a=cl(I,fs,mp.index(p));b=cl(J,gs,mq.index(p));assert len(a)==len(b)==1
    n,Ns=p,x[x.index(p)^1];t,_=socket(G,cs,Fm,Gm,mp,mq,f,h,p,Ns);Q.append((len(t),p,t))
   for _,p,t in sorted(Q,key=lambda z:z[:2]):
    notes=[]
    for sp in t:
     tag,w=singlecheck(G,starG(G,sp),mp,mq,f,h,cs,Fm,Gm,p,True,sets=(X,Y))
     if tag=='alive':break
     notes.append([tag,w])
    else:H['s35']+=1;return ['s',p,notes]
   if len(I)*len(J)>1:
    # Split physical profile indices exactly, avoiding duplicate re-query.
    cut=(I if len(I)>=len(J)else J);n=len(cut)//2
    if cut is I:return ['f',n,branch(I[:n],J,rs),branch(I[n:],J,rs)]
    return ['g',n,branch(I,J[:n],rs),branch(I,J[n:],rs)]
   rest.append([I[0],J[0]]);H['rem']+=1;return None
  pi=[]
  for p in rs:
   aa=cl(I,fs,mp.index(p));bb=cl(J,gs,mq.index(p));a=len(aa)*len(bb)
   pi.append(((0 if a>1 else 1,a,p),p,aa,bb))
  _,p,A,B=min(pi,key=lambda t:t[0])
  nxt=tuple(j for j in rs if j!=p);return ['split',p,[branch(aa,bb,nxt)for aa in A for bb in B]]
 initialP=min(x,key=lambda p:(len(cl(range(len(fs)),fs,mp.index(p)))*len(cl(range(len(gs)),gs,mq.index(p))),p));A=cl(range(len(fs)),fs,mp.index(initialP));B=cl(range(len(gs)),gs,mq.index(initialP));groups=[(i,j)for i in range(len(A))for j in range(len(B))]
 co=0;n=0;proof=[]
 for i,j,*_ in groups:
  co+=len(A[i])*len(B[j]);proof.append((i,j,branch(A[i],B[j],tuple(p for p in x if p!=initialP))))
 return x,y,s,initialP,co,rest,dict(H),proof

def run(t):
 i,x,y,s=t
 import hashlib,gzip,json
 path=destination/(f"{i:03d}.gz")
 if not path.exists():
  z=rec_proc([x,y,s]);bb=gzip.compress(json.dumps(z,separators=(',',':')).encode(),mtime=0);tmp=path.with_suffix('.tmp');tmp.write_bytes(bb);tmp.replace(path)
 else:
  bb=path.read_bytes();z=json.loads(gzip.decompress(bb));assert z[:3]==[x,y,s]
 return [i,z[4],len(z[5]),z[6],len(bb),hashlib.sha256(bb).hexdigest()]
if __name__=="__main__":
 import argparse,sys,json
 from multiprocessing import Pool
 ap=argparse.ArgumentParser();ap.add_argument('manifest');ap.add_argument('destination');ap.add_argument('--start',type=int,default=0);ap.add_argument('--end',type=int,default=114);ap.add_argument('--workers',type=int,default=1);a=ap.parse_args()
 destination=Path(a.destination);destination.mkdir(parents=True,exist_ok=True)
 X=[(x,y,s)for x,y,ss in json.loads(Path(a.manifest).read_text())for s in ss];assert len(X)==114
 with Pool(a.workers) as pp:
  for ans in pp.imap_unordered(run,[(i,*X[i])for i in range(a.start,a.end)]):print(*ans,flush=True)
