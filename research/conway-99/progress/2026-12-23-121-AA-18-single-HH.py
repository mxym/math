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
     if lim is None or n<=lim:results.append(tuple(sel))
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


def prepsig(x):return [set(m>>h&1 for m in x)for h in range(6)]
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
 _,ind=invp(a,p);rest=[h for h in range(17)if h not in ind];q,chk=invp(a[np.ix_(ind,ind)],p);assert len(chk)==len(ind);qi=(a[np.ix_(rest,ind)]@q)%p;cs=[];es=[]
 for k in range(0,len(w),1000):
  # reduce matrix entries after each product. Only reduced residues 0..p-1 enter final products.
  t=w[k:k+1000];u=(((t[:,:,None]>>np.arange(17))&1)-pow(6,-1,p)).astype(np.int16)%p
  v=u[:,:,ind];cost=((v@q%p)@v.transpose(0,2,1))%p;rad=(u[:,:,rest]-v@qi.T)%p
  cs.append(cost.astype(np.uint8));es.append(rad.astype(np.uint8))
 return len(rest),np.concatenate(cs),np.concatenate(es)
def gboard(sh,side):
 S,q,r,z=sh;raw=lambda x:1 if x%6<3 else -1
 sg=(1 if side==0 else -1)
 Y=([1602]if side==0 else [1416,1440]);Z=([2070]if side==0 else [153,169,281,297])
 ans=[]
 for yi in range(6):
  if raw(yi)!=sg or raw(z[yi])!=-sg:continue
  for zi in range(6):
   if raw(zi)!=-sg or raw(z.index(zi))!=sg or (z[yi]==zi)!=(side==0):continue
   data={yi+6:Y,zi+12:Z};ctx=[{s:prepsig([(m>>(mo*6))&63 for m in opts])for s,opts in data.items()}for mo in (0,1)]
   C=oneCgate(S,0,z,-sg,zi,ctx[0],999999)[1];D=oneCgate(S,1,z,sg,yi,ctx[1],999999)[1]
   if not C or not D:continue
   _,rp=boards(sh,C,D,False,True)
   for a,b in rp:
    x=C[a]+D[b]
    if any(mm(h for h in range(12)if (x[h]>>st)&1)not in opts for st,opts in data.items()):continue
    ans.append(x)
 return np.asarray(ans,dtype=np.int32).reshape((-1,12))

def basis(mat):
 a=mat.copy()%7;n,m=a.shape;k=0;p=[]
 for j in range(m):
  rr=np.where(a[k:,j]!=0)[0]
  if not len(rr):continue
  i=k+rr[0];a[[k,i]]=a[[i,k]];a[k]=a[k]*pow(int(a[k,j]),-1,7)%7
  c=a[:,j:j+1].copy();c[k,0]=0;a=(a-c@a[k:k+1])%7;p.append(j);k+=1
 return p
def verify2(S0,S1,a,b,raw=False):
 hbits=[(i|j<<18)for i,j in zip(a[0]+b[0],a[1]+b[1])]
 for h in range(6):
  for j in range(6,12):
   if (hbits[h]&hbits[j]).bit_count()+(DARK[h]&DARK[j]).bit_count()+(DARK[h]>>j&1)>2:return False
 ww=[sum(1<<t for t,hm in enumerate(hbits)if hm>>k&1)for k in range(36)]
 S=[*S0,*(k<<18 for k in S1)]
 if any((ww[i]&DARK[h]).bit_count()+(S[i]&hbits[h]).bit_count()+(ww[i]>>h&1)>2 for i in range(36)for h in range(12)):return False
 if any((ww[i]&ww[j]).bit_count()+(S[i]&S[j]).bit_count()+(S[i]>>j&1)+int(i//6%3==j//6%3)>2 for i,j in combinations(range(36),2)):return False
 # direct GF7 principal rank on the entire 51 known sites, not relying on generalized Schur after pruning.
 h=[sum(1<<j for j in range(3)if i!=j)|sum(1<<(3+j)for j in range(36)if j//6%3==i)for i in range(3)]
 h +=[(1<<(i//6%3))|(S[i]<<3)|(ww[i]<<39)for i in range(36)]
 h +=[(hbits[i]<<3)|(DARK[i]<<39) for i in range(12)]
 a=np.array([[3*int(i==j)+4-(h[i]>>j&1)for j in range(51)]for i in range(51)],np.int16)
 return len(basis(a))

def hcode(x):
 out=np.zeros(len(x),np.int64);on=np.array([i.bit_count()for i in range(64)],np.int8)
 for j in range(12):
  for wing in (0,1):out=3*out+on[(x[:,j]>>(6*wing))&63]
 return out
def blk(sides):
 a,ac=np.unique(sides,return_counts=True);iv=np.argsort(sides);lo=0;dc={}
 for k,c in zip(a,ac):dc[int(k)]=iv[lo:lo+c];lo+=c
 return dc
def hget(i):
 u=gboard(SC[i],SIDE);return i,u
def packall(words,idx,p,sel):
 n=len(sel);n0=len(words);cd=np.empty((n0,n,n),np.uint8);dv=np.empty(n0,np.uint8);ee=np.zeros((n0,n,4),np.uint8)
 for i in np.unique(idx):
  l=np.searchsorted(idx,i);r=np.searchsorted(idx,i,'right');d,c,e=fullhalf(SC[i][0],words[l:r],p,sel);cd[l:r]=c;dv[l:r]=d;ee[l:r,:,:d]=e
 return cd,dv,ee
def packside(u,idx):
 return [packall(u,idx,7,k)for k in (list(range(5)),list(range(6,11)))]
def passp(x,y,al,br,sel,nn):
 p=7;n=len(sel);c1,d1,e1=al;c2,d2,e2=br; T=3*np.eye(n,dtype=np.int16)+3-np.array([[(DARK[i]>>j)&1 for j in sel]for i in sel],np.int16)
 xs=[];ys=[];pairs=d1[x]*8+d2[y]
 for z in np.unique(pairs):
  k,h=divmod(int(z),8);d=k+h;m=np.where(pairs==z)[0]
  for t in range(0,len(m),3072):
   ids=m[t:t+3072];a,b=x[ids],y[ids];A=np.zeros((len(ids),n+d,n+d),np.int16);A[:,d:,d:]=T-c1[a].astype(np.int16)-c2[b].astype(np.int16)
   if d:
    v=np.concatenate((e1[a,:,:k],e2[b,:,:h]),axis=2);A[:,d:,:d]=v;A[:,:d,d:]=v.transpose(0,2,1)
   rank=35-d+rankp(A,7);ok=rank<=nn
   if ok.any():xs.append(a[ok]);ys.append(b[ok])
 if not xs:return np.empty(0,int),np.empty(0,int)
 return np.concatenate(xs),np.concatenate(ys)
def hsright(j):
 u0=LEFT;f=FEAT;idx=idxL;lc=LEFTC;S=SC[j];v=gboard(S,1)
 if not len(v):return j,(0,)*8,{},[]
 g2=3**24-1-hcode(v);v=v[np.isin(g2,LEFTKEY)];g2=3**24-1-hcode(v)
 ks,count=np.unique(g2,return_counts=True);ordr=np.argsort(g2);pt=np.r_[0,count.cumsum()];g=masks_summary(v);bd=packside(v,np.full(len(v),j));res=np.zeros(8,np.int64);res[0]=len(v);cnt=Counter();live=[]
 for tag,kk in enumerate(ks):
  l=lc[int(kk)];r=ordr[pt[tag]:pt[tag+1]]
  for k in range(0,len(l),max(1,60000//len(r))):
   a=l[k:k+max(1,60000//len(r))];x=np.repeat(a,len(r));y=np.tile(r,len(a));res[1]+=len(x)
   ok=(f[0,x]&g[0,y])|(f[1,x]&g[2,y])|(f[2,x]&g[1,y])
   for w in range(3):ok|=f[3+w,x]&g[3+w,y]
   ids=ok==0;x,y=x[ids],y[ids];res[2]+=len(x)
   if not len(x):continue
   x,y=passp(x,y,LCOST[0],bd[0],list(range(5)),38);res[3]+=len(x)
   if not len(x):continue
   x,y=passp(x,y,LCOST[1],bd[1],list(range(6,11)),38);res[4]+=len(x)
   if not len(x):continue
   for i0,j0 in zip(x,y):
    S0=SC[idx[i0]][0];D0=tuple(map(int,u0[i0]));D1=tuple(map(int,v[j0]));W=(D0[:6],D1[:6]);Q=(D0[6:],D1[6:]);rk=verify2(S0,S[0],W,Q)
    if rk:cnt[rk]+=1;res[5]+=1
    if rk and rk<=38:res[6]+=1;live.append((int(idx[i0]),j,D0,D1))
 return j,tuple(map(int,res)),cnt,live[:2]

def single_high_orbits():
 # Numerical *masks*, not multiplicities; these also follow directly from allowedNear.
 allowed=allowedNear();bak=[]
 for name,sign in [('y',1),('y',-1),('z',1),('z',-1)]:
  bak.append(sorted({v for ty,i,j,v in allowed if ty==name and (i if name=='y'else j)==sign and i!=j and v.bit_count()==4}))
 assert [set(t)for t in bak]==[set(u)for u in ([1602,2626,1604,2628],[1224,1416,1248,1440],[153,169,281,297],[531,534,2067,2070])]
 def okay(hp):
  A=[0]*19
  def edge(i,j):A[i]|=1<<j;A[j]|=1<<i
  for i,j in combinations(range(3),2):edge(i,j)
  for i,j in combinations(range(12),2):
   if DARK[i]>>j&1:edge(i+3,j+3)
  for i,m in enumerate(hp):
   edge(15+i,1+i//2)
   for k in bit(m):edge(15+i,3+k)
  edge(15,18)
  return all((A[i]&A[j]).bit_count()+(A[i]>>j&1)<=2 for i,j in combinations(range(19),2))
 good={h for h in product(*bak)if okay(h)}
 def tr(m):return mm([4,3,5,1,0,2][u%6]+(0 if u>=6 else 6)for u in bit(m))
 small={min(h,tuple(tr(m)for m in reversed(h)))for h in good}
 assert len(good)==16 and all(tuple(tr(m)for m in reversed(h))in good for h in good)
 assert small=={(1602,y,z,2070)for y in(1416,1440)for z in (153,169,281,297)}

if __name__=='__main__':
 single_high_orbits()
 import multiprocessing as mp,sys,time
 SC=K18(2)[1];assert len(SC)==841;SIDE=0
 stride=int(sys.argv[1])if len(sys.argv)>1 else 1;rr=int(sys.argv[2])if len(sys.argv)>2 else stride
 ls=list(range(0,841,stride));rs=list(range(0,841,rr));tm=time.time()
 with mp.get_context('fork').Pool(3)as p: dic=dict(p.imap_unordered(hget,ls))
 LEFT=np.concatenate([dic[k]for k in ls]);idxL=np.repeat(ls,[len(dic[k])for k in ls]);del dic
 print('left ready',len(ls),len(LEFT),int(time.time()-tm),flush=True)
 FEAT=masks_summary(LEFT);g1=hcode(LEFT);LEFTC=blk(g1);LEFTKEY=np.array(list(LEFTC),np.int64);LCOST=packside(LEFT,idxL);print('index ready',len(LEFTC),int(time.time()-tm),flush=True)
 res=Counter();rz=Counter();live=[]
 with mp.get_context('fork').Pool(3)as p:
  for k,(j,r,hs,sv) in enumerate(p.imap_unordered(hsright,rs),1):
   res.update(dict(enumerate(r)));rz.update(hs);live+=sv
   if k%50==0 or k<=2:print('step',k,j,res,rz,'live',len(live),int(time.time()-tm),flush=True)
 print('RESULT',len(ls),len(rs),res,rz,live[:3],int(time.time()-tm),flush=True)

 if stride==rr==1:
  assert len(LEFT)==3504492 and len(LEFTC)==13721
  assert [res[k]for k in range(8)]==[1822026,706676750,80353440,239426,718,718,0,0]
  assert rz=={43:2,44:116,45:600}and not live
  print('PASS. At most zero exceptional high-to-high matching edges on a rank<=38 balanced double-eighteen hull, combining the public two-edge exclusion.',flush=True)
