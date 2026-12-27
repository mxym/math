from itertools import combinations,product
from math import comb
from collections import Counter
def templates():
 # Append further s-positive sites after fixed ordinary 11,12,13,14.
 for sr,lt in [(0,(1,)),(0,(2,)),(0,(3,)),(0,(4,)),(-1,(1,3)),(-1,(2,4)),(-1,(3,4))]:
  La=set(lt);i1=int(4 in La);i2=int(3 in La)
  free=[9,10,15,16][:4-i1-i2];P={1,2,*free}|({5} if i1 else set())|({6} if i2 else set())
  k=3-len(P&({5,6}|La));loc={5,6,8,*free[:k]}|La
  nm=15+max(0,len(free)-2);H=list(range(11))+list(range(15,nm));O=[11,12,13,14];alln=list(range(nm))
  sg={i:int(i in P)-int(i in(0,8,13,14)or i==7 and sr==-1) for i in alln}
  C=[{0,5,7},{0,6,7}];F=[{1,2,3},{1,2,4}];R0=range(2)
  for qt in combinations(sorted(P),3):
   qt=set(qt)
   if len(qt&loc)>1 or qt&{5,6} or {1,2}<=qt:continue
   if any(set(seq[:len(qt&set(seq))])!=qt&set(seq)for seq in (free[:k],free[k:])):continue
   for di,cc,dj in product(R0,repeat=3):
    M=[(di,cc),(cc,dj)]
    deg=[2-len(loc&F[i]) for i in R0]
    if any(sum(M[j])>min(1,deg[j])for j in R0)or sum(deg)-sum(map(sum,M))>2:continue
    Y=[0]*nm;W=[0]*nm
    def ed(i,j,t):
     if i==j:return
     d=Y if t else W;d[i]|=1<<j;d[j]|=1<<i
    for i in H[1:]:ed(0,i,int(i in loc))
    for i in P:ed(8,i,int(i in qt))
    for i,j in combinations(H,2):
     if i in P and j in P or sg[i]==sg[j]==-1 and {i,j}!={0,8}:ed(i,j,0)
    for i in R0:
     for x in H:ed(11+i,x,int(x in C[i]));ed(13+i,x,int(x in F[i]))
     for j in R0:ed(11+i,13+j,M[i][j])
     for a,b in combinations(C[i],2):ed(a,b,int({a,b}=={0,5+i}))
     for a,b in combinations(F[i],2):ed(a,b,int({a,b}==({2,3}if i==0 else {1,4})))
    ed(11,12,0);ed(13,14,0);ed(3,4,0)
    for x in loc:ed(7,x,0)
    # p,R are nonadjacent. Apart from C1,C2 no physical p-neighbor sees R.
    for a,b in combinations((5,6,7),2):ed(a,b,0)
    # iterated saturation via the single common edge or two nonedge common neighbors; impose the true p matching too.
    bad=False
    for rep in range(3):
     for i,j in combinations(alln,2):
      nc=(Y[i]&Y[j]).bit_count();adj=Y[i]>>j&1
      if nc>2-adj:bad=True;break
      if nc==2:ed(i,j,0)
      if nc==2-adj:
       for vv in alln:
        if vv in(i,j):continue
        if Y[i]>>vv&1 and not Y[j]>>vv&1:ed(j,vv,0)
        if Y[j]>>vv&1 and not Y[i]>>vv&1:ed(i,vv,0)
     if bad or any(a&b for a,b in zip(Y,W)):bad=True;break
    if bad:continue
    yield (sr,tuple(sorted(loc)),tuple(sorted(qt)),di,cc,dj,lt),(sg,Y,W)

def cone(key,datum,which):
 import numpy as np
 from scipy.sparse import csr_matrix,coo_matrix,vstack
 sg,Y,W=datum;sr,loc,Kq,di,cc,dj,lt=key;loc=set(loc);P={j for j in sg if sg[j]==1};nm0=len(sg);vp={5,6,7};tp={3,4};p=0;allset=set(range(nm0));C=[{0,5,7},{0,6,7}];F=[{1,2,3},{1,2,4}];vals=[]
 def mask(S):return sum(1<<v for v in S)
 pm,vm,tm,um,cm,fm,xm=map(mask,(P,vp,tp,loc,{11,12},{13,14},list(range(11))+list(range(15,nm0))))
 neg={i for i in range(nm0)if sg[i]<0};nm=mask(neg);rrng=range(nm0)
 def co(who,g):
  force=Y[who]if who!=-1 else 0;omit=(W[who]|(1<<who))if who!=-1 else(cm|fm)if g==0 else 0
  caps=[Y[i]|1<<i for i in rrng if i!=who]
  conf=[0]*nm0
  for i,j in combinations(rrng,2):
   nc=(Y[i]&Y[j]).bit_count()-int(who>=0 and Y[who]>>i&1 and Y[who]>>j&1);e=Y[i]>>j&1
   if nc==2-e:conf[i]|=1<<j;conf[j]|=1<<i
  if any((force&q).bit_count()>2 for q in caps):return
  if any(force>>i&1 and(force&conf[i])for i in rrng):return
  ban=omit|force
  for i in rrng:
   if force>>i&1:ban|=conf[i]
  def rec(m,avail):
   if not avail:yield m;return
   a=avail&-avail;i=a.bit_length()-1;rem=avail^a;yield from rec(m,rem)
   mx=m|a
   if all((mx&q).bit_count()<=2 for q in caps if a&q):yield from rec(mx,rem&~conf[i])
  yield from rec(force,((1<<nm0)-1)&~ban)
 # category g: physical 0, ordinary C=1,F=2,ordinary other=3; all C and F disjoint.
 for who,g in [(j,0 if j<11 or j>=15 else 1 if j<13 else 2)for j in rrng]+[(-1,g)for g in range(4)]:
  X=g==0;O=not X;CC=g==1;FF=g==2
  for m in co(who,g):
   has=lambda x:(m>>x)&1
   ap=has(0);qc=has(8);bb=(m&pm).bit_count();np0=(m&pm&um).bit_count()
   if O and ap!=CC:continue
   if who==-1 and X and bb>0 and False:continue
   if who==0 and(bb,np0,qc)!=(3,3,1):continue
   n0=(m&nm).bit_count();c0=(m&cm).bit_count();f0=(m&fm).bit_count();mmu=(m&um).bit_count()
   if who!=0 and ap+c0+mmu>2:continue
   if who==-1 and X and ap and c0:continue
   # All s positives named. p and q are the only negative-negative edge.
   ss=(sg[who],)if who!=-1 else(-1,0)if X else(-1,)if FF else(0,)
   for s0 in ss:
    nn=bb+4*s0+2
    if s0==1 and bb or s0==0 and bb>2 or s0==-1 and(bb!=3 if who in(0,8)else bb!=2):continue
    if nn<n0 or nn>14-bb or nn>n0+17-len(neg)-int(who==-1 and s0==-1):continue
    if s0==-1 and who not in(0,8) and(ap or qc):continue
    # s(U/V) known; all physical s-negative cannot be T-negative (only F1,F2 do both).
    t0=1 if who in tp else 0 if who in(1,2) else -1 if s0==1 or who in(13,14) else 3 if s0==-1 and X and who!=0 else 0 if s0==-1 else 2
    v0=1 if who in vp else -1 if who in(0,11,12) else 0 if ap else 2
    ntp=(m&tm).bit_count();nvp=(m&vm).bit_count()
    for t,w in product((-1,0)if t0==2 else(0,1)if t0==3 else[t0],(-1,0)if v0==2 else[v0]):
     if t==1 and ntp or w==1 and nvp:continue
     if O and(t>0 or w>0):continue
     if who!=0 and O and(w!=-1 and(has(5)or has(6))or t!=-1 and(has(3)or has(4))):continue
     if who not in(11,12)and O and(w==-1)and not(has(5)or has(6)or has(7)):continue # true V-negative outside p arms requires R if both U missed by matched footprint Gram
     if CC and (w==-1)!=(who in(11,12)):continue
     if FF and (t==-1)!=(who in(13,14)):continue
     dv=lambda j:3*int(who==j)-has(j)
     natives=[t-dv(4),t-dv(3),w-dv(6),w-dv(5),sum(dv(i)for i in(1,2,3,4))-s0-t]
     sm=dv(0)+dv(7)+dv(5)+dv(6)-w
     if min(natives)<(-2 if X else -1)or max(natives)>(1 if X else 0):continue
     if who>=0 and X and who==0 and natives!=[sg[5],sg[6],0,0,sr]:continue
     # -2 at the known twin tips is unique, for each of the first four native fields.
     if any((a==-2)!=(who==j)for a,j in zip(natives[:4],(4,3,6,5))):continue
     if any(j in P and who==j and a==1 and j!=pi for a,pi in zip(natives[:2],(1,2))for j in P):continue
     for sig in (range(-2,3 if who==1 else 2)if X else[-1]if CC else[0]if FF else[-1,0]):
      vv=sm-sig
      if vv<(-2 if X else-1)or vv>(1 if X else 0):continue
      if O and CC and vv!=-int(who in(11,12)):continue
      if who==0 and(sig,vv)!=(1,1):continue
      if who>=0 and who in(5,6,7)and (sig,vv)!=({5:(1,0),6:(0,1),7:(1,1)}[who]):continue
      mir=[s0+natives[0]-dv(1),s0+natives[1]-dv(2)]
      if min(mir)<-2 or max(mir)>1 or O and min(mir)<-1:continue
      for c in ((4,)if who==0 else(2,)if who==7 else(1,)if who in(5,6)else(0,)if CC else range(c0,min(2-ap,1 if X else 2)+1)):
       if c<c0 or c>c0+2 or who!=0 and 2-ap-c<mmu:continue
       umem=10 if who==0 else 2-ap-c
       for f in ((4,)if who==1 else(2,)if who==2 else(1,)if who in(3,4)else(0,)if FF else range(f0,min(1 if X else 2,nn,f0+2)+1)):
        if X and who in (3,4)and who in loc and w!=0:continue
        if f<f0 or f>f0+2 or f>nn or nn-f<n0-f0:continue
        if O and CC and f>2 or X and s0==-1 and f:continue
        # The two other F physical triples (z,a,b). Their positive rare endpoints are different from v and each other; no private b in the marked pair reappears.
        for dy in ((0,)if t==1 or who in(3,4)or s0==-1 and who!=0 else(0,1)):
         if t==1 and (ntp or dy):continue
         vals.append((who,g,m,s0,bb,nn,t,w,sig,vv,c,f,umem,*natives,*mir,dy))
 if not vals:return

 labels=(5,6,3,4,7,1,2);out=[]
 for row in vals:
  wi,g,ma,s0,nP,nN,t0,w0,dz,dv,c,f,u,*rem=row;nv=rem[:7]
  if g==0 and ma&1 and c==1 and wi not in (5,6)and (dz+dv!=-1 or dv not in (-2,-1)):continue
  kj=[*nv[:5],dz,dv]
  if sum(z==-2 for z in kj)>1:continue
  if -2 in kj:
   jj=labels[kj.index(-2)]
   if any(z<0 and Y[jj]>>q&1 for q,z in zip(labels,kj)):continue
   pos=[q for q,z in zip(labels,kj)if z==1 and W[jj]>>q&1]
   if len(pos)>2+(wi==1)or wi!=1 and any(Y[k]>>l&1 for k,l in combinations(pos,2)):continue
  out.append(row)
 vals=out
 if not vals:return

 a3,a4=which; labels=(5,6,3,4,7,1,2);out=[]
 for row in vals:
  wi,g,ma,s0,nP,nN,t0,w0,dz,dv,c,f,u,*rem=row;x=g==0;cc=g==1;ff=g==2;ap=ma&1
  adj=lambda j:ma>>j&1
  if wi in P and f!={1:4,2:2,a3:1,a4:1}.get(wi,0):continue
  cc34=c-adj(11)-adj(12);ff34=f-adj(13)-adj(14)
  ciopt=(1,0)if cc and wi==-1 else(0,)
  fiopt=(adj(a3),)if ff and wi==-1 else(0,)
  if ff and wi==-1 and adj(a3)+adj(a4)!=1:continue
  if cc and wi==-1 and a3 in (5,6):ciopt=(int(rem[a3-5]==-1),)
  if cc and wi==-1 and a4 in (5,6):ciopt=tuple(j for j in ciopt if 1-j==int(rem[a4-5]==-1))
  km=dict(zip(labels,[*rem[:5],dz,dv]));km[0]=s0
  for ci,fi,c3,f3 in product(ciopt,fiopt,range(max(0,cc34-1),min(1,cc34)+1),range(max(0,ff34-1),min(1,ff34)+1)):
   if cc and c3 or ff and f3:continue
   c4=cc34-c3;f4=ff34-f3;okay=True
   if x:
    for ai,ch,fh in ((a3,c3,f3),(a4,c4,f4)):
     if wi==0 and not ch or wi in P and fh!=int(wi in(1,ai)):okay=False
     if wi in(3,4)and fh:okay=False
     if sr<0 and len(lt)==2 and any(y in lt for y in (1,2)):
      ip=6 if 3 in lt else 5;jn=11-ip;bj=ip-3 if ip==6 else 4;bi=ip-2 # b_i remote behind positive U_i, b_j local
      if lt==(1,3) and wi==jn and fh:okay=False
      if wi==2 and ch:okay=False
      if ai==ip:
       if wi==bi and not ch or ch and not ap and wi!=0 and wi!=bi:okay=False
       if wi==jn and fh or fh and not s0 and (ap or adj(1)or not adj(ip)):okay=False
       if ch and ap and (dz!=1 or dv!=-2 or (s0!=-1 if lt==(1,3)else s0!=0)):okay=False
       if wi==1 and w0!=0:okay=False
      if ai!=ip and wi==bi and ch:okay=False
      if wi==bj and ch:
       if lt==(1,3)or dz!=0 or dv!=-1:okay=False
      if lt==(2,4)and wi==jn and fh and not adj(1):okay=False 
     if ch and wi!=0 and not ap:
      if wi in (1,7) or dz!=1:okay=False
      if ai in km and km[ai]!=1:okay=False
     if ch and ap:
      nu=1-dz
      if nu not in(0,1) or dv!=nu-2 or km[3] or km[4]:okay=False
      if ai in km and km[ai]!=nu:okay=False
      pi=(ai if nu else 1);seen=[]
      for k,zz in km.items():
       ed=0 if k==pi else 1 if Y[k]>>pi&1 else 0 if W[k]>>pi&1 else None
       if ed is not None:seen.append(sg[k]+zz-3*int(k==pi)+ed)
      if any(vv not in(-2,-1,0,1)for vv in seen)or seen.count(-2)>1:okay=False
     if fh and not s0 and adj(1)+adj(ai)!=1:okay=False
    if not okay:continue
   out.append((*row,ci,fi,c3,f3))
 vals=out
 if not vals:return
 # Actual matched ordinary signatures with the native formula. The two other C,F may be permuted with their own two mates, but only their group is tested.
 v=np.asarray(vals,np.int32);del vals;I=v[:,0];M=v[:,2];gs=v[:,1]
 lhs=[];rhs=[];ks=set()
 for q in range(len(I)):
  if gs[q]==0:lhs.append(None);rhs.append(None);continue
  ma=int(M[q]);wh=int(I[q]);t,w=int(v[q,6]),int(v[q,7])
  a=(1+wh-11 if wh in(11,12)else 3 if gs[q]==1 else 0,(ma>>11)&3,int(v[q,10]),*((ma&mask(z0)).bit_count()for z0 in C),*((ma>>j)&1 for j in(5,6,3,4,7,1,2)),w,t)
  b=(1+wh-13 if wh in(13,14)else 3 if gs[q]==2 else 0,(ma>>13)&3,int(v[q,11]),*((ma&mask(z0)).bit_count()for z0 in F),*(-int(z)for z in [*v[q,13:18],v[q,8],v[q,9]]),t,w)
  a+=tuple(map(int,v[q,[21,23]]));b+=tuple(map(int,v[q,[22,24]]));lhs.append(a);rhs.append(b);ks.add((a,b))
 take=[i for i,(a,b)in enumerate(zip(lhs,rhs))if a is None or (b,a)in ks]
 rows=[];cols=[];rv=[];dd={}
 for j,i in enumerate(take):
  a,b=lhs[i],rhs[i]
  if a is None or a==b:continue
  ky=(min(a,b),max(a,b));rows.append(dd.setdefault(ky,len(dd)));cols.append(j);rv.append(1 if a<b else-1)
 v=v[take];n=len(v);I=v[:,0];gg=v[:,1];M=v[:,2];s,B,N,t,w,sgz,sgv,c,f,u=v[:,3:13].T;nv=[*v[:,13:20].T];X=(gg==0).astype(np.int32);CO=(gg==1).astype(np.int32);FO=(gg==2).astype(np.int32)
 if min(np.sum(I==j)for j in range(nm0))<1:return
 idv=lambda j:(I==j).astype(np.int32);A=lambda j:(M>>j)&1
 RR=[];br=[]
 def eq(vv,bb=0):RR.append(csr_matrix(np.asarray(vv,np.int32)[None,:]));br.append(bb)
 eq(np.ones(n,np.int32),99);eq(X,36)
 for j in rrng:eq(idv(j),1)
 eq((s==-1)*N,2);eq(A(0)*(s==1),3);eq(s*t,-3);eq(s*nv[0],-5);eq(s*nv[1],-5);eq(s*nv[4],2);eq(s*nv[5],9);eq(s*nv[6],9)
 for j in range(7):eq(nv[j]*nv[j],29)
 eq(sgz**2,31);eq(sgv**2,29)
 # exact signed supports include the synthetic field overlaps drawn conditionally neither counted as extra minimum nor assumed negative locations.
 for i,org in enumerate((5,6,3,4,7,1,2)):
  aa=[*nv[:5],sgz,sgv]
  for j in range(i):eq(idv(org)*aa[j]-idv((5,6,3,4,7,1,2)[j])*aa[i])
 dy=v[:,20];yy=(t==1).astype(np.int32)-idv(3)-idv(4);tpD=dy+A(3)+A(4);vpD=A(5)+A(6)+A(7)
 bas=[((s==1).astype(np.int32),B,6),((s==-1).astype(np.int32),N,17),((t==1).astype(np.int32),tpD,3),((w==1).astype(np.int32),vpD,3),((t==-1).astype(np.int32),tpD+4*t+4,25),((w==-1).astype(np.int32),vpD+4*w+4,25),(CO,c,4),(FO,f,4),(A(0)-CO,u,10)]
 bas +=[(yy,dy,1)]
 bas +=[(xx,-4*xx-2,-11)for xx in [*nv,sgz,sgv]]
 ci,fi,c3,f3=v[:,21:25].T;c4=c-A(11)-A(12)-c3;f4=f-A(13)-A(14)-f3;bas.extend([(ci,c3,1),(fi,f3,1)])
 for j in rrng:
  v1=idv(j);d1=A(j);eq(d1,14)
  for z0 in range(j):eq(v1*A(z0)-idv(z0)*d1);eq(d1*A(z0)+v1*A(z0),2)
  for v2,d2,n2 in bas:eq(v1*d2-v2*d1);eq(d1*d2+v1*d2-12*v1*v2,2*n2)
 for z0,(v1,d1,m1)in enumerate(bas):
  eq(v1,m1);eq(d1,14*m1)
  for v2,d2,n2 in bas[:z0+1]:eq(v1*d2-v2*d1);eq(d1*d2+v1*d2-12*v1*v2,2*m1*n2)
 cv=[sum(idv(j)for j in v0)for v0 in C];fv=[sum(idv(j)for j in v0)for v0 in F];ca=[sum(A(j)for j in v0)for v0 in C];fa=[sum(A(j)for j in v0)for v0 in F]
 for i,j in product(range(2),repeat=2):
  for x,y,xx,yy in [(cv[i],ca[j],fv[i],fa[j]),(cv[i],fa[j],fv[i],ca[j])]:eq(x*y-xx*yy)
  eq(X*(ca[i]*ca[j]-fa[i]*fa[j]));eq(X*(ca[i]*fa[j]-fa[i]*ca[j]))

 cx=[A(11),A(12),c3,c4];fx=[A(13),A(14),f3,f4]
 for i,j in product(range(4),repeat=2):
  eq(X*(cx[i]*cx[j]-fx[i]*fx[j]));eq(X*(cx[i]*fx[j]-fx[i]*cx[j]))
 for ch,fh,ai in zip(cx[2:],fx[2:],which):
  uh=X*A(0)*ch;rh=X*(1-A(0)-idv(0))*ch;bh=X*fh*(1-idv(1)-idv(ai));eq(uh,1);eq(rh,1);eq(bh,1)
  eq(uh*s+rh*s+fh*X*A(0),1);eq(uh*(1-sgz)-bh*A(1))
  for j,ncj in zip((5,6,3,4,7,1,2),[*nv[:5],sgz,sgv]):
   eq(X*ch*ncj+X*fh*A(j)-3*idv(j)*fh)
   eq(X*fh*ncj+X*ch*A(j)-3*idv(j)*ch)
 if dd:RR.append(coo_matrix((np.array(rv,np.int32),(rows,cols)),shape=(len(dd),n)).tocsr());br.extend([0]*len(dd))
 return vstack(RR,format='csr'),np.array(br,np.int32)

if __name__=='__main__':
 import numpy as np,base64,zlib,ast,json
 from pathlib import Path
 prices=json.loads(Path(__file__).with_name('prices.json').read_text());seen=set();roots=[];empty=0;tot=0;mins=[]
 for i,(k,d)in enumerate(templates()):
  if k[0]!=-1 or k[-1]!=(1,3):continue
  roots.append(i);sg=d[0];ps=sorted({j for j in sg if sg[j]==1}-{1,2})
  for pair in combinations(ps,2):
   key=','.join(map(str,(i,*pair)));w=cone(k,d,pair)
   if w is None:assert key not in prices;empty+=1;continue
   a,b=w;mt,enc=prices[key];c=ast.literal_eval(zlib.decompress(base64.b64decode(enc)).decode());y=np.zeros(len(b),np.int64)
   assert len({j for j,x in c})==len(c)
   for j,x in c:assert isinstance(j,int)and isinstance(x,int)and 0<=j<len(b);y[j]=x
   assert int(abs(y).sum())*max(int(abs(b).max()),int(abs(a.data).max()))<2**62
   assert (a.T@y).min()>=0 and -int(y@b)==mt and mt>0
   seen.add(key);mins.append(mt);tot+=a.shape[1]
 assert roots==list(range(56,64)) and seen==set(prices) and len(seen)==empty==24 and min(mins)==52195
 print('PASS',len(roots),'roots',empty,'empty',len(seen),'strict',tot,'columns; min margin',min(mins))
