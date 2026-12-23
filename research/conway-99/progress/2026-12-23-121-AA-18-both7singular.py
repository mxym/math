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
 _,ind=invp(a,p);rest=[h for h in range(17)if h not in ind];q,full=invp(a[np.ix_(ind,ind)],p);assert len(full)==len(ind);qi=(a[np.ix_(rest,ind)]@q)%p;cs=[];es=[]
 for k in range(0,len(w),1000):
  # reduce matrix entries after each product. Only reduced residues 0..p-1 enter final products.
  t=w[k:k+1000];u=(((t[:,:,None]>>np.arange(17))&1)-pow(6,-1,p)).astype(np.int16)%p
  v=u[:,:,ind];cost=((v@q%p)@v.transpose(0,2,1))%p;rad=(u[:,:,rest]-v@qi.T)%p
  cs.append(cost.astype(np.uint8));es.append(rad.astype(np.uint8))
 return len(rest),np.concatenate(cs),np.concatenate(es)


JS="\nconst fs=require('fs'); const raw=fs.readFileSync(0);let pos=0;\nfunction i32(n){const a=new Int32Array(raw.buffer,raw.byteOffset+pos,n);pos+=4*n;return a}\nfunction u8(n){const a=new Uint8Array(raw.buffer,raw.byteOffset+pos,n);pos+=n;return a}\nlet [n,sh]=i32(2);const starts=i32(sh+1),fr=i32(sh),wr=i32(sh),g=i32(n),h=i32(n),S=i32(18*sh);\nconst nullity=i32(sh); const rad1=u8(10*n),rad2=u8(10*n);const q1=u8(15*n),q2=u8(15*n),N0=u8(18*n),N1=u8(18*n),N2=u8(18*n),N3=u8(18*n),allow=u8(18*sh*4096);\nif(raw.length!=pos)throw Error('input length '+raw.length+' '+pos);\nconst M=3**12, cnt=new Int32Array(M+1),si=new Int16Array(n);\nfor(let i=0;i<n;i++)++cnt[h[i]+1];\nfor(let k=0;k<M;k++)cnt[k+1]+=cnt[k];\nconst cc=new Int32Array(cnt),orig=new Int32Array(n),v=new Uint8Array(15*n);\nfor(let k=0;k<sh;k++)for(let i=starts[k];i<starts[k+1];i++){\n si[i]=k;let r=cc[h[i]]++;orig[r]=i;for(let t=0;t<15;t++)v[15*r+t]=q2[15*i+t];\n}\nconst V=new Int16Array(25);\nfunction r3(a,b,c,d,e,f,x,y,z,g,p,q,r,h,k){const m=V;\n m.set([a,b,c,x,p,b,d,e,y,q,c,e,f,z,r,x,y,z,g,h,p,q,r,h,k]);\n let w=0;\n for(let j=0;j<5;j++){\n  let z=w;while(z<5&&m[5*z+j]%7==0)z++;\n  if(z==5)continue;\n  if(w==3)return false;\n  if(z!=w)for(let t=j;t<5;t++){let u=m[5*z+t];m[5*z+t]=m[5*w+t];m[5*w+t]=u;}\n  const p=m[5*w+j];\n  for(let l=w+1;l<5;l++){const u=m[5*l+j];if(u%7)for(let t=j+1;t<5;t++)m[5*l+t]=(m[5*l+t]*p-m[5*w+t]*u)%7;}\n  w++;\n }\n return true;\n}\n\nconst order=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2],[0,3],[1,3],[2,3],[3,3],[0,4],[1,4],[2,4],[3,4],[4,4]];\nlet I=[];for(let x=0;x<7;x++)I[x]=[0,1,4,5,2,3,6][x];function mod(x){return (x%7+7)%7}\nfunction echelon(E){\n let a=E.map(x=>x.slice()),p=[],m=0;\n for(let j=0;j<5;j++){let z=m;while(z<a.length&&!a[z][j])z++;if(z==a.length)continue;[a[z],a[m]]=[a[m],a[z]];\n  let u=I[a[m][j]];for(let k=j;k<5;k++)a[m][k]=mod(a[m][k]*u);\n  for(let z=0;z<a.length;z++)if(z!=m&&a[z][j]){let u=a[z][j];for(let k=j;k<5;k++)a[z][k]=mod(a[z][k]-u*a[m][k]);}\n  ++m;p.push(j);\n } a.length=m;return [a,p];\n}\nlet ev=[],h0=new Map(),h1=new Map(),E0=new Int32Array(n),E1=new Int32Array(n);\nfunction reg(v,off,d){\n let A=0,B=0;for(let h=0;h<5;h++){A=7*A+v[off+2*h];B=7*B+v[off+2*h+1];}let rawId=16807*A+B;\n let z=h0.get(rawId);if(z!==undefined)return z;\n const aa=[];for(let j=0;j<d;j++){let b=[];for(let t=0;t<5;t++)b.push(v[off+2*t+j]);aa.push(b);}\n let [ar,p]=echelon(aa),key=ar.flat().join('');z=h1.get(key);if(z===undefined){z=ev.length;ev.push(ar);h1.set(key,z);}\n h0.set(rawId,z);return z;\n}\nfor(let i=0;i<n;i++){E0[i]=reg(rad1,10*i,nullity[si[i]]);E1[i]=reg(rad2,10*i,nullity[si[i]]);}\n\nconst pa=[],tr=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)pa.push([i,j]);\nconst pairidx=Array.from({length:5},()=>new Int8Array(5));for(let h=0;h<10;h++)pairidx[pa[h][0]][pa[h][1]]=h;\nfor(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++)tr.push([i,j,k,pairidx[j][k],pairidx[i][k],pairidx[i][j]]);\nconst esc=282475249,PC=[],ker=new Map(),pf=new Int8Array(10),EV=[],lineid=new Int16Array(ev.length).fill(-1);let nline=0;\nfunction normkey(a,r){\n let n=r==1?5:r==0?0:10;\n let pivot=0;for(let i=0;i<n;i++){const z=mod(a[i]);if(z){pivot=I[z];break;}}if(!pivot&&r)return -1;\n let z=r*esc;for(let i=0,h=1;i<n;i++,h*=7)z+=h*mod(a[i]*pivot);return z;\n}\nfunction addprice(key,l,r){\n let id=ker.get(key);if(id!==undefined)return id;\n const [a,p]=echelon([...ev[l],...ev[r]]),m=p.length,V=[];\n for(let j=0;j<5;j++)if(!p.includes(j)){let v=[0,0,0,0,0];v[j]=1;for(let h=0;h<m;h++)v[p[h]]=mod(-a[h][j]);V.push(v);}\n let n0=V.length;const mat=new Int8Array(n0*(n0+1)/2*15);let mm=0;\n for(let i=0;i<n0;i++)for(let j=i;j<n0;j++)for(let [r,s]of order)mat[mm++]=mod(V[i][r]*V[j][s]+(r==s?0:V[i][s]*V[j][r]));\n id=PC.length;ker.set(key,id);PC.push({n:n0,K:mat});return id;\n}\nfor(let h=0;h<ev.length;h++){\n const a=ev[h],r=a.length,u=new Int8Array(r==2?10:5);\n if(r==1){u.set(a[0]);lineid[h]=nline++;}\n if(r==2)for(let i=0;i<10;i++){let [j,k]=pa[i];u[i]=mod(a[0][j]*a[1][k]-a[0][k]*a[1][j]);}\n let key=normkey(u,r);if(key<0)throw Error('degenerate key');\n EV.push({u:u,key:key,dim:r,own:-1});\n}\nfor(let h=0;h<ev.length;h++)EV[h].own=addprice(EV[h].key,h,h);\nconst PT=new Int32Array(nline*(nline+1)/2),cap=1<<20,cL=new Int32Array(cap),cR=new Int32Array(cap),cV=new Int32Array(cap);\nfunction price(l,r){\n let A=EV[l],B=EV[r];if(A.dim<B.dim){let c=A;A=B;B=c;let t=l;l=r;r=t;}\n if(B.dim==0||l==r)return A.own;\n if(A.dim==1){\n  let a=lineid[l],b=lineid[r],id=a>=b?a*(a+1)/2+b:b*(b+1)/2+a,res=PT[id];\n  if(res)return res-1;\n  let x=A.u,y=B.u;for(let i=0;i<10;i++){let p=pa[i];pf[i]=x[p[0]]*y[p[1]]-x[p[1]]*y[p[0]];}\n  let key=normkey(pf,2);if(key<0)throw Error('two projective lines coincide');\n  res=addprice(key,l,r);PT[id]=res+1;return res;\n }\n let cache=(Math.imul(l,73856093)^Math.imul(r,19349663))&(cap-1);\n if(cV[cache]&&cL[cache]==l&&cR[cache]==r)return cV[cache]-1;\n let x=A.u,y=B.u;if(B.dim!=1)throw Error('uncached plane-plane');\n for(let i=0;i<10;i++){let p=tr[i];pf[i]=y[p[0]]*x[p[3]]-y[p[1]]*x[p[4]]+y[p[2]]*x[p[5]];}\n let key=normkey(pf,3),res=key<0?A.own:addprice(key,l,r);\n cL[cache]=l;cR[cache]=r;cV[cache]=res+1;return res;\n}\nlet F1=new Int16Array(25),W1=new Int16Array(15);\nfunction testP(a,b,k,D){const d=D+3-2*(5-k.n),m=k.n;if(d<0)return false;if(d>=m)return true;\n for(let l=0;l<15;l++)W1[l]=q1[a+l]-v[b+l];\n let pi=0;for(let i=0;i<m;i++)for(let j=i;j<m;j++){const c=k.K,t=15*pi++;let z=0;for(let l=0;l<15;l++)z+=W1[l]*c[t+l];z=mod(z);if(d==0&&z)return false;F1[5*i+j]=z;F1[5*j+i]=z;}\n if(d==0)return true;\n if(m==3){let a=F1[0],b=F1[1],c=F1[2],x=F1[6],y=F1[7],z=F1[12];\n  if(d==2)return (a*(x*z-y*y)+b*(c*y-b*z)+c*(b*y-c*x))%7==0;\n  if(a)return (a*x-b*b)%7==0&&(a*y-b*c)%7==0&&(a*z-c*c)%7==0;\n  return !b&&!c&&(x*z-y*y)%7==0;\n }let r=0;\n for(let j=0;j<m;j++){let z=r;while(z<m&&!F1[5*z+j])z++;if(z==m)continue;if(r==d)return false;\n  if(r!=z)for(let t=j;t<m;t++){let v=F1[5*z+t];F1[5*z+t]=F1[5*r+t];F1[5*r+t]=v;}\n  let v=I[F1[5*r+j]];for(let i=r+1;i<m;i++){let z=F1[5*i+j]*v%7;if(!z)continue;for(let t=j+1;t<m;t++)F1[5*i+t]=mod(F1[5*i+t]-F1[5*r+t]*z);}\n  r++;\n }return true;\n}\n\nfunction directyes(i,j,d0,d1){\n let n=5+d0+d1,a=new Int16Array(n*n);\n for(let h=0;h<15;h++){let [u,v]=order[h];a[n*u+v]=a[n*v+u]=mod(q1[15*i+h]-q2[15*j+h]);}\n for(let k=0;k<5;k++){for(let t=0;t<d0;t++)a[n*k+5+t]=a[n*(5+t)+k]=rad1[10*i+2*k+t];for(let t=0;t<d1;t++)a[n*k+5+d0+t]=a[n*(5+d0+t)+k]=rad2[10*j+2*k+t];}\n let r=0;for(let j=0;j<n;j++){let z=r;while(z<n&&!a[n*z+j])z++;if(z==n)continue;if(r==3+d0+d1)return false;\n if(z!=r)for(let h=j;h<n;h++){let c=a[n*z+h];a[n*z+h]=a[n*r+h];a[n*r+h]=c;}\n let u=I[a[n*r+j]];for(let z=r+1;z<n;z++){let k=a[n*z+j]*u%7;if(k)for(let h=j+1;h<n;h++)a[n*z+h]=mod(a[n*z+h]-a[n*r+h]*k);}\n r++;}return true;\n}\n\nconst T=[],rawCt=[0,0,0,0];\nfor(let h0=0;h0<sh;h0++){\n let es=Array.from({length:sh},()=>[]);\n for(let i=starts[h0];i<starts[h0+1];i++){\n const k=g[i],lo=cnt[k],hi=cnt[k+1],A=E0[i],d0=nullity[h0];\n for(let j=lo;j<hi;j++){const jb=orig[j],d1=nullity[si[jb]];if(d0==2&&d1==2)continue; // independent earlier 380-case verified theorem\n  rawCt[0]++;const b=E1[jb],p=price(A,b),dim=d0+d1;const ok=testP(15*i,15*j,PC[p],dim);if(((Math.imul(i,3011)+Math.imul(jb,4099))&2047)==0){rawCt[1]++;if(directyes(i,jb,d0,d1)!=ok)throw Error('quotient rank mismatch');}if(!ok)continue;\n  es[si[jb]].push(i,jb);rawCt[3]++;\n }}\n T.push(es.map(a=>Int32Array.from(a)));\n if(h0%5==0)console.error('Csing',h0,sh,rawCt.join(','),ev.length,PC.length);\n}\nif(sh==135 && rawCt.join(',')!='299647008,146455,0,932618')throw Error('whole singular C totals');console.error('C FINISHED',sh,rawCt.join(','));\nfunction sign(i){return i%6<3?1:-1}const dark=Array.from({length:12},(_,i)=>{let v=0;for(let j=0;j<12;j++)if(((i/6|0)==(j/6|0)&&sign(i)!=sign(j)&&i%3!=j%3)||((i%6==0||i%6==4)&&Math.abs(i-j)==6))v|=1<<j;return v;});\n\nlet near=0,unf=0,physical=0;let result=[];\nfunction allowed(x,y,w,shape,u,v){let offset=4096*18*shape;\n for(let t=0;t<18;t++)if(!allow[offset+4096*t+u[18*x+t]+64*v[18*y+t]])return false;return true;}\n\nfunction localOK(x,s,shape,U,V,ret){let offset=4096*18*shape;\n const m=new Int32Array(18);\n for(let t=0;t<18;t++){let z=U[18*x+t]+64*V[18*s+t];if(!allow[offset+4096*t+z])return false;m[t]=z;}\n let hct=new Uint8Array(144);\n for(let t=0;t<18;t++){let g=S[18*shape+t],w=m[t],hm=w&63,hd=w>>6;\n  for(let v=hm;v;v&=v-1)for(let z=hd;z;z&=z-1){\n   let k=31-Math.clz32(v&-v),h=37-Math.clz32(z&-z);if(++hct[12*k+h]+((dark[k]>>h)&1)+pc(dark[k]&dark[h])>2)return false;\n  }\n  for(let j=t+1;j<18;j++)if((hm&m[j])&&(hd&(m[j]>>6))&&pc(g&S[18*shape+j])+((g>>j)&1)+((t/6|0)==(j/6|0))>=1)return false;\n  for(const z of [0,4]){\n   const h1=(m[t]>>(z+6))&1,h2=(m[t]>>z)&1;\n   if(!h1&&!h2)continue;\n   let a0=h2+pc((dark[z]&63)&hm),b0=h1+pc((dark[z+6]>>6)&hd);\n   for(let v=g;v;v&=v-1){let vv=m[31-Math.clz32(v&-v)];a0+=(vv>>z)&1;b0+=(vv>>(z+6))&1;}\n   if((h1&&a0>=2)||(h2&&b0>=2))return false;\n  }\n }\n return true;\n}\nfor(let i=0;i<sh;i++){\n const n0=starts[i+1]-starts[i];\n const leftcache=[wr[i],fr[wr[i]]].map(z=>new Uint8Array(n0*(starts[z+1]-starts[z])));\n for(let j=0;j<sh;j++){let a=T[i][j],jright=fr[j];\n for(let rev=0;rev<=1;rev++){\n const ds0=rev?fr[wr[i]]:wr[i],nd=starts[ds0+1]-starts[ds0],ca=leftcache[rev];\n const d= !rev ? T[wr[i]][fr[wr[jright]]] : T[wr[jright]][fr[wr[i]]];\n let lx=-1,ls=[],L=rev?N3:N2,R=rev?N2:N3;\n for(let k=0;k<a.length;k+=2){let x=a[k],y=a[k+1];unf+=d.length/2;\n  if(x!=lx){ls=[];lx=x;let off=(x-starts[i])*nd-starts[ds0];\n   for(let h=0;h<d.length;h+=2){let s=d[h+rev],ix=off+s,v=ca[ix];if(v==0){v=localOK(x,s,i,N0,L)?2:1;ca[ix]=v;}if(v==2)ls.push(h);}\n  }\n  for(let r=0;r<ls.length;r++){let h=ls[r],s=d[h+rev],t=d[h+1-rev];\n   if(!localOK(y,t,jright,N1,R))continue;\n   near++;\n   const mask=new Int32Array(36);for(let h=0;h<18;h++){mask[h]=N0[18*x+h]+64*L[18*s+h];mask[18+h]=N1[18*y+h]+64*R[18*t+h];}\n   if(!sieve(mask,i,jright))continue;\n   physical++;result.push([i,jright,x,y,s,t,rev]);\n  }\n }}}\n if(i%25==0)console.error('both',i,sh,unf,near,physical);\n}\nfunction pc(t){t=t-((t>>>1)&0x55555555);t=(t&0x33333333)+((t>>>2)&0x33333333);return (((t+(t>>>4))&0x0f0f0f0f)*0x01010101)>>>24;}\nfunction sieve(w,a,b){ // dark is initialized before use by moving declaration in invocation.\n const H=new Uint8Array(144);\n for(let i=0;i<36;i++){\n let ii=i%18,tt=i-ii,ss=S[18*(i<18?a:b)+ii];\n for(let j=ii+1;j<18;j++)if(pc(w[i]&w[tt+j])+pc(ss&S[18*(i<18?a:b)+j])+((ss>>j)&1)+((ii/6|0)==(j/6|0))>2)return false;\n if(i<18)for(let j=18;j<36;j++)if(pc(w[i]&w[j])+((ii/6|0)==((j-18)/6|0))>2)return false;\n for(let h=0;h<12;h++){\n let u=pc(w[i]&dark[h])+((w[i]>>h)&1);\n for(let v=ss;v;v&=v-1){let z=31-Math.clz32(v&-v);u+=(w[tt+z]>>h)&1;}if(u>2)return false;\n if(w[i]>>h&1)for(let k=h+1;k<12;k++)if(w[i]>>k&1)if(++H[12*h+k]+pc(dark[h]&dark[k])+((dark[h]>>k)&1)>2)return false;\n }}return true;\n}\nif(sh==135&&(unf!=100091288||near!=14276||physical!=743))throw Error('whole singular join totals');console.error('JOINED',unf,near,physical);\nlet rows=new Int32Array(7*result.length);for(let j=0;j<result.length;j++)rows.set(result[j],7*j);\nprocess.stdout.write(Buffer.from(rows.buffer));\n"

def regeo(H):
 srepr={tuple(sh[0]):k for k,sh in enumerate(H)}

 js=[];ps=[]
 for sh in H:
  S=sh[0];j=[];ps0=[]
  for fl,sw in ((0,0),(1,0),(0,1),(1,1)):
   for pm in permutations(range(3)):
    pp=[( (([0,2,1]if sw else [0,1,2])[k//6])*6 + pm[k%3]+3*((k%6//3)^fl) )for k in range(18)]
    ss=[0]*18
    for k in range(18):ss[pp[k]]=mm(pp[b]for b in bit(S[k]))
    if tuple(ss)in srepr:break
   else:raise AssertionError
   j.append(srepr[tuple(ss)]);ps0.append(pp)
  js.append(j);ps.append(ps0)
 a=np.array(js);assert (a[a[:,1],1]==np.arange(len(H))).all()and(a[a[:,2],2]==np.arange(len(H))).all()and(a[a[:,1],2]==a[:,3]).all()and(a[a[:,2],1]==a[:,3]).all()
 return a,ps
def genneg(k):
 S,_,_,z=FULL[k];w=[]
 for hi in (3,4,5):
  ct,a=oneCgate(S,0,z,-1,hi,{},9999999);assert ct==len(a);w.extend(a)
 return k,np.array(w,np.int32).reshape((-1,6))
def writeall(P,arr):
 import sys
 for x in arr:
  y=np.ascontiguousarray(x);P.write(memoryview(y).cast('B'))
def getnear(field,pr,rot):
 if rot:field=field[:,[4,3,5,1,0,2]]
 init=((((field[:,:,None]>>np.arange(18))&1)<<np.arange(6)[None,:,None]).sum(axis=1)).astype(np.uint8)
 return init[:,np.argsort(pr)]
def fullproof(sample):
 import multiprocessing as mp,sys,time,subprocess,io,os
 global FULL
 FULL=K18(2)[1];J,pr=regeo(FULL)
 good=[];nd=[]
 for k,sh in enumerate(FULL):
  a=np.array([[3*int(i==j)-(sh[0][i]>>j&1)for j in range(17)]for i in range(17)],np.int16)
  dd=17-len(invp(a,7)[1]);nd.append(dd)
  if dd:good.append(k)
 seeds=good[::sample];sub=np.array(sorted({J[k,h]for k in seeds for h in range(4)}))
 assert all(k in good for k in sub)
 group=np.array([[np.searchsorted(sub,J[k,h])for h in range(4)]for k in sub],np.int32)
 print('singular only shapes',len(good),len(sub),'of',len(FULL),flush=True);tm=time.time()
 with mp.get_context('fork').Pool(3)as p:ws=dict(p.imap_unordered(genneg,sub))
 start=np.array([0,*np.cumsum([len(ws[k])for k in sub])],np.int32);nn=int(start[-1]);S=np.array([FULL[k][0]for k in sub],np.int32)
 print('negative C',nn,int(time.time()-tm),flush=True)
 TB=np.zeros((len(sub),18,4096),np.uint8);allow=allowedNear()
 T=3*np.eye(5,dtype=np.int16)+3-np.array([[(DARK[i]>>j)&1 for j in range(5)]for i in range(5)],np.int16)
 left=np.empty((nn,15),np.uint8);right=left.copy();k1=np.empty(nn,np.int32);k2=k1.copy()
 order=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2),(0,3),(1,3),(2,3),(3,3),(0,4),(1,4),(2,4),(3,4),(4,4))
 Ra=[np.zeros((nn,5,2),np.uint8)for _ in range(2)];N=[np.empty((nn,18),np.uint8)for _ in range(4)];on=np.array([i.bit_count()for i in range(64)],np.uint8)
 for i,k in enumerate(sub):
  sh=FULL[k];u=ws[k];off=slice(start[i],start[i+1])
  for v,typ in enumerate(tables(sh,False)):
   for k2b in range(4096):
    if (*typ,k2b)in allow:TB[i,v,k2b]=1
  bs=[0,1,2,3,4];pi=[4,3,5,1,0,2]
  for f,qs in enumerate((bs,pi[:5])):
   dim,mat,rd=fullhalf(sh[0],u,7,qs);assert dim==nd[k];Ra[f][off,:,:dim]=rd
   c=T-mat if f==0 else mat.astype(np.int16)
   dest=right if f else left;dest[off]=np.array([c[:,aa,bb]%7 for aa,bb in order]).T
   cu=u[:,(pi if f else list(range(6)))];code=np.zeros(len(u),np.int32)
   for hh in range(6):
    for w in (0,1):code=3*code+on[cu[:,hh]>>(6*w)&63]
   if f:k2[off]=3**12-1-code
   else:k1[off]=code
  for h in range(4):N[h][off]=getnear(u,pr[k][h],h%2)
 del ws
 print('starting projected join',int(time.time()-tm),flush=True)
 executable=subprocess.Popen(['node','--max-old-space-size=3500','-e',JS],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 writeall(executable.stdin,[np.array([nn,len(sub)],np.int32),start,group[:,1],group[:,2],k1,k2,S,np.array([nd[k]for k in sub],np.int32),*Ra,left,right,*N,TB]);executable.stdin.close()
 rows=np.frombuffer(executable.stdout.read(),dtype=np.int32).reshape((-1,7));assert executable.wait()==0
 print('rows',len(rows),int(time.time()-tm),flush=True)
 # all combos encoded by role-specific stored near masks, actual 51x51 rank and a second direct codegree test.
 G=np.zeros((51,51),np.int16);G[:3,:3]=1-np.eye(3,dtype=np.int16);G[39:,39:]=np.array([[(v>>j)&1 for j in range(12)]for v in DARK],np.int16)
 for i in range(36):G[i//6%3,3+i]=G[3+i,i//6%3]=1
 mat=(S[:,:,None]>>np.arange(18))&1
 hist=Counter();sur=[]
 for off in range(0,len(rows),96):
  r=rows[off:off+96];xs=np.tile(G,(len(r),1,1))
  for k,(i,j,x,y,s,t,rev)in enumerate(r):
   L=(N[3]if rev else N[2])[s];R=(N[2]if rev else N[3])[t]
   W=np.r_[N[0][x].astype(np.int16)+64*L.astype(np.int16),N[1][y].astype(np.int16)+64*R.astype(np.int16)]
   m=(W[:,None]>>np.arange(12))&1
   xs[k,3:21,3:21]=mat[i];xs[k,21:39,21:39]=mat[j];xs[k,3:39,39:]=m;xs[k,39:,3:39]=m.T
  assert np.max(xs+xs@xs-100*np.eye(51,dtype=np.int16)[None])<=2
  h=27*np.eye(51,dtype=np.int16)[None]+1-9*xs
  rk=rankp(h,7);hist.update(map(int,rk));sur.extend(r[rk<=38].tolist())
 print('RESULT',len(sub),nn,len(rows),sorted(hist.items()),len(sur),sur[:3],int(time.time()-tm),flush=True)
 if sample==1:
  assert len(sub)==135 and nn==390092 and len(rows)==743 and hist=={43:15,44:102,45:626}and not sur
  print('PASS: at rank <=38 a balanced double-eighteen hull cannot have two 7-singular wing components, together with the prior (d0,d1)=(2,2) result.',flush=True)
if __name__=='__main__':
 import sys
 fullproof(int(sys.argv[1])if len(sys.argv)>1 else 1)
