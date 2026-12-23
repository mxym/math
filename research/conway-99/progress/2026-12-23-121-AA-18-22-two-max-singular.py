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
   if (q,r,z)==min(cod(pp,f)for pp in PP for f in range(2)):sc.append((S,q,r,z))
 return mt,sc
def oneC(S,mode,z,hraw,lim=None):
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
  if raw(hi)!=hraw:continue
  ps=[]
  for i in range(6):
   ma=[a for a in range(6)if dsig[a]==-raw(i)]
   if i not in mism:ps.append([0])
   elif i==hi:
    odd=0 if raw(i)>0 else 4;ant=zzz(odd)
    ps.append([1<<odd|1<<ant|1<<a for a in ma if a!=ant])
   else:ps.append([1<<a for a in ma])
  for qq in product(*ps):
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
 return n,results


import numpy as np
def inv7(B):
 n=B.shape[0];a=np.hstack([B,np.eye(n,dtype=int)])%7
 for j in range(n):
  rr=np.where(a[j:,j]!=0)[0]
  if not len(rr):return None
  i=j+rr[0];a[[j,i]]=a[[i,j]];a[j]=(a[j]*pow(int(a[j,j]),-1,7))%7
  c=a[:,j:j+1].copy();c[j,0]=0;a=(a-c@a[j:j+1])%7
 return a[:,n:]
def rankbatch(a):
 a=a.copy()%7;ne,n,_=a.shape;rank=np.zeros(ne,int);uid=np.arange(ne)
 for j in range(n):
  cand=(a[:,:,j]!=0)&(np.arange(n)[None]>=rank[:,None]);inds=np.where(np.any(cand,axis=1))[0]
  if not len(inds):continue
  r=rank[inds];i=np.argmax(cand[inds],axis=1);a[inds,r],a[inds,i]=a[inds,i].copy(),a[inds,r].copy()
  ir=np.array([0,1,4,5,2,3,6],int)[a[inds,r,j]];v=a[inds,r]*ir[:,None];c=a[inds,:,j].copy();c[np.arange(len(inds)),r]=0
  a[inds]=(a[inds]-c[:,:,None]*v[:,None,:])%7;rank[inds]+=1
 return rank
def basis(mat):
 a=mat.copy()%7;n,m=a.shape;k=0;p=[]
 for j in range(m):
  rr=np.where(a[k:,j]!=0)[0]
  if not len(rr):continue
  i=k+rr[0];a[[k,i]]=a[[i,k]];a[k]=a[k]*pow(int(a[k,j]),-1,7)%7
  c=a[:,j:j+1].copy();c[k,0]=0;a=(a-c@a[k:k+1])%7;p.append(j);k+=1
 return p
def shape(sig):
 S=sig[0];a=np.array([[3*int(i==j)-(S[i]>>j&1) for j in range(17)]for i in range(17)],np.int16)
 p=basis(a);o=[k for k in range(17)if k not in p];li=inv7(a[np.ix_(p,p)]).astype(np.int16)
 return p,o,li,a[np.ix_(o,p)]@li%7
def halfm(inf,u,flip=False):
 p,o,q,qq=inf;u=np.asarray(u,np.int32);m=((u[:,:,None]>>np.arange(18,dtype=np.int32)[None,None,:])&1).astype(np.int16);v=m[:,:,:-1]+1
 c=((v[:,:,p]@q)@v[:,:,p].transpose(0,2,1))%7
 e=(v[:,:,o]-v[:,:,p]@qq.T)%7
 gr=m.reshape(-1,6,3,6).sum(axis=3).astype(np.int8)
 # encode group tuple as single 29-bit integer, base3, for 6x3 flattened counts
 code=gr.reshape(-1,18)@(3**np.arange(18,dtype=np.int32));return u,c.astype(np.int8),e.astype(np.int8),code
def match6(a,b):
 # physical dark-cycle coordinates both in 0..5 (same adjacency for D)
 u,x,rx,g1=a;v,y,ry,g2=b
 ix=defaultdict(list);iy=defaultdict(list)
 for i,g in enumerate(g1):ix[int(g)].append(i)
 for i,g in enumerate(g2):iy[int(3**18-1-g)].append(i)
 tar=np.array([[(-1 if i==j else 3-(DARK[i]>>j&1))for j in range(5)]for i in range(5)],np.int8);s=rx.shape[2]+ry.shape[2]
 bound=3+s
 cand=[]
 for k,l1 in ix.items():
  l2=iy.get(k)
  if l2:
   ia,ib=np.repeat(l1,len(l2)),np.tile(l2,len(l1));cand.extend(zip(ia,ib))
 if not cand:return []
 cand=np.array(cand);lst=[]
 for ii in range(0,len(cand),8000):
  sub=cand[ii:ii+8000];ia,ib=sub.T;aux=np.zeros((len(ia),s+5,s+5),np.int16)
  aux[:,s:,s:]=tar-x[ia,:5,:5]-y[ib,:5,:5]
  rr=np.concatenate((rx[ia,:5],ry[ib,:5]),axis=2)
  aux[:,s:,:s]=rr;aux[:,:s,s:]=rr.transpose(0,2,1)
  rank=rankbatch(aux);lst.extend(sub[rank<=bound].tolist())
 return [(tuple(map(int,u[i])),tuple(map(int,v[j])))for i,j in lst]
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
def prepone(i):
 sh=SC[i];T={};q=shape(sh);pi=(4,3,5,1,0,2)
 for mo,g in product(range(2),(-1,1)):
  S,_,_,z=sh;u=oneC(S,mo,z,g,9999999)[1];T[mo,g,False]=halfm(q,u)
  v=[tuple(x[k]for k in pi)for x in u];T[mo,-g,True]=halfm(q,v)
 return T
def stageone(i):return (i,prepone(i))
def nearpass(ww,sh,fl):
 R=tables(sh,fl);good=allowedNear()
 return all((*k,m)in good for k,m in zip(R,ww))
def cardpair(params):
 i,j,fl=params;u0,u1=DATA[i],DATA[j];ls=[]
 for mo in range(2):
  a=[]
  for g in (-1,1):a.extend(match6(u0[mo,g,False],u1[mo,-g,fl]))
  ls.append(a)
 # each listed two-component one-mark solution is assigned a numpy uint16 signature for cross-mark common-neighbor tests.
 A=np.array(ls[0],dtype=np.int32).reshape((-1,2,6));B=np.array(ls[1],dtype=np.int32).reshape((-1,2,6))
 if not len(A)or not len(B):return (params,list(map(len,ls)),0,0,{})
 # Expand six dark parent words into a one-mark dark-neighbor mask for each of the 36 near sites.
 def words(x):return np.sum((((x[:,:,:,None]>>np.arange(18))&1)<<np.arange(6)[None,None,:,None]),axis=2).reshape(-1,36).astype(np.int16)
 U=words(A);V=words(B)
 near=tables(SC[i],False)+tables(SC[j],fl);good=allowedNear()
 ao=np.zeros((len(set(near)),4096),bool);idx={c:k for k,c in enumerate(sorted(set(near)))}
 for (ty,s,t,m) in good:
  if (ty,s,t) in idx:ao[idx[ty,s,t],m]=1
 count=0;npass=0;rks=Counter()
 # each pair test direct physical old 791 zero-face masks, no assumption about F contacts of its high mates.
 for pos,u in enumerate(U):
  yes=np.ones(len(V),bool)
  for col in range(36):
   yes &=ao[idx[near[col]],u[col]+64*V[:,col]]
   if not yes.any():break
  for b in np.nonzero(yes)[0]:
   count+=1;t=verify2(SC[i][0],SC[j][0],ls[0][pos],ls[1][b]);
   if t:npass+=1;rks[int(t)]+=1
 return(params,list(map(len,ls)),count,npass,dict(rks))

if __name__=='__main__':
 import multiprocessing as mp,time,sys
 SC=K18(2)[1];sing=[k for k,v in enumerate(SC)if len(shape(v)[1])==2];assert sing==[4,8,17,19,20,23,40,47,61,62,65,69,103,104,177,261,274,286,316]
 ii=int(sys.argv[1])if len(sys.argv)>1 else 0;nn=int(sys.argv[2])if len(sys.argv)>2 else 1;work=[(i,j,fl)for i,j in I.combinations_with_replacement(sing,2)for fl in (False,True)][ii::nn];t=time.time()
 with mp.get_context('fork').Pool(3) as p:DATA=dict(p.imap_unordered(stageone,sorted({k for i,j,fl in work for k in [i,j]})))
 print('PREP',len(DATA),int(time.time()-t),flush=True);acc=Counter();nr=Counter();n0=0;worst=[]
 with mp.get_context('fork').Pool(3) as p:
  for k,(pa,individual,passed,npass,ranks)in enumerate(p.imap_unordered(cardpair,work),1):
   nr.update(ranks);acc.update(dict(cases=1,C=individual[0],D=individual[1],joint=individual[0]*individual[1],near=passed,final=npass))
   if any(r<=38 for r in ranks):worst.append((pa,ranks))
   if k%20==0 or k<=3:print('progress',k,pa,acc,nr,'live',len(worst),int(time.time()-t),flush=True)
 print('RESULT',ii,nn,acc,nr,worst,flush=True)

 assert not worst
 if nn==1:assert acc==dict(cases=380,C=53508,D=53508,joint=7419989,near=500821,final=39) and nr=={43:5,44:17,45:17}
