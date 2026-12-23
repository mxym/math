from itertools import permutations,combinations,product
import itertools as I
from collections import Counter,defaultdict
import numpy as np
from functools import cache
def ds(i):return 1 if i%6<3 else -1
def zzz(i):return (i%6+3)%6
def bit(n):return tuple(i for i in range(n.bit_length())if n>>i&1)
def mm(h):return sum(1<<i for i in h)
DARK=[mm(j for j in range(12)if (i//6==j//6 and ds(i)!=ds(j)and i%3!=j%3)or (i%6 in (0,4)and abs(i-j)==6))for i in range(12)]

def K18(t):
 PP=list(permutations(range(3))); mt=0;sc=[]
 for q,r in product(PP,repeat=2):
  for z in permutations(range(6)):
   if sum(z[i]>=3 for i in range(3))!=t:continue
   S=[0]*18
   def link(i,k):S[i]|=1<<k;S[k]|=1<<i
   for i in range(3):link(i,3+i);link(i+6,9+q[i]);link(i+12,15+r[i])
   for i in range(6):link(i,6+i);link(i,12+i);link(6+i,12+z[i])
   h=1
   while 1:
    old=h
    for i in bit(h):h|=S[i]
    if h==old:break
   if len(bit(h))!=18:continue
   if any((S[i]&S[k]).bit_count()+(S[i]>>k&1)+(i//6==k//6)>2 for i,k in combinations(range(18),2)):continue
   mt+=1
   # permitted sym: root permutation among active wings not necessary
   def cod(pm,flip):
    p=[pm[i%3]+3*(i//3^flip)for i in range(6)];pin=list(map(p.index,range(6)))
    zn=tuple(p[z[pin[j]]]for j in range(6))
    def mate(ll):
     tr=list(ll)
     if flip:tr=list(map(tr.index,range(3)))
     return tuple(pm[tr[pm.index(j)]]for j in range(3))
    return (mate(q),mate(r),zn)
   if (q,r,z)==min(cod(pp,f)for pp in PP for f in (0,)):sc.append((S,q,r,z))
 return mt,sc


from collections import Counter
import itertools as I
def oneCgate(S,mode,z,hraw,hiidx,fc,lim=None):
 base=6
 dsig=[ds(i) for i in range(6)]
 raw=lambda j:1 if j%6<3 else -1
 actw=1+mode;pasw=2-mode;pasoff=pasw*6;actoff=actw*6;off=mode*6
 zz=list(z) if mode else list(map(z.index,range(6)))
 # h is crossed (0 pos,4 neg), old j4 A,A; ignore other mark's tags for now
 cand=[[0]*0 for _ in range(6)];active=[i for i in range(18)if i//6!=pasw]
 mism=[i for i in range(6) if raw(i)!=raw(zz[i])]
 met={(i,j):2-(S[i]>>j&1)-(S[i]&S[j]).bit_count()-(i//6==j//6)for i,j in combinations(range(18),2)}
 bad=[(1<<i|1<<j)for (i,j),v in met.items()if v==0]
 inside=[sum(1<<k for k in range(6)if dsig[k]!=dsig[h]and k%3!=h%3)for h in range(6)]
 # on act near no other mark used here
 results=[];n=0
 for hi in mism:
  if raw(hi)!=hraw or hi!=hiidx:continue
  ps=[]
  for i in range(6):
   ma=[a for a in range(6)if dsig[a]==-raw(i)]
   if i not in mism:ps.append([0])
   elif i==hi:
    odd=0 if raw(i)>0 else 4;ant=zzz(odd)
    ps.append([1<<odd|1<<ant|1<<a for a in ma if a!=ant])
   else:ps.append([1<<a for a in ma])
  for qq in product(*ps):
   if any(not all(((qq[s-pasoff]>>h)&1)in rs[h]for h in range(6)) for s,rs in fc.items() if pasoff<=s<pasoff+6):continue
   # prescribed two active neighbors of hi must cover exactly ant and miss.
   ah=next(h for h in active if S[hi+pasoff]>>h&1 and h//6==0)
   bh=next(h for h in active if S[hi+pasoff]>>h&1 and h//6==actw)
   need=((7 if raw(hi)<0 else 56)&~qq[hi])|(1<<zzz(0 if raw(hi)>0 else 4))
   p=[sum(1<<(i+pasoff)for i,m in enumerate(qq)if m>>h&1)for h in range(6)]
   dfs=[]
   for h in range(6):
    a=[i for i in active if (raw(i)if i//6!=0 else -raw(i))==dsig[h]]
    opts=[]
    for ss in combinations(a,3-p[h].bit_count()) if p[h].bit_count()<=3 else ():
     w=p[h]|mm(ss)
     if any(((w>>(6*ax))&63).bit_count()>2 for ax in range(3)):continue
     if any((w>>b&1) not in rs[h] for b,rs in fc.items()):continue
     if any(w&v==v for v in bad):continue
     if (w&(1<<ah|1<<bh)).bit_count()!=(need>>h&1):continue
     if any(((w>>i)&1)+(w&S[i]).bit_count()>2 for i in range(18)):continue
     opts.append(w)
    dfs.append(opts)
   if not all(dfs):continue
   order=sorted(range(6),key=lambda h:len(dfs[h]));sel=[0]*6;use=[0]*18
   def go(t,used,seen):
    nonlocal n
    if t==6:
     if any((S[i]&sel[h]).bit_count()+(inside[h]&use[i]).bit_count()+(sel[h]>>i&1)>2 for h in range(6)for i in range(18)):return
     n+=1
     if lim is not None and n<=lim:results.append(tuple(sel))
     return
    h=order[t]
    for w in dfs[h]:
     if used&w&~(((1<<6)-1)<<pasoff):continue
     for b in order[:t]:
      nh=(w&sel[b]).bit_count()
      if nh+(inside[h]&inside[b]).bit_count()+(inside[h]>>b&1)>2:break
     else:
      q=bit(w);qpair=[e for e in combinations(q,2)if met[e]==1]
      if any(e in seen for e in qpair):continue
      for i in q:use[i]|=1<<h
      sel[h]=w;go(t+1,used|w,seen|set(qpair))
      for i in q:use[i]^=1<<h
   go(0,0,set())
 assert lim is None or n<=lim
 return n,results


from functools import cache
@cache
def allowedNear():
 okay=set()
 for wi in range(3):
  for i,j in product((-1,1),repeat=2):
   if wi==0:
    for c in range(6):
     for d in range(6):
      if ds(c)==ds(d)==-i:okay.add(('x',i,0,(1<<c)|(1<<(d+6))))
    continue
   raw=i if wi==1 else j;acoff=(0 if wi==1 else 6);paoff=6-acoff;odd=(0 if raw==1 else 4)
   f=lambda ind:ds(ind)==-raw
   ps=[()]if i==j else [(h,)for h in range(6)if f(h)]+[(odd,zzz(odd),h)for h in range(6)if f(h)and h!=zzz(odd)]
   for ac in range(6):
    if ds(ac)!=raw:continue
    for pp in ps:
     if len(pp)==3 and ac==odd:continue
     full=(1<<(ac+acoff))|mm(v+paoff for v in pp)
     if any((full&DARK[v]).bit_count()+(full>>v&1)>2 for v in range(12)):continue
     if any((DARK[c]&DARK[d]).bit_count()+(DARK[c]>>d&1)>=2 for c,d in combinations(bit(full),2)):continue
     okay.add(('yz'[wi-1],i,j,full))
 return okay

def tables(sh,fl):
 S,q,r,z=sh;out=[]
 for i in range(18):
  sg=lambda x:(1 if x%6<3 else -1)*(-1 if fl else 1)
  if i<6:out.append(('x',sg(i),0))
  elif i<12:out.append(('y',sg(i),sg(z[i%6])))
  else:out.append(('z',sg(z.index(i%6)),sg(i)))
 return out


@cache
def POP18():return np.array([i.bit_count()for i in range(1<<18)],dtype=np.uint8)
def boards(shp,c,d,ccflip=False,ret=False):
 from collections import defaultdict
 S=shp[0];c=np.asarray(c,np.uint32);d=np.asarray(d,np.uint32);n,m=len(c),len(d)
 if not n or not m:return 0,[]
 tbl=tables(shp,ccflip); good=allowedNear()
 def nearone(arr):
  cube=(((arr[:,:,None]>>np.arange(18))&1)<<np.arange(6)[None,:,None]).sum(axis=1).astype(np.uint8)
  return cube
 u=nearone(c);v=nearone(d)
 def bmask(flag):return int.from_bytes(np.packbits(flag.astype(np.uint8),bitorder='little').tobytes(),'little')
 count=0;univ=(1<<m)-1
 # 18 x 64 masks of admissible single near 121 pair column.
 kg=[]
 for t,typ in enumerate(tbl):
  kg.append({int(w):bmask(np.isin(v[:,t], [k for k in range(64)if (*typ,int(w)+64*k)in good])) for w in np.unique(u[:,t])})
 # for common-neighbor checks use population-count table
 ones=POP18()
 pairs=list(combinations(range(18),2));cmb={}
 for i,j in pairs:
  cap=2-(S[i]>>j&1)-(S[i]&S[j]).bit_count()-int(i//6==j//6)
  for k in range(1,cap+1):
   cmb[i,j,k]=bmask(ones[v[:,i]&v[:,j]]<=cap-k)
 # for near v vs dark h only those crossed gain additional cross-mark common neighbors, at most 1.
 xmask={};dsafe={}
 for i in range(18):
  for h in (0,4):
   xmask[i,h]=bmask((v[:,i]&(1<<h))==0)
   old=ones[d[:,h]&S[i]]+ones[v[:,i]&(DARK[6+h]>>6)]+((v[:,i]>>h)&1)
   dsafe[i,h]=bmask(old<=1)
 crossq={}
 for i in range(6):
  for j in range(6):
   cap=2-(DARK[i]>>(j+6)&1)-(DARK[i]&DARK[j+6]).bit_count()
   for w0 in np.unique(c[:,i]):
    w=int(w0);crossq[i,j,w]=bmask(ones[d[:,j]&w]<=cap)
 results=[]
 for k,(ws,uc)in enumerate(zip(c,u)):
  live=univ
  for i in range(18):live &=kg[i][int(uc[i])]
  if not live:continue
  for i,j in pairs:
   num=(int(uc[i])&int(uc[j])).bit_count()
   if num: live &=cmb[i,j,num]
   if not live:break
  if not live:continue
  for i,m1 in enumerate(uc):
   for h in (0,4):
    if int(m1)>>h&1:live &=dsafe[i,h]
    old=(int(ws[h])&S[i]).bit_count()+(int(m1)&(DARK[h]&63)).bit_count()+(int(m1)>>h&1)
    if old>=2:live &=xmask[i,h]
  if not live:continue
  for i,w0 in enumerate(ws):
   w=int(w0)
   for j in range(6):live &=crossq[i,j,w]
   if not live:break
  if live:
   count+=live.bit_count()
   if ret:
    while live:
     m0=live&-live;j=m0.bit_length()-1;results.append((k,j));live^=m0
 return count,results


def flipsig(sh,fl):
 if not fl:return sh
 S,q,r,z=sh;p=[(i//6)*6+(i%6+3)%6 for i in range(18)];sn=[0]*18
 for i in range(18):sn[p[i]]=mm(p[k]for k in bit(S[i]))
 zn=tuple((z[(i+3)%6]+3)%6 for i in range(6));return sn,None,None,zn
def prepsig(x):return [set(m>>h&1 for m in x)for h in range(6)]
def Hboards(sh,hp,sg,ret=True):
 # sg is sign of the unique exceptional Y on this component; its Z-matching partner is high with opposite sign.
 S,q,r,z=sh;ans=[];raw=lambda x:1 if x%6<3 else -1
 for yi in range(6):
  zi=z[yi]
  if raw(yi)!=sg or raw(zi)!=-sg:continue
  y,zp=yi+6,zi+12;I=0 if sg==1 else 1;J=2 if sg==-1 else 3;data={y:[hp[I]],zp:[hp[J]]}
  if hp[0]==1602:
   live=y if I==1 else zp
   op=([1<<c|1<<11 for c in (1,2)] if I==1 else [1<<5|1<<(6+c) for c in (1,2)])
  else:
   live=y if I==0 else zp
   op=([1<<(6+2)|1<<c for c in (3,5)] if I==0 else [1<<2|1<<(6+c)for c in (3,5)])
  mu=next(k for k in bit(S[live]) if k//6==live//6)
  if live//6==1 and raw(mu)==raw(z[mu%6]):continue
  if live//6==2 and raw(mu)==raw(z.index(mu%6)):continue
  data[mu]=op
  ctx=[{s:prepsig([(m>>(mo*6))&63 for m in ks])for s,ks in data.items()}for mo in (0,1)]
  C=oneCgate(S,0,z,-sg,zi,ctx[0],999999)[1]
  D=oneCgate(S,1,z,sg,yi,ctx[1],999999)[1]
  if not C or not D:continue
  _,pairs=boards(sh,C,D,False,True)
  for a,b in pairs:ans.append(C[a]+D[b])
 return ans


def sfred(sh):
 S,q,r,z=sh;p=[*range(6),*range(12,18),*range(6,12)];m=[0]*18
 for i in range(18):m[p[i]]=mm(p[k]for k in bit(S[i]))
 return (m,r,q,tuple(z.index(i)for i in range(6)))
def sw(x):
 return (x&63)|((x>>6&63)<<12)|((x>>12&63)<<6)
def hhlocal(i):
 sh=SC[i];ls=Hboards(sh,(1602,1440,153,2070),1)
 return i,np.asarray(ls,dtype=np.int32).reshape((-1,12))
def hhprep(K):
 import multiprocessing as mp
 with mp.get_context('fork').Pool(3)as p: data=dict(p.imap_unordered(hhlocal,K))
 u=np.concatenate([data[k]for k in K]);idx=np.repeat(K,[len(data[k])for k in K]);stat=Counter(map(len,data.values()))
 v=np.hstack((u[:,6:],u[:,:6]));v=sw(v)
 def fp(x):
  out=np.zeros(len(x),np.int64);on=np.array([i.bit_count()for i in range(64)],np.int8)
  for j in range(12):
   # only two wing multiplicities need recording, each dark sees three per side. 24 base3 digits.
   for wing in (0,1):out=3*out+on[(x[:,j]>>(6*wing))&63]
  return out
 h1=fp(u);h2=3**24-1-fp(v);a,ac=np.unique(h1,return_counts=True);b,bc=np.unique(h2,return_counts=True)
 ab,ka,kb=np.intersect1d(a,b,return_indices=True)
 assert len(K)!=841 or (len(idx),len(a),len(b),len(ab),int(ac[ka]@bc[kb]))==(1690978,10123,10123,1056,32868150)
 print('PREP',len(data),len(idx),len(a),len(b),'keys',len(ab),'pairs',int(ac[ka]@bc[kb]),'maxbatch',int(np.max(ac[ka]*bc[kb],initial=0)),flush=True)
 return idx,u,v,h1,h2


def masks_summary(a):
 n=len(a);F=np.zeros((6,n),np.uint64);pc=np.array([i.bit_count()for i in range(1<<18)],np.uint8);k1=k2=0
 for h,k in combinations(range(12),2):
  cap=2-(DARK[h]>>k&1)-(DARK[h]&DARK[k]).bit_count();over=a[:,h]&a[:,k]
  if cap==0:assert not over.any();continue
  if cap==1:
   F[0]|=(over>0).astype(np.uint64)<<k1;k1+=1;continue
  F[1]|=(over>0).astype(np.uint64)<<k2;F[2]|=(pc[over]>=2).astype(np.uint64)<<k2
  for w in range(3):F[3+w]|=((over&(63<<(6*w)))>0).astype(np.uint64)<<k2
  k2+=1
 assert(k1,k2)==(30,34);return F
def rankp(a,p):
 a=a.copy()%p;ne,n,_=a.shape;rank=np.zeros(ne,int);iv=np.array([0]+[pow(i,-1,p)for i in range(1,p)])
 for j in range(n):
  cand=(a[:,:,j]!=0)&(np.arange(n)[None]>=rank[:,None]);inds=np.where(np.any(cand,axis=1))[0]
  if not len(inds):continue
  r=rank[inds];i=np.argmax(cand[inds],axis=1);a[inds,r],a[inds,i]=a[inds,i].copy(),a[inds,r].copy()
  ir=iv[a[inds,r,j]];v=(a[inds,r]*ir[:,None])%p;c=a[inds,:,j].copy();c[np.arange(len(inds)),r]=0
  a[inds]=(a[inds]-c[:,:,None]*v[:,None,:])%p;rank[inds]+=1
 return rank
def hhjoin(idx,u,v,ga,gb,step=100000):
 K=len(idx);f=masks_summary(u);g=masks_summary(v);ai=np.argsort(ga);bi=np.argsort(gb)
 ka,cp=np.unique(ga[ai],return_counts=True);kb,dp=np.unique(gb[bi],return_counts=True);ac=np.r_[0,cp.cumsum()];bc=np.r_[0,dp.cumsum()]
 vals,a,b=np.intersect1d(ka,kb,return_indices=True);xs=[];ys=[];total=0
 for aa,bb in zip(a,b):
  l=ai[ac[aa]:ac[aa+1]];r=bi[bc[bb]:bc[bb+1]]
  for start in range(0,len(l),max(1,step//len(r))):
   sl=l[start:start+max(1,step//len(r))];x=np.repeat(sl,len(r));y=np.tile(r,len(sl));total+=len(x)
   ok=(f[0,x]&g[0,y])|(f[1,x]&g[2,y])|(f[2,x]&g[1,y])
   for w in range(3):ok|=f[3+w,x]&g[3+w,y]
   ok=(ok==0)
   if np.any(ok):xs.append(x[ok]);ys.append(y[ok])
 if not xs:print('JOIN',total,0,flush=True);return np.empty(0,int),np.empty(0,int)
 x=np.concatenate(xs);y=np.concatenate(ys);print('JOIN',total,len(x),flush=True);return x,y


def invp(A,p):
 n=len(A);a=np.hstack([A,np.eye(n,dtype=np.int16)])%p;ix=[];k=0
 for j in range(n):
  rr=np.where(a[k:,j]!=0)[0]
  if not len(rr):continue
  i=k+rr[0];a[[k,i]]=a[[i,k]];a[k]=a[k]*pow(int(a[k,j]),-1,p)%p
  c=a[:,j:j+1].copy();c[k,0]=0;a=(a-c@a[k:k+1])%p;ix.append(j);k+=1
 return a[:,n:],ix
def fullhalf(S,words,p,sel):
 w=words[:,sel]
 a=np.array([[3*int(i==j)-(S[i]>>j&1)for j in range(17)]for i in range(17)],np.int16)
 _,ind=invp(a,p);rest=[h for h in range(17)if h not in ind];q,ri=invp(a[np.ix_(ind,ind)],p);assert len(ri)==len(ind);qi=(a[np.ix_(rest,ind)]@q)%p;cs=[];es=[]
 for k in range(0,len(w),1000):
  # reduce matrix entries after each product. Only reduced residues 0..p-1 enter final products.
  t=w[k:k+1000];u=(((t[:,:,None]>>np.arange(17))&1)-pow(6,-1,p)).astype(np.int16)%p
  v=u[:,:,ind];cost=((v@q%p)@v.transpose(0,2,1))%p;rad=(u[:,:,rest]-v@qi.T)%p
  cs.append(cost.astype(np.uint8));es.append(rad.astype(np.uint8))
 return len(rest),np.concatenate(cs),np.concatenate(es)
def modtest(idx,u,v,sc,x,y,p,bound,sel,verbose=True):
 # All 12 dark sites, or any specified principal subset. Axes 0/1/2 have global totals 2 per dark.
 n=len(sel);aim0=3*np.eye(n,dtype=np.int16)+pow(12,-1,p)*np.ones((n,n),dtype=np.int16)-np.array([[(DARK[i]>>j)&1 for j in sel]for i in sel],np.int16)
 ui=np.unique(x);vi=np.unique(y);xx=np.searchsorted(ui,x);yy=np.searchsorted(vi,y)
 def pack(coords,val,selidx,shapes):
  ids=np.empty(len(coords),np.int8);c=np.empty((len(coords),n,n),np.uint8);e=np.zeros((len(coords),n,8),np.uint8)
  tags=selidx[coords];nmax=0
  for z in np.unique(tags):
   l=np.searchsorted(tags,z);r=np.searchsorted(tags,z,'right');k,mc,me=fullhalf(shapes[z][0],val[coords[l:r]],p,sel);ids[l:r]=k;c[l:r]=mc;e[l:r,:,:k]=me;nmax=max(nmax,k)
  return ids,c,e[:,:,:nmax]
 da,c1,e1=pack(ui,u,idx,SC);db,c2,e2=pack(vi,v,idx,sc)
 hist=Counter();kept=[];f=np.where
 for k,h in product(np.unique(da),np.unique(db)):
  ks=f((da[xx]==k)&(db[yy]==h))[0];dim=int(k)+int(h)
  for z in range(0,len(ks),1536):
   ar=ks[z:z+1536];a,b=xx[ar],yy[ar]
   Q=np.zeros((len(ar),n+dim,n+dim),np.int16)
   Q[:,dim:,dim:]=aim0-c1[a].astype(np.int16)-c2[b].astype(np.int16)
   if dim:
    E=np.concatenate((e1[a,:,:k],e2[b,:,:h]),axis=2)
    Q[:,dim:,:dim]=E;Q[:,:dim,dim:]=E.transpose(0,2,1)
   rk=35-dim+rankp(Q,p);hist.update(map(int,rk))
   sel0=np.where(rk<=bound)[0]
   if len(sel0):kept.append(ar[sel0])
 keep=np.concatenate(kept)if kept else np.empty(0,dtype=int)
 if verbose:print('MOD',p,bound,len(x),hist,'survivors',len(keep),flush=True)
 return x[keep],y[keep],hist

def direct(idx,u,v,sc,x,y,p):
 flat=np.array([[[int(S[i]>>j&1)for j in range(18)]for i in range(18)]for S,*_ in SC],np.int16)
 flat2=np.array([[[int(S[i]>>j&1)for j in range(18)]for i in range(18)]for S,*_ in sc],np.int16)
 AA=np.zeros((51,51),np.int16);AA[:3,:3]=1-np.eye(3,dtype=np.int16)
 for k in range(36):AA[k//6%3,3+k]=AA[3+k,k//6%3]=1
 AA[39:,39:]=np.array([[DARK[i]>>j&1 for j in range(12)]for i in range(12)],np.int16);hist=Counter()
 for j in range(0,len(x),128):
  ix=x[j:j+128];iy=y[j:j+128];z=np.tile(AA,(len(ix),1,1));z[:,3:21,3:21]=flat[idx[ix]];z[:,21:39,21:39]=flat2[idx[iy]]
  for start,word,lv in ((3,u,ix),(21,v,iy)):
   m=(word[lv,:,None]>>np.arange(18))&1;z[:,39:,start:start+18]=m;z[:,start:start+18,39:]=m.transpose(0,2,1)
  H=27*np.eye(51,dtype=np.int16)[None]-9*z+1;hist.update(map(int,rankp(H,p)))
 return hist

if __name__=='__main__':
 import sys
 mt,SC=K18(2);assert (mt,len(SC))==(5046,841)
 pi=(4,3,5,1,0,2);fl=lambda w:mm((k//6)*6+pi[k%6]for k in bit(w));hc=(1602,1440,153,2070)
 assert tuple(fl(hc[i])for i in (1,0,3,2))==(2628,1224,297,531)
 exchange=lambda w:(w>>6)|((w&63)<<6)
 assert tuple(exchange(hc[i])for i in (2,3,0,1))==hc
 # optional --stride N provides an undersampled control, not a proof; --direct independently replays
 # every 51-square matrix (much slower). The default also checks a uniformly spaced direct sample.
 step=int(sys.argv[sys.argv.index('--stride')+1])if '--stride'in sys.argv else 1
 q=hhprep(list(range(0,841,step)));I1,U,V,g1,g2=q;S2=[sfred(s)for s in SC];x,y=hhjoin(*q)
 if not len(x):assert step>1;print('empty control');quit()
 if step==1:assert len(x)==5169066
 stride=1 if '--direct'in sys.argv else max(1,len(x)//512)
 X=x[::stride];Y=y[::stride];Dh=direct(I1,U,V,S2,X,Y,13)
 _a,_b,Sh=modtest(I1,U,V,S2,X,Y,13,44,list(range(12)),False);assert Dh==Sh
 print('DIRECT',len(X),sorted(Dh.items()),flush=True)
 xx,yy,h=modtest(I1,U,V,S2,x,y,13,44,list(range(12)))
 assert not len(xx) and not len(yy)
 if step==1:assert h=={45:2471,46:398331,47:4768264}
 print('PASS: both opposite-component exceptional YZ matches cannot both join two high sites.',flush=True)
