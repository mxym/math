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
 import base64,zlib
 key=(num,ib,tuple((int(e),int(h.astype(np.int64)@(1<<np.arange(len(h),dtype=np.int64))))for e,h in path));rx,LL,RR=PRICES.pop(key);rbuf=zlib.decompress(base64.b64decode(rx));assert len(rbuf)==4*len(rhs)
 la=np.frombuffer(rbuf,dtype='<i4').astype(np.int64);A.sum_duplicates();Ai=A.astype(np.int64);rhs0=rhs.astype(np.int64)
 assert np.array_equal(A.data,Ai.data) and np.array_equal(rhs,rhs0)
 assert A.nnz<100000000 and max(abs(A.data))<128 and max(abs(la))<1000001
 vv=Ai.T@la;left=sum(int(x)*int(y)for x,y in zip(la,rhs0));right=sum(int(x)for x in np.maximum.reduceat(vv,starts))
 assert (left,right)==(LL,RR) and left>right
 print('EXACT',num,ib,left,right);return 'EXACT'

PRICES={(num,ib,tuple((u,mask)for u,mask in pp)):(a,l,r)for num,ib,pp,a,l,r in [[408,0,[[21,66050]],"eNqNVbtuwzAQU1qgk6dO+c1MmTJ1ypTJ/9ipUyejtlrCJsywlBIBh5PP1L11Ov7UetzoutT6fSgF+8/XneueHNhS/mNA0yYflvXfR133wCcOIj7RMzoenVf/oQv8In62zjM2nqUcOiBL+q/LntOUn0Q8o1jUIp1DzPhHDgy4yrDUZ9aEcnKec2Jc3g9fL6VAF/n7vOp2OTjPaI00J+rLsPWek+d9kL7zWOiz1lNx3Gs8mlPVpXl2fzRv6pfqU1/IaVvjmSwHZVuKadWdGK+71kzl1KffrT7o1YT/e4s+t2ra0ktivM/YaN2vwe6U41RGm5q31h32HkozUm2/1exj8gt8Ev1pviTbuIcJ4/rcLucg9rizrZwScyn3vpKGML9SbPp9mzO+NSNT/eAP5zhm6Ghz3s/4TO/ZTrjRZvVt7uNTDNyfD9k+3yfth1L2Guvd4nK7wBKv/5Er74dUO77jOoPOckdOf70CQm9DPtq7P4aa+QzUuabvhc4Yvwd8e3v957FB1y8KfBTb",500,0],[408,0,[[21,328194]],"eNqNVbttwzAQpWQglSpXqjRABnCTMVxlgIyRKgN4gAzgKmO40QAZQFWqVC4jyXoQH/R0OoohcLgjeR/el/XfONYCP4cQSD+P817PmmKmgXF+6tc8im/T3UsZAvSEaX0VIVgMHuoGfXVwTkdOHnenfsHQVUe9lCNWgCxsgO81+hXiepLYALD4jnbib8tlz/tqmOWx5xt4r3FTYA40tt0w08RqE4vY5s7LkbfsPeUR66vgS5jz5+GzvNHWlX1HSKzaqU2V4fuA78U2D4BqWNvRfapuU8uTow21y94gPgo/6k/90xiRvxqWWqUem3Oba8Wsa+qjfmuPviJ2CrAPsOeE3NL4p+5yMf6PDZ0/7/22rtTH30Sf6Zu0nlJ16vWohb26vRfbPrA6rbx9o1eDdn/biYfuzzKTrA2+NeUT64u9l4pFyjdPbxNrzPJ9h8VeLl6aW3uPs0tYzwv1V3WmasbaqzN/6F6+QX8O21xVg+8Lz705rbYAH+Wah7PP+km6MrO6kX5XHtLovbc4L46H5X8Dbku/1+ystLNa65I051UX51Jn5qPXQ3r+AN7F+lc=",495,29],[408,0,[[21,524802]],"eNqVVS10wkAMPopBTExWIpFI5GQlcnKyYgI5iZhAViKRk0jkJBI5iUQiEAja231cvtf07sreeC8vJZefL8kll9+sPQ2NAeXuey3fETXW5oEueHXz8pBwVjSeTzNjZtbavYl50Sgb9z1uYv7mdB/5gO1x4DGm7JeZ1wGdTTcnnBND0XTpePNxx8iF9XHya23ts5WYQT34/ZopucpxLTUJa6Xtr2K7cVi/e/RRE82BsxCcE+MxT0yLoXREX6O6yxEHunvFWVecLxxtbRt/I2fkoIl8g6NuP6K/G3jbl0SeGsc5iE9+z6329vBbqZqvJHfyrfCZxCZnjXLBdVL9JJ6wJpAbVQvi0fdnLHrABTtdo7nokW8VhlKwrWy3n3dbl99aYds96Dlqq3sNboQzFvCulX/M67fc/VL14jLo0pPclVBO+uuna5vyjbM+3xfp8X9ihBTKw1ljn8PZCucxJQ/jVg8wsKfh2dykdVO7ZJp1cyLnXdY5pfCXiT1F3RTG1D4nBtJXFuMBcS9rOfvJ/+MmxpjKW2NZDON+p/qCnXSo+3crCTNLHKCzSb97wN53J2A/l3xnNsZ+DDBsTOzrmsV1567cqbpVg3YnYZbha1m3PSdxzokbdKi7ddPv3alpY2k/W5VPKZj4zlLnU/URMbBneNdwn6j74bBWyu49a98Kvj/Mjdgh5xuKHKmjc8EbvJQ5ntbxLhgFunwnieMXW19AJQ==",2040,0],[408,0,[[21,2621954]],"eNqFVTFoVEEQ3b0oKkaQIyYxjU0woGgRFCOioEWsjGBhpcIVipImgqiFhAMRbRQ7LVIERbCzECSVhWASi1gYxERQ7wqjCGowEcXc/vUNO8vO3/2X+/CYmd2d2Zk3u/srxtqvbUpVWHY3nIzRj/HuVSB9R7TzuSNiDmfWTtpU0hqa/wV0wJ4wqWwVo5U/zc8Cu0tKlWBf0y6el/d5zS3jdA8a28L1TwMnYFex5xrMtdtQ+zDi9GWBN8mJt6ex/luW8lXEd8znDOfSocJYn83LdcByyWEr1n2HLKuwR1nwOOL7xHII63qAQ0LuVSGXKcheHex5lZcoyy4AWcPJjcZJXw/1gc5PPapZ5nEMsY4DO1hSHntE/uR/EphEHkvM/T/ew8tTkPMY3w4cZr9BweUl4DXnNJDle3CXdS8fI9YM8AF4wfW94/PyFmueAjuhX+C4s4Ifz52X4/C9yTmfBvZDH7CBh07WV5SLS3oP8EycjbjfXeAYy9XaNscZSeLsdymckSXYVO8mjn8E+MS2NiH2ss6jnbmJxz1afbSX4h7Gn99zgTmlT/oR/mLsD0D+PyA3QG6O4vs4czq9L/H9Krpn8f2U+xetLXrn4hg/bbG/n19R6bva7N7HsVfT/foh9O2VOIdPxB1+rotrf2TyHFEN71Uaf1ycq4dRD8Zg79PpvyO2R8Wd6+QYlSzlzNu9mGuY9F+zje/AA9v8X1TEVVnEOqqa96CofwdR3xj8r3ANt036jn+J7MEsn9ci53vZ5vOqit5Mwecec/kR+gHWz3C+ddjrMT7H9/cqYp3nuyr3nmDQ2HWsfwncsM25OYe5zyL/unVvVZdJea1FfFWZk5oN/heh17jefp3uJxHnTtAYI/jYb6he//aBi7Owd6niuKT7t2ZR9Ok/rBeedQ==",2071,61],[408,0,[[21,34079234]],"eNqFlbtug0AQRZdESuWKyv+YD6BylcpVKv+jq1SuUAzRFRxxc9nFK42GfczrzoPz7zyfKzR0pYjf3xcuuk7LHp7kstp/zMs71s/bnusNcvqu0Ssdr+Q9rrEsvn0/t9h4U5OVjXElvcEP/Mr48ZVvSJjcVh8cK6fU41yYy2fOsA8XDpDjg3z/bOsnzlz4hS7H0DnysuFcd6dpw9dtph/lYBF3Ykou4V4r6IR7rrNea5i0Vubd8+d2+C7m26Pb1yp5wddHt9fbyjl2aj2RGHkfsO+tnmTXSXkT5bnoaHmOxvKf8DvPR8Mqa3FcuXyp5cvrGz2t/oK+5nrfOV6pI+ulZUdn2WueU2x4fboet9+aBT6zWn4e9Vqee58P3b43vG4z/paf3rMin7et/PQhw3+mZlvxU+fed+Ink/uM+cf/wn0vZR+H71Uvg2HgfQN5fKJLaWMmfdTgxXyXjlulnoR/6idP3Pus0x337D0PmYM8u07bPKN2FTNzvcTcxTfhjqz3gOPMPyHjEx7Sk3OxVeu1HvQzciRbf3jkGLM=",2000,0],[408,1,[],"eNqFVT1IHEEUnt20wUYSLAwiQiCFhT/YBa9Ic9iIIHIoIcE2KYLYhKSwEJRwREIQLEQRLWyCjQhyCCGtChIj4SCNiAh2IY2Y3fF7zHvs29lZ7+Djm5/3/97cXj0w5kqhaRyfJ9YSd/zP+AYgbvK+qe4FPyJjZmK3prse2FuwTmY3cuc+k8we/DVSa4exP4a+z61stNLvRSwk+zF1OaxF+bxpf2OzO0EDuMY5QjQnrPsa/B38jOWlBrNRlrcGnRnEt2PcHcnp+3/e/pWyM27yNdZyVa6JcB/nSuiE3jK4brIcT5PMzmNeC/+EXAq8Yza8Fp+TZF/ttd8q16HNuBiIN9l3H/u7RE6/UbctyE2ouhC2eE1cZ98+dygZWjdU/w48nuI4a/BXSzNfxIvKb1dJDMTi13hxiJ151ltU/WhXfRzCmt6H8CGwnmayG6j7uortEusKzl5AfpJ9SK3EZ6jfhmv9GWfU8wH19sTWvprTVM0AzZ3Gw9Td+eeCVj9/7v25LeM/Ni/bn5Tb0fYol6c239+QbCgGwo4p/n99i4pntJ9hP3/Bsc3bqUXh3O+LJRQX9b+icl+Nw3H7a4rtUL3zOudVLYlJ9G69/8BblfsXzMJRkpcvs/XV631ZzS/UHP6Kw3Xw9d9AZ9MWZ8afo5c2PGsCme1q7PBc5T6n4toH5myxb4/U25+w+Tck/rrhozvN1+YT9ivAmDcjTxKHUf6e0Nk0fCwF3o1fW4qf1vQ9It0x1j/hHDdYt8Jv/UPge0Pn20k214L32PeyH/pWjgBn2L8tiWvQFvt9ByKW6F0=",2516,58],[408,2,[],"eNqFVa1OA0EQ3isJClUMjgegNW1IQNUU0xowTRUKhwFVVYUCU0xfAIXiBQ4DHkzTB6irQqFIr8t+3Hy5ueke3WQye3Pz+83u7HLHuYOV98vAbzLv54lz2INeslwOOloXe62vZdAfiv13ksvOfK4Dv7c197cs7/pcD/r9EAcyy7f52GbPnEGLoNsKds/hH+oCh31PuKZJqCmV+A2pcxboI8iPpTb6hi/uwUFPQWfhy7IYaT9apuXEgPuZyMlTV6xU8a5gQxy5bwl24JC/Bb2m4g0Vv2Hyt/FTE1Nz6A/EDrroGX1g1bM8H/CY747Km9+6p3e+zK8DnSa5LWgcdAcKQ8jaIYd3v4k31let4PSrcaENZbS9yMr4ENe28P66iIe9/p6Yu1RXvmJ9PkniWGscmgqz2ap8BnhHNe1JPlZO2rbsOY6deYu3rs/qc75QtxeZQeTInbOnKv48Kcti+7Hb1LE+q2T7tf/9o6fTin/8tjNV6/wojF9dOZeq+YGZ1PXb+0Kaqj3jpW7Tlvx+HcdoFLC+8tUzLnWbuVs8YvXZGvk9qcBtZmwea+VcD108Ft8veyf5LiykNq2H88cz+Jnl7+E8idfGO4/eYIYMlA7v6IPK59LlhNioYSh+9czRtCs970jvpuL3PCtyBuF8II9JVryToJHUgfOIPnKmxHphz8QvOj7rqg==",5587,21],[408,3,[],"eNqNVa1yAjEQzqUzKFQVL4Gh5mrAgKlqVV+gDoVCoU6dquI5WlPMYVpTTDHwEFUoVAcuzTfZnewtoTQz32ySy26+/cle5+BcxyPPjIH8voqSIfdXdfobMHLBlvz+qc7fZqcSZybWmMLrj+mclpdsQD+lp/XXxyYfxt7b2NkgJSoTfGzXwTesMUq/fnLB1o8J3GVMJHo27L3Y05hhPiaZZ3FvZuK85W1fe94D09R9Jl9Y9k2IJXLE876JPi5Ejivar8Q9uOPd33Xn9eDjkHwy4szENiWw8ShJR0oZC3AcC9+7ZJflnnIIPiwXIh7QH7pmXJfEayn4cZ4kuGZh494Ddfrq75gfYr3qeCAWzAWYZqGWvijW2HvLgs0+5X9OtgbmtL4A5taum/mHnFJuYF/GVecY53jwPM9ijvYUM84P9ACsH0Vd8VkJ5qX3GZeGjrvuHed6it7nXvSXjXPz/6y1zZQtyMI1feEcpnIrdTfK3oje0Zbyoe/LE7lPcZPY2bSfqfjLte4rlarV+SHdx7Au1PtDLHQt81mMGYH3dU+QekOXrpuVeM+yP57zk+db6mf6W5cg3/2Hi3lhnn3Ra1v03VBPlfb4vTHXFD/YX1PvkT5zL7k+xveO+Ub48SB4cSxxZ0mxL4kPuLXrZuxk34bNGxv1uWci7uABsP2ejbku6N/DfjB/2Zt0Ln8BxpXTmg==",2995,44],[408,4,[],"eNqVlUsOgzAMRNMiddUD9P6nY9VVV6hqihejjJ7sAEgR4PgzntjOurS27iuedRnr9e2d/60NPe1nei6T/vPX++fWWrb0hF2lc8bHkb1W+AndeDM3/3aZbOJf8R59+HFfvkLX+eB+xhvl1blQv3ocyxVbyZUDbeIdHMziem4ZF+Q/w0AfbuM15rVJvB5XZ3WFw4x75pVhyvBkvlg/ZzFlOfs5sw8U56gXz5zpLL/ZjJAs4qmHyB97dea7mkFV/W0tx0+/XiecIdUilq2oSWHJaqfillzNZkXFecUte5G1qX2vU3LH2qzmDeudGBlvdla8a7xGvUd85jPn4DXkshfP2f1CjNm5sWap7zK/01xP/Dh2/cf3+z5yEwbvfZ/72uf96XE4E7O84v0H5rlMPg==",6000,0],[408,5,[],"eNqNVTtuAjEQnV2kFCgHSE3NMbbNAXIAamqUA1BvjXKKbTkAB6Cm5gARVXYNL/hpn2dtwNLTjH/jmefxuA0hfPyFcJ6ZQZ7MDDqkjiswto7rOE9d+1y/iXp7O2tZm3mJuUX0AzKH8xMbr+wHuiGNheA4pAe42Fdmn9XoA2y+3XDsQzCbcqQ4CVc5PoFmuEP5W/V3uavz3HZxfSf74MuqHyXGwQ/vS+/Q2/Lg3L5K9+m5iA0NPnrpOW+iNJvGEs38rzVpbUh52sxSLhXqu/IDnVxcXG6qH2hrmzbMtZJD6o/yivyATsmmOUbf1A7Xs395cMc5njGnfNOe5jr7x36M47dK8R7P8OPEs5arE5TM7Y2rF76e+LmvDO+5eyjdaQ5cx9pTehO5WqY+eTuvnFuKZffAl0VIx3P+lerLIaTzF/fm/PvI+biSnIGua1gT+ba1TjK3d3U5dspDSP8gyGM/zSef0yWfrfB/8T9o4luAb4gJOt+H34vcZJ3zPOFdMLfbMD3P933OqT32v4cxnp/Iwfymz+UOcJaC/xJ5A5b1yMk22oYOnxeurm5jnLl65HOM96u1RPm/Avh+P4k=",3665,55],[408,6,[],"eNqFVaFyAjEQzcHgMDgMohJRg8PUYWrqampwmLqaisoKDK6mDtMPqOkHYHAYRGVFDa4GV+7SvLm8ybsllJvZeUlud7P7spv0D973RW5L73dt53QNc8ijT+NT8nBo6sD+PficBByF+TSIReh8lfVevcK5b+ecxXM+ztlPYlzEvskbelgHqlB3XHk/i/IR/EEug1y0ap2JcGW5u/ZpfRXsl/L/ztXr9E09yyvXsCfn6xBfJ4yJ3ar2uRKkvRM7nCNyI3ZjTuCYqDHMXeIXfO+Lmvd9tIXOVeRKkfHQ/6/k/VrUMRFvIo+K4I37alwUawMBh841OcQe9mx2kbepIPxwj4Gv61a5VxxXyc8+5kxcyJkxf86RB/XGsRbI11MrIfsQ3I8igo+5S7nCD9a6UpPknAIdFfyH2HXKuc9yYcdvPv//uWzOc/dLruatTt/0WS4G60M5s/86/+xDfKmO7zTV1T4Dt9o/1redvxbH8feKpKd7Y44zQG3qvQVk39n4prEnMN76/N3nXOpj2mkdYf7ZOs6b78XIxD/IvBOLdrNH1NewrGPAfYQ6uc/0a+5dofC+Qy8gV+S59c33LFcTwzJxDP1V7A3rW+1wV6wlB95P8KdnkOM5Vwtzd1y7mG/kzQH+xLj0jVBfsyq9J+SP5605bQ75O21i3kEIdJcneP8DDzrPcQ==",10059,57],[114,0,[[36,69636]],"eNqVlVkKwkAQRCP+egDv62U9gJ9ipJHC56MSNdBMZqaX6nXO93W9HpflXNZGt8PrLit55z8UnnxzNnuvQ6fHW3ejbzq+yYfXfo3OkbUt7odveIYWfJf10+etGPiuxTf6KRsKJuOeO8bkF58jQz955nPGl9h/sT/n8SsUedqhDmOjncSfeoKLK3m48j4fY27bkWu42AvERp0tTzlzrCLDfYh95pjQJ9aRbbvmnI+GqfVG68mtzzPDtbHXq/H5Hxv0mTnN2vjdp94zl61v20xpetp/4w8xN1tzo9W/9bb9nq38NxnWvX10He35zppM7RpTcsm8GiN5ibu9Xdbredbst7tWe3ybmo6GpfUDZwRj7V5lnTtOrg3n0/Heen88sz1T6EOr14Z5Ly5+c4y99WWrw9avmWFPpaelTg==",500,0],[114,0,[[36,200708]],"eNqNVruOAjEMNCBRXUV1v3kV30DFb15FRRXdEXbEjpidtTesFDlxHD8nzh577/ddxO8hgpTj+693zrGH9XGSJ1/3MT/9L9cRr/nP/kW5VoqPOqP4RjpG52/7d0yYn6dYLo/eoRNUZV1PpRc2oY80y5nzlCJXXMOf8265r3pUVvdIq5zRd57x3EEv58of+a66q482M6y4H1Vd3Zbqc3liV2vm9rd0f+KP59/xkcWrsl+Pdc6ye5TFyTnwS8qYiac2+wA74DeJEzwM7qt/0KODss7nGH1e62xv666PsOX1q/KtuagwrXcj4/MM73llz+ct1r2Afaq6F+5jhr3sLqlO1jbDo66912e9hfMtv4lrj7vqZcpv5jtxTJ3kwb6uiX895/nOzkZSE82z81vCZ9/M7mt1jzOM8YMN9v5Kb4Yvymb9gr7r2wja5rXaUV2aK+0Nbv86yV/nNwlvqOKDddA3K8NqizWGeA5D/zNaLOuh8dKOv8Mq9wSrdHOt",500,0],[114,0,[[36,1052676]],"eNqFVU1kHVEUvjNP6CKLbB6PCuVtugmPbEI2pZvwVEvWoTxZRSjRVYS3yOJRJctsQjchmxCqlG4aUUKFkE3IJkQITwnNIovM3JzPPcece2bmzXCc+3N+vvN3p/Pk/VnufYf4Xcs5TT8T5+T8D/Fh6tyYCPLgOJf7G1es5Xychf0F2Vmj+wXvveWQgSxoQHa/5GXeZKNJX+613Lsk4PxFNrpZwCFYxma/S/KPtO5RzFukM0U041W+GKPEL350LnR+NJY6+ab1C86t8Dd0d0o+QK8VF70jX/gaMF7h80mQ7VJ8/TSs+6q+nxBzHmPW/u8r/ILjvEO2r0kH+HaSOFaNA7677HsjDfSRa7uVB/3veSDRlxoKP+R4R6yH3ljN4jzD1y6t22mcT5sT3ElOhDvFIQM7/5LCLvpF8vSffNsa4dyZHJ26Yt5eMb9W/fGb9ke+iGHkY67rinhlHqQ/L3m/pHpo5ylg0/E/JDFNcx7suVDTp+tcZRt3dbZ1rpp86PnZzuNaC/9gZO0s2fmy74WWzVx5XifpY7Z+UM+sqFmss61jr7I9CXvd+3PrJ8dd9b6cmTdz2YfZxd1biuM8LXws5rG9PZmHFs+/mTGNYz8vY6qqk6V2Ft9NKzvnWWzL2sZ8TikcszwfVyyz4uLc6JpoW2POAf4d+2rO6t5yPc9V/SO9gvVfX7Yzy3Ucst9N2h+74FfbeekK3GKjTxhPSO8kLffLMCv3jF0j33smNpnhHt0dEH1lsrlvEb7PjGWJdN5zraSfQPq9+ObiORgwR9+B5kh/3Yf/gGAHx/6C3+GRL8cBbDPm/BmeGFfi",2045,34],[114,0,[[36,17829892]],"eNqFVT1oFEEUnl2rhEM0EtAjEItgYoIIQb3IQfzDdEGw8Ac0/lSmkfhXWFjY2FraCKJdRGIRrAUtciAE4bCOIEhUkBTiiWb3+T3nPfbt7Jy38PHNvHl/897M7PoW53ZuEq0L69iCZdtdea78JPXcyAqZ6r0S2WUiGgNaWZVZR+Pey4kQxoXcy0cv+z5gPin21xCw32vkZa8zj6aMX8p8A/PzuddZk33tBWrk7bcGdWF8oyInlv/Mi5qwLA3W7fiQ8fcpLfeh4wrdBdFXngQfxPo0UDes/r+a/Z+W3JUngQH2DR4GdjnParsCfhD018afhf4BYBw4JXGZE6nbGYDzcyaHJdmLMlTpM/Bx0zOjberD9kcgO2Fy6Jf9Kd/B+hBiTEl9D5O3G88LP8cgW8b4vSvXPZbTjcznwWegI7l1TO9WYdcSXY45ReW7E/bonPOf9mYE4J49ldpyXh+AeehPAHU5c9w7zfG3xFC+QGZvwB5gRuLdNvtbFZ3jAMtvZf5usOwH/FvUUC9GKFf0+thnXTi2xvnox/Ul6bfW7Rd5e641391twHcqfHW7O6HMueo7Zsc70kI2khd5xd7CffT/mN1iWP1LadWvzoco7oe5RVWfjCVzFi265RrL1+oo7so9XUiqe4j9I3j+OKjbRclh2tjMJfH41q5fdBzOZ5ZUc+ZzOQzfa8BNjAcjNWhn3d/XZ7I2a2Ifzat7tLkNuvJaBv3riFvjdy+P15e5GeS1IX3kd3wx8VC7hsmZ18+Kbp9wE2fnCzCB+WiQ5x+5qzb+/cQj1qvFyB1qG72T8Lc/8o+6Ij3ejfHV3ONfTSXOsuxhRs75Shbv9QvI34rv0S535mHqwf/eduDnUe7f4TfQfQ68kxrNmV64yH/5L3vhhDU=",2092,103],[114,0,[[36,34607108]],"eNqNVT1KxFAQfsmChWxlEba2XqzTCgu2gpW1p/AAsvUeYO9gKwRsPYCFRxAL2UK2EJOYj+Qjky/zkn0wzMtk/v/e6q+uPxchrGaw3pUGTOD3smrvP0kLOIrBsy97WXwrntMxJ/8o/gKuymFc4LMy9juYA5uQOatb+fMGNtUwV3no7XxVQwx5m6us+S46IO3Y6TkaPi+/FscOeewdvn+nbQzAsTv56XOsPzRHPKA/mbjIj1z8Nv8vyh7DpqXxrjY05hgmP+vJGFg/jcnLCXywNGIbj7XFuzcb6p/maZ2Oe1TlpmJWH3LJhafb+sf5IjBnHkwd9Vv/xeQtP23Hetna8GJaVv5OsjSt0bXDnyVj/cjrQ6RW3n7kXOuOYB9aUNp7OdZ5k/q9FZvNj2R+p1vQvXjKG1Ak/n6N2fF0qR930rd5GPpzX/s59+rBfjiU/U7QGADUaXW9GdqubnfzrvZr7s2t11PPixZAK5z6XIp+9A50oR9ezE5cm13Et4o9mofpebf75FD6Mdx2fBujW/ccbaPe6N8s6ftY9xffVJ1pvKGvDe/WAHK87/zivAFvT5hppf8DuBbwcA==",2003,9],[114,1,[],"eNqVVTFIHUEQnfsivwmCTbAQLKxSRkFsQkREkCCkCxKwCTZCCglYWWrAQgSVxEaQoJUggsUHCzshRUwpHyWkC19SBIIg4r9d57Ez3Py9PUkOhre7Mzs782Z2r9VFVPPetwTfERHGKRlN6BqydiE+rLxy3ve1vZ9hXGZhU7rNywgblUW26/Vl/FcfVfuPRb/rCttpjrHbhbg/so8tEehixNl1Hq9IbnWWZ+x3IiOy8UOnY5y7LXqc89V36lOi3P1l20NXzA988KFz2D7Nw1zxinGB+YA4Cp+jwr7H1G9KYlF8zrLG+k81ou8s/RRQ974Vjmyc+wbX5LwYLSew+5kVa3Ec91kRBxDx7tUCWh9NF1BjGcmCXvEbC7jTWn/JO7kd4/kvF3JC/T6bnFK84BvmONZ5bU+4sbxoD5z44Oco78zZcjXeDj1hOSLjD7gi41XZ/8foTyWHU5OL6nBHZqRHVqN+Uq7GZQ3fTdYpGke8bvWPfaletnjoivU4Zytx3FXjDePvJcuA1Ew5qfILnPOhZ+N4m658R+1eV/E+pu5wigPVDeXlu4+zm67sJxWnjj9Izpdi9xiPKj1Uji+uw5RPv0u21g3BXp/O84zSsdzVivvyP7WHTFKa61QtqnJrmXc/1qn9D0H0mNYcb9el2OBOvpBabcp7Az6UE43zPctSFmpzbmo+n4f3G/+V11Ef1KP3Cvy+EcEcZx+bvJDLrfT8ddT7gyYnvEtLcpc11yMTE2L5zYj/vP738Nbt8Lmz7eLsFK870i9P2McDUycROw==",2516,48],[114,2,[],"eNqNVbtuhDAQNJyUiooqf3RVqqtSUV1133MV33BVKv4oVSqqKMa5ER4xrNchSKs1Zr2PmV0zNyF8LCm9/qQE/XkKAetLCAFrCvag56f9d1jfqbH/kraz53Y9A83v8P3W+Bo2IfsKlefIB2ywrj2aBzR9Yv8a19opxMK+w2581gRBLNQMnIYcn1ixbiuMZ+U9lfjTD/eUB/WlWnNWQa6wGdsSB42J+lAHNWPyvBeX+JIDxVtlbPd9pPGJKR6rNRY5oE/kxfzIKXOhvYe9V5PF45Zr03yYq/JBP7ZfPH6Iq9fbHse1XFVsv9p59bigDWZZpVu2Gffk6LFYdyYfnTnVf9Vu66G+5zWx8fxpj2gPQoalnMe58X0c5VzL25v9/3Bsvz1S2b+6HpZtxizGj1SfAYrOJntoiiVf2m+Qr9a/kxizj35My4W9j2v9oxzxH+XV5eGsc+nhP8jcqw3O8T7vY+nD9gxy7gRDfIPGHT/FkgfyjrvhlvU17vnp48aL3iH6z73ke9v2Lc/YPkdc7jMm9vgv0rnx+l3xnOLe/heLUfKt",3702,90],[114,3,[],"eNqFVa1SA0EMXq4zVcWAoYonqCmDpQZMQYChDwAoVBUKhUKhQKF4AAYBqqpgUJjCM4ChCkOHdsk3l28ul9tpbyaT7G6S/fJz2WYIYe0vxq9aCMNpjJRBd3J2upTLIJyBOlkInzHXs/o8p/wh9o1ZjMJCU+hV5E6CQ+dN734WvyvTKl/kY5E9MfWzHOun2QMdyBo4QFhTBm2IzVjtRnJWF5/7or+pOXjIcj/jUM4D6XpW5OVxWqxT5HNqcwu+JXdcK3Z8wEY+Ed6q5YS4wYexXB/ykcrkg5ATP8q0ha9JKGLDGesCjntQB++X+sD9rnbca+k5Oc52YprTZqSc9YDcVpmcNl3J867J/ZXr7zWH0eLh3Sk8X0YP8rupX9/ggv5Y60O8dVMX2rdDee174ULvJD8VOhF/h3J2rjkfmbjQC1zDL/N24OL/WSoTej21T1r0+T6ux/J9dcU/yco93ojVfvf18Xv+P/Nn7ayqn7KbN79S+95Pd1buoZTuIFRjsz7OYmFnZzDz92Fyu5cVMvz2DF6sG4k6PBn/mJNHs2rerNw1s5Fz1dOq9MM9elPfB/se2Phv3TuxEwvsnGHz8mxxbQnub/M/34T5/ZLqj2OxWc7SPfWYiPXV4Pf9vC36Pxr/WS1/n2yv4/28NLXsZ9U+IWGGcrYdmjs6arMu94AgLxs/TZF/Fduvq1eq34n5pZb/79YXZgXrhVnZS/iYaIwr0wK3r8E/PsEbuQ==",5655,103],[114,4,[],"eNqFVS1XAkEUncWDiWKjEIwGC81CM0ixWSjbKPwAgpFKo5BMFCxS/AEWG4UfYLBg0UISd8d33bln3g4zuOe882be19y5b2a2/WNt28n2xBgK53vRHVuN3wofS7/Ow/g187axreKQvxHJxdYVCTViUHshMe/GmDOpEer/ahBbKh++icR0HdY7GUNgeykrvIiD6DFkKP5nqQNBnSuZw3bp5tyj5oYytof8AtOyYf4+HbuwdU6JizXo4/hJsN0o/S31HiXnQ+I/pT617s+5m6NPTaWxH6yHGGrm4WP+PKvm1LD1ZR3G3Da8hm9VVNzpffZcLjXiUWOXHWriQI1WWfWXuHZZXbO3rbLOOddn7FXpudQ4epmvrXGgHvRFUWn6iAl8zUSWDX8Hcsdt7rgAD5BO0Mup6g1xhTzq/gHnUOGfZ96neQYuYAwF9pRv53g49qXuPc8NbbOy7g9ztA/7Mebw7QnfmmakRnjfQl8vq+f07WFcuG6sPnof2wt1N1EvxBXaRurM4byMFN5T68/HdeI+hm+Cfkd0fOxt0jX0vRqWadzsQ4w39nKq7n/srLAPKVwQnX/sXKQEcWv3X5kUdU4mRR3Pg6nOK8Zf7m2P8QqONu4/tFX/kdjZ2ydwbezxPgxcHwbGv9c6FuvdK9uq8Hm56gE0+rRw600cD+uglu5njG99p7X9F8hVzc0=",10078,59],[114,5,[],"eNqFVT1oVEEQ3veu0EIbD0IEsYhEIoFAsPAnEDiwslBOBAsxIIYUqSKIIZBauENIZ3UgxMrCBCQpFBsPxDQpLCRgZSlKwEKwye46nzPD7tu37/Jg+HZnZmd2fnbe+JH3P1rGjAumBP66ZdkL5z32xgcE/4DW05Z5PVu1A95Lx7RGsjljTIrQWZPzY551UzzOxnHnIQNdLMK9FNsF465lWnRhvSvxvCEaliGeeeLfljyk8SrGslx+VQd0jmIANZ29Q74XI3/AVdFfjc71KZYtwgFhj/TPONafcsHevMSkiPhBh6QP2jO8huwJ8W+ZcKcN4p2nveI63esK0XtafyfcF7wgvrqec6XnvyS+gagJPsX/vSV7jUttPCzq+VF6RDE+FUrzd6LkdSfKX5oH9R/fpS2otoZlyCFsTB9x/6lN5G2hxflbiOqOcwPSGxC/56t3h+y0YZtdIuyf2xBDrs6KD0hvh3CWaFJq/NlybNfIzo7YwR7981tyC70/RZXwnSIbKT+Wj/qa+l3rFb/DtP9z9ezovDHN8yn1gXXcIzH/V1l/d39N/n2md3rV8C5bfvQbfxv14ruifmfgDVvPR25GxLLXRdXfoWvOYze6I+4zIfm8KX67Nn/uEmZikvsVy/2hvu6X9Vp8KIP8nh0dz+VMPjoi27JMo3Khc7+Mcrgp67OZnLSFliL95SJv+yvFMSkz92Q0A5fJbttU3yEQs7cvNY7/hx9tvrfmEhuPaX/VB//b5H/Ghf/amNTxp6n24gbmveXZr7auZ3Lep3PDhlhBnzzHhvU3F+Yj6JmrxnBX/pNp7TA//gEQXB0P",3023,102],[114,6,[],"eNqVVTtuhEAMHVgpVapUudFWVFulSkWVI1HtGahyoxxgKrQw4QmeeGts0I5kGTz+vrFncpXS+1RKnvnfJaVrvfDPRykk/FMGDn3KQG9lr0tqx1LSvJrZfz8t35ZDB7ZHOmc+GD/a7+rFXvW4N6z2yAMEOXMC71ZMaM99rRt+9B8EO+7dZ1tgfK82bBQztcuiw2/Iv6dn/2oL7i3Ku9qPGdlx8Vw8O9YW2Wk8+rC9dOSD+asfYsq8lZ/1LaifXsOPvr1zaqrXMbX52H6h3NZ2S359Xq3oTe0fJc6ulZPO1hG+jO31SXQeng8rG0zcI/um2st1RqmnGHGmwQfpJcqYQzS3PKeobtJX2eRZZiqbnDWOvQOjeyK6SyLcvLPUuzHC+WOM6yX2uhf1SDs+z3A0v17vRHVpb1PGO5n52XtIc+2nLSbqzJVfh+IP/9onrI+xLK4/j/3bqbE1vvYNcT86R3yzJ37HbRb1vbM93477udO3j7LbGucffjSgdQ==",6008,27]]};assert len(PRICES)==22
seen={114:[],408:[]};allstat=co.Counter()
rep={"0,1591":[[0,76],[0,79],[0,87],[0,88],[0,90],[1,76],[1,77],[1,79],[1,80],[1,81],[1,84],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,87],[3,88],[3,90],[3,96],[5,76],[5,79],[5,87],[5,88],[5,90],[5,91],[5,93],[6,76],[6,77],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,76],[7,77],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"0,1592":[[0,76],[0,77],[0,79],[0,80],[0,88],[0,89],[0,90],[0,96],[0,97],[1,76],[1,77],[1,79],[1,80],[1,81],[1,83],[1,84],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,88],[3,89],[3,90],[3,96],[3,97],[4,76],[4,77],[4,79],[4,80],[4,81],[4,83],[4,84],[4,86],[4,88],[4,89],[4,90],[4,91],[4,92],[4,93],[4,96],[4,97],[5,76],[5,77],[5,79],[5,80],[5,88],[5,89],[5,90],[5,91],[5,92],[5,93],[5,96],[5,97],[6,76],[6,77],[6,79],[6,80],[6,81],[6,83],[6,84],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,76],[7,77],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[12,76],[12,77],[12,79],[12,80],[12,88],[12,89],[12,90],[12,96],[12,97],[13,76],[13,77],[13,79],[13,80],[13,88],[13,89],[13,90],[13,91],[13,92],[13,93],[13,96],[13,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1576":[[0,77],[0,79],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,77],[3,78],[3,79],[3,80],[3,87],[3,88],[3,90],[3,91],[3,93],[5,77],[5,79],[5,87],[5,88],[5,90],[5,96],[6,77],[6,78],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,77],[7,78],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"1,1577":[[0,77],[0,78],[0,81],[0,83],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,77],[2,78],[2,79],[2,80],[2,81],[2,82],[2,83],[2,86],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,77],[3,78],[3,79],[3,80],[3,81],[3,82],[3,83],[3,86],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[5,77],[5,78],[5,88],[5,89],[5,90],[5,96],[5,97],[6,77],[6,78],[6,79],[6,80],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,77],[7,78],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[10,81],[10,83],[10,88],[10,89],[10,90],[10,96],[10,97],[11,81],[11,82],[11,83],[11,86],[11,88],[11,89],[11,90],[11,91],[11,92],[11,93],[11,96],[11,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1607":[[0,76],[0,77],[0,78],[0,79],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,76],[3,77],[3,78],[3,79],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,81],[4,82],[4,83],[4,86],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[5,76],[5,77],[5,78],[5,79],[5,88],[5,89],[5,90],[5,91],[5,93],[5,96],[5,97],[5,98],[6,76],[6,77],[6,78],[6,79],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[7,76],[7,77],[7,78],[7,79],[7,88],[7,89],[7,90],[7,91],[7,93],[7,96],[7,97],[7,98],[12,76],[12,77],[12,78],[12,79],[12,88],[12,89],[12,90],[12,91],[12,93],[13,76],[13,77],[13,78],[13,79],[13,88],[13,89],[13,90],[13,91],[13,93],[13,96],[13,97],[13,98],[15,88],[15,89],[15,90],[15,91],[15,93]],"1,1638":[[0,40],[0,43],[0,59],[0,60],[0,61],[0,88],[1,40],[1,42],[1,46],[1,49],[1,51],[1,56],[1,59],[1,60],[1,67],[1,68],[1,72],[1,78],[3,40],[3,42],[3,59],[3,60],[6,40],[6,49],[6,59],[6,60],[6,68]],"1,1641":[[0,40],[0,42],[0,46],[0,49],[0,51],[0,52],[0,56],[0,59],[0,60],[0,67],[0,72],[0,78],[1,40],[1,42],[1,43],[1,46],[1,49],[1,51],[1,52],[1,56],[1,78],[1,88],[2,40],[2,42],[2,49],[2,51],[2,52],[5,40],[5,42],[5,46],[5,49],[5,51],[5,52],[5,56],[5,59],[5,60],[5,67],[5,72],[5,78],[7,40],[7,42],[7,49],[7,51],[7,52],[7,59],[7,60],[7,67],[13,40],[13,42],[13,49],[13,51],[13,52]],"2,1579":[[0,67],[0,69],[0,73],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,87],[3,88],[3,90],[3,91],[3,93],[6,87],[6,88],[6,90],[6,92],[6,93]],"2,1580":[[0,67],[0,69],[0,71],[0,77],[0,78],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,69],[2,70],[2,71],[2,74],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97]],"2,1610":[[0,67],[0,69],[0,70],[0,71],[0,74],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[12,88],[12,89],[12,90],[12,91],[12,93]]}
num=-1; hist=co.Counter(); hhsh=hashlib.sha256(); nr=0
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
  if num not in (114,408):continue
  nr+=1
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
   DOM={}; seen[num].append(ib)
   if ib:
    answer=d27(w,srow);assert answer=='EXACT';allstat[answer]+=1
   else:
    hs,sites2=d27(w,srow,probe=True);parent=dict(zip(sites2,hs));z={114:36,408:21}[num];opts=parent[z];assert len(opts)==6
    now=co.Counter(d27(w,srow,[(z,h)],parent)for h in opts);assert now=={'EXACT':5,'interval':1};allstat.update(now)
assert seen=={114:list(range(7)),408:list(range(7))} and not PRICES and allstat=={'EXACT':22,'interval':2}
print('PASS two complete representatives, 14 boards, 22 strict grouped prices and 2 interval leaves:',seen,dict(allstat))
