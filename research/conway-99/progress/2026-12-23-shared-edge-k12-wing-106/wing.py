import sys,time,itertools as it,numpy as np,collections as co
import types,base64,zlib,hashlib,json
C=types.ModuleType('numbering');exec("import numpy as np\nimport itertools as it,collections,sys\nU=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}\ndef match(t):\n if not t:yield ();return\n for j in range(1,len(t)):\n  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p\ndef make(u,flags,m,n):\n # flags[h]=sign at tip 2h. Zero on active axis.\n H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14\n for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]\n c[1:15]=s\n pin=lambda a,b:PI[min(a,b),max(a,b)]\n for t in U:\n  if t//2!=H:c[pin(u,t)]=-s[t]\n for k,M in ((1,m),(-1,n)):\n  for a,b in M:\n   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)\n   c[pin(ta,tb)]=-2*k\n return tuple(c)\ndef fields(u):\n J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15\n for sgn in it.product((1,-1),repeat=5):\n  flags=[0]*7\n  for h,s in zip(J,(1,)+sgn):flags[h]=s\n  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)\ndef first(t):\n flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]\n return make(0,flags,m,n),(0,flags,m,n)\ndef gram(c,d):return sum(a*b for a,b in zip(c,d))\nTT=np.array(S)\ndef to(x): return np.array(x,dtype=np.int16)\ndef delta(t):\n a=np.zeros(99,dtype=np.int16);a[t+1]=3;a[0]=-1;a[1+(t^1)]=-1\n a[15:]=-((TT[:,0]==t)|(TT[:,1]==t)).astype(np.int16)\n return a\ndc=np.array([3]+[-1]*14+[0]*84,dtype=np.int16);du=[delta(t)for t in U]\ndef forcedDark(X,Y):\n n=99\n # Known star edges and nonedges; outside unspecified. Packed mandated edges among first 15 and others.\n ne=[0]*99;fixed=[0]*99\n for i in range(15):\n  nb=([j+1 for j in U] if i==0 else [0,1+((i-1)^1)]+[PI[e]for e in S if i-1 in e])\n  for j in nb:ne[i]|=1<<j;ne[j]|=1<<i\n  fixed[i]=(1<<99)-1\n for i in range(15,99):fixed[i]=(1<<15)-1\n def msk(x):return sum(1<<int(i)for i in np.flatnonzero(x))\n def opt(x):\n  a=list(map(int,np.flatnonzero(x==2)));b=list(map(int,np.flatnonzero(x==-2)))\n  out=[]\n  for p in it.permutations(b):\n   out.append([(i,j,int(j!=p[k]))for k,i in enumerate(a)for j in b]+[(i,j,0)for c in(a,b)for i,j in it.combinations(c,2)])\n  return out\n return ne,fixed,opt(X),opt(Y)\n\n",C.__dict__)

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


def d27(w,srow,extra=None,evec=None,probe=False):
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

 # Fixed 6-seat private-wing half-stars: total intersections with D,w and signed part from eigen -4.
 B0=np.array([C.PI[0,i]for i in range(2,14)]);C0=np.array([C.PI[1,i]for i in range(2,14)])
 Xall=(Hs,O); group_options=[]; halfcounts=[]
 for L0,f in((B0,P),(C0,R)):
  assert all(j in O for j in L0)
  needphi=-4*f[S]-G@f[S]
  # all h_z with z private dark or w; each station outside T-seats misses both root u or v, so exactly two neighbors in its wing
  assert (needphi[15:]%2==0).all()
  km=int(R[S]@(4*P[S]+G@P[S]));assigned_other=R if f is P else P
  for vsg in (1,-1):
   ids=[j for j in L0 if f[j]==vsg];need=((2+vsg*needphi[15:])//2); assert len(ids)==6
   masks=[sorted(set(int(row[15:].astype(np.int64)@(1<<np.arange(u-15,dtype=np.int64)))for row in Hs[O.index(j)] if abs(int(row@assigned_other[S]))==1 and int(row@f[S])==-3*int(f[j])))for j in ids];nz=u-15; order=sorted(range(6),key=lambda j:len(masks[j]))
   opts=[masks[j]for j in order]; ids=[ids[j]for j in order];N0=tuple(map(int,need)); nbits=range(nz);storep=[];nret=[0]
   def reco(i,rem,chosen):
    if i==6:
     if any(rem):return
     cents=[z for z in ids];pp=[-int(assigned_other[csite[0]+1]+assigned_other[csite[1]+1]+sum(assigned_other[j1]for h1,j1 in enumerate(S[15:])if (m0>>h1)&1))for csite,m0 in zip([C.S[j-15]for j in ids],chosen)]
     if sum(vsg*p==1 for p in pp)!=(12+km)//4: return
     nret[0]+=1
     if nret[0]<=20000:storep.append(tuple(chosen))
     return
    no=sum(1<<b for b,n in enumerate(rem)if n<=0); force=sum(1<<b for b,n in enumerate(rem)if n==6-i)
    for zzz in opts[i]:
     if zzz&no or zzz&force!=force or any((zzz&other).bit_count()>1 for other in chosen):continue
     new=tuple(n-((zzz>>h)&1)for h,n in enumerate(rem));reco(i+1,new,chosen+[zzz])
   if min(N0)>=0 and max(N0)<=2:reco(0,N0,[])
   halfcounts.append(nret[0]);group_options.append((ids,storep))
 assert km in (-12,-8,-4,0,4,8,12);print('HALF2',num,ib,km,halfcounts,flush=True)

 if not min(halfcounts):return 'halfempty'
 spec=[(0,3),(1,2)]if km>=0 else [(0,2),(1,3)];g,h=min(spec,key=lambda x:halfcounts[x[0]]*halfcounts[x[1]])
 mism=(12-abs(km))//4
 if max(halfcounts[g],halfcounts[h])>20000:return 'hold'
  # Gram diagonal from Q/63 projection and both full-grid centered fields, lifted to an exact rational formulation later if needed.
 SI=np.triu_indices(u);rb=rhs[SI];Bbit=1<<np.arange(26,dtype=np.int64)
 XX0=np.array([P[S],R[S]]).T.astype('i8');J2=np.array([[6,-1],[-1,6]],dtype='i8');qq0=280*(27*np.eye(26,dtype='i8')-9*G+1)-63*XX0@J2@XX0.T
 ee,U=np.linalg.eigh(qq0);use=ee>.001;inv0=(U[:,use]/ee[use])@U[:,use].T;oldcx=XX0@J2
 def batch32(H,ids):
  XX1=np.column_stack((P[ids],R[ids])).astype('i8');b=280*(1-9*H.astype('i8'))-63*XX1@oldcx.T;bi=b@inv0;qq=280*(27*np.eye(6,dtype='i8')+1)-63*XX1@J2@XX1.T
  J=qq-bi@b.transpose(0,2,1);e,w=np.linalg.eigh(J)
  ix=np.flatnonzero(e[:,0]<-0.001);good=np.ones(len(H),bool)
  if not len(ix):return good
  vv=w[ix,:,0];t0=-(vv[:,None,:]@bi[ix]).squeeze(1);r=np.column_stack((t0,vv));v=np.rint(10000*r/np.max(abs(r),axis=1)[:,None]).astype('i8');z1=v[:,:26];z2=v[:,26:]
  score=(z1*(z1@qq0)).sum(1)+2*(z1*(z2[:,None,:]@b[ix]).squeeze(1)).sum(1)+(z2*(z2@qq)).sum(1)
  good[ix[score<0]]=False;return good
 def profile(k,isB):
  ids,ms=group_options[k];uf=P if isB else R;ot=R if isB else P
  ids=np.array(ids);sg0=int(uf[ids[0]]);sign1=int((R if isB else P)[group_options[h if isB else g][0][0]])
  m=np.array(ms,np.uint16);H2=np.zeros((len(m),6,u),np.int16);H2[:,:,15:]=((m[:,:,None]>>np.arange(11))&1)
  H2[:,:,:15]=np.array([[(ne[j]>>a)&1 for a in S[:15]]for j in ids]);sig=-H2@ot[S];assert (abs(sig)==1).all()
  fm=(sig==sign1);assert (fm.sum(1)==(12-abs(km))//4).all(); im=np.argmax(fm,axis=1)
  ps=np.ones(len(m),bool)
  vals=(H2.transpose(0,2,1)@H2)[:,SI[0],SI[1]]
  ps&=(vals<=rb).all(1);ps&=batch32(H2,ids);ix=np.flatnonzero(ps)
  print('HALFPS',k,len(ms),len(ix),flush=True);return ids,H2[ix],fm[ix],im[ix],vals[ix]
 aA,HA,fa,ia,va=profile(g,True);aB,HB,fb,ibm,vb=profile(h,False);counts=co.Counter();mins=[];seen=[]
 na,nb=len(HA),len(HB);rows0=np.arange(6)
 if na*nb==0:return 'CLOSED'
 # Fast inverted columns for residual pair budgets; machine's Python bits are exact at arbitrary length.
 def bits(q):return int.from_bytes(np.packbits(q,bitorder='little').tobytes(),'little')
 all_b=(1<<nb)-1;badcache=[{}for k in rb]
 for qj,mx in enumerate(rb):
  for x in range(1,int(vb[:,qj].max(initial=0))+1):badcache[qj][x]=bits(vb[:,qj]>=x)
 # tabulate all cross-row compatibility by actual named row options plus unique mate status if any.
 cache={};hmB=HB@Bbit;hmA=HA@Bbit;stmask=(1<<u)-1
 for rowA in range(6):
  for mm in np.unique(hmA[:,rowA]):
   for match in ([False,True]if mism else [False]):
    itA=np.flatnonzero(hmA[:,rowA]==mm)[0];x=HA[itA,rowA];xR=2-x-G@x
    q=(HB@x); good=(q<=2-(fb if match and mism==1 else 0)).all(axis=1)
    if match and mism==1:
     rhsB=2-HB[np.arange(nb),ibm]-HB[np.arange(nb),ibm]@G
     good&=(HB[np.arange(nb),ibm]<=xR).all(1)&(x[None,:]<=rhsB).all(1)
    # pairwise principal 2-pivot projection, numerical negative-control exploratory only

    cache[rowA,int(mm),match]=bits(good)

 # Candidate columns to the two six-seat halves, with their degrees uniquely fixed by the signed eigenvectors.
 from itertools import combinations
 S38=S+list(aA)+list(aB);O38=[z for z in O if z not in S38];SelB=set(B0);SelC=set(C0)
 BP=int(P[aA[0]]);CR=int(R[aB[0]]);opts38=[]
 for z in O38:
  opt=[];hseq=Hs[O.index(z)]
  for hc in hseq:
   bsc=int(-4*P[z]-hc@P[S]);csc=int(-4*R[z]-hc@R[S])
   deg=(1,1)if z in (SelB|SelC)else(2,2)
   if (deg[0]+BP*bsc)%2 or (deg[1]+CR*csc)%2:continue
   db=(deg[0]+BP*bsc)//2;dc=(deg[1]+CR*csc)//2
   if not(0<=db<=deg[0]and 0<=dc<=deg[1]):continue
   for i0 in combinations(range(6),db):
    for i1 in combinations(range(6),dc):
     a0=np.zeros(38,'i1');a0[:26]=hc;a0[26+np.asarray(i0,dtype=int)]=1;a0[32+np.asarray(i1,dtype=int)]=1;opt.append(a0)
  hh=np.array(opt,dtype=np.int8);assert len(hh)
  opts38.append((z,hh))
 opts38.sort(key=lambda t:len(t[1]))
 print('OUT_QT',[(t,len(v))for t,v in opts38[:8]],flush=True)
 def ext38(ai,bi,E,least=61):
  GG=np.block([[G,HA[ai].T,HB[bi].T],[HA[ai],np.zeros_like(E),E],[HB[bi],E.T,np.zeros_like(E)]])

  if (12*np.eye(38,dtype='i2')+2-GG-GG@GG).min()<0:return ('pair_geometry',),0
  XX=np.array([P[S38],R[S38]]).T.astype('i8')
  J2=np.array([[6,-1],[-1,6]],dtype='i8');XJ=XX@J2
  assert P@P==R@R==48 and P@R==8
  qreal=280*(27*np.eye(38,dtype='i8')-9*GG+1)-63*XJ@XX.T
  vals,U=np.linalg.eigh(qreal);scale=10000
  if vals[0]<-0.0001:
   v=np.rint(U[:,0]*scale).astype('i8');Qv=int(v@qreal@v)
   if Qv<0:return ('psdseed',),0
  reciv=(U/np.maximum(vals,0.0005))@U.T

  Oall=[j for j in range(99)if j not in S38]; features=np.column_stack((np.ones(len(Oall),dtype='i8'),P[Oall],R[Oall])).astype('i8');sp=P[S38].astype('i8');sr=R[S38].astype('i8');zzg=GG.astype('i8')
  extD=12*np.eye(38,dtype='i8')+2-zzg-zzg@zzg
  HY=np.column_stack((14-zzg.sum(1),-4*sp-zzg@sp,-4*sr-zzg@sr))
  extU=np.block([[extD,HY],[HY.T,features.T@features]])
  evz,vecz=np.linalg.eigh(extU)
  if evz[0]<-1.e-5:
   qz=np.rint(10000*vecz[:,0]).astype('i8')
   if qz@extU@qz<0:return ('EXTGEOM38',),0
  ivz=(vecz/np.maximum(evz,0.00001))@vecz.T
  def extGram_bad(t,z):
   if not len(t):return np.array([],dtype=bool)
   ht=t.astype('i8');deg=14-ht.sum(1)
   ca=np.column_stack((ht,np.tile([1,P[z],R[z]],(len(t),1))))
   cb=np.column_stack((2-ht-ht@zzg,deg,-4*P[z]-ht@sp,-4*R[z]-ht@sr))
   ia=ca@ivz;ibz=cb@ivz;aa=1-np.sum(ia*ca,1);ab=-np.sum(ia*cb,1);bb=deg-np.sum(ibz*cb,1)
   dd=.5*(aa+bb-np.sqrt((aa-bb)**2+4*ab**2));ix=np.flatnonzero(dd<-.0001);good=np.zeros(len(t),bool)
   if len(ix):
    # One of (b,lambda-a), (lambda-d,b) is a nonzero direction for smallest eigenvalue.
    va=ab[ix];vb=dd[ix]-aa[ix];jj=abs(dd[ix]-bb[ix])+abs(ab[ix])>abs(va)+abs(vb);va=va.copy();vb=vb.copy();va[jj]=dd[ix][jj]-bb[ix][jj];vb[jj]=ab[ix][jj]
    vv=np.column_stack((-va[:,None]*ia[ix]-vb[:,None]*ibz[ix],va,vb))
    vv=np.rint(vv*(10000/np.maximum(1.e-20,abs(vv).max(1)))[:,None]).astype('i8');head,za,zb=vv[:,:-2],vv[:,-2],vv[:,-1]
    chk=np.sum(head*(head@extU),1)+2*za*np.sum(head*ca[ix],1)+2*zb*np.sum(head*cb[ix],1)+za**2+deg[ix]*zb**2
    good[ix[chk<0]]=True
   return good

  def justified_bad(t,z):
   xx=np.array([P[z],R[z]],dtype='i8');b=280*(1-9*t.astype('i8'))-63*(XJ@xx);d=280*28-63*xx@J2@xx
   alg=(b@reciv);vv=d-np.sum(alg*b,axis=1);bad=np.flatnonzero(vv<-.002)
   if not len(bad):return np.zeros(len(t),bool)
   # scaled directions (max coordinate <=10000 means all exact products sum below signed64)
   nrm=scale/np.maximum(1,np.max(abs(alg[bad]),axis=1));zi=np.rint(-nrm[:,None]*alg[bad]).astype('i8');ki=np.rint(nrm).astype('i8')
   ev=np.sum(zi*(zi@qreal),axis=1)+2*ki*np.sum(zi*b[bad],axis=1)+ki*ki*d
   out=np.zeros(len(t),bool);out[bad[ev<0]]=True;return out
  tot=0;keep=0;outs=[];O2=[];F38=[f[S38]+sum((kn*GG[S38.index(j)]for j,kn in dd.items()),start=0)for f,dd,q,tag in F]
  rc=12*np.eye(38,dtype=int)+2-GG-GG@GG;ii,jj=np.where(np.tril(rc==-0,k=-1))

  rk=0 # no Seidel-rank hypothesis
  for zid,(z,Hk) in enumerate(opts38[:least]):
   ok=((Hk@GG+Hk)<=2).all(1)
   if len(ii):ok&=(Hk[:,ii]*Hk[:,jj]).sum(1)==0
   t=Hk[ok];tot+=len(t)
   if not len(t):return ('empty_local',zid),tot
   ok=np.ones(len(t),bool)
   for idx,(f,ds,q,tag)in enumerate(F):
    fv=f[z]+sum((s*t[:,S38.index(j)]for j,s in ds.items()),start=0);cc=F38[idx];pt={'121':5,'129':9,'028':14,'236':7,'pivot':7}[tag]
    np0=t@(cc==1).astype('i2');nn0=t@(cc==-1).astype('i2');ok&=(abs(fv)<=1)&(nn0<=np0+pt-int((cc==1).sum())+4*fv+2*q)&(np0<=nn0+pt+11*q-int((cc==-1).sum())-4*fv-2*q)
    if tag=='121':ok&=(fv>=0)|((nn0==0)&(np0==2));ok&=(fv!=0)|(np0<=2);ok&=(fv<=0)|(np0==0)
    if tag in('129','236'):ok&=(fv<=0)|(np0<=1)
   t=t[ok]
   t=t[~justified_bad(t,z)]; t=t[~extGram_bad(t,z)]
   if len(t)==0:return ('emptyfield',zid),tot
   keep+=len(t);outs.append(t);O2.append(z)



  # Exact scatter of degrees, physical remaining wing stocks and codegrees at 38.
  if len(O2)==61 and keep<35000:
   hiu=np.tril_indices(38);Grr=rc[hiu].astype('i2')
   exclB=set(B0)-set(S38);exclC=set(C0)-set(S38)
   assert len(exclB)==len(exclC)==6
   ssB=next(iter(exclB));ssC=next(iter(exclC))
   rB=(-4*P[S38]-GG@P[S38])*int(P[ssB]);rC=(-4*R[S38]-GG@R[S38])*int(R[ssC])
   assert all(P[z]==P[ssB]for z in exclB)and all(R[z]==R[ssC]for z in exclC)
   assert all(P[z]==0 for z in O2 if z not in exclB)and all(R[z]==0 for z in O2 if z not in exclC)
   RR=[Grr,rB,rC];mat=[];dindi=[];posi=[]
   for fi,(fs,dss,qj,tagg)in enumerate(F):
    Cc=F38[fi].astype('i2');plus=(Cc==1).astype('i2')
    RR.extend([np.array([{'121':5,'129':9,'028':14,'236':7,'pivot':7}[tagg]-sum(plus)]),-4*Cc-2*qj-GG@Cc])
    sel=[];want=[]
    for oi,xoid in enumerate(S38):
     sc=int(Cc[oi]);rhsval=None
     if tagg=='121' and sc:rhsval=2 if sc<0 else int(xoid<3)
     if tagg=='028' and sc==1 and xoid in(1,2,xp,yn):rhsval=1
     if tagg=='236' and xoid in(1,2,xp,yn):rhsval=1
     if tagg=='pivot' and sc==1 and xoid in(0,a,b):rhsval=1
     if rhsval is not None:sel.append(oi);want.append(rhsval-int(GG[oi]@plus))
    if sel:RR.append(np.array(want))
    dindi.append([(S38.index(jj),ss)for jj,ss in dss.items()]);posi.append(sel)
   target=np.concatenate(RR).astype('i2')
   for iz,(z,t0)in enumerate(zip(O2,outs)):
    t=t0.astype('i1');mm=[t[:,hiu[0]]*t[:,hiu[1]],t*int(z in exclB),t*int(z in exclC)]
    for fi,(fs,ds,qj,tagg)in enumerate(F):
     fv=np.full(len(t),fs[z],dtype='i1')
     for jj,ss in dindi[fi]:fv+=ss*t[:,jj]
     pp=fv==1;mm.extend([pp[:,None],fv[:,None]*t]);
     if posi[fi]:mm.append(pp[:,None]*t[:,posi[fi]])
    mat.append(np.column_stack(mm).astype('i1'));assert mat[-1].shape[1]==len(target)
   for loop in range(8):
    low=np.array([m.min(axis=0)for m in mat],'i1');high=np.array([m.max(axis=0)for m in mat],'i1');lw=low.sum(0);hg=high.sum(0)
    bad=np.flatnonzero((target<lw)|(target>hg))
    if len(bad):return ('M38bound',loop),keep
    satL=(target==lw);satH=(target==hg);changed=False
    for iz,(m,t0)in enumerate(zip(mat,outs)):
     fLo=satL&(low[iz]<high[iz]);fHi=satH&(low[iz]<high[iz]);cond=np.ones(len(t0),bool)
     if fLo.any():cond&=(m[:,fLo]==low[iz,fLo]).all(1)
     if fHi.any():cond&=(m[:,fHi]==high[iz,fHi]).all(1)
     if not cond.any():return ('M38sat',loop),keep
     if not cond.all():outs[iz]=t0[cond];mat[iz]=m[cond];changed=True

    # Enforce pair moments jointly with B/C/far marginal vertex quotas; never assume sufficiency.
    if loop<4:
     n0=38;ii0,jj0=hiu;npair=len(ii0);diagcorr=np.flatnonzero(ii0==jj0)
     nn=np.array([m.shape[0] for m in mat],dtype='i4');n11=np.array([m[:,:npair].sum(0,dtype='i4') for m in mat],dtype='i4')
     ci=n11[:,diagcorr];aa=ci[:,ii0];bb=ci[:,jj0]
     pc=(nn[:,None]-aa-bb+n11>0).astype('u1')+2*(bb>n11).astype('u1')+4*(aa>n11).astype('u1')+8*(n11>0).astype('u1')
     groups=[];delta=np.diag(rc);basegroup=np.array([0 if z in exclB else 1 if z in exclC else 2 for z in O2],int)
     groups.append((basegroup,[rB,rC,delta-rB-rC]))
     for rx in range(1,15,2):
      sel=np.array([int(tt[0,rx])+2*int(tt[0,rx+1])for tt in outs],int)
      assert sel.max()<=2 and all((t[:,rx]==int(v==1)).all()and(t[:,rx+1]==int(v==2)).all()for t,v in zip(outs,sel))
      groups.append((sel,[delta-rc[:,rx]-rc[:,rx+1],rc[:,rx],rc[:,rx+1]]))
     dv=np.arange(npair);ra=target[:npair];allowpc=pc.copy()
     ab=np.array(Alist,dtype='i2');loPi=Plo[:,pc];upPi=Pup[:,pc];loAll=loPi.sum(1,dtype='i2');upAll=upPi.sum(1,dtype='i2')
     for ll,(grup,want) in enumerate(groups):
      ld=[];ud=[];la=[];ua=[]
      for gg in range(3):
       tgt=want[gg];b2=ab[:,0,None]*tgt[ii0]+ab[:,1,None]*tgt[jj0]
       if gg<2:
        LW=loPi[:,grup==gg].sum(1,dtype='i2');UW=upPi[:,grup==gg].sum(1,dtype='i2')
        if gg==0:xsum=LW.copy();ysum=UW.copy()
        else:xsum+=LW;ysum+=UW
       else:LW=loAll-xsum;UW=upAll-ysum
       LW=LW-b2;UW=UW-b2;lll=LW.argmax(0);uuu=UW.argmin(0);ld.append(LW[lll,dv]);ud.append(UW[uuu,dv]);la.append(lll);ua.append(uuu)
      ls=np.sum(ld,axis=0);us=np.sum(ud,axis=0)
      if np.any((ls>ra)|(us<ra)):return ('PAIR38bound',loop,ll),keep
      csl=(ls==ra);csu=(us==ra)
      for g0 in range(3):
       izs=np.flatnonzero(grup==g0);pp=pc[izs];allowpc[izs]&=np.where(csl,Pml[la[g0],pp],15).astype('u1')&np.where(csu,Pmu[ua[g0],pp],15).astype('u1')
     for iz,(m,t0)in enumerate(zip(mat,outs)):
      p0=pc[iz];bad=p0&~allowpc[iz];ixb=np.flatnonzero(bad)
      if not len(ixb):continue
      # packed mask digit is twice H_i+H_j, with 00,01,10,11 in increasing binary order
      cond=np.ones(len(t0),bool)
      for lo0 in range(0,len(ixb),96):
       ix2=ixb[lo0:lo0+96];ij=2*t0[:,ii0[ix2]]+t0[:,jj0[ix2]];cond&=((bad[ix2]&(1<<ij))==0).all(1)
      if not cond.any():return ('PAIR38sat',loop),keep
      if not cond.all():outs[iz]=t0[cond];mat[iz]=m[cond];changed=True

    if not changed:break




   # Exact three-site gate. rc(ii,jj) and diag(rc) determine all 8 pattern-bin
   # capacities up to one integer triple intersection tau in {0,1,2}.
   # The 61 exterior physical sites have arbitrary finite admissible incidence profiles.
   for triiter in range(3):
    tri=np.array(list(it.combinations(range(15,38),3)),dtype=int);ntri=len(tri);i,j,k=tri.T
    Hpat=[];Tpat=[]
    for t0 in outs:
     p1=np.zeros(ntri,dtype='u1')
     for ss0 in range(0,len(t0),80):
      hbuf=t0[ss0:ss0+80];p=hbuf[:,i].astype('u1')*4+hbuf[:,j].astype('u1')*2+hbuf[:,k].astype('u1')
      p1|=np.bitwise_or.reduce(1<<p,axis=0)
     Hpat.append(p1)
    pat=np.row_stack(Hpat);nO=len(outs);nt=np.arange(ntri);bins=np.arange(256,dtype=int);pats8=np.arange(8,dtype=int)
    hist=np.bincount((pat.astype('i4')+256*nt).ravel(),minlength=ntri*256).reshape(ntri,256).astype('i2')
    # lo[:,D] = number of exterior sites whose entire allowed mask lies inside D.
    for d0 in range(8):
     sel=bins[(bins>>d0)&1==1];hist[:,sel]+=hist[:,sel^(1<<d0)]
    di=np.diag(rc)
    q0=np.array([nO-di[i]-di[j]-di[k]+rc[i,j]+rc[i,k]+rc[j,k],di[k]-rc[i,k]-rc[j,k],di[j]-rc[i,j]-rc[j,k],rc[j,k],di[i]-rc[i,j]-rc[i,k],rc[i,k],rc[i,j],np.zeros(ntri,dtype=int)],dtype='i2').T
    sg=np.array([-1,1,1,-1,1,-1,-1,1],'i2')
    cf=np.array([sum(sg[hh_] for hh_ in range(8)if v>>hh_&1)for v in range(256)],dtype='i2')
    ab=np.zeros((ntri,256),'i2')
    for hh_ in range(8):ab[:,1<<hh_:2<<hh_]=ab[:,:1<<hh_]+q0[:,hh_:hh_+1]
    allgood=np.zeros_like(pat,dtype='u1');some=np.zeros(ntri,bool)
    for tau in range(2): # No two witnesses can share three old sites.
     # Checking all 256 subsets is exactly the capacitated matching Hall criterion.
     dd=ab+tau*cf-hist;ok=dd.min(1)>=0
     if not ok.any():continue
     some|=ok
     iiok=np.flatnonzero(ok);tight=(dd[iiok]==0)
     for hh_ in range(8):
      bs=bins[bins&(1<<hh_)!=0];common=np.bitwise_and.reduce(np.where(tight[:,bs],bs,255).astype('u1'),axis=1)
      allgood[:,iiok]|=(((pat[:,iiok] & ~common)==0).astype('u1')*(1<<hh_))
    if not some.all():return ('TRIPLE38empty',triiter),keep
    ch=False
    for iz,t0 in enumerate(outs):
     bad=pat[iz]&~allgood[iz];ixx=np.flatnonzero(bad)
     if not len(ixx):continue
     cond=np.ones(len(t0),bool)
     for loff in range(0,len(ixx),96):
      ix2=ixx[loff:loff+96];p=t0[:,i[ix2]].astype('u1')*4+t0[:,j[ix2]].astype('u1')*2+t0[:,k[ix2]].astype('u1');cond&=((bad[ix2]&(1<<p))==0).all(1)
     if not cond.any():return ('TRIPLE38sat',triiter),keep
     if not cond.all():outs[iz]=t0[cond];mat[iz]=mat[iz][cond];ch=True
    if not ch:break
  other=min([g^1,h^1],key=lambda k:halfcounts[k]);idz,mrows=group_options[other]
  if halfcounts[other]>20000:return ('HALFLIMIT',),keep
  byZ=dict(zip(O2,outs)); lastk=next(i0 for i0 in range(4)if i0 not in (g,h,other)); LID=group_options[lastk][0];thirdB=other<2
  def wing(z,isB):
   t=byZ[z];own=t[:,26:32]if isB else t[:,32:];cross=t[:,32:]if isB else t[:,26:32];k0=cross.sum(1);used=E.any(0)if isB else E.any(1)
   return t[(own.sum(1)==1)&(k0<=1)&(k0>=int(mism==0))&(cross[:,used].sum(1)==0)]
  LastMask=[wing(z,not thirdB)for z in LID]
  if any(len(ts)==0 for ts in LastMask):return ('ABSENT50',),keep
  rci=np.triu_indices(38,1);r1=bits(rc[rci]==1);r2=bits(rc[rci]==2)
  opts3=[];nd=0; hpool=[]; zpool=[]
  for j in idz:
   oj=wing(j,thirdB)
   if not len(oj):return ('ABSENT44',j),keep
   h26=oj[:,:26];bbits=h26[:,15:].astype('i8')@ (1<<np.arange(11,dtype='i8'))
   ma=oj[:,26:32].astype('i2')@(1<<np.arange(6));mb=oj[:,32:].astype('i2')@(1<<np.arange(6));dic={}
   for ind,row in enumerate(oj):
    mask=bits((row[rci[0]]*row[rci[1]])>0)
    di0=dic.setdefault(int(bbits[ind]),[]);di0.append((int(ma[ind]),int(mb[ind]),mask,nd));nd+=1
   opts3.append(dic);hpool.extend(list(oj));zpool.extend([j]*len(oj))
  hpool=np.array(hpool,dtype='i2');bat=[];exam=0;passn=0;alive_example=[];smallstat=co.Counter();passed44=0;wcol=co.Counter()
  xts=np.c_[P[zpool],R[zpool]].astype('i8');assert np.all(xts==xts[0]);j6=280*(27*np.eye(6,dtype='i8')+1)-63*(xts[0]@J2@xts[0])
  bopts=280*(1-9*hpool.astype('i8'))-63*xts@J2@XX.T;p38=bopts@reciv
  def real44(js):
   hs=hpool[js];ns=[zpool[j]for j in js];ids44=S38+ns
   GG4=np.block([[GG,hs.T],[hs,np.zeros((6,6),'i2')]])
   rc4=12*np.eye(44,dtype='i2')+2-GG4-GG4@GG4
   if rc4.min()<0:return 'geom44'
   X4=np.array([P[ids44],R[ids44]]).T.astype('i8');XL=X4@J2
   M4=280*(27*np.eye(44,dtype='i8')-9*GG4+1)-63*XL@X4.T
   e,V=np.linalg.eigh(M4);zdir=np.rint(10000*V[:,0]).astype('i8')
   if int(zdir@M4@zdir)<0:return 'PSD44'
   prime=101
   def pivot101(A):
    A=np.array(A,dtype='i8')%prime;rr=0;idx=[]
    for col in range(A.shape[1]):
     can=np.flatnonzero(A[rr:,col])
     if not len(can):continue
     a=rr+can[0];A[[rr,a]]=A[[a,rr]]
     A[rr]=A[rr]*pow(int(A[rr,col]),-1,prime)%prime
     v=A[:,col].copy();v[rr]=0;A=(A-v[:,None]*A[rr])%prime
     idx.append(col);rr+=1
     if rr==len(A):break
    return idx,A
   piv4,_=pivot101(M4);r4=len(piv4)
   if r4>42:return 'rank44'
   dead=[y for y in range(44)if y not in piv4]
   A4=M4[np.ix_(piv4,piv4)]%prime; pp,rd=pivot101(np.c_[A4,np.eye(r4,dtype='i8')]);inv=rd[:,r4:]
   assert pp==list(range(r4))and np.array_equal(A4@inv%prime,np.eye(r4,dtype='i8'))
   iv4=(V/np.maximum(e,.0001))@V.T
   n41,j41=np.where(np.tril(rc4==0,-1))
   miss=np.where((hs[:,32:38]if thirdB else hs[:,26:32]).sum(1)==0)[0];assert len(miss)==mism
   pools=[]
   for z,ts in zip(LID,LastMask):
    xp4=np.zeros((len(ts),6),dtype='i2')
    if len(miss):
     mp=(ts[:,26:32]if thirdB else ts[:,32:38]).sum(1)==0
     base=np.column_stack((ts,xp4));parts=[base[~mp]]
     for idx1 in miss:
      part=base[mp].copy();part[:,38+idx1]=1;parts.append(part)
     tt=np.vstack(parts)
    else:tt=np.column_stack((ts,xp4))
    sel=(tt@GG4+tt<=2).all(1)
    if len(n41):sel&=(tt[:,n41]*tt[:,j41]).sum(1)==0
    tt=tt[sel]
    if not len(tt):return 'geometry45'
    xz=np.array([P[z],R[z]],dtype='i8')
    cross=280*(1-9*tt.astype('i8'))-63*XL@xz;diag=int(280*28-63*xz@J2@xz)
    vdir=-(cross@iv4);nrm=10000/np.maximum(1,np.max(abs(vdir),1));z0=np.rint(nrm[:,None]*vdir).astype('i8');zz=np.rint(nrm).astype('i8')
    legal=(z0*(z0@M4)).sum(1)+2*zz*(z0*cross).sum(1)+zz*zz*diag>=0
    tt=tt[legal];cross=cross[legal];core=cross[:,piv4]%prime;coef=core@inv%prime;rad=(cross[:,dead]-coef@M4[np.ix_(piv4,dead)])%prime
    h=(diag-(coef*core).sum(1))%prime
    valid=np.ones(len(tt),bool)
    if r4>=41:valid&=(rad==0).all(1)
    if r4>=42:valid&=(h==0)
    if not valid.any():return 'joint45'
    pools.append((tt[valid],coef[valid],core[valid],rad[valid],h[valid],xz))
   ii4=np.triu_indices(44,1);r_1=bits(rc4[ii4]==1);r_2=bits(rc4[ii4]==2)
   Lp=[]
   for ti,ci,vi,ra,hi,xz in pools:
    pool=[]
    for itime,t in enumerate(ti):
     mask=bits(t[ii4[0]]*t[ii4[1]]>0)
     pool.append((mask,t,ci[itime],vi[itime],ra[itime],hi[itime],xz))
    Lp.append(pool)
   Lp.sort(key=len);nrad=44-r4
   def go50(j,GS,sc,used,twice):
    if j==6:return True
    for mask,t,c,vi,ra,hi,xz in Lp[j]:
     if (mask&used&r_1)or(mask&twice&r_2)or any(t@prev[1]>2 for prev in sc):continue
     vnew=ra.tolist()+[(280-63*(xz@J2@prev[6])-c@prev[3])%prime for prev in sc]
     XG=np.zeros((nrad+j+1,nrad+j+1),dtype='i8');XG[:-1,:-1]=GS;XG[-1,:-1]=vnew;XG[:-1,-1]=vnew;XG[-1,-1]=hi
     if len(pivot101(XG)[0])+r4>42:continue
     if go50(j+1,XG,sc+[(mask,t,c,vi,ra,hi,xz)],used|mask,twice|(used&mask)):return True
    return False
   return 'open' if go50(0,np.zeros((nrad,nrad),dtype='i8'),[],0,0)else 'six_real50'
  def checkbatch():
   nonlocal exam,passn,passed44
   if not bat:return
   pick=np.asarray(bat,dtype=int);bt=bopts[pick];pp=p38[pick];sch=j6[None,:,:]-pp@bt.transpose(0,2,1)
   ev,V6=np.linalg.eigh(sch);cand=np.flatnonzero(ev[:,0]<-0.001);good=np.ones(len(bat),bool)
   if len(cand):
    z=V6[cand,:,0];old=-(z[:,None,:]@pp[cand]).squeeze(1);v0=np.c_[old,z];iv0=np.rint(v0*(10000/np.max(abs(v0),axis=1))[:,None]).astype('i8')
    a0,b0=iv0[:,:38],iv0[:,38:];score=(a0*(a0@qreal)).sum(1)+(b0*(b0@j6)).sum(1)+2*((b0[:,None,:]@bt[cand]).squeeze(1)*a0).sum(1)
    good[cand[score<0]]=False
   exam+=int((~good).sum());wcol['PSD44_batch']+=int((~good).sum())
   for jj in np.flatnonzero(good):
    js=bat[jj];why=real44(js);exam+=1;wcol[why]+=1
    if why in ('six_real50','open'):passed44+=1
    if why=='open':passn+=1;break
   bat.clear()
  for profile3 in mrows:
   ll=[o.get(int(hv),[])for o,hv in zip(opts3,profile3)]
   if not all(ll):continue
   walkord=sorted(range(6),key=lambda j:len(ll[j]))
   def choose(j,ma,mb,used,twice,ndx):
    if j==6:
     if ma.bit_count()!=6-(0 if thirdB else int(E.sum())) or mb.bit_count()!=6-(int(E.sum()) if thirdB else 0):return
     bat.append(ndx)
     if len(bat)>=512:checkbatch()
     return
    for a,b,mask,opid in ll[walkord[j]]:
     if ma&a or mb&b or (mask&used&r1)or(mask&twice&r2):continue
     choose(j+1,ma|a,mb|b,used|mask,twice|(mask&used),ndx+[opid])
     if passn:return
   choose(0,0,0,0,0,[])
   if passn:break
  checkbatch()
  accum[0]+=1;accum[1]+=exam;accum[2]+=passed44
  if passn:print('EXPLICIT_50_HOLD',num,ib,ai,bi,flush=True)
  return ('R44PASS'if passn else 'R44NO',),keep

 # Batch all matched-wing choices; reject only an explicit upper codegree violation or a checked integral negative form.
 XA=np.column_stack((P[aA],R[aA])).astype('i8');XB=np.column_stack((P[aB],R[aB])).astype('i8')
 BAW=280*(1-9*HA.astype('i8'))-63*XA@J2@XX0.T;BBW=280*(1-9*HB.astype('i8'))-63*XB@J2@XX0.T
 PAW=BAW@inv0;PBW=BBW@inv0;JA0=280*(27*np.eye(6,dtype='i8')+1)-63*XA@J2@XA.T;JB0=280*(27*np.eye(6,dtype='i8')+1)-63*XB@J2@XB.T
 JAB=JA0-PAW@BAW.transpose(0,2,1);JBB=JB0-PBW@BBW.transpose(0,2,1);JC0=280*np.ones((6,6),dtype='i8')-63*XA@J2@XB.T
 tail1=HA@G+HA;tail2=HB@G+HB;fbm=np.array([np.flatnonzero(row)for row in fb],dtype=int)
 for ai in range(na):
  valid=all_b
  for qj in np.flatnonzero(va[ai]):
   j0=int(rb[qj]-va[ai,qj]+1);valid&=~badcache[qj].get(j0,0)
  for ra in range(6):valid&=cache[ra,int(hmA[ai,ra]),bool(fa[ai,ra])]
  rows=[];vl=valid
  while vl:
   lb=vl&-vl;rows.append(lb.bit_length()-1);vl-=lb
  if not rows:continue
  jj=np.array(rows);nc=len(jj);counts['pair']+=nc

  rows2=jj;counts['fullPSD']+=len(rows2);counts['pilot']+=len(rows2);ix1=np.flatnonzero(fa[ai])
  for ip in it.permutations(range(mism)):
   for st0 in range(0,len(rows2),220):
    bid=rows2[st0:st0+220];nrow=len(bid);counts['tickets']+=nrow
    ov=HB[bid]@HA[ai].T;im=fbm[bid][:,ip];good=(ov<=2).all((1,2))
    for r1,a1 in enumerate(ix1):
     b1=im[:,r1];good&=(ov[np.arange(nrow),b1,a1]<=1)&((tail1[ai,a1]+HB[bid,b1])<=2).all(1)&((tail2[bid,b1]+HA[ai,a1])<=2).all(1)
    ng=int((~good).sum());counts[('Batch38Geometry',)]+=ng
    bid=bid[good];im=im[good];nrow=len(bid)
    if not nrow:continue
    Jc=np.broadcast_to(JC0,(nrow,6,6)).copy()
    for r1,a1 in enumerate(ix1):Jc[np.arange(nrow),a1,im[:,r1]]-=2520
    cross=Jc-PAW[ai]@BBW[bid].transpose(0,2,1);Qsm=np.zeros((nrow,12,12));Qsm[:,:6,:6]=JAB[ai];Qsm[:,6:,6:]=JBB[bid];Qsm[:,:6,6:]=cross;Qsm[:,6:,:6]=cross.transpose(0,2,1)
    ev,VV=np.linalg.eigh(Qsm);ixq=np.flatnonzero(ev[:,0]<-.002);good=np.ones(nrow,bool)
    if len(ixq):
     v=VV[ixq,:,0];left0,right0=v[:,:6],v[:,6:];head=-(left0@PAW[ai]+(right0[:,None,:]@PBW[bid[ixq]]).squeeze(1));vv=np.column_stack((head,v))
     vv=np.rint(vv*(10000/np.maximum(1.e-14,np.max(abs(vv),axis=1)))[:,None]).astype('i8');a0,l0,r0=vv[:,:26],vv[:,26:32],vv[:,32:]
     val=(a0*(a0@qq0)).sum(1)+(l0*(l0@JA0)).sum(1)+(r0*(r0@JB0)).sum(1)+2*(a0*(l0@BAW[ai]+(r0[:,None,:]@BBW[bid[ixq]]).squeeze(1))).sum(1)+2*(r0*(l0[:,None,:]@Jc[ixq]).squeeze(1)).sum(1)
     good[ixq[val<0]]=False
    counts[('Batch38IntegralPSD',)]+=int((~good).sum());bid=bid[good];im=im[good]
    for kk,bi in enumerate(bid):
     E=np.zeros((6,6),dtype='i2')
     for row0,col0 in zip(ix1,im[kk]):E[row0,col0]=1
     why,nt=ext38(ai,int(bi),E);counts[why]+=1
     if why[0]=='R44PASS':return 'HOLD'
     if len(seen)<15:seen.append((ai,int(bi),why))
 print('SUPERJOIN',num,ib,g,h,na,nb,dict(counts),'examples',seen[:5],flush=True)
 assert sum(v for k,v in counts.items()if isinstance(k,tuple))==counts['tickets'];assert counts['pilot']==counts['pair'] and counts['tickets']==counts['pair']*__import__('math').factorial(mism)
 assert all(k[0] in {'EXTGEOM38','pair_geometry','psdseed','emptyfield','Batch38Geometry','Batch38IntegralPSD','M38bound','M38sat','PAIR38bound','PAIR38sat','TRIPLE38empty','TRIPLE38sat','R44NO','empty_local','ABSENT50','ABSENT44'} for k in counts if isinstance(k,tuple))
 return 'PILOT' if counts['pilot']!=counts['pair'] else 'HOLD' if any(v and k[0]in('R44PASS','RANKPASS','LOWRANK','OTHERK','HALFLIMIT','M38OPEN') for k,v in counts.items() if isinstance(k,tuple)) else 'CLOSED'

Alist=[(a,b)for a in(-1,0,1)for b in(-1,0,1)]
Plo=np.zeros((len(Alist),16),'i1');Pup=Plo.copy();Pml=Plo.astype('u1');Pmu=Pml.copy()
for k0,(a0,b0)in enumerate(Alist):
 vv=(0,b0,a0,a0+b0+1)
 for c0 in range(1,16):
  value=[vv[k]for k in range(4)if c0>>k&1];llo,upp=min(value),max(value);Plo[k0,c0]=llo;Pup[k0,c0]=upp
  Pml[k0,c0]=sum((1<<k)for k in range(4)if c0>>k&1 and vv[k]==llo);Pmu[k0,c0]=sum((1<<k)for k in range(4)if c0>>k&1 and vv[k]==upp)
rep={"0,1591":[[0,76],[0,79],[0,87],[0,88],[0,90],[1,76],[1,77],[1,79],[1,80],[1,81],[1,84],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,87],[3,88],[3,90],[3,96],[5,76],[5,79],[5,87],[5,88],[5,90],[5,91],[5,93],[6,76],[6,77],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,76],[7,77],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"0,1592":[[0,76],[0,77],[0,79],[0,80],[0,88],[0,89],[0,90],[0,96],[0,97],[1,76],[1,77],[1,79],[1,80],[1,81],[1,83],[1,84],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,88],[3,89],[3,90],[3,96],[3,97],[4,76],[4,77],[4,79],[4,80],[4,81],[4,83],[4,84],[4,86],[4,88],[4,89],[4,90],[4,91],[4,92],[4,93],[4,96],[4,97],[5,76],[5,77],[5,79],[5,80],[5,88],[5,89],[5,90],[5,91],[5,92],[5,93],[5,96],[5,97],[6,76],[6,77],[6,79],[6,80],[6,81],[6,83],[6,84],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,76],[7,77],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[12,76],[12,77],[12,79],[12,80],[12,88],[12,89],[12,90],[12,96],[12,97],[13,76],[13,77],[13,79],[13,80],[13,88],[13,89],[13,90],[13,91],[13,92],[13,93],[13,96],[13,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1576":[[0,77],[0,79],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,77],[3,78],[3,79],[3,80],[3,87],[3,88],[3,90],[3,91],[3,93],[5,77],[5,79],[5,87],[5,88],[5,90],[5,96],[6,77],[6,78],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,77],[7,78],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"1,1577":[[0,77],[0,78],[0,81],[0,83],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,77],[2,78],[2,79],[2,80],[2,81],[2,82],[2,83],[2,86],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,77],[3,78],[3,79],[3,80],[3,81],[3,82],[3,83],[3,86],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[5,77],[5,78],[5,88],[5,89],[5,90],[5,96],[5,97],[6,77],[6,78],[6,79],[6,80],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,77],[7,78],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[10,81],[10,83],[10,88],[10,89],[10,90],[10,96],[10,97],[11,81],[11,82],[11,83],[11,86],[11,88],[11,89],[11,90],[11,91],[11,92],[11,93],[11,96],[11,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1607":[[0,76],[0,77],[0,78],[0,79],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,76],[3,77],[3,78],[3,79],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,81],[4,82],[4,83],[4,86],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[5,76],[5,77],[5,78],[5,79],[5,88],[5,89],[5,90],[5,91],[5,93],[5,96],[5,97],[5,98],[6,76],[6,77],[6,78],[6,79],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[7,76],[7,77],[7,78],[7,79],[7,88],[7,89],[7,90],[7,91],[7,93],[7,96],[7,97],[7,98],[12,76],[12,77],[12,78],[12,79],[12,88],[12,89],[12,90],[12,91],[12,93],[13,76],[13,77],[13,78],[13,79],[13,88],[13,89],[13,90],[13,91],[13,93],[13,96],[13,97],[13,98],[15,88],[15,89],[15,90],[15,91],[15,93]],"1,1638":[[0,40],[0,43],[0,59],[0,60],[0,61],[0,88],[1,40],[1,42],[1,46],[1,49],[1,51],[1,56],[1,59],[1,60],[1,67],[1,68],[1,72],[1,78],[3,40],[3,42],[3,59],[3,60],[6,40],[6,49],[6,59],[6,60],[6,68]],"1,1641":[[0,40],[0,42],[0,46],[0,49],[0,51],[0,52],[0,56],[0,59],[0,60],[0,67],[0,72],[0,78],[1,40],[1,42],[1,43],[1,46],[1,49],[1,51],[1,52],[1,56],[1,78],[1,88],[2,40],[2,42],[2,49],[2,51],[2,52],[5,40],[5,42],[5,46],[5,49],[5,51],[5,52],[5,56],[5,59],[5,60],[5,67],[5,72],[5,78],[7,40],[7,42],[7,49],[7,51],[7,52],[7,59],[7,60],[7,67],[13,40],[13,42],[13,49],[13,51],[13,52]],"2,1579":[[0,67],[0,69],[0,73],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,87],[3,88],[3,90],[3,91],[3,93],[6,87],[6,88],[6,90],[6,92],[6,93]],"2,1580":[[0,67],[0,69],[0,71],[0,77],[0,78],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,69],[2,70],[2,71],[2,74],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97]],"2,1610":[[0,67],[0,69],[0,70],[0,71],[0,74],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[12,88],[12,89],[12,90],[12,91],[12,93]]}
flags=set(t for t in sys.argv[1:]if not '/' in t);marker=next((t for t in sys.argv[1:]if t.startswith('PILOT=')),''); JOBS={tuple(map(int,t.split('/'))) for t in sys.argv[1:]if '/' in t};TARGET={i for i,b in JOBS};assert JOBS
num=-1;result={}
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
  oa,ob=phases[ph]
  L=ne[:];dark0=set(D)
  for b,c,sg in oa+ob:
   if sg:L[b]|=1<<c;L[c]|=1<<b
  for b in hh:
   b=int(b);L[b]|=1<<w;L[w]|=1<<b
  RECEIPTS=[];stats=co.Counter()
  for ib,srow in enumerate(cores(w)):
   if (num,ib) not in JOBS:continue
   accum=[0,0,0];ret=d27(w,srow);result[num,ib]=[ret,accum];print('RESULT',num,ib,ret,accum,flush=True)
assert set(result)==JOBS;print("FINAL",result)
