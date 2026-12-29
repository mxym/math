from HtSatUpdate import *
def rootrows(d,r,mode):
 ix,n,L,H,fs,it=d;I0=np.unique(np.r_[np.arange(n),np.flatnonzero(np.any(fs[:2]!=0,axis=0))]);R=np.flatnonzero(L[r]);I=np.unique(np.r_[I0,R]);O=np.setdiff1d(np.arange(99),I);C=np.isin(I,[0,1,2]).astype(int)
 V=L[I[:,None],I].astype(int);assert (V==H[I[:,None],I]).all()
 h=makerows(d,I0,L[I0[:,None],I0],True)
 if isinstance(h[0],str):return h
 _,_,O0,_,ii,jj,rows0,_=h;C0=np.searchsorted(I,I0);gam=np.flatnonzero(np.isin(I0,R));R0=np.searchsorted(I,I0[gam]);pos=np.searchsorted(I,R);pad=np.setdiff1d(pos,R0)
 mul2=2**np.arange(len(gam));pairs=[];k=len(I)
 for u,v in combinations(R,2):
  if L[u,v]or int(L[u,I].astype(int)@L[v,I])>=2:continue
  P=np.zeros(k,dtype=np.int8);P[np.searchsorted(I,[u,v])]=1;pairs.append(P)
 pts=np.array(pairs);idx=pts[:,R0]@mul2;pa,pb=np.triu_indices(k,1);MM=V@V;sat=MM>=2-V;np.fill_diagonal(sat,0)
 olist=[];sz=[]
 for w in O:
  cand=rows0[np.searchsorted(O0,w)];ia=cand[:,gam]@mul2;zs=[]
  for g in set(ia):
   B=cand[ia==g];pp=pts[(idx==g)&(pts[:,pad]>=L[w,I[pad]]).all(1)&(pts[:,pad]<=H[w,I[pad]]).all(1)]
   if not len(pp):continue
   ccc=np.tile(B[:,-1],len(pp));wl=np.repeat(pp,len(B),axis=0);wl[:,C0]=np.tile(B[:,:-1],(len(pp),1))
   ok=(wl@V<=2-wl).all(1)&(((wl@sat)*wl).sum(1)==0)
   if ok.any():zs.append(np.c_[wl[ok],ccc[ok]])
  if not zs:return ('rootempty',int(w))
  sol=np.vstack(zs);olist.append(sol);sz.append(len(sol))
 return I,V,O,C,pa,pb,olist,sz

def solve(d,root,j,diag=False,dual=False):
 data=rootrows(d,root,diag)
 if isinstance(data[0],str):return data
 I,V,O,C,pa,pb,xs,sizes=data;V=V.astype(int);ix,n,L,H,fs,it=d;A,B=fs[:2];diff=A-B;pp=(diff[I]>0).astype(int);nn=(diff[I]<0).astype(int)
 hI=V@pp;ka=3*abs(diff[I])+2-V@abs(diff[I])-diff[I];assert not np.any(ka%2);sa=A[I]+ka//2;sb=-C-sa;assert max(abs(sa))<=1 and max(abs(sb))<=1
 uq=[[],[],[]];ch=np.array([1,1,2]);E=np.vstack([A[I],B[I],-C]);G=np.block([[7*(27*np.eye(len(I),dtype=int)+1-9*V),7*(9*E.T+ch)],[7*(9*E+ch[:,None]),9*np.array([[21,12,-3],[12,21,-3],[-3,-3,22]])-11*ch[:,None]*ch[None,:]]])

 if diag:
  sc=32768;import zlib
  m=np.frombuffer(zlib.decompress(open('HtP2mat-%s-%s-%s.z'%(ix,*j),'rb').read()),dtype='<i4').astype(np.int64).reshape(G.shape)
  assert 3*(len(m)*int(abs(m).max()))**2*int(abs(G).max())<2**62
  Tq=sc*(m+m.T)-m.T@G@m
  assert len(m)**2*70**2*int(abs(Tq).max())<2**62
 groups={};arr=[];count=[];ov=[];hist=[]
 for i,(v,x)in enumerate(zip(O,xs)):
  a=x[:,:-1].astype(np.int16);c=x[:,-1];h=a@pp;ya=1-h;yb=-c-ya
  ok=(abs(ya)<=1)&(abs(yb)<=1)
  for st,ev in [(sa,ya),(sb,yb)]:
   nc=a@(st>0).astype(int)
   ok&=(ev!=1)|(nc<=1)
   sat=(st>0)&(V@(st>0).astype(int)==1)
   if np.any(sat):ok&=(ev!=1)|(a[:,sat].sum(1)==0)
  if diag:
   y=np.c_[7*(1-9*a.astype(int)),7*(9*A[v]+1)*np.ones(len(a),int),7*(9*B[v]+1)*np.ones(len(a),int),7*(-9*c+2)]
   ok&=((y@Tq)*y).sum(1)<=196*sc*sc
  x=x[ok];h=h[ok];ya=ya[ok];yb=yb[ok]
  if not len(x):return ('emptyPSD'if diag else 'empty',int(v))
  key=x.tobytes(),fs[:,v].tobytes()
  if key in groups:count[groups[key]]+=1;continue
  groups[key]=len(arr);arr.append(x);ov.append(v);count.append(1);hist.append(np.stack([h,ya,yb]).T)
 sz=[len(x)for x in arr];vid=np.repeat(np.arange(len(arr)),sz);ln=len(vid);z=np.vstack(arr).astype(np.int16);x=z[:,:-1];c=z[:,-1];hx,ya,yb=np.vstack(hist).T;uv=np.repeat(ov,sz);un=coo_matrix((np.ones(ln,dtype=np.int8),(vid,np.arange(ln))),shape=(len(sz),ln))
 W=[un];rhs=[np.array(count)]
 def add(w,t):
  W.append(csr_matrix(w.T));rhs.append(np.atleast_1d(t))
 add(x,14-V.sum(1));add(x[:,pa]*x[:,pb],2-V[pa,pb]-(V@V)[pa,pb]);add(x*c[:,None],4-4*C-V@C);add(c[:,None],[22-C.sum()])
 for u,(q,k)in zip(fs,it):add(x*u[uv,None],-2*q-4*u[I]-V@u[I])
 for st,ev in [(sa,ya),(sb,yb)]:
  add(x*ev[:,None],-2-4*st-V@st);add((ev==1)[:,None],8-(st==1).sum())
 for h,n0 in enumerate([8,57,15,1]):
  add((hx==h)[:,None],n0-((diff[I]==0)&(hI==h)).sum())
 W=vstack(W).tocsr();b=np.concatenate(rhs).astype(int)
 # degree of each positive site on the positive shore of a genuine 127 at most one. Add only upper bounds, implemented by nonnegative slacks.
 from scipy.sparse import hstack,eye
 ub=[];ubr=[]
 for st,ev in [(sa,ya),(sb,yb)]:
  p=st==1;ub.append(csr_matrix((x[:,p]*(ev==1)[:,None]).T));ubr.extend((1-V@(st==1).astype(int))[p])
 U=vstack(ub).tocsr();W=vstack([hstack([W,csr_matrix((W.shape[0],U.shape[0]))]),hstack([U,eye(U.shape[0])])]).astype(np.int64).tocsr();b=np.r_[b,ubr].astype(int)
 return ('matrix',W,b,sz)
