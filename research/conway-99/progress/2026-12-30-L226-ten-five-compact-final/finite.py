from physical import *
def exact(M,y):
 gap=valid(*M,y);assert gap>0;return gap
def momcheck(e,j,sm,rec):
 (A,b,q,h),n,add,_=create(e,j,-sm)
 rr=[];target=[]
 for u,k in rec[0]:
  assert len(u)==len(k)==len(n) and max(abs(t)for t in u)<=1024 and max(abs(t)for t in k)<=15000
  v,c=add(u,k);rr.append(csr_matrix(v));target.append(c)
 M=(vstack([A]+rr,format='csr'),np.r_[b,target].astype(np.int64),np.r_[q,np.zeros(len(rr),bool)],h)
 return exact(M,rec[1])
def runparent(e,j,rec):
 global counts
 f='safe5e%d.rows'%e; z=Base(e,j);hist=Counter();gaps=[]
 if 'whole'in rec:
  gap=momcheck(e,j,0,rec['whole']);print('WHOLE',e,j,gap,flush=True);return
 for sm,(X,b,q,h,_),nt,qt,ar in setup(f,j):
  assert str(sm)in rec['masks'];typ,yp=rec['masks'][str(sm)]
  hist['mask-'+typ]+=1
  if typ=='base':gaps.append(exact((X,b,q,h),yp))
  elif typ=='flow':
   rate,y=yp;assert rate in(14,18,24,28,34,38);gaps.append(exact(msmodel(f,j,rate,True,sm)[0],y))
  elif typ=='moment':gaps.append(momcheck(e,j,sm,yp))
  else:assert typ=='actual'and yp is None
 assert hist.total()==len(rec['masks'])
 if not hist['mask-actual']:print('MASKS',e,j,hist,min(gaps),flush=True);return
 ar=P(f).read_text().splitlines()[j];out=subprocess.check_output(['./rings',str(e)],input=ar+'\n',text=True);boards=[list(map(int,k.split()))for k in out.splitlines()]
 assert len(boards)==len(set(map(tuple,boards)));name='ring5-%d-%d.out'%(e,j);P(name).write_text(out)
 # Archived optional cap IDs are never accepted without an explicit negative quadratic / exact inertia test in physical.Base.setup.
 z.archive=rec['caps'];ks=0
 for k,row in enumerate(boards):
  bd=np.array(row,np.int64);sm=sum(1<<i for i,v in enumerate(row)if v);typ,_=rec['masks'][str(sm)]
  if typ!='actual':continue
  method,obj=rec['rings'][str(k)];hist[method]+=1;ks+=1
  G=z.g0.copy();G[:10,:10]-=63*((bd[:,None]>>np.arange(10))&1)
  if method=='negativeGram':
   y=np.array(obj,dtype=np.int64);assert y.shape==(22,)and max(abs(y))<=4096 and y@G@y<0;continue
  if method=='short':
   charge,n,*cx=obj;c=np.array([0]+cx[:-1],np.int64)*2
   assert len(cx)==22 and max(map(abs,cx))<=4;c+=cx[-1]*np.r_[np.full(14,-1),np.zeros(4,int),np.ones(4,int)]
   assert z.q@c==2*charge and c@(G+11*np.outer(z.q,z.q))@c==36*n
   q=abs(charge);assert n<11*q or q==0 and(n in(16,24,26)or 0<n<14)or q==1 and n<=21 or q==2 and(n<26 or n==28);continue
  bb,h=z.setup(bd)
  if method=='invalid':assert isinstance(bb,str) and bb=='invalid';continue
  if method=='exterior':gaps.append(exact((z.X,bb,z.eq,h),obj));continue
  if method=='edges':
   marks,y=obj;assert marks[:4]==[10,11,12,13]and len(set(marks))==len(marks)and all(0<=a<18 for a in marks);gaps.append(exact(matrec(z,bd,marks)[0],y));continue
  assert method=='integerMoment'
  # moment_mat uses Base(e,j) as well; give it same archive before recomputing degree/role bounds.
  Base.register[e,j]=rec['caps'];cuts,yy=obj;cp='moment5-%d-%d-%d.cuts'%(e,j,k);P(cp).write_text(''.join(json.dumps(s)+'\n'for s in cuts))
  gaps.append(exact(mat(e,j,k),yy))
 assert ks==len(rec['rings'])
 print('S-RINGS',e,j,len(boards),dict(hist),'minimum gap',min(gaps),flush=True)
