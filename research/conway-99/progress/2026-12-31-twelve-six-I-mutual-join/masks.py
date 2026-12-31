import numpy as np,itertools
ar=np.arange(26)
def gen(A,wh,ext):
 maps=set()
 for klass in set(wh):
  rows=np.flatnonzero(wh==klass)
  if len(rows)<2:continue
  ks=set(wh[np.flatnonzero(np.any(A[rows,:],axis=0)&(ar>=8))])-{klass}
  vs=[rows]+[np.flatnonzero(wh==kk)for kk in sorted(ks)]
  for vals in itertools.product(*(itertools.permutations(v)for v in vs)):
   p=ar.copy()
   for v,q in zip(vs,vals):p[v]=q
   if np.array_equal(A,A[np.ix_(p,p)]):maps.add(tuple(p))
 assert all(all(p[j]==j for j in ar if j not in ext)for p in maps)
 x=np.arange(65536);G=[]
 for pp in sorted(maps):
  p=np.array([ext.index(pp[j])for j in ext])
  if np.array_equal(p,np.arange(16)):continue
  lut=np.zeros(65536,int)
  for a,b in enumerate(p):lut|=((x>>a)&1)<<b
  G.append(lut)
 return G
def masks(file,j,object,E,old,sh,matrix):
 k,A,wh,*_=object;sp0=[list(wh).index(old[h]) for h in sh];ext=[a for a in range(26)if a not in sp0]
 assert len(ext)==16 and all(sum(wh==old[h])==1 for h in sh)
 yr=set(old)-set(old[sh]);assert len([a for a in range(26) if old[a] in yr])==16
 G=gen(A,wh,ext);t=matrix(object,E);assert t;_,_,_,(_,_,_,_,v,u,*_)=t
 ok=np.isin(u,list(yr));v=v[ok];u=u[ok];mi=v[:,sp0]@(1<<np.array(sh));me=v[:,ext]@(1<<np.arange(16))
 with file.open('w')as f:
  for a,b in sorted(set(zip(u,mi))):
   ok=np.zeros(65536,bool);ok[me[(u==a)&(mi==b)]]=1
   while True:
    n=ok.sum()
    for g in G:ok[g[ok]]=1
    if ok.sum()==n:break
   m=np.flatnonzero(ok);print(j,a,b,len(m),*m,file=f)
