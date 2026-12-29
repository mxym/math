from core36 import *
ii=lambda x:np.ascontiguousarray(x,dtype=np.int32)
uu=lambda x:np.ascontiguousarray(x,dtype=np.uint64)
lb=CDLL('./libjoint.so');ex2=lb.runbeam;ex2.argtypes=[c_int,c_int]+[c_void_p]*7+[c_longlong,c_int,c_int,c_void_p,c_void_p,c_int,c_void_p]
def prepare(nr,n,d,k,ox,info=None):
 ss,pool,rows,arr,*_=info if info is not None else data(nr,n,d);a=lift(nr,[PSET[ox//24],PSET[ox%24]])
 G=mp(a,n)
 if wit(G) is not None:return None
 va,ev=np.linalg.eigh(G.astype(float));pos=va>1e-6;Q=(ev[:,pos]/va[pos])@ev[:,pos].T
 M=arr[:,2].astype(np.uint64)+(arr[:,3].astype(np.uint64)<<np.uint64(28));flag=np.ones(len(M),bool)
 for j,m in enumerate(a):flag&=(np.bitwise_count(M&np.uint64(m))+(M>>np.uint64(j)&np.uint64(1))<=2)
 for i,j in C(range(36),2):
  if (a[i]&a[j]).bit_count()>=2-(a[i]>>j&1):
   v=np.uint64(1<<i|1<<j);flag&=(M&v)!=v
 M=M[flag];arr=arr[flag]
 X=np.ones((len(M),37),dtype=np.int64)*7;X[:,-1]=-49
 for i,m in enumerate(M):X[i,pts(int(m))]=-56
 # P is chosen arbitrarily by rounding; the proof never trusts it to be a projection.
 p0=np.rint(1024*(X@Q));p0[np.max(np.abs(p0),axis=1)>2**19]=0;P0=p0.astype(np.int64)
 # max 37^2*(2^19)^2*196 + 2*1024*37*2^19*56 + 196*1024^2 < 2^63.
 Bp=P0@G-1024*X
 fn=196*1024**2+np.einsum('ij,ij->i',P0,Bp-1024*X)
 fl=fn>=0
 M=M[fl];arr=arr[fl];X=X[fl];P0=P0[fl];Bp=Bp[fl]
 K=G[:36,:36]//7%7;L=X[:,:36]//7%7
 A=K.copy();rank0=0;ids=[]
 for v in range(36):
  i0=np.flatnonzero(A[rank0:,v])
  if not len(i0):continue
  j=rank0+i0[0];A[[rank0,j]]=A[[j,rank0]]
  piv=A[rank0];q=A[:,v]*pow(int(piv[v]),-1,7)%7;q[rank0]=0;A=(A-q[:,None]*piv)%7;ids.append(v);rank0+=1
 iv=ff_inv(K[np.ix_(ids,ids)]);opp=[i for i in range(36)if i not in ids];assert not np.any((K[:,ids]@iv@K[ids]-K)%7);cross=(L[:,opp]-L[:,ids]@iv@K[np.ix_(ids,opp)])%7
 return arr,uu(a),ii([1+(m&(Ftc&~n)).bit_count()for m in a[28:]]),M,X,P0,Bp,L[:,ids],iv,rank0,cross
def one(ss,dd0,ij,bdg,rf):
 i,j=ij;ll,rr=ss[0][i],ss[1][j]
 ar,aa,ww,MM,XX,PP,BB,LP,iv,rk,cr=dd0
 ff=np.isin(ar[:,0],ll)&np.isin(ar[:,1],rr);m=uu(MM[ff]);ls=ii([ll.index(v)for v in ar[ff,0]]);rs=ii([rr.index(v)for v in ar[ff,1]])
 if len(set(ls))<10 or len(set(rs))<10:return 0,[0]*11,None
 X=XX[ff];P0=PP[ff];B=BB[ff];b=P0@B.T-1024*X@P0.T+7*1024**2;np.fill_diagonal(b,b.diagonal()+27*7*1024**2)
 assert np.array_equal(b,b.T);weak=(b+112)//224;np.fill_diagonal(weak,weak.diagonal()+6)
 # A matrix on at most 10 chosen ports differs from exact scaled residual Gram by a symmetric
 # entrywise rounding error of absolute size <= 1/2 + added 6I: its quadratic form is therefore
 # an upper bound on the exact Gram. Reject only by an explicit integer negative vector for weak.
 while len(weak) and max(abs(int(weak.min())),abs(int(weak.max())))>=2**30:
  weak=(weak+1)//2;np.fill_diagonal(weak,weak.diagonal()+6)
 assert not len(weak) or max(abs(int(weak.min())),abs(int(weak.max())))<2**31
 g=ii(weak);xp=LP[ff];s7=ii((1+27*np.eye(len(m),dtype=int)-xp@iv@xp.T)%7)if rf else None
 out=np.zeros(11,dtype=np.int64);sol=np.zeros(10,dtype=np.int32)
 crf=ii(cr[ff][:,np.any(cr[ff]!=0,axis=0)]);res=ex2(len(m),38-rk,aa.ctypes.data,ww.ctypes.data,m.ctypes.data,ls.ctypes.data,rs.ctypes.data,g.ctypes.data,s7.ctypes.data if rf else None,bdg,rf,1,out.ctypes.data,sol.ctypes.data,crf.shape[1],crf.ctypes.data)
 return res,out.tolist(),m[sol].tolist() if res==2 else None
