def star_choices(A,v,t,l,i,cap,ind=True):
 ids=np.repeat(np.arange(len(v)),l);W=v[ids];T=t[ids];s=len(W)
 wt=W.sum(axis=1);u=W[i];wt0=int(u.sum());assert wt0
 need=2-u-A@u;ov=W@W.T
 allowed=(wt>0)&(ov[i]<=1)&~W[:,need==0].any(axis=1);allowed[i]=False
 if ind and 6<=T[i]<12:allowed&=(T!=T[i])
 def bits(x):return sum(1<<int(k)for k in np.flatnonzero(x))
 avail0=bits(allowed);forb=[bits(ov[k]>=2)|(1<<k)for k in range(s)]
 Y=np.column_stack((W,wt==2,wt==4));rows=[bits(z)for z in Y.T];cols=[np.flatnonzero(z).tolist()for z in Y]
 out=[];nodes=0
 def rec(sm,av,b,c):
  nonlocal nodes
  if cap is not None and len(out)>=cap:return
  nodes+=1
  for p,r in enumerate(b):
   if r==0:av&=~rows[p]
  best=None;cost=10**30
  for p,r in enumerate(b):
   if r==0:continue
   m=av&rows[p];nn=m.bit_count()
   if nn<r:return
   z=comb(nn,r)
   if z<cost:best=(m,r);cost=z
  if best is None:out.append(sm|((1<<c)-1)<<(s-3));return
  m,r=best;ls=[];a=m
  while a:
   bt=a&-a;ls.append(bt.bit_length()-1);a-=bt
  for gg in it.combinations(ls,r):
   pat=sum(1<<z for z in gg);av1=av&~m;bb=b.copy();ok=True
   for k in gg:
    if (pat^(1<<k))&forb[k]:ok=False;break
    av1 &=~forb[k]
    for h in cols[k]:bb[h]-=1
   if ok and min(bb)>=0:rec(sm|pat,av1,bb,c)
   if cap is not None and len(out)>=cap:return
 for c in range(4):
  q1=4+wt0-2*c;q2=10-2*wt0+c
  if min(q1,q2)<0:continue
  rec(0,avail0,[int(b)for b in need]+[q1,q2],c)
  if cap is not None and len(out)>=cap:break
 return out,nodes
def empt_stars(A,v,t,l,c,maxsol=10**100,callback=None):
 ids=np.repeat(np.arange(len(v)),l);W=v[ids];T=t[ids];n=len(W)
 assert np.all(T[-3:]==12)
 W=W[:-3];T=T[:-3];n=len(W);ov=W@W.T
 def bits(rr):return sum(1<<int(k)for k in np.flatnonzero(rr))
 forb=[bits(r>=2) |(1<<k) for k,r in enumerate(ov)]
 weights=W.sum(axis=1);Vx=np.column_stack((W,weights==2,weights==4))
 row=[bits(Vx[:,i])for i in range(Vx.shape[1])]
 cols=[np.flatnonzero(x).tolist()for x in Vx]
 target=[2]*24+[4-2*c,10+c];sol=[];nn=0;sk=0
 def walk(mask,avail,b):
  nonlocal nn,sk
  nn+=1
  if len(sol)>=maxsol:return
  for i,j in enumerate(b):
   if not j:avail &=~row[i]
  best=None;cost=10**20
  for i,j in enumerate(b):
   if j:
    rr=row[i]&avail;deg=rr.bit_count()
    if deg<j:return
    co=comb(deg,j)
    if co<cost:cost=co;best=(i,rr)
  if best is None:sol.append(mask);return
  i,rr=best;pivot=rr;ls=[]
  while rr:
   bt=rr&-rr;ls.append(bt.bit_length()-1);rr-=bt
  for cs in it.combinations(ls,b[i]):
   use=sum(1<<k for k in cs);ch=avail &~pivot;ok=True;bb=b.copy()
   for k in cs:
    if (use^(1<<k))&forb[k]:ok=False;break
    ch &=~forb[k]
    for g in cols[k]:bb[g]-=1
   if ok and min(bb)>=0:walk(use|mask,ch,bb)
   if len(sol)>=maxsol:return
 walk(0,(1<<n)-1,target)
 return sol,nn
class Bank:
 def __init__(self,A,v,t,l):
  self.A,self.v,self.t,self.l=A,v,t,l;self.st={};self.W=np.repeat(v,l,axis=0);self.T=np.repeat(t,l);self.ov=self.W@self.W.T;self.ef=None
 def get(self,j):
  if j in self.st:return self.st[j]
  if j<72:
   ww,nod=star_choices(self.A,self.v,self.t,self.l,j,None)
   r=[(w&((1<<72)-1))|sum(1<<x for x in sub) for w in ww for sub in it.combinations(range(72,75),(w>>72).bit_count())]
  else:
   if self.ef is None:self.ef=[empt_stars(self.A,self.v,self.t,self.l,c,maxsol=10**100)[0] for c in range(3)]
   r=[z|sum(1<<x for x in sub) for c,ls in enumerate(self.ef) for z in ls for sub in it.combinations([a for a in range(72,75)if a!=j],c)]
  self.st[j]=r;return r
def cdomain(H,i,m,solve=False):
 S=[j for j in range(75) if m>>j&1]; n=len(S);assert n==10
 ib=1<<i; zero=sum(1<<j for j in range(75) if j!=i and not m>>j&1 and H.ov[i,j]==2)
 dom=[];mul=1
 for j in S:
  q=[w for w in H.get(j) if w&ib and not w&zero and (w&m).bit_count()==1];dom.append(q);mul*=len(q)
  if not q:return False,0,[len(a)for a in dom],0
 og=[len(a) for a in dom]
 # Pairwise arc consistency, then exact constrained station labeling.
 def prune(dd):
  while True:
   changed=False
   for k,l in it.combinations(range(n),2):
    u,v=S[k],S[l];su=1<<u;sv=1<<v;p=2-int(H.ov[u,v])
    for a,b,jb,ia in ((k,l,sv,su),(l,k,su,sv)):
     dp=dd[b];p0=[w for w in dp if not(w&ia)];p1=[w for w in dp if w&ia]
     ok=[r for r in dd[a] if any((r&w).bit_count()==p-(1 if r&jb else 0) for w in (p1 if r&jb else p0))]
     if not ok:return None
     if len(ok)<len(dd[a]):dd[a]=ok;changed=True
   if not changed:return dd
 dd=prune(dom)
 if dd is None:return False,1,og,0
 if not solve:return True,2,og,[len(a)for a in dd]
 # station quotas can also be enforced by propagation across all n rows.
 need=2-H.ov[i].copy()
 for z in S:need[z]=1
 need[i]=10;nodes=0
 def dfs(d):
  nonlocal nodes
  nodes+=1
  while True:
   cm=[];px=[]
   for ls in d:
    g,uu=ls[0],0
    for w in ls:g&=w;uu|=w
    cm.append(g);px.append(uu)
   glo=[sum((w>>j)&1 for w in cm)for j in range(75)]
   ghi=[sum((w>>j)&1 for w in px)for j in range(75)]
   if any(glo[j]>need[j] or ghi[j]<need[j]for j in range(75)):return False
   must0=sum(1<<j for j in range(75)if glo[j]==need[j])
   must1=sum(1<<j for j in range(75)if ghi[j]==need[j])
   nd=[[w for w in ls if not(w&(must0&~cm[k])) and not((must1&px[k])&~w)] for k,ls in enumerate(d)]
   if any(not ls for ls in nd):return False
   if all(len(a)==len(b) for a,b in zip(d,nd)):break
   d=prune(nd)
   if d is None:return False
  sizes=[(len(x),k)for k,x in enumerate(d)if len(x)>1]
  if not sizes:return True
  _,k=min(sizes)
  for w in d[k]:
   nd=list(d);nd[k]=[w];nd=prune(nd)
   if nd is not None and dfs(nd):return True
  return False
 return dfs(dd),3,og,nodes
def localclose(A,v,t,l,condition=None,ret=False):
 W=np.repeat(v,l,axis=0);T=np.repeat(t,l);n=len(W);s=len(A)
 L=np.block([[A,W.T],[W,np.zeros((n,n),int)]]).astype(np.int16)
 H=L.copy();H[s:,s:]=np.ones((n,n),np.int16)-np.eye(n,dtype=np.int16)
 caps=(T>=6)&(T<12);H[s:,s:][caps[:,None]&caps[None,:]&(T[:,None]==T[None,:])]=0
 if condition is not None:
  for i,m in condition:
   q=np.array([(m>>j)&1 for j in range(n)],np.int16)
   if np.any((q<L[s+i,s:])|(q>H[s+i,s:])):return True,-1,'start'
   H[s+i,s:]=H[s:,s+i]=q;L[s+i,s:]=L[s:,s+i]=q
 def go(L,H):
  core=2+12*np.eye(len(L),dtype=int)
  for phase in range(10000):
   l2=L@L;h2=H@H
   if np.any((l2+L>core)|(h2+H<core)):return True,phase,'inc'
   nL=L.copy();nH=H.copy()
   nH[(l2==core)&(L==0)]=0
   nL[(h2+H==core)&(H==1)]=1
   # lower saturation excludes any new common candidate k; upper saturation fixes all potential common k.
   tight=(L+l2)==core;full=(H+h2)==core
   nH[(L==0)&((tight.astype(np.int16)@L)>0)]=0
   nL[(H!=0)&((full.astype(np.int16)@H)>0)]=1
   dt=np.diag(tight);nH[dt]=np.minimum(nH[dt],L[dt]);dt=np.diag(full);nL[dt]=np.maximum(nL[dt],H[dt])
   nL=np.maximum(nL,nL.T);nH=np.minimum(nH,nH.T)
   if np.any(nL>nH):return True,phase,'bounds'
   if np.array_equal(nL,L)and np.array_equal(nH,H):return (False,phase,(L,H)) if ret else (False,phase,int(sum((nL!=nH).flat)//2))
   L,H=nL,nH
 return go(L,H)
def csorbs(A,v,t,l,i,ss):
 ms=lc_orb2(A,v,l)
 ids=np.repeat(np.arange(len(v)),l);wh=np.cumsum(l)-l;ri=ids[i];keep=[p for p in ms if p[ri]==ri]
 def key(w):
  c=np.bincount([ids[j]for j in range(75) if w>>j&1],minlength=len(l));return min(bytes(np.array(c[p],np.uint8)) for p in keep)
 d={}
 for w in ss:d.setdefault(key(w),w)
 return list(d.values())
def lc_orb2(A,v,l):
 E={(u,w):tuple(A[u*3:u*3+3,w*3:w*3+3].argmax(axis=1)) for u in range(8)for w in range(8)if u!=w and np.any(A[u*3:u*3+3,w*3:w*3+3])}
 L={tuple(map(int,z)):j for j,z in enumerate(v)};ms=[]
 for p,rev,s in it.product(it.permutations(range(4)),(0,1),P):
  f=[p[j%4]+4*((j>=4)^rev)for j in range(8)];g={0:s};q=[0]
  while q:
   a=q.pop()
   for u,w in baseE:
    if w==a:u,w=w,u
    if u==a and w not in g:g[w]=tuple(E[f[u],f[w]][g[u][k]]for k in range(3));q.append(w)
  o=np.array([f[a]*3+g[a][k]for a in range(8)for k in range(3)])
  if not np.array_equal(A[o][:,o],A):continue
  m=np.array([L[tuple(z[o])]for z in v])
  if np.array_equal(l[m],l):ms.append(m)
 return ms
