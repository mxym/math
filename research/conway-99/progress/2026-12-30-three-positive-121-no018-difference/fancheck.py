from exterior import np,I,idx,masks,Path
from collections import Counter
def dans(A,X):
 K=[int(j)for j in np.flatnonzero(A[18])if j>=21];L=np.flatnonzero(A[18]);assert len(K)==4 and len(L)==10
 req=2+12*(np.arange(30)==18)-A[18]-A@A[18]
 slots=[np.flatnonzero(X[:,18]*X[:,k]) for k in K]
 assert list(map(len,slots))==[10,10,10,6]
 fan=[]
 for v in I.product(*slots):
  U=X[list(v)]
  if not np.all(U.sum(0)==req):continue
  G=np.pad(A,((0,4),(0,4)));G[30:,:30]=U;G[:30,30:]=U.T
  if np.max(G@G-2+G-12*np.eye(34,dtype=np.int16))<=0:fan.append(G)
 return fan

def maps(file,graphs,fields):
 maps_=[s.split()for s in Path(file).read_text().splitlines()if s.startswith(('MAP ','REP '))]
 assert list(map(lambda s:int(s[1]),maps_))==list(range(len(graphs)))
 reps=set()
 for row in maps_:
  i=int(row[1])
  if row[0]=='REP':
   reps.add(i);continue
  j,sw,*m=map(int,row[2:]);assert j in reps and sorted(m)==list(range(len(graphs[i]))) and sw in (0,1)
  assert np.array_equal(graphs[i],graphs[j][np.ix_(m,m)])
  assert np.array_equal(fields[i][[sw,1-sw]],fields[j][:,m])
 return sorted(reps)

def tree(G,P,Y,S,L,trace,path,seen,leaves):
 assert path not in seen;seen.add(path)
 x,M,b=idx(G,P,Y,S);assert M is not None and len(x)
 n=len(G);m=2**np.arange(14);gx=G[:,L]@m;zx=x[:,L]@m
 labels=np.array(sorted([1<<a | 1<<d for a,d in I.combinations(range(14),2) if G[L[a],L[d]]==0 and (1<<a | 1<<d) not in gx]))
 assert len(labels)==99-n and set(labels)==set(zx)
 ss=np.argsort(zx,kind='stable');M=M[:,ss].astype(np.int16);x=x[ss].astype(np.int16);zx=zx[ss]
 # distinct external sites cannot have three common named neighbors
 yes=np.ones(len(x),bool);bad=x@x.T>2
 for _ in range(25):
  groups=[np.flatnonzero(yes&(zx==s))for s in labels]
  assert all(map(len,groups));new=yes.copy()
  for g in groups:
   banned=bad[:,g].all(axis=1);banned[g]=False;new[banned]=False
  lows=np.column_stack([M[:,g].min(1)for g in groups]);highs=np.column_stack([M[:,g].max(1)for g in groups])
  lo=lows.sum(1);hi=highs.sum(1);assert np.all(lo<=b) and np.all(b<=hi)
  for g,lg,hg in zip(groups,lows.T,highs.T):
   new[g]&=np.all((M[:,g]>=(b-hi+hg)[:,None])&(M[:,g]<=(b-lo+lg)[:,None]),axis=0)
  if np.array_equal(yes,new):break
  yes=new
 xx=x[yes];zx=zx[yes];MM=np.vstack([M[:,yes],*[zx==s for s in labels]]);bb=np.r_[b,np.ones(len(labels),dtype=np.int16)]
 row=trace[path]
 if row[0]=='price':
  _,count,v,gap=row;assert count==len(xx) and max(map(abs,v))*max(MM.shape)*99*14<2**62
  d=np.array(v,dtype=np.int64);assert (99-n)*int((d@MM).min())-int(d@bb)==gap>0
  leaves.append((n,count,gap));return
 assert row[0]=='branch';_,lb,count=row;assert lb in labels;ids=np.flatnonzero(zx==lb);assert len(ids)==count
 for r in ids:
  G1=np.pad(G,((0,1),(0,1)));G1[-1,:-1]=G1[:-1,-1]=xx[r]
  v1=np.concatenate([np.column_stack([xx,np.full(len(xx),d,dtype=np.int16)])for d in (0,1)])
  tree(G1,np.pad(P,((0,0),(0,1))),np.pad(Y,((0,0),(0,1))),v1,L,trace,path+'.'+str(r),seen,leaves)

def check(certs):
 A,P,Y,X=masks(9);Gs=dans(A,X);assert len(Gs)==48;P=np.pad(P,((0,0),(0,4)));Y=np.pad(Y,((0,0),(0,4)))
 reps=maps('fan-maps.tsv',Gs,[Y]*len(Gs));assert len(reps)==24 and set(map(int,certs))==set(reps)
 leaves=[]
 for i in reps:
  G=Gs[i];L=np.flatnonzero(G[18]);assert len(L)==14 and np.all(G[np.ix_(L,L)].sum(0)==1)
  chk=X[:,L[:-4]].sum(1);s=[]
  for ext in I.product((0,1),repeat=4):
   take=X[(X[:,18]==0)&(chk+sum(ext)==2)]
   if len(take):s.append(np.column_stack([take,np.tile(ext,(len(take),1))]))
  seen=set();t=certs[str(i)];tree(G,P,Y,np.vstack(s).astype(np.int16),L,t,'r',seen,leaves);assert seen==set(t)
 print('full fourteen-neighbor star: 6000 ->',len(Gs),'->',len(reps),'orbits;',len(leaves),'integer leaves, longest core',max(q[0]for q in leaves),'smallest gap',min(q[2]for q in leaves),flush=True)
