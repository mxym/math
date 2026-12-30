from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
import collections,sys,itertools,tempfile,json,os,time,subprocess
import numpy as np
from parents4 import parents
Q=np.array([1]*4+[2]*4+[1]*4);Wco=np.array([-1]*4+[1]*4+[0]*4)
def comp(name):
 p=Path(name)
 if not p.exists():subprocess.run(['c++','-std=c++17','-O2',name+'.cc','-o',name],check=True)
 return './'+name
def call(name,ind):
 return subprocess.run([comp(name)],input=ind,text=True,capture_output=True,check=True).stdout
def line(seq):return ' '.join(map(str,seq))+'\n'
def board(r):
 c=r[:20:2];neg=r[1:20:2];R=collections.Counter()
 def add(a,b=1):
  if b:R[tuple(a)]+=b
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)])
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4)
 def role(i,m):return [-int(i==j)for j in range(4)]+[-(m>>j&1)for j in range(4)]
 for i,m in zip(c,neg):add(role(i,m))
 for i in range(4):
  for g in range(5):add(role(i,15^(1<<((2+i)%4))if g==0 else 1<<(g-1)),r[20+5*i+g])
 for m,n in zip((3,5,9,6,10,12),r[40:46]):add(role(-1,m),n)
 add(role(-1,0),51-sum(i<0 for i in c)-sum(r[40:46]))
 S=list(R);N=list(R.values());assert sum(N)==99 and min(N)>0
 G=[[sum(n*s[i]*s[j]for s,n in zip(S,N))for j in range(8)]for i in range(8)]
 for i in range(8):assert G[i][i]==(23 if i<4 else 26)
 return S,N,G

def tables(B):
 bits=range(4);big=[m for m in range(16)if m.bit_count()>2];pairs=[m for m in range(16)if m.bit_count()==2]
 cap={m:2-int(sum(i for i in bits if m>>i&1)%2==1)for m in pairs}
 for z in itertools.product(range(2),repeat=5):
  n=dict(zip(big,z))
  for m in pairs:n[m]=cap[m]-sum(v for h,v in zip(big,z)if h&m==m)
  for i in bits:n[1<<i]=10-sum(v for h,v in n.items()if h>>i&1 and h.bit_count()>1)
  n[0]=B-sum(n.values())
  if min(n.values())<0:continue
  assert all(sum(n[m]for m in n if m>>i&1)==10 for i in bits)
  assert all(sum(n[m]for m in n if m&p==p)==cap[p]for p in pairs)
  if n[15]:assert n[15]==1 and n[5]==n[10]==1 and sum(n[1<<i]for i in bits)==32 and n[0]==B-35
  yield n

@lru_cache(None)
def raw(j):
 r=list(parents());assert len(r)==3605
 S,N,G=board(r[j]);out=call('all4',line([len(N),*sum(G,[]),*(v for u,a in zip(N,S)for v in (u,*a))])).split()
 assert out[0]=='LIVE';be=np.zeros((len(N),len(N)),int);it=iter(map(int,out[2]))
 for i in range(len(N)):
  for k in range(i+1):be[i,k]=be[k,i]=next(it)
 try:next(it);raise ValueError()
 except StopIteration:pass
 def build(table,unified=False):
  ff=[];nc=[];pr=[]
  def add(i,a,num):
   if num:ff.append([*S[i],*a]);nc.append(num);pr.append(i)
  for i,(s,n) in enumerate(zip(S,N)):
   if i<4:add(i,[-int(i in(h,(h+1)%4))for h in range(4)],n)
   elif i<8:add(i,[3*int(h==i-4)for h in range(4)],n)
   elif i==len(N)-1:
    assert s==(0,)*8
    for m in range(15 if unified else 16):add(i,[-(m>>h&1)for h in range(4)],1 if unified else table[m])
   else:
    cs=[x for x in range(4)if s[x]<0];bs=[x for x in range(4)if s[4+x]<0]
    v=[-int(len(cs)==len(bs)==1 and ((cs[0]==(h+2)%4 and bs[0]==(h+1)%4)or(cs[0]==(h+3)%4 and bs[0]==h)))for h in range(4)]
    if sum(v):add(i,v,1);n-=1
    add(i,[0]*4,n)
  f=np.array(ff);n=np.array(nc);base=be[np.ix_(pr,pr)].copy()
  if unified:base[np.diag_indices_from(base)]|=1
  return f,n,base
 return build(None,True),[build(t)for t in tables(N[-1])]
class tw:
 @staticmethod
 @lru_cache(None)
 def united(j,dummy):
  (f,n,E),tabs=raw(j);ri=np.repeat(np.arange(len(n)),n);fq=f[ri]
  r= tabs[0];g=(r[0]*r[1][:,None]).T@r[0];return (f,n,g,E,ri,fq,f@Wco,None),40
def bits(a):return sum((int(x<0)<<h) for h,x in enumerate(a))
def build(j):
 tabs=raw(j)[1];assert len(tabs)==8
 union=defaultdict(set);Us=[];ex0=None
 for a,(f,n,Eb) in enumerate(tabs):
  g=(f*n[:,None]).T@f;K=12;N=len(n);rv=call('extstage',line([N,K,*g.ravel(),*np.c_[n,f].ravel()])).split()
  E=np.zeros((N,N),int)
  if len(rv)==1 and rv[0].isdigit():
   it=iter(map(int,rv[0]))
   for i in range(N):
    for k in range(i+1):E[i,k]=E[k,i]=next(it)&Eb[i,k]
   if any(not E[i,k]for i in range(N)for k in range(i+1)if k!=i or n[i]>1):E*=0
  ix=np.repeat(np.arange(N),n);src=[N]
  flag=[[int(nn),bits(s[:4]),bits(s[4:8]),bits(s[8:])]for nn,s in zip(n,f)]
  if ex0 is None:ex0=(flag,E[np.ix_(ix,ix)])
  assert len(ix)==99 and all((f[ix[u],:8]!=0).any()==(u<59)for u in range(99))
  Us.append(E[np.ix_(ix[:59],ix[:59])])
  for fl,s in zip(flag,f):src +=[fl[0],fl[1],fl[3],fl[2],int(s@Wco)]
  text=call('farwing',line([*src,*E.ravel()])).splitlines();assert text[-1]=='END'
  for x in text[1:-1]:
   u,m,ta,h=map(int,x.split());union[tuple(f[ix[u]])].add((m,ta,h))
 f,n,g,E,ri,fq,*_=tw.united(j,0)[0];L=[[v.tolist(),sorted(union[tuple(v)])]for v in f];Path(f'funion-{j}.json').write_text(json.dumps(L,separators=(',',':')))
 fl,Ec=ex0;Ec[:59,:59]=np.bitwise_or.reduce(Us);s=line([len(fl),*sum(fl,[]),*Ec.ravel()])
 for exe,out in [('fraygroups4','frall'),('rayodd4','orays')]:Path(f'{out}-{j}.tab').write_text(call(exe,s))
 ix=np.flatnonzero((fq@Wco)%2);assert list(ix)==list(range(8,18));oo=fq[ix]
 p=line([*[v for u in oo for v in(bits(u[:4]),bits(u[8:]),int(u@Wco),bits(u[4:8]))],*E[np.ix_(ri[ix],ri[ix])].ravel()])
 Path(f'ograph-{j}.tab').write_text(call('ocorr4',p))
class Local:
 def __init__(self,j):
  self.j=j;z,nb=tw.united(j,0);f,n,_,E,ri,fq,w,*_=z;self.f=f;self.n=n;self.nb=nb
  F=np.flatnonzero((fq[:,:4]==0).all(1)&(fq[:,4:8]<0).any(1));assert len(F)==11;self.F=F;self.Fids=ri[F];self.ft=fq[F]
  self.g=np.asarray(tw.united(j,0)[0][2]);self.oo=fq[(fq@Wco)%2!=0];self.an=[0,1,2,3,8,9,10,11]
  raw=json.loads(Path('funion-%s.json'%j).read_text());assert all((np.array(k[0])==v).all()for k,v in zip(raw,f));self.opts=[]
  for rr,(v,rd)in enumerate(raw):
   if rd:
    ar=np.array(rd,int);self.opts.append((rr,ar))
  self.bx=(7*self.ft+2*Q).T;self.Ga=44*np.eye(8,dtype=int)+11*(f[:8,self.an]<0)-2
  self.fa=np.c_[7*f+2*Q, np.ones((len(f),1),int)]
  self.gs=np.loadtxt('frall-%s.tab'%j,dtype=int,ndmin=2);self.T=(np.arange(2048)[:,None]>>np.arange(11))&1
def primitive(v,g=64):
 a=np.rint(v/max(abs(v))*g).astype(int);return a//np.gcd.reduce(abs(a))
def mat(k,h):
 pairs=list(itertools.product(range(k),range(h)));out=[]
 for m in range(min(h,k)+1):
  for p in itertools.combinations(pairs,m):
   if len(set(a for a,b in p))<m or len(set(b for a,b in p))<m:continue
   g=np.zeros((k,h),int)
   for a,b in p:g[a,b]=1
   out.append(g)
 return out
def orbits(H):
 fq=tw.united(H.j,0)[0][5];fo=fq[(fq[:,:4]==-1).any(1)&((fq[:,4:8]==-1).sum(1)==3)];assert len(fo)==8
 I=np.array([np.flatnonzero(r[:4]==-1)[0]for r in fo]);perm=[np.where(I==c)[0]for c in range(4)];pp=iter(itertools.product(*[list(itertools.permutations(a))for a in perm]));perms=[np.asarray(sum((list(x)for x in p),[]))for p in pp]
 out={}
 for ma,mb in itertools.product(mat(len(perm[0]),len(perm[2])),mat(len(perm[1]),len(perm[3]))):
  T=np.zeros((8,8),int);T[np.ix_(perm[0],perm[2])]=ma;T[np.ix_(perm[1],perm[3])]=mb;T+=T.T.copy()
  Fs=[]
  for sing in (0,1):
   b=H.ft[sing,4:8];ix=np.flatnonzero(((fo[:,4:8]<0)&(b<0)).sum(1)==0);u=[]
   for s in range(min(2,len(ix))+1):
    for a in itertools.combinations(ix,s):
     m=np.zeros(8,int);m[list(a)]=1;u.append(m)
   Fs.append(u)
  for a,b in itertools.product(*Fs):
   V=np.stack((a,b),axis=1);ky=min(np.concatenate([V[p].ravel(),T[np.ix_(p,p)].ravel()]).astype(np.uint8).tobytes()for p in perms)
   if ky not in out:out[ky]=(V,T)
 return fo,list(out.values())
def extras(j):
 H=Local(j);z,_=tw.united(j,0);f,n,g,E,ri,fq,w,U,*_=z;W=f@Wco;od=fq[8:18];wO=od@Wco;nc=len(n)-15;labels=(0,1,2,3,8,9,10,11)
 begin=[];opts=[];T=H.T;F=H.F
 def mb(v):return sum(1<<i for i,x in enumerate(v)if x)
 for r,tu in H.opts:
  if r<8 or r in H.Fids or W[r]%2:continue
  ini=mb(f[r,list(labels)]<0);p=0;ls=set()
  for m,ta,h in tu:
   if m.bit_count() > 14:continue
   mask=mb(od[:8]@Wco==1);tc=2*ta-(int(m)&3).bit_count();k=[u for u in range(256)if u.bit_count()==tc and (u&mask).bit_count()==h]
   for o in k:
    if any(not (E[r,ri[8+a]]&(1+(o>>a&1)))for a in range(8)):continue
    # Two of the eight O wings in one wing cannot be neighboring and hit a different vertex except center.
    for c in range(4):
     req=2-int(f[r,c]==-1)-sum(f[r,ii]==-1 for ii in ((c+1)%4,(c+3)%4,8+c,8+(c+3)%4))
     if sum((o>>a&1)and od[a,c]==-1 for a in range(8))>req:break
    else:ls.add(ini |(o<<8)|(int(m)<<16))
  begin.append((r,0 if r>=nc else int(n[r]),len(ls),list(map(int,f[r]))));opts.append(sorted(ls))
 with open('exmask-%s.dat'%j,'w')as fp:
  print(len(begin),file=fp)
  for (r,n,k,v),ls in zip(begin,opts):print(r,n,k,*v,*ls,file=fp)

def initrows(j):
 H=Local(j);T,ts=orbits(H);z,_=tw.united(j,0);f,n,g,E,ri,fq,w,*_=z;tk=[int(np.flatnonzero((f==t).all(1))[0])for t in T];W=f@Wco;anc=[0,1,2,3,8,9,10,11];tb=(np.arange(256)[:,None]>>np.arange(8))&1;Fneg=(H.ft[:,4:8]<0);nc=len(f)-15;Bcap=np.array([40 if h==0 else 10 if h.bit_count()==1 else 2 if h.bit_count()==2 else 1 for h in range(15)])
 rows=[];Qe=np.array([((-1 if W[x]==-2 else 0)) for x in H.Fids]);ab=H.T@(W[H.Fids]==-2).astype(int)
 for r,o in H.opts:
  if r<8 or r in H.Fids or r in tk:continue
  a=f[r];at=a[anc]<0;cn=a[:4]<0;hn=a[8:]<0;tr=T[:,4:8]<0;neg=(a[4:8]<0)
  req=[2-int(cn[c])-int(cn[(c+1)%4])-int(cn[(c+3)%4])-int(hn[c])-int(hn[(c+3)%4])for c in range(4)]
  possible=(((tb@(-T[:,:4]))<=req).all(1));nx=(np.arange(256)[:,None]>>np.arange(8))&1
  poss=np.full(8,True)
  for it,s in enumerate(tk):
   M=E[r,s];possible&=(M&(1+tb[:,it]))!=0
   con=np.flatnonzero(neg&tr[it])
   if len(con) and (not cn.any() or np.any((cn|(T[it,:4]<0))[con])):poss[it]=False
  possible&=(tb[:,~poss]==0).all(1)
  # Wing cap already spent by named corner/leaf adjacency in the target station.
  ii=4+2*W[r]+o[:,2]-o[:,1];need=ii-int(hn.sum())-ab[o[:,0]]
  masks=[np.flatnonzero(possible & (tb.sum(1)==d))for d in range(9)];ls=[]
  for (m,tau,hh),d in zip(o,need):
   if d not in range(9):continue
   ls.extend(((t, int(m),int(tau),int(hh))for t in masks[d]))
  ns=0 if r>=nc else int(n[r]);cap=int(Bcap[r-nc])if r>=nc else ns;rows.append((r,ns,cap,ls))
 with open('trows-%s.dat'%j,'w')as fp:
  print(len(rows),file=fp)
  for r,ns,cap,ls in rows:
   print(r,ns,cap,len(ls),*f[r],file=fp)
   for t,m,z,h in ls:print((int(t)<<11)|m,z,h,file=fp)
 with open('tmeta-%s.dat'%j,'w')as fp:
  qq=np.r_[Q,np.ones(19,int)];print(*np.asarray(H.g).ravel(),*H.ft.ravel(),*T.ravel(),*H.Ga.ravel(),file=fp)
  print(len(ts),file=fp)
  for V,R in ts:print(*V.ravel(),*R.ravel(),file=fp)
 print(j,len(rows),sum(len(x[3])for x in rows),[(x[0],x[1],len(x[3]))for x in rows if x[1]],flush=True)
def bit(a):return np.asarray(a,dtype=np.int64)@(1<<np.arange(np.shape(a)[-1],dtype=np.int64))
def bc(a):return np.bitwise_count(a.astype(np.uint32)).astype(int)
class TSite(Local):
 def __init__(self,j):
  super().__init__(j);z=self.j;t1,ts=orbits(self);self.tx=np.asarray([v for u,v in ts]);self.tv=np.asarray([np.r_[u.T,np.zeros((9,8),int)]for u,v in ts]);fq=tw.united(j,0)[0][5];self.tr=fq[(fq[:,:4]==-1).any(1)&((fq[:,4:8]==-1).sum(1)==3)];ff=self.f[:8];self.fn=np.r_[ff,self.ft,self.tr];self.wn=self.fn@Wco;self.pos=bit((fq[8:16]@Wco)==1);self.sel=[]
  vt={};phi={}
  for ln in open('exmask-%s.dat'%j):
   a=list(map(int,ln.split()));
   if len(a)<15:continue
   if sum(a[7:11])-sum(a[3:7])!=-2 or not a[1]:continue
   opt=set()
   for m in a[15:]:
    om=(m>>8)&1023;h=(om&self.pos).bit_count();ta=om.bit_count()//2;opt.add((m>>16,h-ta))
   vt[a[0]]=opt
  self.tperm=[vt[np.nonzero((self.f==t).all(1))[0][0]]for t in self.tr]
  it=open('trows-%s.dat'%j);nd=int(it.readline());self.ss=[]
  I=np.arange(19);ac=[0,1,2,3,8,9,10,11];self.cnt=0
  for i in range(nd):
   r,n,c,nr,*v=map(int,it.readline().split());assert len(v)==12;dat=np.array([list(map(int,it.readline().split()))for _ in range(nr)]);m=dat[:,0];u=np.r_[v];am=bit(u[ac]<0);x=(m<<8)|am;w=(m[:,None]>>I)&1
   qA=np.c_[np.broadcast_to(63*u+7*Q,(len(m),12)),7-63*w];qB=np.c_[np.broadcast_to(11*(u[ac]<0)-2,(len(m),8)),11*w-2]
   # Dedup PSD by unique bitmap, not assignment of tau,h (needed in later LP)
   uniq,ix,rev=np.unique(x,return_index=True,return_inverse=True);self.ss.append((r,n,c,dat,x,uniq,qA[ix],qB[ix],rev))
  self.ss.sort(key=lambda x:(0 if x[1]else 1,len(x[5])))
 def kernel(self,i,t):
  A=self.T[self.gs[i]];B=self.tv[t];T=self.tx[t];C=np.zeros((27,27),int);C[:8,:]=self.fn[:,self.an].T<0;C[:,:8]=C[:8,:].T.copy();C[8:19,8:19]=A;C[8:19,19:]=B;C[19:,8:19]=B.T;C[19:,19:]=T;assert np.array_equal(C,C.T) and np.all(C.diagonal()==0)
  tk=[(int(m),int(t))for m,t in zip(bit(B.T),T.sum(1))];v=np.array([a in x for a,x in zip(tk,self.tperm)])
  if not v.all():return 'ti',np.flatnonzero(~v).tolist()
  cap=2-C-C@C;np.fill_diagonal(cap,14-C.sum(1))
  if cap.min()<0:return 'codeg',np.argwhere(cap<0)[0].tolist()
  q=np.r_[Q,np.ones(19,int)];d=np.block([[self.g,7*self.fn[8:].T+2*Q[:,None]],[(7*self.fn[8:].T+2*Q[:,None]).T,21*np.eye(19,dtype=int)+2-7*C[8:,8:]]]);d=9*d-11*np.outer(q,q);g=44*np.eye(27,dtype=int)-2+11*C
  return C,cap,d,g
 def process(self,i,t,allstates=0):
  dat=self.kernel(i,t)
  if isinstance(dat[0],str):return dat
  C,cap,d,g=dat;adj=bit(C);zero=bit(cap==0);cs=[];lb=[];held={}
  scale=1024
  for G in (d,g):
   ex,eu=np.linalg.eigh(G.astype(float));u=primitive(eu[:,0],256)
   if u@G@u<0:return 'base',(len(G),u.tolist())
   iv=np.linalg.pinv(G.astype(float),hermitian=True);ic=np.rint(scale*iv).astype(np.int64);a=int(np.max(abs(ic)));b=int(np.max(abs(G)));assert a*a*len(G)**2*b+2*scale*a < 2**61;M=(ic@G)@ic-2*scale*ic;assert int(np.max(abs(M)))*len(G)**2*196**2<2**61;cs.append(M)
  for r,n,c,dat,x,un,q0,q1,rev in self.ss:
   use=np.ones(len(un),bool);ii=np.arange(len(un))
   for h in range(27):
    v=un[ii];v1=(v>>h)&1;ii=ii[((v1==0)|((v&zero[h])==0))&(bc(v&adj[h])<=2-v1)]
    if not len(ii):break
   for M,v,q in zip(cs,(q0,q1),(196,42)):
    b=v[ii];ii=ii[scale**2*q+((b@M)*b).sum(1)>=0];
    if not len(ii):break
   so=np.flatnonzero(np.isin(rev,ii))if allstates else ii
   if not len(so) and n:return 'role',r
   V=un[ii];multi=np.where(bc(V)>2,1,c);cnt=multi.sum()
   if cnt<n:return 'few',r
   held[r]=so;lb.append((V,int(n),int(c),multi))
   if not allstates and sum(1 for s in self.ss if s[1])==len(lb):break
  if not allstates:return 'partial',sum(len(l[0])for l in lb)
  if allstates>0:return 'states',held
  J=(1<<np.arange(27));capx=np.zeros((27,27),int)
  for ar,n,c,mul in lb:
   U=((ar[:,None]&J)!=0).astype(int);capx+=np.minimum(c,(U.T*mul)@U)
  if np.any(capx<cap):return 'cap',np.argwhere(capx<cap)[0].tolist()
  return 'space',sum(map(len,held.values()))
class OData:
 def __init__(self,H):
  f=H.oo;pd=(f@Wco==1);self.p=pd;is0=np.r_[np.ones(8,int),0,0]
  tt,ww=np.loadtxt('ograph-%s.tab'%H.j,int).T;ij=np.asarray(list((i,j)for i in range(10)for j in range(i)));ix,u=ij.T;ar=np.zeros((len(tt),10,10),np.int8);ar[:,ix,u]=ar[:,u,ix]=(ww[:,None]>>np.arange(45))&1; oo=ar.sum(axis=2);self.ta=oo//2;self.h=ar@pd.astype(int);self.e=self.ta.sum(1);self.sig=3+self.e//4-self.h[:,~pd].sum(1)//2
  self.A=ar;self.t=tt;self.ms=ar[:,:,8]+2*ar[:,:,9];self.rQ=(4*self.ta[:,:8]+self.h[:,:8])*4+self.ms[:,:8]
 def viable(self,H,ii,t,data):
  C,cap,D,G=data;N=H.wn;I=N==-2;di=C@I;ng=di-4-2*N
  valid=(self.sig==int(di[I].sum()//2))&(self.A[:,8,9]==C[8,9])
  valid&=np.all((self.h-self.ta)[:,8:]==ng[8:10],axis=1)
  return np.flatnonzero(valid)
