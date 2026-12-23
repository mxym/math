# Scoped exact residual h-signature screen. Usage: python3 verify.py profile-verify.py [shard count].
# Source profile script hash is validated before use. Genuinely physical exclusions only.
import hashlib,sys
p=sys.argv[1] if len(sys.argv)>1 else "profile-verify.py"
src=open(p).read();assert hashlib.sha256(src.encode()).hexdigest()=="420ca48c49784d44889fb9806f152bc976cbfc0b73aaeddedb5dbbdfa0741a7e"
src=src[:src.rindex('for ms in [')].replace("if not solve:return ('cols',len(total))","if not solve:return gkeys,sizes,coc,val,total")
exec(src)
m=(9,)*3
ns=next(ns for c,g,a,ns in models(m) if (c,g,a)==((2,2,2),0,1))
g,n,C,V,t=run(m,go(m),ns,False);k=len(n)
D=[[] for _ in range(k)]
for i,dd in t:
 row=np.zeros(k,dtype='int16')
 for j,x in dd: row[j]=x
 D[i].append(row)
D=[np.array(t) for t in D];n=np.array(n)
A={3,4,5,6,7,8,9,10,11,12,13,14,21,22,23,24,26}
P={3,7,11,21,22,23,24};Q=A-P
hh=sorted(set(tuple(row) for row in D[26]))
I=np.arange(k)
ind=np.array([np.ones(k)]+[[(c>>j)&1 for c in C] for j in range(3)]+[[1 if i in [0,1,2] else -int(i in A) for i in I]]+[[3*int(i==j)-((g[i][1]>>j)&1) for i in I] for j in range(3)],int)
W=[]
axes=[(0,1),(0,2),(1,2)]
for i in I:
 y=np.column_stack([ -3*int(bool(C[i]&1<<a) and not C[i]&1<<b) + D[i][:,[bool(c&1<<a) and not c&1<<b for c in C]].sum(axis=1)-2+4*((C[i]>>a)&1)-2*((C[i]>>b)&1) for a,b in axes])
 W.append(np.column_stack((np.tile(ind[:,i],(len(y),1)),y)))
W=np.concatenate(W)
charge=np.array([-9,-2,-2,-2,3,1,1,1,2,2,3],dtype=int)
bl=ind@n
G=np.zeros((11,11),int);G[:8,:8]=(ind*n)@ind.T
for i,(a,b) in enumerate(axes,8):
 S=np.array([int(bool(c&1<<a) and not c&1<<b) for c in C]);R=np.array([int(bool(c&1<<b) and not c&1<<a) for c in C]);J=np.array([int(bool(c&1<<a) and bool(c&1<<b)) for c in C]);s0=n@S
 G[i,:8]=ind@(n*(-3*S-2*R+2*J))+(22-2*s0)*charge[:8];G[:8,i]=G[i,:8]
G[8:,8:]=[[32,16,12],[16,32,18],[12,18,33]]
u,F0,cnt=np.unique(W,axis=0,return_inverse=True,return_counts=True);T,_=u.shape
cho=np.linalg.cholesky(G).T
def closewords(lim):
 x=np.zeros(11,int)
 def rec(i,v):
  if i<0:
   yield x.copy();return
  lo=cho[i]@x/cho[i,i]-x[i];w=np.sqrt(max(0,lim-v))/cho[i,i];x[i]=0
  for xi in range(int(np.ceil(-lo-w-1e-8)),int(np.floor(-lo+w+1e-8))+1):
   x[i]=xi;yield from rec(i-1,v+cho[i,i]**2*(xi+lo)**2)
  x[i]=0
 return np.array(list(rec(10,0)))

def bad(q,c):
 return (c<11*abs(q)) | ((q==0)&(c!=0)&(c<14))|((abs(q)==1)&(c<21))|((abs(q)==2)&(c==24))
x=closewords(80);qq=x@charge; cc=np.einsum('ai,ij,aj->a',x,G,x);x=x[(qq>=0)&(cc>0)];qq=x@charge;cc=np.einsum('ai,ij,aj->a',x,G,x);Y=u@x.T
# single station, after k shifts all known coordinate + bounds on rest
def single(t):
 val=Y[t]; ok=True
 for k in [-2,-1,0,1,2]:
  q=qq+k;c=cc+23*k*k+2*k*(7*val+2*qq);z=val+3*k
  if np.any(bad(q,c) | (c-z*z < abs(11*q+z))):ok=False
 return ok
isk=np.array([single(i) for i in range(T)]);print("SINGLE",sum(isk),T,flush=True)

def exactgram(U,GG,QQ):
 import sympy as sp
 Z=sp.Matrix(GG.tolist());pass
 det=int(Z.det());assert det>0
 rt=np.array([(sp.Integer(det)*s) for s in Z.inv()],dtype=object).reshape(GG.shape)
 rt=np.vectorize(int,otypes=[object])(rt);BI=(7*U+2*QQ).astype(object)
 M=(BI@rt)@BI.T;dd=23*det-M.diagonal();dp=dd[:,None]*dd[None,:]
 return np.array([(dd>=0)[:,None] & (dd>=0)[None,:] & (dp>=((2-7*e)*det-M)**2) for e in range(2)],bool)

ib=7*u+2*charge
MM=ib@np.linalg.inv(G)@ib.T
diag=23-MM.diagonal();S=diag[:,None]*diag[None,:]
dom0=(np.logical_and.outer(isk,isk))&(diag>=-1e-8)[:,None]&(diag>=-1e-8)[None,:]
allow=np.array([dom0 & (S+1e-6>=(2-7*a-MM)**2) for a in range(2)])
at=np.repeat(np.arange(k),list(map(len,D)))
cl=np.array([at[list(F0).index(i)] for i in range(T)])
allow = exactgram(u,G,charge) & np.logical_and.outer(isk,isk)
print("raw, psd",len(x),allow.sum(axis=(1,2)),flush=True)

def twoword(allowed):
 for adj in [0,1]:
  # all classes with matching pair field values; include exact joint station shifts, both coordinate sum
  for va in range(-7,8):
   Sa=(Y==va)&isk[:,None];Ea=Sa.any(axis=0)
   if not np.any(Ea):continue
   for vb in range(va,8):
    Sb=(Y==vb)&isk[:,None];E=Ea&Sb.any(axis=0);Eidx=np.nonzero(E)[0]
    if len(Eidx)==0:continue
    q0=qq[Eidx];c0=cc[Eidx];kill=np.zeros(len(Eidx),bool)
    for a,b in itertools.product(range(-2,3),repeat=2):
     q=q0+a+b;c=c0+23*(a*a+b*b)+2*a*b*(2-7*adj)+2*(a*(7*va+2*q0)+b*(7*vb+2*q0))
     za=va+3*a-adj*b;zb=vb+3*b-adj*a
     kill|=bad(q,c)|(c-za*za-zb*zb<abs(11*q+za+zb))
    ids=Eidx[kill]
    if len(ids):
     ib=np.flatnonzero(isk)
     zz=(Sa[ib][:,ids].astype('int16')@Sb[ib][:,ids].astype('int16').T)>0
     allowed[adj][np.ix_(ib,ib)] &= ~(zz|zz.T)
 return allowed
allow=twoword(allow)
print("after 2-station",allow.sum(axis=(1,2)),flush=True)


def local(r,baseU,baseInv,baseAllow,baseMask,baseG,charge1,cl0,cellstar=26,centeridx=None):
 global u,F0,G,charge,T,isk,allow,cl
 D0=np.concatenate(D); src1=(np.arange(len(D0))[at==cellstar][centeridx],)
 oh=baseU[baseInv[src1[0]]]
 cc=7*oh+2*charge1;GG=np.block([[baseG,cc[:,None]],[cc[None],np.array([[23]])]])
 QQ=np.r_[charge1,1];w0=np.column_stack((baseU[baseInv],np.where(at==cellstar,3,-D0[:,cellstar])))
 uu,ii=np.unique(w0,axis=0,return_inverse=True);ii=ii.ravel()
 first=np.zeros(len(uu),int)
 first[ii]=np.arange(len(ii));cl1=at[first]
 pind=baseInv[first];mask=baseMask[pind].copy()
 hc=uu[:,-1]
 for t0,tc in enumerate(cl1):
  if tc==cellstar:mask[t0] &= bool(np.all(uu[t0][:-1]==oh))
  elif hc[t0]==-1:mask[t0]&=(r[tc]!=0)
  elif hc[t0]==0:mask[t0]&=(r[tc]!=n[tc])
 xx=enumGram(GG,70);q0=xx@QQ;c0=np.einsum('ai,ij,aj->a',xx,GG,xx);jj=(q0>=0)&(c0>0);xx=xx[jj];q0=q0[jj];c0=c0[jj]
 yy=uu@xx.T
 for t0 in np.flatnonzero(mask):
  for sh in range(-2,3):
   y=yy[t0];q=q0+sh;c=c0+23*sh*sh+2*sh*(7*y+2*q0);z=y+3*sh
   if np.any(bad(q,c) | (c-z*z < abs(11*q+z))):mask[t0]=False;break
 if not np.all(np.any(mask[cl1==tc]) for tc in range(k)):return 
 mat=7*uu+2*QQ;mm=mat@np.linalg.inv(GG)@mat.T; dd=23-mm.diagonal();dp=dd[:,None]*dd[None,:]
 al=baseAllow[:,pind[:,None],pind[None,:]] &(dp+1e-6>=(2-7*np.arange(2)[:,None,None]-mm)**2) & (dd[None,:,None]>-1e-6)&(dd[None,None,:]>-1e-6) &mask[None,:,None]&mask[None,None,:]
 al=exactgram(uu,GG,QQ)&baseAllow[:,pind[:,None],pind[None,:]]&mask[None,:,None]&mask[None,None,:]
 u,F0,G,charge,T,isk,allow,cl=uu,ii,GG,QQ,len(uu),mask,al,cl1
def enumGram(G,lim):
 L=__import__('math').isqrt;W=np.linalg.cholesky(G).T;dim=len(W);x=np.zeros(dim,int)
 def rec(i,v):
  if i<0:yield x.copy();return
  lo=W[i,i+1:]@x[i+1:]/W[i,i];w=np.sqrt(max(0,lim-v))/W[i,i]
  for xi in range(int(np.ceil(-lo-w-1e-8)),int(np.floor(-lo+w+1e-8))+1):
   x[i]=xi;yield from rec(i-1,v+W[i,i]**2*(xi+lo)**2)
  x[i]=0
 return np.array(list(rec(dim-1,0)))
def weighted(board=None,secs=90,ipm=True):
 from scipy.sparse import coo_matrix,eye,hstack
 from scipy.optimize import linprog
 tstart=__import__('time').time()
 rows=[];ccs=[];co=[];rhs=[];upper=[];keys={};cols=[]
 def rid(key,target=0,ineq=False):
  if key not in keys:
   keys[key]=len(rhs);rhs.append(int(target));upper.append(ineq)
  return keys[key]
 def add(key,v):
  if v:rows.append(keys[key]);ccs.append(len(cols)-1);co.append(int(v))
 # augmented class is old + three heights + h bit
 allD=np.concatenate(D)
 vals=np.column_stack((F0,allD[:,26]))
 tt,inv=np.unique(vals,axis=0,return_inverse=True); NN=len(tt)
 rtcl=cl[tt[:,0]]
 sh=(isk[tt[:,0]]).copy()
 colrow=np.ones(len(allD),bool)
 if board is not None:
  colrow[at==26]=np.all(allD[at==26]==board,axis=1)
  for t,(f,hb) in enumerate(tt):
   if rtcl[t]==26:sh[t]&=not hb
   elif hb and board[rtcl[t]]==0 or (not hb and board[rtcl[t]]==n[rtcl[t]]):sh[t]=False
 repl=lambda:None
 for loop in range(3):
  sh &= np.bincount(inv,weights=(sh[inv]&colrow),minlength=NN)>0
  ix=np.flatnonzero(sh);f0=tt[ix,0];hbit=tt[ix,1];cells=rtcl[ix]
  q=np.ones((len(ix),len(ix)),bool)
  for t,cell in enumerate(cells):
   if cell==26:q[t,:]&=(hbit!=0);q[:,t]&=(hbit!=0)
   if cell<3:
    nb=np.array([g[i][1]>>cell&1 for i in cells],bool)
    q[t,:]&=nb;q[:,t]&=nb
  K=q & allow[1][f0[:,None],f0]
  non=allow[0][f0[:,None],f0]
  # number of neighbor slots in entire old cell bounded by accessible types, if none =>0; likewise non-neighbors
  for t,t0 in enumerate(ix):
   rr=np.flatnonzero((inv==t0)&colrow)
   for b in range(k):
    mb=cells==b
    if not np.any(K[t,mb]):colrow[rr[allD[rr,b]>0]]=False
    if not np.any(non[t,mb]):colrow[rr[allD[rr,b] < n[b]-int(b==cells[t])]]=False
 if any(not any(colrow & sh[inv] & (at==b))for b in range(k)):
  print('no class',board,flush=True);return 3 
 colsR=np.flatnonzero(colrow & sh[inv]);print("cols",len(colsR),"sub",len(ix),"time",round(__import__('time').time()-tstart,1),flush=True)
 newix=dict(zip(ix,range(len(ix))));axisV=u[f0,8:11]; nc=len(ix)
 for b in range(k):
  rid(('n',b),n[b])
  for c in range(b+1):rid(('p',b,c),2*n[b]*n[c]+12*(b==c)*n[b])
 for i in range(nc):
  for b in set(cells[K[i]]):rid(('d',i,b))
  for j in range(3):rid(('w',i,j))
 for j in range(3):
  for a in range(11):rid(('gram',j,a),G[8+j,a])
 for j in range(2):
  rid(('zero',j),1,True);rid(('z+',j));rid(('++',j),2,True)
 for h in colsR:
  i=at[h]; t=newix[inv[h]]; vals=u[F0[h]];d=allD[h];cols.append(('row',h))
  add(('n',i),1)
  nn=np.flatnonzero(d)
  for b in nn:
   add(('d',t,b),-d[b]); 
   if b<=i:add(('p',i,b),d[b])
   for c in nn[nn<=b]:add(('p',b,c),d[b]*d[c])
  for j in range(3):
   add(('w',t,j),4*vals[8+j]+2*charge[8+j])
   for a in range(11):add(('gram',j,a),vals[8+j]*vals[a])
  for j in range(2):
   if vals[8+j]==-2:
    add(('zero',j),1);add(('z+',j),-4);add(('++',j),0)
 for i in range(nc):
  for j in range(i+1):
   if not K[i,j]:continue
   cols.append(('e',i,j))
   for a,b in ([(i,j),(j,i)] if i!=j else [(i,j)]):
    add(('d',a,cells[b]),1)
    for t in range(3):add(('w',a,t),axisV[b,t])
   for z in range(2):
    if {axisV[i,z],axisV[j,z]}=={-2,1}:add(('z+',z),1)
    if axisV[i,z]==axisV[j,z]==1:add(('++',z),2 if i!=j else 1) # diagonal edge flow counts directed: change row to 2-scale later
 M=coo_matrix((co,(rows,ccs)),shape=(len(rhs),len(cols))).tocsr()
 rhs=np.array(rhs);up=np.array(upper)
 print("LP",M.shape,M.nnz,flush=True)
 z=linprog(np.zeros(M.shape[1]),A_eq=M[~up],b_eq=rhs[~up],A_ub=M[up],b_ub=rhs[up],method='highs-ipm' if ipm else 'highs-ds',options={'time_limit':secs})
 
 if z.status==2:
  from scipy.sparse import bmat
  truecost=np.r_[np.zeros(M.shape[1]),np.ones(2*len(rhs))]
  Z0=hstack([M,eye(len(rhs)),-eye(len(rhs))],format='csr')
  sol=linprog(truecost,A_eq=Z0[~up],b_eq=rhs[~up],A_ub=Z0[up],b_ub=rhs[up],method="highs-ipm",options={'time_limit':200})
  assert sol.status==0,(sol.status,sol.message);print('phase',sol.fun,flush=True)
  pp=np.zeros(len(rhs));pp[~up]=-sol.eqlin.marginals;pp[up]=-sol.ineqlin.marginals
  for scale in [1000,10000,100000,1000000,10000000,100000000]:
   pp0=np.rint(pp*scale).astype('int64'); assert min(pp0[up])>=0 
   vv=M.T@pp0; lb1=max(0,-int(min(vv[:len(colsR)])));lb2=max(0,-int(min(vv[len(colsR):])))
   if int(rhs@pp0) < -99*lb1-1386*lb2:
    print("EXACT",scale,lb1,lb2,int(rhs@pp0),len(np.nonzero(pp0)[0]),"shape",M.shape,flush=True);break
  else:assert False
 print('result',z.status,z.message,'seconds',round(__import__('time').time()-tstart,2),flush=True);return z.status
smap=list(range(k))
for i,((a,b),c) in enumerate(zip(g,C)):
 perm=(b&1)|((b&2)<<1)|((b&4)>>1)
 sw={1:2,2:1,4:5,5:4,7:8,8:7}.get(a,a)
 smap[i]=g.index((sw,perm))
def srcboards():
 return [(j,r)for j,r in enumerate(D[26]) if isk[F0[np.flatnonzero(at==26)[j]]] and tuple(r)<=tuple(r[smap])]
print('h filtered',len(srcboards()),[i for i,r in srcboards()],flush=True)

save=(u.copy(),F0.copy(),allow.copy(),isk.copy(),G.copy(),charge.copy(),cl.copy())
bs=srcboards()
assert [j for j,_ in bs]==[0,1,2,3,14,15,16,17,19,30,33,46,47,54]
for bi,(j,r) in enumerate(bs):
 if len(sys.argv)>3 and bi%int(sys.argv[3])!=int(sys.argv[2]):continue
 local(r,*save,centeridx=j)
 print('ref h',j,'kept',sum(isk),flush=True)
 out=weighted(r,180)
 if j in (19,47,54):assert out==2
 elif j in (15,46):assert out==3
 else:assert out==0
 u,F0,allow,isk,G,charge,cl=save;T=len(u)
