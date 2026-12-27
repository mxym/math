def realm(key,D,moment=False,acheck=None):
 import numpy as np
 from scipy.sparse import csr_matrix,coo_matrix,vstack
 from collections import Counter
 C,F,U,s,col,yes,no,G=D;core=sorted(set.union(*C,*F));O=list(range(15,23));V=core+O;n=len(V);ix={v:i for i,v in enumerate(V)};bit={v:1<<ix[v]for v in V};ed=lambda x,y:tuple(sorted((x,y)))
 C0=O[:4];F0=O[4:];p=14;nx=len(core);cm=sum(bit[i]for i in C0);fm=sum(bit[i]for i in F0);xm=(1<<nx)-1;pm=sum(bit[x]for x in core if s[x]==1);qm=sum(bit[x]for x in core if s[x]==-1)|fm;um=sum(bit[x]for x in U)
 posleft=6-pm.bit_count();negleft=17-qm.bit_count();sig={**s,**{x:0 for x in C0},**{x:-1 for x in F0}}
 ucore=bit[p]|um|cm;rows=[];own=[];xx=[];ss=[];bd=[];H=[];qn=[];tzs=[];uzs=[];ads3=[]
 forbidden0={};closed={x:sum(bit[y]for y in G[x])|bit[x]for x in V}
 def gen(who,isx):
  # candidate footprint of a single true station. New X rows have no C/F adjacency: all their H/X neighbors are explicitly named.
  badpairs={}
  for i in V:
   badpairs[i]=0
   for j in V:
    if j==i:continue
    known=len(G[i]&G[j])-int(who in G[i]and who in G[j]);cap=2-int(ed(i,j)in yes)
    if known>=cap:badpairs[i]|=bit[j]
  forced=sum(bit[y]for y in (G[who]if who in G else []));omit=bit[who]if who in bit else 0
  if who in bit:omit|=sum(bit[y]for y in V if ed(who,y)in no)
  if who is None and isx:omit|=cm|fm
  if isx and who is None and any((forced& (cm|fm))for _ in [0]):return
  X=[i for i in V if not((bit[i]&(forced|omit)))]
  # Closed neighborhood test only sees edges known in the support. It bounds common-neighbor count plus adjacency.
  caps=[k for j,k in closed.items()if j!=who]
  if any((forced&k).bit_count()>2 for k in caps):return
  if any(badpairs[i]&forced for i in V if bit[i]&forced):return
  def rec(st,mask,ban):
   if st==len(X):yield mask;return
   v=X[st];yield from rec(st+1,mask,ban)
   if not (bit[v]&ban):
    mask|=bit[v]
    if all((mask&k).bit_count()<=2 for k in caps if k&bit[v]):yield from rec(st+1,mask,ban|badpairs[v])
  ban=0
  for i in V:
   if forced&bit[i]:ban|=badpairs[i]
  yield from rec(0,forced,ban)
 uu1,uu2=key[9],key[10];RR=key[3];nu=sum(key[16][:2]);pv1,pv2=2,3;TS=(2,3,0 if nu==0 else 1 if nu==2 else 45);US=(uu1,uu2,RR)
 def hist228(who,isx,m,s0):
  dd=lambda v:3*int(who==v)-int(bool(m&bit[v]));ad=lambda v:int(bool(m&bit[v]))
  if isx:
   ux=(1,)if who in US else(-1,)if who==14 else(-1,0)
   tx=(1,)if who in TS else(1-nu,)if who==0 else(nu-1,)if who==1 else (-1,0,1)if nu==1 else(-1,0)
  else:
   ux=(-1,)if ad(uu1)or ad(uu2)else(-1,0)if ad(RR)else(0,)
   tx=(-1,)if ad(2)or ad(3)else(-1,0) # third positive in X, exact involution rows follow
  for tt,ut in product(tx,ux):
   if s0==1 and tt!=(0 if who in (0,1)else -1):continue
   if s0==-1 and tt<0 and who not in (19,20):continue
   if tt==1 and who not in (2,3) and (s0!=-1 or who is not None or not isx):continue
   if who is not None and isx and acheck is not None and (acx:=acheck.get(who)) and (tt not in acx[0] or ut not in acx[1]):continue
   vals=[tt-dd(3),tt-dd(2),ut-dd(uu2),ut-dd(uu1),sum(dd(j)for j in (0,1,2,3))-s0-tt]
   sm=sum(dd(j)for j in (14,RR,uu1,uu2))-ut
   if min(vals)<(-2 if isx else -1)or max(vals)>(1 if isx else 0)or sm<(-4 if isx else-2)or sm>(3 if isx else 0):continue
   if who==14 and vals!=[s[v]for v in (uu1,uu2,2,3,RR)]:continue
   if nu==1 and tt==1 and who not in (2,3)and(ad(2)or ad(3)):continue
   if (tt==1 and ut==1 and (who in TS and who not in US)):continue # no site outside the proven V-positive triple may be V-positive
   Udeg=sum(ad(v)for v in US);TXdeg=ad(2)+ad(3)
   for a in ((ad(TS[2]),)if nu!=1 else (0,)if tt==1 else(0,1)):
    if a and ((s0==-1 and who!=14)or who in O):continue
    tdeg=TXdeg+a
    if tt==1 and tdeg or ut==1 and Udeg:continue
    yield tt,ut,a
 for who,isx in [(j,True)for j in core]+[(j,False)for j in O]+[(None,True),(None,False)]:
  for mask in gen(who,isx):
   ap=int(bool(mask&bit[p]));cq=(mask&cm).bit_count();fq=(mask&fm).bit_count();mu=(mask&um).bit_count()
   # Every remote (resp. p-local) nonspecial row sees exactly 2 (resp.1) p-anchors.
   if who!=p and cq+mu>2-ap:continue
   if who is None and not isx and ap:continue # all ordinary p-neighbors are C
   if who is None and isx and ap and cq:continue # all C mates U_i are in core
   ns0=(mask&qm).bit_count();ps0=(mask&pm).bit_count();vs=(sig[who],)if who is not None else(-1,0,1)if isx else(0,)
   for s0 in vs:
    is_q=(s0==-1 and isx and (ap or who==p))
    for B in ((0,)if s0==1 else(3,)if is_q else(2,)if s0==-1 else(0,1,2)):
     nt=B+4*s0+2
     if not ps0<=B<=ps0+posleft-int(who is None and s0==1)or not ns0<=nt<=ns0+negleft-int(who is None and s0==-1):continue
     if s0==-1 and isx and (who==p or ap) and nt!=1:continue
     if s0==-1 and who!=p and not ap and nt:continue
     if who==p and (B!=3 or nt!=1):continue
     # In addition to known core U, pure unseen U on this row are all in X. Their number is actually determined by C count and locality.
     uall=10 if who==p else(2-ap-cq)
     if uall<mu:continue
     knownH=(mask&xm).bit_count();neutralH=knownH-ps0-(ns0-fq)
     lo=max(knownH+uall-mu,neutralH+B+nt-fq);hi=min(14-(mask&~xm).bit_count(),knownH+36-nx-int(who is None and isx)) # outside-named O unknown
     if lo>hi:continue
     for h in range(lo,hi+1)if moment else [lo]:
      for tt,ut,a3x in hist228(who,isx,mask,s0):
       tzs.append(tt);uzs.append(ut);ads3.append(a3x);rows.append(mask);own.append(ix.get(who,-1));ss.append(s0);xx.append(isx);bd.append(B);H.append(h);qn.append(uall)
 if not rows:return
 # Pair-support reduction for ordinary types: keep a column only if a reverse physical signature is actually present.
 keys=[None]*len(rows);seenkeys=set()
 cms=[sum(bit[x]for x in c)for c in C];fms=[sum(bit[x]for x in f)for f in F]
 oo={ix[x]:x for x in O};ik=(uu1,uu2,2,3,RR)
 for m0,isx in enumerate(xx):
  if isx:continue
  ma=rows[m0];o=oo.get(own[m0],-1);tt=tzs[m0];ut=uzs[m0];al=lambda i:int(bool(ma&bit[i]))
  av=(tt+al(3),tt+al(2),ut+al(uu2),ut+al(uu1),-sum(al(hh)for hh in (0,1,2,3))-ss[m0]-tt)
  la=(1+C0.index(o)if o in C0 else 0,(ma>>ix[C0[0]])&15,*((ma&q).bit_count()for q in cms),*(al(i)for i in ik),tt,ut)
  rb=(1+F0.index(o)if o in F0 else 0,(ma>>ix[F0[0]])&15,*((ma&q).bit_count()for q in fms),*(-a for a in av),ut,tt)
  kk=(H[m0]if moment else 0,la,rb);keys[m0]=kk;seenkeys.add(kk)
 take=[i for i,k0 in enumerate(keys)if k0 is None or(k0[0],k0[2],k0[1])in seenkeys]
 if not all(ix[v]in {own[i]for i in take}for v in V):return
 def sco(z):return [z[i]for i in take]
 rows,own,xx,ss,bd,H,qn,tzs,uzs,ads3=map(sco,(rows,own,xx,ss,bd,H,qn,tzs,uzs,ads3));del keys,seenkeys,take
 mask=np.array(rows,np.uint32);own=np.array(own,np.int32);X=np.array(xx,np.int32);sr=np.array(ss,np.int32);B=np.array(bd,np.int32);h=np.array(H,np.int32);du=np.array(qn,np.int32);P=(sr==1).astype(np.int32);Q=(sr==-1).astype(np.int32);N=B+4*sr+2
 grad=[((mask>>j)&1).astype(np.int32)for j in range(n)];node=[(own==j).astype(np.int32)for j in range(n)];rr=[];bb=[]
 def eq(v,z):rr.append(csr_matrix(np.asarray(v,np.int32)[None,:]));bb.append(z)
 eq(np.ones(len(mask),np.int32),99)
 for v in V:eq(node[ix[v]],1)
 p0=node[ix[p]];ap=grad[ix[p]];U0=ap-sum(node[ix[c]]for c in C0);Cset=sum(node[ix[c]]for c in C0);Fset=sum(node[ix[c]]for c in F0)
 bas=[(P,B,6),(Q,N,17),(U0,du,10)]+([(X,h,36)]if moment else[])
 eq(X,36);eq(P*ap,3);eq(Q*ap,1)
 eq(Q*N,2)
 t0=np.asarray(tzs,np.int32);u0=np.asarray(uzs,np.int32);a3s=np.asarray(ads3,np.int32)
 def I(j):return node[ix[j]]
 def ad(j):return grad[ix[j]]
 def dv(j):return 3*I(j)-ad(j)
 VA=[t0-dv(3),t0-dv(2),u0-dv(uu2),u0-dv(uu1),sum(dv(j)for j in (0,1,2,3))-sr-t0]
 marked=[uu1,uu2,2,3,RR]
 # duplicate marked labels obey the same entire station vector; all station columns are genuinely symmetric.
 for j in range(5):
  eq(VA[j],-11);eq(VA[j]**2,29)
  for l in range(j):
   eq(I(marked[j])*VA[l]-I(marked[l])*VA[j],0)
   if marked[j]==marked[l]:eq((VA[j]-VA[l])**2,0)
 tuB=ad(2)+ad(3)+a3s;uuB=sum(ad(j)for j in US)
 for tt,po in ((t0,tuB),(u0,uuB)):
  bas.extend([((tt==1).astype(np.int32),po,3),((tt==-1).astype(np.int32),po+4*tt+4,25)])
 if nu==1:bas.append(((t0==1).astype(np.int32)-I(2)-I(3),a3s,1))
 eq(sr*t0,-3)
 # Native columns are genuine signed fields with A action -4 col -2; the old p-native pairings at the three twin sites are exact.
 for h1 in VA:bas.append((h1,-4*h1-2,-11))
 eq(sr*VA[0],-5);eq(sr*VA[1],-5);eq(sr*VA[4],2)
 # Literal degree-2 and sign-station matching information, by f on the ordinary graph.

 for j,v in enumerate(V):
  I,g=node[j],grad[j];eq(g,14)
  for j2 in range(j):eq(I*grad[j2]-node[j2]*g,0);eq(g*grad[j2]+I*grad[j2],2)
  for f,df,nf in bas:eq(I*df-f*g,0);eq(g*df+I*df-12*I*f,2*nf)
 for j,(v,g,z)in enumerate(bas):
  eq(v,z);eq(g,14*z)
  for w,dz,nw in bas[:j+1]:eq(v*dz-w*g,0);eq(g*dz+v*dz-12*v*w,2*z*nw)
 cs=[np.sum([grad[ix[v]]for v in c],axis=0)for c in C];fs=[np.sum([grad[ix[v]]for v in f],axis=0)for f in F]
 cv=[sum(node[ix[y]]for y in c)for c in C];fv=[sum(node[ix[y]]for y in f)for f in F]
 for i in range(4):
  for j in range(i+1):
   eq(cv[i]*cs[j]-fv[i]*fs[j],0);eq(X*(cs[i]*cs[j]-fs[i]*fs[j]),0)
   if i!=j:eq(cv[i]*fs[j]-fv[i]*cs[j],0);eq(X*(cs[i]*fs[j]-fs[i]*cs[j]),0)
 # Full ordinary f including ordinary C/F adjacency and the entire X-sandwich into each C/F footprint.
 Lb=np.stack([*[node[ix[y]]for y in C0],*[grad[ix[y]]for y in C0],*cs]);Rb=np.stack([*[node[ix[y]]for y in F0],*[grad[ix[y]]for y in F0],*fs])
 Lb=np.vstack([Lb,*(ad(j)for j in (uu1,uu2,2,3,RR)) ,t0,u0])
 Rb=np.vstack([Rb,*(-v for v in VA),u0,t0])
 ar=[];cl=[];val=[];ids={}
 for j in np.flatnonzero(1-X):
  a,b=tuple(Lb[:,j]),tuple(Rb[:,j])
  if a==b:continue
  key=(h[j]if moment else 0,min(a,b),max(a,b));i=ids.setdefault(key,len(ids));ar.append(i);cl.append(j);val.append(1 if a<b else -1)
 if ar:rr.append(coo_matrix((np.array(val,np.int32),(ar,cl)),shape=(len(ids),len(mask))).tocsr());bb.extend([0]*len(ids))
 return vstack(rr,format='csr'),np.asarray(bb,np.int32),mask,(X,sr,h,B,N,own)
