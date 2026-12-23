import sys,time,itertools as it,numpy as np,collections as co
import types,base64,zlib,hashlib,json
C=types.ModuleType('numbering');exec("import numpy as np\nimport itertools as it,collections,sys\nU=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}\ndef match(t):\n if not t:yield ();return\n for j in range(1,len(t)):\n  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p\ndef make(u,flags,m,n):\n # flags[h]=sign at tip 2h. Zero on active axis.\n H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14\n for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]\n c[1:15]=s\n pin=lambda a,b:PI[min(a,b),max(a,b)]\n for t in U:\n  if t//2!=H:c[pin(u,t)]=-s[t]\n for k,M in ((1,m),(-1,n)):\n  for a,b in M:\n   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)\n   c[pin(ta,tb)]=-2*k\n return tuple(c)\ndef fields(u):\n J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15\n for sgn in it.product((1,-1),repeat=5):\n  flags=[0]*7\n  for h,s in zip(J,(1,)+sgn):flags[h]=s\n  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)\ndef first(t):\n flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]\n return make(0,flags,m,n),(0,flags,m,n)\ndef gram(c,d):return sum(a*b for a,b in zip(c,d))\nTT=np.array(S)\ndef to(x): return np.array(x,dtype=np.int16)\ndef delta(t):\n a=np.zeros(99,dtype=np.int16);a[t+1]=3;a[0]=-1;a[1+(t^1)]=-1\n a[15:]=-((TT[:,0]==t)|(TT[:,1]==t)).astype(np.int16)\n return a\ndc=np.array([3]+[-1]*14+[0]*84,dtype=np.int16);du=[delta(t)for t in U]\ndef forcedDark(X,Y):\n n=99\n # Known star edges and nonedges; outside unspecified. Packed mandated edges among first 15 and others.\n ne=[0]*99;fixed=[0]*99\n for i in range(15):\n  nb=([j+1 for j in U] if i==0 else [0,1+((i-1)^1)]+[PI[e]for e in S if i-1 in e])\n  for j in nb:ne[i]|=1<<j;ne[j]|=1<<i\n  fixed[i]=(1<<99)-1\n for i in range(15,99):fixed[i]=(1<<15)-1\n def msk(x):return sum(1<<int(i)for i in np.flatnonzero(x))\n def opt(x):\n  a=list(map(int,np.flatnonzero(x==2)));b=list(map(int,np.flatnonzero(x==-2)))\n  out=[]\n  for p in it.permutations(b):\n   out.append([(i,j,int(j!=p[k]))for k,i in enumerate(a)for j in b]+[(i,j,0)for c in(a,b)for i,j in it.combinations(c,2)])\n  return out\n return ne,fixed,opt(X),opt(Y)\n\n",C.__dict__)
from scipy.sparse import coo_matrix, hstack, eye
def cores(w,ret=0):
 A=list(range(15))+D+[w];nc=len(A);I={a:j for j,a in enumerate(A)};kx=I[xp];ky=I[yn];kw=I[w];h=[sum((ne[e]>>j&1)<<I[j]for j in A)for e in A]
 def add(a,b):
  h[a]|=1<<b;h[b]|=1<<a
 for a,b,k in oa+ob:
  if k:add(I[a],I[b])
 for a in hh:add(I[int(a)],kw)
 T=[np.array([int(d[a]+s*(P[a]+R[a]))//2-3*int(a==k)+(h[I[a]]>>I[k]&1)for a in A])for s,k in ((1,xp),(-1,yn))]
 Q2=[d[A]-tt for tt in T];Q1=[(d[A]+sg*(P[A]-R[A]))//2 for sg in(1,-1)]
 def mask(a):return sum((1<<j)for j,k in enumerate(a)if k)
 F=list(zip(ff,[1]*4));F=[(f[A],q)for f,q in F]+[(q,2)for q in Q2]+[(q,1)for q in Q1]
 M=[(mask(f>0),mask(f<0),q,f)for f,q in F];NW=[(mask(s==1),mask(s==-1))for s in T]
 def check(a):
  n=h[a]
  for b in range(nc):
   if a!=b and (h[b]&n).bit_count()>2-(n>>b&1):return 0
  for im,(ps,ns,q,f)in enumerate(M):
   p=(n&ps).bit_count();nn=(n&ns).bit_count();fa=int(f[a])
   if im<4:
    if (fa<0 and (p>2 or nn)) or (fa>0 and p>(1 if A[a]in(0,1,2)else 0)) or (fa==0 and p>2):return 0
   elif nn>p+4*fa+2*q or (fa>0 and p>1):return 0
  for ps,ns in NW:
   for sg in(ps,ns):
    if sg>>a&1:
     if (n&sg).bit_count()>2:return 0
     for b in range(nc):
      if (sg&n)>>b&1 and (h[b]&sg&~(1<<a)) and (n&sg&~(1<<b)):return 0
  return 1
 # Caution on partial edge pruning: p in nn<=p+... is not yet fixed until all free edges are specified. At leaves only.
 p0=[I[j]for j in D if abs(P[j])==2 and not R[j]];r0=[I[j]for j in D if abs(R[j])==2 and not P[j]]
 ixp=[(a,b)for a,b in it.product(p0,r0)if all(k==a or k==b or (h[a]&h[k]).bit_count()+(h[k]>>b&1)<=2-(h[a]>>k&1) and (h[b]&h[k]).bit_count()+(h[k]>>a&1)<=2-(h[b]>>k&1) for k in range(nc))and (h[a]&h[b]).bit_count()<=1]
 def walk(i,bits):
  if i==len(ixp):
   if all(check(a)for a in range(nc)):yield tuple(h)
   return
  a,b=ixp[i];yield from walk(i+1,bits)
  if (h[a]&h[b]).bit_count()>1:return
  if any(k!=a and k!=b and ((h[a]&h[k]).bit_count()+(h[k]>>b&1)>2-(h[a]>>k&1) or (h[b]&h[k]).bit_count()+(h[k]>>a&1)>2-(h[b]>>k&1))for k in range(nc)):return
  add(a,b);yield from walk(i+1,bits|(1<<i));h[a]^=1<<b;h[b]^=1<<a
 yield from walk(0,0)
def fans(w,x,y):
 axesx=set(C.S[x-15]);axesy=set(C.S[y-15])
 grade=tuple(1 if i in axesx or (i^1) in axesx else 2 for i in range(14))
 Dlab=set(D)
 rem=sorted({int(a)if b==x else int(b)for a,b,k in oa+ob if k and x in(a,b)}|{w})
 assert len(rem)==4 and y in rem
 grade=list(grade)
 for a in rem:
  for i in C.S[a-15]:grade[i]-=1
 if min(grade)<0:return
 sig=int(P[x])//2
 I=[i for i in range(15,99)if i not in Dlab and i!=w and (d[i]!=-1 or P[i]==-sig or R[i]==-sig)]
 # private far sites adjacent old root u or v: must have opposite sign of corresponding centered 121.
 L=[[]for k in range(14)]
 for i in I:
  a,b=C.S[i-15];L[a].append((b,i));L[b].append((a,i))
 def go(g,sel):
  if sum(g)==0:
   cand=tuple(sorted(sel+rem));assert len(cand)==12
   yield cand;return
  k=next(i for i in range(14)if g[i]);lst=[o for o in L[k]if g[o[0]]>0 and o[0]!=k and o[1]not in sel]
  v=g[k];g[k]=0
  for line in it.combinations(lst,v):
   for h,j in line:g[h]-=1
   if min(g)>=0:yield from go(g,sel+[j for h,j in line])
   for h,j in line:g[h]+=1
  g[k]=v
 yield from go(grade,[])
def fcore(neigh,seenroots):
 # Check known c-root incidences and all mandatory original cycle edges. Other c labels not in N(x) do not belong in this calculation.
 A=set(neigh)|set(k+1 for k in seenroots)
 le={a:{b for b in A if ne[a]>>b&1}for a in A}
 for a,b,k in oa+ob:
  if k and a in A and b in A:le[a].add(b);le[b].add(a)
 return all(len(v)<=1 for v in le.values())


def sites(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a-=b
allbits=(1<<99)-1
def pm(a):return sum(1<<int(i)for i in np.flatnonzero(a))


def d26old(w,srow,extra=None,evec=None,probe=False):
 B=list(range(15))+D+[w];cs=len(B);S=B+([] if extra is None else [extra]);u=len(S);ss={j:i for i,j in enumerate(S)}
 G=np.array([[(v>>i)&1 for i in range(cs)]for v in srow],np.int16)
 if extra is not None:G=np.block([[G,evec[:,None]],[evec[None,:],np.array([[0]])]])
 O=[j for j in range(99)if j not in ss];rhs=12*np.eye(u,dtype=int)+2-G@G-G
 if rhs.min()<0:return 'forced'
 rv=np.array([[(v>>i)&1 for i in range(u-15)]for v in range(1<<(u-15))],np.int8)
 def di(e):return 3*(np.arange(99)==e)-np.array([ne[e]>>t&1 for t in range(99)],int)
 w0=(d+P+R)//2-3*(np.arange(99)==xp);v0=(d-P-R)//2-3*(np.arange(99)==yn);W=w0[S]+G[ss[xp]];V=v0[S]+G[ss[yn]];a=next(i for i in range(3,15)if W[i]<0);b=next(i for i in range(3,15)if V[i]<0)
 F=[(f,{},1,'121')for f in ff]+[((d+j*(P-R))//2,{},1,'129')for j in(-1,1)]
 F.extend([(w0,{xp:1},0,'028'),(-w0,{xp:-1},0,'028'),(v0,{yn:1},0,'028'),(-v0,{yn:-1},0,'028'),(d-w0,{xp:-1},2,'236'),(d-v0,{yn:-1},2,'236'),(w0+di(0)+di(a),{xp:1},2,'pivot'),(v0+di(0)+di(b),{yn:1},2,'pivot')])
 fc=[f[S]+sum((v*G[ss[s]]for s,v in ds.items()),start=0) for f,ds,q,tag in F]
 if any(np.max(abs(c))>1 for c in fc):return 'forced'
 Hs=[];As=[];group=[]; cstar=np.array(S[:15]);full=[j for j in range(15,u)if int(G[j].sum())==14]
 for ind,j in enumerate(O):
  hh0=np.array([int(ne[j]>>int(a)&1)for a in cstar]);H=np.column_stack((np.tile(hh0,(len(rv),1)),rv)).astype('int8')
  ok=(H@G+H<=2).all(1)
  for k in range(15,u):
   zz=np.flatnonzero(rhs[k,:k]==0)
   if len(zz):ok&=(H[:,k]==0)|(H[:,zz].sum(1)==0)
  if full:ok&=H[:,full].sum(1)==0
  # if extra is any original 84, its first 15 adjacencies come from its two c-ticket parents
  for f in (P,R):
   fp=(H[:,f[S]==2]).sum(1);fn=(H[:,f[S]==-2]).sum(1);v=f[j]
   if v:ok&=(fp+fn==abs(v))&((fp if v>0 else fn)==0)
   else:
    ok&=(fp<=2)&(fn<=2)
    if j>=15 and not d[j]:ok&=fp+fn<=2
  for fi,(f,ds,q,tag) in enumerate(F):
   CC=fc[fi];v=f[j]+sum((s*H[:,ss[k]]for k,s in ds.items()),start=0);np0=H[:,CC==1].sum(1);nn=H[:,CC==-1].sum(1)
   ptotal=(int((q,tag)==(1,'121'))*5 if tag=='121' else {'129':9,'028':14,'236':7,'pivot':7}[tag]);ntotal=ptotal+11*q
   ok&=(abs(v)<=1)&(nn<=np0+ptotal-int((CC==1).sum())+4*v+2*q)&(np0<=nn+ntotal-int((CC==-1).sum())-4*v-2*q)
   if tag=='121':
    ok&=(v>=0)|((nn==0)&(np0==2));ok&=(v!=0)|(np0<=2);ok&=(v<=0)|(np0==int(j<3))
   elif tag in('129','236'):ok&=(v<=0)|(np0<=1)
   else:ok&=(v<=0)|(np0<=2)
  vv=H[ok]
  if len(vv)==0:return 'empty'
  Hs.append(vv);group.extend([ind]*len(vv))
 group=np.array(group);site=np.array(O)[group];H=np.vstack(Hs);n=len(H);starts=np.r_[0,np.cumsum([len(a)for a in Hs])[:-1]]
 def viable_price(f,c,lo,hi):return
 from scipy.sparse import csr_matrix,vstack,eye,hstack
 Z=[];rr=[]
 def add(v,q):
  mi=np.minimum.reduceat(v,starts);mx=np.maximum.reduceat(v,starts);lo=int(mi.sum());hi=int(mx.sum())
  if q<lo or q>hi:raise ValueError('interval')
  if lo!=hi:Z.append(v);rr.append(int(q))
 try:
  for i in range(u):
   for j in range(i+1):add(H[:,i]*H[:,j],rhs[i,j])
  for val in(P,R):
   s=val[S];r=val[site]
   for i in range(u):
    add(H[:,i]*r, -4*s[i]-G[i]@s)
    if s[i]:
     for sg in (2,-2):add(H[:,i]*(r==sg),int(abs(s[i])*(sg*s[i]<0))-G[i]@(s==sg))
  for fi,(f,ds,q,tag)in enumerate(F):
   Cc=fc[fi];vv=f[site]+sum((s*H[:,ss[k]]for k,s in ds.items()),start=0);pp=(vv==1);nn=(vv==-1)
   add(pp,({'121':5,'129':9,'028':14,'236':7,'pivot':7}[tag])-int((Cc==1).sum()))
   for i,j in enumerate(S):
    add(H[:,i]*vv,-4*Cc[i]-2*q-G[i]@Cc)
    if tag=='121'and Cc[i]:add(H[:,i]*pp,int(2 if Cc[i]<0 else j<3)-G[i]@(Cc==1))
    if tag=='028'and Cc[i]==1 and j in(1,2,xp,yn):add(H[:,i]*pp,1-G[i]@(Cc==1))
    if tag=='236'and j in(1,2,xp,yn):add(H[:,i]*pp,1-G[i]@(Cc==1))
    if tag=='pivot'and Cc[i]==1 and j in(0,a,b):add(H[:,i]*pp,1-G[i]@(Cc==1))
 except ValueError:return 'interval'
 rhs_old=rhs.copy();A=vstack([coo_matrix((np.ones(n),(group,np.arange(n))),shape=(len(O),n)),csr_matrix(np.array(Z,dtype=np.int16))]).tocsr();rhs=np.r_[np.ones(len(O)),rr]
 if probe:
  print('masks',sorted((len(aa),j)for j,aa in zip(O,Hs))[:25],flush=True)
  return Hs,O
 import base64,zlib
 rx,LL,RR=OLDP;rbuf=zlib.decompress(base64.b64decode(rx));assert len(rbuf)==4*len(rhs)
 la=np.frombuffer(rbuf,dtype='<i4').astype(np.int64);A.sum_duplicates();Ai=A.astype(np.int64);rhs0=rhs.astype(np.int64)
 assert np.array_equal(A.data,Ai.data) and np.array_equal(rhs,rhs0)
 assert A.nnz<100000000 and max(abs(A.data))<128 and max(abs(la))<1000001
 vv=Ai.T@la;left=sum(int(x)*int(y)for x,y in zip(la,rhs0));right=sum(int(x)for x in np.maximum.reduceat(vv,starts))
 assert (left,right)==(LL,RR) and left>right
 return 'EXACT'

def d27(w,srow,path=(),parent=None,probe=False):
 B=list(range(15))+D+[w];cs=len(B);S=B+[e for e,_ in path];u=len(S);ss={j:i for i,j in enumerate(S)}
 G=np.array([[(v>>i)&1 for i in range(cs)]for v in srow],np.int16)
 for e,evec in path:G=np.block([[G,evec[:,None]],[evec[None,:],np.array([[0]],dtype=np.int16)]])
 O=[j for j in range(99)if j not in ss];rhs=12*np.eye(u,dtype=int)+2-G@G-G
 if rhs.min()<0:return 'forced'
 if parent is None:rv=np.array([[(v>>i)&1 for i in range(u-15)]for v in range(1<<(u-15))],np.int8)
 def di(e):return 3*(np.arange(99)==e)-np.array([ne[e]>>t&1 for t in range(99)],int)
 w0=(d+P+R)//2-3*(np.arange(99)==xp);v0=(d-P-R)//2-3*(np.arange(99)==yn);W=w0[S]+G[ss[xp]];V=v0[S]+G[ss[yn]];a=next(i for i in range(3,15)if W[i]<0);b=next(i for i in range(3,15)if V[i]<0)
 F=[(f,{},1,'121')for f in ff]+[((d+j*(P-R))//2,{},1,'129')for j in(-1,1)]
 F.extend([(w0,{xp:1},0,'028'),(-w0,{xp:-1},0,'028'),(v0,{yn:1},0,'028'),(-v0,{yn:-1},0,'028'),(d-w0,{xp:-1},2,'236'),(d-v0,{yn:-1},2,'236'),(w0+di(0)+di(a),{xp:1},2,'pivot'),(v0+di(0)+di(b),{yn:1},2,'pivot')])
 fc=[f[S]+sum((v*G[ss[s]]for s,v in ds.items()),start=0) for f,ds,q,tag in F]
 if any(np.max(abs(c))>1 for c in fc):return 'forced'
 Bwing=set(C.PI[0,i]for i in range(2,14));Cwing=set(C.PI[1,i]for i in range(2,14))
 ss0=S[:26];G0=G[:26,:26];km=int(R[ss0]@(4*P[ss0]+G0@P[ss0]))
 if km not in (-12,-8,-4,0,4,8,12):return 'wingK'
 ncross=(12+km)//4
 extraB=[(ss[e],int(P[e]),int(-h[:26]@R[ss0]))for e,h in path if e in Bwing];extraC=[(ss[e],int(R[e]),int(-h[:26]@P[ss0]))for e,h in path if e in Cwing]
 assert len(extraB)+len(extraC)==len(path) and all(abs(s)==abs(m)==1 for _,s,m in extraB+extraC)

 Hs=[];As=[];group=[]; cstar=np.array(S[:15]);full=[j for j in range(15,u)if int(G[j].sum())==14]
 for ind,j in enumerate(O):
  if parent is not None:
   hx=parent[j];H=np.column_stack((np.repeat(hx,2,axis=0),np.tile([0,1],len(hx)))).astype('int8')
  else:
   hh0=np.array([int(ne[j]>>int(a)&1)for a in cstar]);H=np.column_stack((np.tile(hh0,(len(rv),1)),rv)).astype('int8')
  ok=(H@G+H<=2).all(1)
  for k in range(15,u):
   zz=np.flatnonzero(rhs[k,:k]==0)
   if len(zz):ok&=(H[:,k]==0)|(H[:,zz].sum(1)==0)
  if full:ok&=H[:,full].sum(1)==0
  # if extra is any original 84, its first 15 adjacencies come from its two c-ticket parents
  for f in (P,R):
   fp=(H[:,f[S]==2]).sum(1);fn=(H[:,f[S]==-2]).sum(1);v=f[j]
   if v:ok&=(fp+fn==abs(v))&((fp if v>0 else fn)==0)
   else:
    ok&=(fp<=2)&(fn<=2)
    if j>=15 and not d[j]:ok&=fp+fn<=2
  for fi,(f,ds,q,tag) in enumerate(F):
   CC=fc[fi];v=f[j]+sum((s*H[:,ss[k]]for k,s in ds.items()),start=0);np0=H[:,CC==1].sum(1);nn=H[:,CC==-1].sum(1)
   ptotal=(int((q,tag)==(1,'121'))*5 if tag=='121' else {'129':9,'028':14,'236':7,'pivot':7}[tag]);ntotal=ptotal+11*q
   ok&=(abs(v)<=1)&(nn<=np0+ptotal-int((CC==1).sum())+4*v+2*q)&(np0<=nn+ntotal-int((CC==-1).sum())-4*v-2*q)
   if tag=='121':
    ok&=(v>=0)|((nn==0)&(np0==2));ok&=(v!=0)|(np0<=2);ok&=(v<=0)|(np0==int(j<3))
   elif tag in('129','236'):ok&=(v<=0)|(np0<=1)
   else:ok&=(v<=0)|(np0<=2)
  h0=H[:,:26];qb=-4*int(P[j])-h0@P[ss0];qc=-4*int(R[j])-h0@R[ss0];du0=1 if j in Bwing|Cwing else 2
  if j in Bwing:ok&=(qb==-P[j])&(abs(qc)==1)
  elif j in Cwing:ok&=(qc==-R[j])&(abs(qb)==1)
  else:ok&=(abs(qb)<=2)&(abs(qc)<=2)&(qb%2==0)&(qc%2==0)
  if abs(km)==12:
   if j in Bwing:ok&=(qc==km//12*P[j])
   if j in Cwing:ok&=(qb==km//12*R[j])
  for eh,cf,otherWing,eo in [(extraB,qb,Cwing,R),(extraC,qc,Bwing,P)]:
   for sg in (-1,1):
    ix=[i for i,s,m in eh if s==sg]
    if ix:ok&=H[:,ix].sum(1)<=(du0+sg*cf)//2
   if j in otherWing:
    ix=[i for i,s,m in eh if m!=int(eo[j])]
    if ix:ok&=(H[:,ix].sum(1)==0)
  vv=H[ok]
  if len(vv)==0:return 'empty'
  Hs.append(vv);group.extend([ind]*len(vv))
 if probe:return Hs,O
 DOM.clear();DOM.update(zip(O,Hs))
 group=np.array(group);site=np.array(O)[group];H=np.vstack(Hs);n=len(H);starts=np.r_[0,np.cumsum([len(a)for a in Hs])[:-1]]
 def viable_price(f,c,lo,hi):return
 from scipy.sparse import csr_matrix,vstack,eye,hstack
 Z=[];rr=[]
 def add(v,q):
  mi=np.minimum.reduceat(v,starts);mx=np.maximum.reduceat(v,starts);lo=int(mi.sum());hi=int(mx.sum())
  if q<lo or q>hi:raise ValueError('interval')
  if lo!=hi:Z.append(v);rr.append(int(q))
 try:
  bscore=-4*P[site]-H[:,:26]@P[ss0];cscore=-4*R[site]-H[:,:26]@R[ss0];far=np.isin(site,list(set(O)-Bwing-Cwing))
  q0=(-4*P[ss0]-G0@P[ss0])[15:];r0=(-4*R[ss0]-G0@R[ss0])[15:]
  for vv,vo in((bscore,q0),(cscore,r0)):
   for sg in (-2,0,2):add(far*(vv==sg),(30 if sg==0 else 15)-int((vo==sg).sum()))
  add(far*bscore*cscore, km-int(q0@r0))
  for ww,var,other in ((Bwing,P,cscore),(Cwing,R,bscore)):
   for sgg in (1,-1):
    dt=sum(s==sgg and m==sgg for i,s,m in (extraB if ww==Bwing else extraC))
    add(np.isin(site,list(ww))*(var[site]==sgg)*(other==sgg),ncross-dt)
  for i in range(u):
   for j in range(i+1):add(H[:,i]*H[:,j],rhs[i,j])
  for val in(P,R):
   s=val[S];r=val[site]
   for i in range(u):
    add(H[:,i]*r, -4*s[i]-G[i]@s)
    if s[i]:
     for sg in (2,-2):add(H[:,i]*(r==sg),int(abs(s[i])*(sg*s[i]<0))-G[i]@(s==sg))
  for fi,(f,ds,q,tag)in enumerate(F):
   Cc=fc[fi];vv=f[site]+sum((s*H[:,ss[k]]for k,s in ds.items()),start=0);pp=(vv==1);nn=(vv==-1)
   add(pp,({'121':5,'129':9,'028':14,'236':7,'pivot':7}[tag])-int((Cc==1).sum()))
   for i,j in enumerate(S):
    add(H[:,i]*vv,-4*Cc[i]-2*q-G[i]@Cc)
    if tag=='121'and Cc[i]:add(H[:,i]*pp,int(2 if Cc[i]<0 else j<3)-G[i]@(Cc==1))
    if tag=='028'and Cc[i]==1 and j in(1,2,xp,yn):add(H[:,i]*pp,1-G[i]@(Cc==1))
    if tag=='236'and j in(1,2,xp,yn):add(H[:,i]*pp,1-G[i]@(Cc==1))
    if tag=='pivot'and Cc[i]==1 and j in(0,a,b):add(H[:,i]*pp,1-G[i]@(Cc==1))
 except ValueError:return 'interval'
 A=vstack([coo_matrix((np.ones(n),(group,np.arange(n))),shape=(len(O),n)),csr_matrix(np.array(Z,dtype=np.int16))]).tocsr();rhs=np.r_[np.ones(len(O)),rr]
 if probe:
  pass
  return Hs,O
 # Replace independent private wing site blocks with physically complete 6-tuples.
 import scipy.sparse as sp
 XX=np.column_stack((P[S],R[S])).astype('i8');L2=np.array([[6,-1],[-1,6]],dtype='i8');M=280*(27*np.eye(u,dtype='i8')-9*G+1)-63*XX@L2@XX.T; UX=XX@L2
 ev,V0=np.linalg.eigh(M);zv=np.rint(V0[:,0]*12000).astype('i8')
 if zv@M@zv<0:return 'PSD26'
 pos=ev>.001; pinv=(V0[:,pos]/ev[pos])@V0[:,pos].T
 collector=[]; profs={};maxcol=3000; singled=0; tags=[]
 for wing,f in [(Bwing,P),(Cwing,R)]:
  g=R if f is P else P;dem=(-4*f[S]-G@f[S])[15:]
  for sg in (1,-1):
   ids=sorted(j for j in wing if f[j]==sg);want=(2+sg*dem)//2;assert len(ids)==6
   if want.min()<0 or want.max()>2:return 'dem'
   Bvec=[];Msk=[];Xv=[];sigl=[];rawid=[];grp=[]
   for z in ids:
    k=O.index(z);tt=Hs[k];xx=np.array([P[z],R[z]],dtype='i8');bs=280*(1-9*tt.astype('i8'))-63*UX@xx
    fromid=int(starts[k])
    grp.append(list(range(len(Msk),len(Msk)+len(tt))))
    hmask=tt[:,15:].astype('i8')@(1<<np.arange(11,dtype='i8'))
    Bvec.extend(bs);Xv.extend([xx]*len(tt));Msk.extend(map(int,hmask));sigl.extend(map(int,-sg*(tt@g[S])==1));rawid.extend(fromid+j for j in range(len(tt)))
   Xv=np.array(Xv);Bv=np.array(Bvec);BP=Bv@pinv;J0=280*np.ones((len(Bv),len(Bv)),dtype='i8')-63*Xv@L2@Xv.T;np.fill_diagonal(J0,np.diag(J0)+280*27);Sch=J0-BP@Bv.T
   out=[];numscan=[0];grp.sort(key=len);budget=40000
   def negative(ss):
    jj=np.ix_(ss,ss);ev,v0=np.linalg.eigh(Sch[jj]);vec=v0[:,0]
    if ev[0]>-1.e-4:return False
    vv=np.r_[-BP[ss].T@vec,vec];zz=np.rint(vv*10000/np.max(abs(vv))).astype('i8');t=zz[:u];v=zz[u:]
    return (t@M@t+2*(v@Bv[ss]@t)+v@J0[jj]@v)<0
   def rec(i,re,g0,sel):
    if i==6:
     if not any(re) and g0==ncross:out.append([rawid[j]for j in sel])
     return
    force=sum(1<<j for j,n in enumerate(re)if n==6-i); ban=sum(1<<j for j,n in enumerate(re)if n<=0)
    for j in grp[i]:
     m=Msk[j];g1=g0+sigl[j]
     if m&ban or m&force!=force or not g1<=ncross<=g1+5-i or any((m&Msk[k]).bit_count()>1 for k in sel):continue
     numscan[0]+=1
     if len(out)>maxcol or numscan[0]>budget:return
     ix=sel+[j]
     if negative(ix):continue
     rec(i+1,[v-(m>>b&1)for b,v in enumerate(re)],g1,ix)
     if len(out)>maxcol or numscan[0]>budget:return
   rec(0,want.tolist(),0,[])
   if len(out)>maxcol or numscan[0]>budget:
    for z in ids:
     k=O.index(z);collector.append(np.arange(starts[k],starts[k]+len(Hs[k]))[:,None]);singled+=1
    tags.append(-1);continue
   if not out:return 'HALF_EMPTY'
   tags.append(len(out));collector.append(np.array(out));profs[len(tags)-1]=collector[-1]
 # Merge opposite sign-halves using the COMPLETE matching geometry and a verified integral 38-point PSD witness.
 nmatch=(12-abs(km))//4;mpairs=[(0,3),(1,2)]if km>=0 else [(0,2),(1,3)];merged=[]
 for ga,gb in sorted(mpairs,key=lambda ij:0 if min(tags[i]for i in ij)<=0 else tags[ij[0]]*tags[ij[1]]):
  if not(ga in profs and gb in profs):continue
  AA=profs[ga];BB=profs[gb];na,nb=len(AA),len(BB)
  if na*nb>190000:continue
  id1=site[AA[0]];id2=site[BB[0]];assert (site[AA]==id1).all()and (site[BB]==id2).all()
  HA=H[AA].astype('i2');HB=H[BB].astype('i2');S0=np.array(S);iu=np.triu_indices(26)
  XA=np.column_stack((P[id1],R[id1])).astype('i8');XB=np.column_stack((P[id2],R[id2])).astype('i8')
  JA0=280*(27*np.eye(6,dtype='i8')+1)-63*XA@L2@XA.T; JB0=280*(27*np.eye(6,dtype='i8')+1)-63*XB@L2@XB.T;JC0=280*np.ones((6,6),dtype='i8')-63*XA@L2@XB.T
  BA=(280*(1-9*HA.astype('i8'))-63*XA@L2@XX.T);BC=(280*(1-9*HB.astype('i8'))-63*XB@L2@XX.T)
  PA=BA@pinv;PB=BC@pinv;JA=JA0-PA@BA.transpose(0,2,1);JB=JB0-PB@BC.transpose(0,2,1)
  cc1=(HA.transpose(0,2,1)@HA)[:,iu[0],iu[1]];cc2=(HB.transpose(0,2,1)@HB)[:,iu[0],iu[1]]
  tail1=HA@G+HA;tail2=HB@G+HB;req26=(12*np.eye(u,dtype=int)+2-G-G@G)[iu]
  fa=(-(HA@R[S])==R[id2[0]]);fb=(-(HB@P[S])==P[id1[0]])
  assert (fa.sum(1)==nmatch).all() and (fb.sum(1)==nmatch).all();ims=np.array([np.flatnonzero(v)for v in fb],dtype=int)
  keep=[];too=False
  for a in range(na):
   aH=HA[a];ov=HB@aH.T;legal=((cc1[a]+cc2)<=req26).all(1)&(ov<=2).all((1,2));am=np.flatnonzero(fa[a]);alive=np.zeros(nb,bool)
   for perm in it.permutations(range(nmatch)):
    bid=np.flatnonzero(legal&~alive)
    if not len(bid):break
    im=ims[bid][:,perm];yes=np.ones(len(bid),bool)
    for kk,ar in enumerate(am):
     jbb=im[:,kk];yes&=(ov[bid,jbb,ar]<=1)&((tail1[a,ar]+HB[bid,jbb])<=2).all(1)&((tail2[bid,jbb]+aH[ar])<=2).all(1)
    bid=bid[yes];im=im[yes];nr=len(bid)
    if not nr:continue
    jc=np.broadcast_to(JC0,(nr,6,6)).copy()
    for kk,ar in enumerate(am):jc[np.arange(nr),ar,im[:,kk]]-=2520
    cr=jc-PA[a]@BC[bid].transpose(0,2,1);Qb=np.zeros((nr,12,12));Qb[:,:6,:6]=JA[a];Qb[:,6:,6:]=JB[bid];Qb[:,:6,6:]=cr;Qb[:,6:,:6]=cr.transpose(0,2,1)
    ev,vs=np.linalg.eigh(Qb);z=np.flatnonzero(ev[:,0]<-.001);passb=np.ones(nr,bool)
    if len(z):
     zz=vs[z,:,0];aa,bb=zz[:,:6],zz[:,6:];k0=-(aa@PA[a]+(bb[:,None,:]@PB[bid[z]]).squeeze(1));v=np.column_stack((k0,zz))
     v=np.rint(v*(10000/np.max(abs(v),axis=1))[:,None]).astype('i8');q0,tt,yy=v[:,:26],v[:,26:32],v[:,32:]
     val=(q0*(q0@M)).sum(1)+ (tt*(tt@JA0)).sum(1)+(yy*(yy@JB0)).sum(1)+2*(q0*(tt@BA[a]+(yy[:,None,:]@BC[bid[z]]).squeeze(1))).sum(1)+2*(yy*(tt[:,None,:]@jc[z]).squeeze(1)).sum(1)
     passb[z[val<0]]=False
    alive[bid[passb]]=True
   for b in np.flatnonzero(alive):keep.append(np.r_[AA[a],BB[b]])
   if len(keep)>4500:too=True;break
  if too:continue
  if not keep:return 'PAIR_EMPTY'
  origA=id(AA);origB=id(BB);collector=[q for q in collector if id(q)not in(origA,origB)];collector.append(np.array(keep));merged.append((ga,gb,len(keep)))
 # Complete simultaneous 24-point private hull: only merge completed pairs.
 if len(merged)==2:
  G1,G2=collector[-2],collector[-1]
  if len(G1)*len(G2)<=850000:
   X1=H[G1].astype('i2');X2=H[G2].astype('i2');t1=site[G1[0]];t2=site[G2[0]]
   assert all(k in Bwing|Cwing for k in t1) and len(set(t1)|set(t2))==24
   assert (site[G1]==t1).all()and(site[G2]==t2).all()
   iu=np.triu_indices(26);K26=(12*np.eye(26,dtype='i2')+2-G-G@G)[iu]
   W1=(X1.transpose(0,2,1)@X1)[:,iu[0],iu[1]];W2=(X2.transpose(0,2,1)@X2)[:,iu[0],iu[1]]
   T1=X1@G+X1;T2=X2@G+X2
   va1=[];va2=[]
   for t,tx,own,other in ((t1,X1,va1,va2),(t2,X2,va2,va1)):
    for offs in (0,6):
     z=t[offs];ww=P if z in Bwing else R;oo=R if z in Bwing else P;sel=t[offs:offs+6];assert len(set(ww[sel]))==1
     own.append((int(ww[z]),z in Bwing,-(tx[:,offs:offs+6]@oo[S])))
   from functools import lru_cache
   @lru_cache(maxsize=65536)
   def hall(e):
    if not e:return True
    if not e[0]:return False
    q=e[0]
    while q:
     b=q&-q;q-=b
     if hall(tuple(sorted((n&~b for n in e[1:]),key=int.bit_count))):return True
    return False
   zkeep=[];qhold=False
   for ia,Xa in enumerate(X1):
    yy=np.flatnonzero(np.all(W1[ia]+W2<=K26,axis=1))
    for pos in range(0,len(yy),96):
     bb=yy[pos:pos+96];common=Xa@X2[bb].transpose(0,2,1);good=(common<=2).all((1,2));bb=bb[good];common=common[good]
     if not len(bb):continue
     legal=(common<=1)&((T1[ia,None,:,None,:]+X2[bb,None,:,:])<=2).all(3)&((Xa[None,:,None,:]+T2[bb,None,:,:])<=2).all(3)
     for q,j in enumerate(bb):
      adm=True
      for k,(sx,wing,otherx)in enumerate(va1):
       for l,(sy,ywing,othery)in enumerate(va2):
        ax=np.arange(6) if wing==ywing else np.flatnonzero(otherx[ia]==sy)
        ay=np.arange(6) if wing==ywing else np.flatnonzero(othery[j]==sx)
        assert len(ax)==len(ay)
        Z=legal[q][np.ix_(ax+6*k,ay+6*l)]
        ms=tuple(sorted(map(int,Z.astype('i2')@(1<<np.arange(len(ay),dtype='i2'))),key=int.bit_count))
        if not hall(ms):adm=False;break
       if not adm:break
      if adm:zkeep.append(np.r_[G1[ia],G2[j]])
     if len(zkeep)>5000:qhold=True;break
    if qhold:break
   if not qhold:
    if not zkeep:return 'WING24_EMPTY'
    collector=collector[:-2]+[np.array(zkeep)];merged.append(('all24',len(zkeep)))
 for k,z in enumerate(O):
  if z not in Bwing|Cwing:collector.append(np.arange(starts[k],starts[k]+len(Hs[k]))[:,None])
 sizes=list(map(len,collector));sta=np.r_[0,np.cumsum(sizes)[:-1]];grflat=[];orflat=[]
 for cols,start0 in zip(collector,sta):
  nr0,ng=cols.shape;grflat.extend(np.repeat(np.arange(start0,start0+nr0),ng));orflat.extend(cols.ravel())
 D0=sp.csr_matrix((np.ones(len(grflat),dtype='i2'),(orflat,grflat)),shape=(n,sum(sizes)));Ap=(A@D0).tocsr();Ap.sum_duplicates()
 # Try every single-coordinate stock before floating LP; all cuts rechecked on integer data.
 vv=Ap.toarray().astype('i2');high=np.maximum.reduceat(vv,sta,axis=1).sum(1);low=np.minimum.reduceat(vv,sta,axis=1).sum(1)
 if (rhs>high).any()or(rhs<low).any():return 'HALF_INTERVAL'
 cert=DATA[f'{num}/{ib}'];assert isinstance(cert,list)and len(cert)==3
 xx,l,r=cert;dd=zlib.decompress(bytes.fromhex(xx));assert len(dd)==4*Ap.shape[0]
 la=np.frombuffer(dd,dtype='<i4').astype('i8');AA=Ap.astype('i8');rh=rhs.astype('i8')
 assert np.array_equal(AA.data,Ap.data)and np.array_equal(rh,rhs)and np.max(abs(AA.data))<1000 and np.max(abs(la))<1000001 and len(la)<20000
 vals=AA.T@la;left=sum(int(x)*int(y)for x,y in zip(la,rh));right=sum(map(int,np.maximum.reduceat(vals,sta)))
 assert left==l and right==r and l>r;return 'HALF_EXACT'
DOM={};gc=co.Counter()
rep={"0,1591":[[0,76],[0,79],[0,87],[0,88],[0,90],[1,76],[1,77],[1,79],[1,80],[1,81],[1,84],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,87],[3,88],[3,90],[3,96],[5,76],[5,79],[5,87],[5,88],[5,90],[5,91],[5,93],[6,76],[6,77],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,76],[7,77],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"0,1592":[[0,76],[0,77],[0,79],[0,80],[0,88],[0,89],[0,90],[0,96],[0,97],[1,76],[1,77],[1,79],[1,80],[1,81],[1,83],[1,84],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,88],[3,89],[3,90],[3,96],[3,97],[4,76],[4,77],[4,79],[4,80],[4,81],[4,83],[4,84],[4,86],[4,88],[4,89],[4,90],[4,91],[4,92],[4,93],[4,96],[4,97],[5,76],[5,77],[5,79],[5,80],[5,88],[5,89],[5,90],[5,91],[5,92],[5,93],[5,96],[5,97],[6,76],[6,77],[6,79],[6,80],[6,81],[6,83],[6,84],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,76],[7,77],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[12,76],[12,77],[12,79],[12,80],[12,88],[12,89],[12,90],[12,96],[12,97],[13,76],[13,77],[13,79],[13,80],[13,88],[13,89],[13,90],[13,91],[13,92],[13,93],[13,96],[13,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1576":[[0,77],[0,79],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,77],[3,78],[3,79],[3,80],[3,87],[3,88],[3,90],[3,91],[3,93],[5,77],[5,79],[5,87],[5,88],[5,90],[5,96],[6,77],[6,78],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,77],[7,78],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"1,1577":[[0,77],[0,78],[0,81],[0,83],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,77],[2,78],[2,79],[2,80],[2,81],[2,82],[2,83],[2,86],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,77],[3,78],[3,79],[3,80],[3,81],[3,82],[3,83],[3,86],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[5,77],[5,78],[5,88],[5,89],[5,90],[5,96],[5,97],[6,77],[6,78],[6,79],[6,80],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,77],[7,78],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[10,81],[10,83],[10,88],[10,89],[10,90],[10,96],[10,97],[11,81],[11,82],[11,83],[11,86],[11,88],[11,89],[11,90],[11,91],[11,92],[11,93],[11,96],[11,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1607":[[0,76],[0,77],[0,78],[0,79],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,76],[3,77],[3,78],[3,79],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,81],[4,82],[4,83],[4,86],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[5,76],[5,77],[5,78],[5,79],[5,88],[5,89],[5,90],[5,91],[5,93],[5,96],[5,97],[5,98],[6,76],[6,77],[6,78],[6,79],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[7,76],[7,77],[7,78],[7,79],[7,88],[7,89],[7,90],[7,91],[7,93],[7,96],[7,97],[7,98],[12,76],[12,77],[12,78],[12,79],[12,88],[12,89],[12,90],[12,91],[12,93],[13,76],[13,77],[13,78],[13,79],[13,88],[13,89],[13,90],[13,91],[13,93],[13,96],[13,97],[13,98],[15,88],[15,89],[15,90],[15,91],[15,93]],"1,1638":[[0,40],[0,43],[0,59],[0,60],[0,61],[0,88],[1,40],[1,42],[1,46],[1,49],[1,51],[1,56],[1,59],[1,60],[1,67],[1,68],[1,72],[1,78],[3,40],[3,42],[3,59],[3,60],[6,40],[6,49],[6,59],[6,60],[6,68]],"1,1641":[[0,40],[0,42],[0,46],[0,49],[0,51],[0,52],[0,56],[0,59],[0,60],[0,67],[0,72],[0,78],[1,40],[1,42],[1,43],[1,46],[1,49],[1,51],[1,52],[1,56],[1,78],[1,88],[2,40],[2,42],[2,49],[2,51],[2,52],[5,40],[5,42],[5,46],[5,49],[5,51],[5,52],[5,56],[5,59],[5,60],[5,67],[5,72],[5,78],[7,40],[7,42],[7,49],[7,51],[7,52],[7,59],[7,60],[7,67],[13,40],[13,42],[13,49],[13,51],[13,52]],"2,1579":[[0,67],[0,69],[0,73],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,87],[3,88],[3,90],[3,91],[3,93],[6,87],[6,88],[6,90],[6,92],[6,93]],"2,1580":[[0,67],[0,69],[0,71],[0,77],[0,78],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,69],[2,70],[2,71],[2,74],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97]],"2,1610":[[0,67],[0,69],[0,70],[0,71],[0,74],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[12,88],[12,89],[12,90],[12,91],[12,93]]}
from pathlib import Path
ALL=json.loads(Path(sys.argv[1]).read_text()); count=int(sys.argv[2]) if len(sys.argv)>2 else 1; shard=int(sys.argv[3]) if len(sys.argv)>3 else 0; assert len(ALL)==307 and 0<=shard<count; DATA={k:ALL[k] for i,k in enumerate(sorted(ALL,key=lambda z:tuple(map(int,z.split('/'))))) if i%count==shard}; TARGET={int(k.split('/')[0]) for k in DATA};num=-1; hist=co.Counter(); hhsh=hashlib.sha256(); nr=0
for key,L in rep.items():
 t,ii=map(int,key.split(','))
 ph=L[0][0]
 P=C.to(C.first(t)[0]);R=C.to(next(y for j,(y,m)in enumerate(C.fields(1))if j==ii));R*=int(np.sign(P@R));assert int(P@R)==8
 hh=np.flatnonzero((abs(P)==2)&(abs(R)==2));xp=int(next(a for a in hh if P[a]==2));yn=int(next(a for a in hh if P[a]==-2));D=sorted(np.flatnonzero((abs(P)==2)|(abs(R)==2)).tolist())
 d=C.du[0]+C.du[1];ff=[(C.dc+C.du[0]+k*P)//2 for k in (1,-1)]+[(C.dc+C.du[1]+k*R)//2 for k in(1,-1)]
 ne,fx,op,orr=C.forcedDark(P,R)
 phases=[(o,z)for o,z in it.product(op,orr) if all(k for a,b,k in o+z if {a,b}=={xp,yn})];assert len(phases)==16
 oa,ob=phases[ph]
 parents={j for i in hh for j in C.S[i-15]}
 ws=[i for i,(a,b) in enumerate(C.S,15) if a>=2 and b>=2 and a not in parents and b not in parents and i not in D]
 for ph,w in L:
  num+=1
  if num not in TARGET:continue
  nr+=1;seen=0;stats=co.Counter()
  oa,ob=phases[ph]
  L=ne[:];dark0=set(D)
  for b,c,sg in oa+ob:
   if sg:L[b]|=1<<c;L[c]|=1<<b
  for b in hh:
   b=int(b);L[b]|=1<<w;L[w]|=1<<b
  RECEIPTS=[];stats=co.Counter()
  S0=list(range(15))+D+[w];iS={a:i for i,a in enumerate(S0)}
  for ib,srow in enumerate(cores(w)):
   G=np.array([[(v>>a)&1 for a in range(26)]for v in srow],np.int16);vs0=[]
   for sg,k in[(1,xp),(-1,yn)]:
    W=(d[S0]+sg*(P[S0]+R[S0]))//2-3*(np.array(S0)==k)+G[iS[k]]
    f=d[S0]-W;pp=f==1;assert pp.sum()==7
    vs0.append(int(G[pp][:,pp].sum())//2)

   if vs0!=[2,2]:continue
   kk=int(R[S0]@(4*P[S0]+G@P[S0]));


   if f'{num}/{ib}' not in DATA:continue
   assert kk==-4;seen+=1;cc=DATA[f'{num}/{ib}']
   if cc=='HOLD':raise AssertionError('unexcluded')
   else:
    ret=d27(w,srow);assert ret==(cc if isinstance(cc,str)else 'HALF_EXACT')
   stats[ret]+=1
   print('BOARD',num,ib,kk,ret,flush=True)
  gc.update(stats);print('REP',num,seen,dict(stats),flush=True)
assert sum(gc.values())==len(DATA);print('FINAL',dict(gc))
