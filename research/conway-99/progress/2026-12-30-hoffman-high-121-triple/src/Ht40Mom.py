from Ht40Check import *
from HtMixMom import *
def pack(line):
 w=line.split();uid,ix=map(int,w[:2]);rows=[];i=2
 while i<len(w):
  n=int(w[i]);i+=1;rows.append(np.array([int(q,16)for q in w[i:i+n]],dtype=np.int64));i+=n
 return uid,ix,rows
def bd(d,I,V):
 ix,n,L,H,fs,it=d;k=len(I);C=np.isin(I,[0,1,2]).astype(int);O=np.setdiff1d(np.arange(99),I);ch=np.array([1,1,2]);A,B=fs[:2];E=np.vstack([A[I],B[I],-C]);G=np.block([[7*(27*np.eye(k,dtype=int)+1-9*V),7*(9*E.T+ch)],[7*(9*E+ch[:,None]),9*np.array([[21,6,-3],[6,21,-3],[-3,-3,22]])-11*ch[:,None]*ch[None,:]]])
 return G,None,None,C,O
def calc(d,I,V,rows,uid,diag=False,dual=False,stats=False,raw=False):
 ix,n,L,H,fs,it=d;k=len(I);G,pr,ker,C,O=bd(d,I,V);assert len(rows)==len(O);pa,pb=np.triu_indices(k,1);arr=[];sz=[];cnt=[];vv=[];grp={};b62=np.arange(k,dtype=np.int64)
 for i,(v,w)in enumerate(zip(O,rows)):
  x=((w[:,None]>>b62)&1).astype(np.int8);ok=np.ones(len(x),bool)
  for j,(f,(q,co))in enumerate(zip(fs,it)):
   if np.any(f[O]>0):continue
   pt=x@(f[I]>0).astype(np.int8);rem=2*q+4*f[v]+x@f[I]
   lo=int(L[v,O]@(f[O]<0));hi=int(H[v,O]@(f[O]<0));ok&=(rem>=lo)&(rem<=hi)
   if co in(-1,21) and f[v]<0:ok&=pt==2
   if co in(-1,21)and not f[v]:
    ok&=pt<=2
    if f[v]==0 and x.shape[0]:
     ep=(0,3)if j in(0,2)else (1,5);ok&=~((x[:,ep[0]]+x[:,ep[1]]>0)&(pt>1))
  x=x[ok];w=w[ok];outs=[]
  for c in ([0]if L[v,:3].any()else [0,1]):
   xx=x[(x@C<=(0 if c else 4))];w2=w[(x@C<=(0 if c else 4))]
   if not len(xx):continue
   if len(xx):outs.append(np.c_[xx,np.full(len(xx),c,dtype=np.int8)])
  if not outs:return ('empty',v)
  zr=np.vstack(outs)
  if raw:arr.append(zr);continue
  kk=(zr.tobytes(),fs[:,v].tobytes())
  if kk in grp:cnt[grp[kk]]+=1;continue
  grp[kk]=len(arr);arr.append(zr);sz.append(len(zr));cnt.append(1);vv.append(v)
 if raw:return arr
 if stats:return ('stats',len(vv),sum(sz),min(sz),max(sz))
 x=np.vstack(arr).astype(np.int16);c=x[:,-1];x=x[:,:-1];vid=np.repeat(np.arange(len(vv)),sz);uv=np.repeat(vv,sz);ln=len(vid);un=coo_matrix((np.ones(ln,dtype=np.int8),(vid,np.arange(ln))),shape=(len(vv),ln));W=[un];rhs=[np.asarray(cnt,int)]
 def add(w,t):W.append(csr_matrix(w.T));rhs.append(np.atleast_1d(t))
 add(x,14-V.sum(1));add(x[:,pa]*x[:,pb],2-V[pa,pb]-(V@V)[pa,pb]);add(x*c[:,None],4-4*C-V@C);add(c[:,None],[22-C.sum()])
 for w,(q,k0)in zip(fs,it):add(x*w[uv,None],-2*q-4*w[I]-V@w[I])
 W=vstack(W).astype(np.int64).tocsr();b=np.concatenate(rhs).astype(int)
 return ('matrix',W,b,sz)
