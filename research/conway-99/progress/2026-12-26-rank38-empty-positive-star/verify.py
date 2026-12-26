import numpy as np,itertools as I,base64,json,zlib,math
from collections import Counter
import subprocess
raw=json.loads(zlib.decompress(base64.b64decode(subprocess.run(['node','-'],input="const n=65536,R=[53,77,83,106,154,166,169,212],N=R.map(x=>x<<8).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0)));\nconst pc=new Uint8Array(n), ed=new Uint8Array(n),dm=new Uint8Array(n),df=new Uint8Array(n);const bc=x=>pc[x],id=x=>31-Math.clz32(x&-x);\nfor(let s=1;s<n;s++){let k=id(s),a=s&(s-1);pc[s]=pc[a]+1;ed[s]=ed[a]+bc(N[k]&a);dm[s]=Math.max(dm[a],bc(N[k]&a));for(let z=N[k]&a;z;z&=z-1)dm[s]=Math.max(dm[s],bc(s&N[id(z)]));}\nfor(let s=1;s<n;s++){let k=id(s),a=s&(s-1);df[s]=df[a];for(let z=a;z;z&=z-1)df[s]+=bc(N[k]&N[id(z)])==1}function shape(P,M,t){let F=255;let C=[P&F,P&(65280),M&F,M&(65280)],a=pc[C[0]],d=pc[C[1]],c=pc[C[2]],b=pc[C[3]];if(a+b-c-d!=t)return;if(t==7&&(!d||c))return;if(t==-7&&(!a||b))return;let e=0;for(let i=0;i<4;i++){let X=C[i],pos=i<2,opp=pos?M:P;let same=pos?P:M, need=(pos?6:2)*pc[X];for(let z=X;z;z&=z-1){let j=id(z),r=bc(opp&N[j]);if(r>(pos?7:3))return;need+=bc(same&N[j])-r;if(pos)e+=r}let U=(pos?17:6)-pc[opp];if(need>U+Math.min(U,df[X]))return}\nreturn [a,b,c,d,e]}\nlet ts=[];for(let a=0;a<=3;a++)for(let b=0;b<=3-a;b++)ts.push([a,b]);let uniq=new Map(),ct=0;for(let P=0;P<n;P++)if(pc[P]<=6&&ed[P]==0){let sub=65535^P;for(let M=sub;;M=(M-1)&sub){if(ed[M]<=1 && shape(P,M,0)){++ct;let arr=Array(78+162+54).fill(0);const S=i=>(P>>i&1)?1:(M>>i&1)?-1:0;for(let k=0;k<16;k++){let a=bc(N[k]&P),b=bc(N[k]&M);if(S(k)==1&&b>2)throw Error();for(let z=N[k];z;z&=z-1){let s=S(id(z)),aa=a-(s==1),bb=b-(s==-1);let idx=ts.findIndex(([x,y])=>x==aa&&y==bb);arr[10*(S(k)+1)+idx]++}}\nfor(let i=0;i<16;i++)for(let j=0;j<i;j++)if((i>=8)!=(j>=8)&&!(N[i]>>j&1)){let nn=0;for(let z=N[i];z;z&=z-1)nn+=bc(N[id(z)]&N[j]);let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[30+bcls]+=nn-4;\nfor(const [p,q]of [[i,j],[j,i]])for(let zz=N[p];zz;zz&=zz-1){let x=id(zz);if(bc(N[x]&N[q])===2){let m=N[x]&N[q],a=S(id(m))+1,b=S(id(m&(m-1)))+1,k=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);let ix=9*(S(p)+1)+3*(S(q)+1)+S(x)+1;arr[42+ix]++;arr[78+6*ix+k]++;}}}\nfor(let i=0;i<16;i++)for(let j=0;j<i;j++)if((i>=8)==(j>=8)&&bc(N[i]&N[j])==1){let rt=id(N[i]&N[j]);for(let uu=N[rt]&~((1<<i)|(1<<j));uu;uu&=uu-1){let pp=id(uu);let ix=3*(S(pp)+1)+S(rt)+1;arr[69+ix]++;let a=S(i)+1,b=S(j)+1;let k=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[240+6*ix+k]++;}let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[36+bcls]++}\nlet key=arr.join(',');uniq.set(key,1+(uniq.get(key)||0))}if(!M)break}}\nconsole.log(require('zlib').deflateSync(JSON.stringify({ct,n:uniq.size,ts,co:[...uniq.keys()].map(v=>v.split(',').map(Number))})).toString('base64'));",text=True,capture_output=True,check=True).stdout)));co=np.array(raw['co']);ts=[tuple(x)for x in raw['ts']];cols=[]
opts=[(-1,-1),(-1,0),(-1,1),(0,0),(0,1),(1,1)]
for y in (-1,0,1):
 for ms in I.combinations_with_replacement(range(5),7):
  n=[sum(p==sign for k in ms for p in opts[k])for sign in [-1,0,1]];b,z,a=n
  if b-a!=2+4*y or (y==1 and a)or(y==-1 and b>1)or(y==0 and a>=3)or ms.count(0)>1:continue
  cap=np.zeros(30,dtype=int)
  for i,j,k in I.combinations(ms,3):
   for u in opts[i]:
    for v in opts[j]:
     for w in opts[k]:
      h=(u,v,w);cap[10*(y+1)+ts.index((h.count(1),h.count(-1)))]+=1
  cols.append((y,ms,a,b,cap))
Y=len(cols);F=len(co);rows=[];rs=[];eq=[];rhs=[];zero=np.zeros(Y);nf=np.ones(F)
def ge(x,b):rows.append(x);rs.append(b)
def le(x,b):ge(-x,-b)
def equal(x,b):eq.append(x);rhs.append(b)
def sv(fn):return np.r_[np.zeros(F),[fn(*h) for h in cols]]
def fv(q):return np.r_[q,zero]
for s,val in [(-1,17),(0,76),(1,6)]:equal(sv(lambda y,m,a,b,c:int(y==s)),val)
equal(sv(lambda y,m,a,b,c:int(y==-1 and b==1)),2);equal(sv(lambda y,m,a,b,c:math.comb(a,2)if y==0 else 0),9)
le(sv(lambda y,m,a,b,c:m.count(0)),1)
for triangle in I.combinations_with_replacement([-1,0,1],3):
 signs=sorted(set(triangle));h=[]
 for z in signs:
  rem=list(triangle);rem.remove(z);pair=opts.index(tuple(rem))
  h.append(sv(lambda y,m,a,b,c:(m.count(pair)/triangle.count(z) if y==z else 0)))
 for z in h[1:]:equal(h[0]-z,0)
for j in range(30):ge(np.r_[-co[:,j],np.array([h[-1][j]for h in cols])],0)
V={-1:17,0:76,1:6};ED={(-1,-1):1,(-1,0):200,(-1,1):36,(0,0):408,(0,1):48,(1,1):0}
for i,(a,b)in enumerate(opts):
 # opts order differs from triangular indexing!
 ix=(b+1)*(b+2)//2+a+1
 avail=(math.comb(V[a],2) if a==b else V[a]*V[b])-ED[a,b]
 le(fv(co[:,30+ix]),10*avail)
# Physical vertex and edge deficits for this Y
site={s:co[:,10*(s+1):10*(s+2)].sum(1)/4 for s in [-1,0,1]}
edge=lambda s,j:co[:,10*(s+1):10*(s+2)]@np.array([v[j] for v in ts])/3/(2 if (j==0 and s==1)or(j==1 and s==-1)else 1)
le(fv(site[1]),6*70-95);le(fv(site[-1]),17*70-157)
le(fv(edge(1,1)),720-279)
ge(fv(4*site[-1]-3*site[1]),-240-3*6*70+4*17*70 if False else -999999)
# 4S_M-3S_P >=240 -> -4cost_M+3cost_P >=240-4*1190+3*420
ge(fv(-4*site[-1]+3*site[1]),240-4*1190+3*420)
# E, 3E<=4 Mdef+210 ...
ge(fv(3*edge(1,1)-4*site[-1]),3*720-4*1190-210)
# mandatory all-Y zero-shore bound S≥2P+4M/3−45
ge(fv(-16*nf+2*site[1]+(4/3)*site[-1]),2*420+(4/3)*1190-45-6930)
# for fixed Y-root, T deficit=sum eps flows gives all edges and point deficits capacities
# extract true degree+cost for each sign class and all aggregated all-sign destination
def rcross(s,t):
 if t==0:return site[s]*4-edge(s,0)*(2 if s==1 else 1)-edge(s,1)*(2 if s==-1 else 1)
 return edge(s,0 if t==1 else 1)*(2 if s==t else 1)
for s in [-1,0,1]:
 for t in [-1,0,1]:
  ed=ED[tuple(sorted([s,t]))];c0=2 if s==t else 1
  # genuine usage ≤20 * number of respective edge slots
  le(fv(rcross(s,t)),20*ed*c0);ge(fv(rcross(s,t)),0)
def sup(y,m,a,b,cap):
 deg={-1:b,1:a,0:14-a-b};V={-1:17,1:6,0:76};sig=[0]*27
 for k in m:
  w=(y,)+opts[k]
  for i,j,l in I.permutations(range(3)):
   p,x=w[i],w[j]
   for t in (-1,0,1):
    key=9*(p+1)+3*(t+1)+x+1
    sig[key] += ((V[t]+w.count(t)) if i==0 else 0)-deg[t]
 return sig
SUP=[sup(*h)for h in cols]
for j in range(27): ge(np.r_[-co[:,42+j],np.array([s[j]for s in SUP])],0)
for p in range(3):
 for x in range(3):
  A=[9*p+3*q+x for q in range(3)];ge(np.r_[-co[:,69+3*p+x]-co[:,[42+z for z in A]].sum(1),np.array([sum(s[z]for z in A)for s in SUP])],0)
from collections import defaultdict
from scipy.sparse import csr_matrix, vstack
def keys(tip,m):
 return {(u,v) for i,u in enumerate(tip) for v in range(i+1,14) if v//2!=i//2}
slots=[]; event=[];classes={}
for k,(y,m,a,b,cap) in enumerate(cols):
 tip=sum((list(opts[z]) for z in m),[]); groups=defaultdict(list)
 for i in range(14):
  u,v=tip[i],tip[i^1];groups[(u,v)].append(i)
 pp=Counter()
 for i,j in I.combinations(range(14),2):
  if i//2==j//2:continue
  s=tuple(sorted(((tip[i],tip[i^1]),(tip[j],tip[j^1]))))
  pp[s]+=1
 for key,n in pp.items():
  for q in [-1,0,1]:slots.append((k,key,q,n))
 classes[k]=[Counter(tip),groups,pp]
Vn=F+Y+len(slots);pr=lambda xs:csr_matrix(np.pad(xs,((0,0),(0,len(slots)))))
base_ub=pr(-np.asarray(rows));base_eq=pr(np.array(eq));ub=[];eu=[];eq2=[];ee=[]
def elem(r):return csr_matrix(([v for v in r.values()],([0]*len(r),list(r.keys()))),shape=(1,Vn))
def le2(r,b):ub.append(elem(r));eu.append(b)
def eqn(r,b):eq2.append(elem(r));ee.append(b)
costdef=defaultdict(dict);sup=defaultdict(dict);pap=defaultdict(dict);nne=defaultdict(dict);ex=defaultdict(dict)
for j,(k,key,q,n) in enumerate(slots):
 jj=j+F+Y;y=cols[k][0];xcount,groups,pp=classes[k];(u,v),(u2,v2)=key
 pap[k,key][jj]=1
 for t in set(key):nne[k,t,q][jj]=key.count(t)
 # near-witness receiver p can be any different spoke except mates
 a,b=sorted([u+1,u2+1]);si=b*(b+1)//2+a
 for p in [-1,0,1]:
  cnt=xcount[p]-(u,v,u2,v2).count(p)
  if cnt:
   ix=9*(p+1)+3*(q+1)+y+1
   sup[ix,si][jj]=-cnt
   ex[3*(p+1)+y+1,si][jj]=-cnt
for (k,key),r in pap.items():
 r[F+k]=-classes[k][2][key];eqn(r,0)
for k,(y,m,a,b,c) in enumerate(cols):
 xc,gr,pp=classes[k]
 for t,inds in gr.items():
  z,ma=t;n=len(inds)
  # neighbor u has d_M-d_P=2+4z. Far neighbors exclude root and mate.
  r=dict(nne[k,t,-1]);r.update({i:-v for i,v in nne[k,t,1].items()})
  r[F+k]=-n*(2+4*z-(y==-1)-(ma==-1)+(y==1)+(ma==1));eqn(r,0)
  lo,hi={-1:(2,3),0:(0,2),1:(0,0)}[z]
  r=dict(nne[k,t,1]);r[F+k]=-n*(hi-(y==1)-(ma==1));le2(r,0)
  r={i:-v for i,v in nne[k,t,1].items()};r[F+k]=n*(lo-(y==1)-(ma==1));le2(r,0)
 # sum d_P(u)=12−a+12[site=P] for u neighbors of root x.
 # each q of positive color contributes two far incidences; neighbors also contribute via y and mates.
 r={}
 for j,(kk,_,q,_) in enumerate(slots):
  if kk==k and q==1:r[F+Y+j]=2
 r[F+k]=-(12-a+12*(y==1)-14*(y==1)-a);eqn(r,0)
for ix in range(27):
 for si in range(6):
  r=dict(sup[ix,si]);vec=co[:,78+6*ix+si]
  r.update({int(i):int(vec[i]) for i in np.nonzero(vec)[0]});le2(r,0)
for ix in range(9):
 for si in range(6):
  p,x=divmod(ix,3);rec=[78+6*(9*p+3*q+x)+si for q in range(3)]
  r=dict(ex[ix,si]);vec=co[:,rec].sum(1)+co[:,240+6*ix+si]
  r.update({int(i):int(vec[i]) for i in np.nonzero(vec)[0]});le2(r,0)

# Undirected far pairs have symmetric common-neighbor data. Far target q must obey its own signed neighbor-degree bounds.
bal=defaultdict(dict)
for j,(k,key,q,n)in enumerate(slots):
 y=cols[k][0];C=tuple(sorted(t[0]for t in key));jj=j+F+Y
 if y!=q:bal[min(y,q),max(y,q),C][jj]=int(y<q)*2-1
 if (q==-1 and C==(-1,-1)) or (q==1 and 1 in C):eqn({jj:1},0)
for r in bal.values():eqn(r,0)

U=vstack([base_ub]+ub).tocsr();E=vstack([base_eq]+eq2).tocsr();c=np.zeros(Vn);c[:F]=-1


from fractions import Fraction
FFdata=json.loads(zlib.decompress(base64.b64decode(subprocess.run(['node','-'],input="const R=Array.from({length:7},(_,i)=>[2,4,5,6].reduce((x,k)=>x|1<<((i+k)%7),0)),N=R.map(x=>x<<7).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0))),n=16384, pc=new Uint8Array(n),ed=new Uint8Array(n);let id=s=>31-Math.clz32(s&-s);\nfor(let s=1;s<n;s++){let k=id(s),t=s&(s-1);pc[s]=pc[t]+1;ed[s]=ed[t]+pc[N[k]&t]}\nlet ts=[];for(let a=0;a<=3;a++)for(let b=0;a+b<=3;b++)ts.push([a,b]);let uniq=new Map();let L=Infinity,ne=0,ct=0,wt={},ex;\nfor(let P=0;P<n;P++)if(pc[P]<=6&&ed[P]==0){let rest=n-1-P;for(let M=rest;;M=(M-1)&rest){if(ed[M]<=1){let good=true;for(let [X,opp,own,s] of [[P&127,M,P,6],[P&16256,M,P,6],[M&127,P,M,2],[M&16256,P,M,2]]){let need=0;for(let u=X;u;u&=u-1){let i=id(u);need+=s+pc[N[i]&own]-pc[N[i]&opp];if(pc[N[i]&opp]>(s==6?6:3))good=false}if(need>(s==6?17:6)-pc[opp])good=false}if(good){ct++;const S=k=>(P>>k&1)?1:(M>>k&1)?-1:0;let arr=Array(294).fill(0);\nfor(let k=0;k<14;k++){let a=pc[N[k]&P],b=pc[N[k]&M];for(let zz=N[k];zz;zz&=zz-1){let s=S(id(zz)),aa=a-(s==1),bb=b-(s==-1);let ix=ts.findIndex(([x,y])=>x==aa&&y==bb);arr[10*(S(k)+1)+ix]++}}\nfor(let i=0;i<14;i++)for(let j=0;j<i;j++)if((i>=7)!=(j>=7)&&!(N[i]>>j&1)){let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[30+bcls]+=4;\nfor(const [p,q]of [[i,j],[j,i]])for(let zz=N[p];zz;zz&=zz-1){let x=id(zz),m=N[x]&N[q];if(pc[m]!==2)throw Error('Fano');let a=S(id(m))+1,b=S(id(m&(m-1)))+1,k=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b),ix=9*(S(p)+1)+3*(S(q)+1)+S(x)+1;arr[42+ix]++;arr[78+6*ix+k]++;}}\nlet sign=pc[P&127]-pc[P&16256]-pc[M&127]+pc[M&16256];if(sign%7==0)uniq.set([sign?1:0,...arr].join(','),1);\n}}if(!M)break}} console.log(require('zlib').deflateSync(JSON.stringify({ct,co:[...uniq.keys()].map(k=>k.split(',').map(Number))})).toString('base64'));",text=True,capture_output=True,check=True).stdout)))
FF=np.array(FFdata['co']);fsign=FF[:,0];ff=FF[:,1:];ftot=len(ff)
tr=[];tr.extend([np.zeros(ftot,dtype='int64')]);tr.extend(ff[:,:30].T)
for a0,b0 in opts:tr.append(ff[:,30+(b0+1)*(b0+2)//2+a0+1])
# 7 016-only point/deficit rows then 18 site-neighbor rows: do not extrapolate their Y-sensitive prices or charge Fano.
for i in range(25):tr.append(np.zeros(ftot,dtype='int64'))
tr.extend(ff[:,42:69].T)
for p in range(3):
 for x in range(3):
  A=[9*p+3*q+x for q in range(3)];tr.append(ff[:,[42+z for z in A]].sum(1))
assert len(tr)==len(rs)
# first nonbase |ub| rows from local tip bounds have zero physical Fano coefficient; then 162 fine charges, 54 all-q; finally no ub in reversal rows.
unl=len(eu)-216;assert unl>=0
for i in range(unl):tr.append(np.zeros(ftot,dtype='int64'))
for ix in range(27):
 for si in range(6):tr.append(ff[:,78+6*ix+si])
for ix in range(9):
 for si in range(6):
  p,x=divmod(ix,3);tr.append(ff[:,[78+6*(9*p+3*q+x)+si for q in range(3)]].sum(1))
assert len(tr)==U.shape[0]


from scipy.sparse import hstack

H=hstack((U, csr_matrix(np.array(tr)))).tocsr();K=hstack((E,csr_matrix((E.shape[0],ftot)))).tocsr();from scipy.sparse import vstack
zu=np.array([-v for v in rs]+eu);ze=np.array(rhs+ee);bounds=[(0,None)]*(H.shape[1])

wc=np.zeros(H.shape[1])
for k,(ys,m,a,b,co)in enumerate(cols):
 pass
for j,(k,key,q,n0)in enumerate(slots):
 if cols[k][0]==1 and q==1:
  wc[F+Y+j]=int(all(t[0]==0 for t in key))+sum(t==(0,0)for t in key)
# has each native field accounted once per actual p which is root of Z
c2=np.r_[c,np.zeros(ftot)];rr=np.zeros(H.shape[1]);rr[-ftot:]=1;ss=np.zeros(H.shape[1]);ss[-ftot:]=(fsign==0);q=csr_matrix(rr);z=csr_matrix(ss)
w2=wc.copy()
for j,(k,key,far,n0)in enumerate(slots):
 if cols[k][0]==1 and far==1:w2[F+Y+j]=int(all(t[0]==0 for t in key))
for k,(ys,m,a,b,co)in enumerate(cols):
 if ys==0 and a==2:w2[F+k]=2-m.count(2)
K=vstack((K,csr_matrix(wc-w2)));ze=np.r_[ze,0]

jv=np.zeros(H.shape[1])
for k,(ys,m,a,b,co)in enumerate(cols):
 if ys==1:jv[F+k]=m.count(0)
bal4=defaultdict(dict); flip=defaultdict(dict)
for j,(k,key,far,n0) in enumerate(slots):
 p0=cols[k][0];pair1=tuple(sorted((p0,far)));pair2=tuple(sorted(t[0]for t in key))
 if pair1!=pair2:
  Ls,Lt=sorted((pair1,pair2));flip[Ls,Lt][F+Y+j]=1 if Ls==pair1 else -1
 for aQ in set(key):
  u,v=aQ
  bal4[p0,u,v,far][F+Y+j]=key.count(aQ)
for k,(u,ms,_,_,_) in enumerate(cols):
 tips=sum((list(opts[z0])for z0 in ms),[])
 for i in range(14):
  p0,v=tips[i],tips[i^1]
  for h in range(14):
   if h//2==i//2:continue
   b=bal4[p0,u,v,tips[h]];b[F+k]=b.get(F+k,0)-1
rowsX=[elem(row) for row in list(bal4.values())+list(flip.values())]
rowsX=hstack((vstack(rowsX),csr_matrix((len(rowsX),ftot))))
K=vstack((K,rowsX));ze=np.r_[ze,np.zeros(len(bal4)+len(flip))]

from fractions import Fraction
from scipy.sparse import hstack
prices_by_index={"15_3":[[[1,33741],[2,152702],[6,190807],[11,156250],[12,171045],[14,122509],[16,154228],[62,274608],[106,1101413],[110,2216238],[116,2274140],[122,2179198],[134,156250],[150,156250],[162,156250],[180,78125],[185,139433],[192,39137],[206,156250],[216,156250],[262,94942],[263,194958],[265,156250],[266,156250],[267,16817],[268,156250],[281,42114],[287,43639],[344,60456],[375,139433],[431,36934],[474,482268],[475,482268],[484,1929070],[486,88689873]],[[0,217246466],[2,59322846],[3,-12719735],[5,-46770691],[6,-45710266],[13,2126908],[15,1898145],[16,4112197],[17,936165],[18,936165],[19,4253816],[20,2126908],[21,2126908],[23,94942],[24,-4672634],[25,2126908],[27,1898145],[28,2126908],[30,-4904632],[31,4253816],[32,2126908],[33,2126908],[36,-4862518],[37,4253816],[38,2126908],[39,2126908],[42,-4867592],[50,78125],[51,78125],[54,78125],[55,78125],[57,156250],[58,156250],[59,78125],[60,156250],[61,78125],[72,78125],[73,78125],[77,78125],[78,78125],[80,78125],[81,78125],[83,78125],[84,78125],[86,156250],[87,156250],[88,78125],[94,78125],[95,78125],[97,78125],[98,78125],[100,156250],[101,156250],[102,78125],[108,78125],[110,78125],[111,156250],[115,78125],[116,78125],[117,156250],[119,156250],[121,22320],[122,100445],[123,100445],[124,-2037578],[126,78125],[127,78125],[129,156250],[130,78125],[131,156250],[132,78125],[133,-4982119],[137,-2037578],[138,78125],[139,78125],[140,-2037578],[144,78125],[145,78125],[147,78125],[148,78125],[149,-2037578],[150,78125],[151,78125],[152,-5062692],[153,156250],[154,249010],[155,78125],[158,78125],[159,78125],[160,-2037578],[162,78125],[163,78125],[165,156250],[166,156250],[167,78125],[171,-2037578],[172,78125],[176,78125],[178,-2037578],[179,78125],[180,-5143265],[181,78125],[182,156250],[186,-2037578],[187,78125],[191,78125],[192,78125],[193,78125],[194,156250],[197,78125],[199,78125],[200,156250],[202,-181369],[205,-181369],[208,120913],[209,241826],[211,-181369],[214,120913],[223,-2126908],[225,94942],[226,-2197718],[227,-2126908],[230,-2197718],[232,156250],[233,156250],[234,234375],[235,234375],[236,312500],[237,156250],[239,156250],[240,156250],[241,156250],[242,156250],[243,234375],[244,234375],[245,312500],[246,156250],[248,78125],[249,78125],[250,156250],[251,156250],[252,234375],[253,78125],[255,156250],[256,156250],[257,234375],[258,156250],[260,78125],[261,78125],[262,156250],[263,78125],[265,78125],[267,75373],[268,214806],[269,292931],[270,292931],[271,253944],[272,214806],[273,156250],[274,156250],[275,156250],[276,156250],[277,234375],[278,234375],[279,312500],[280,156250],[281,78125],[282,78125],[283,156250],[284,156250],[285,234375],[286,78125],[287,156250],[288,156250],[289,156250],[290,156250],[291,234375],[292,156250],[293,78125],[294,78125],[295,78125],[296,78125],[297,156250],[298,78125],[301,78125],[303,199889],[304,199889],[305,-18520],[306,-7264632],[307,2633685],[308,199889],[309,-18520],[310,-7264632],[311,2633685],[403,-1898145],[404,176473],[406,-2074618],[419,-7367024],[423,-2126908],[428,4253816],[432,-936165],[437,141620],[442,78125],[444,78125],[451,-78125],[454,-78125],[472,181369],[474,7125199],[482,-2037578],[485,-2037578],[486,4867592],[487,4904632],[488,4904632],[490,5304411],[491,5217132],[492,-1934179],[493,-6815821]]],"15_6":[[[2,152702],[6,190807],[9,42114],[11,156250],[12,171045],[16,154228],[62,274608],[106,1099205],[110,1752863],[116,1847805],[122,1734343],[134,156250],[150,156250],[162,156250],[180,43781],[185,101767],[186,18833],[192,54483],[196,19528],[206,136722],[216,156250],[262,94942],[263,152844],[265,156250],[266,156250],[267,16817],[268,156250],[287,43639],[344,60456],[375,139433],[440,11247],[465,18467],[474,482268],[475,482268],[484,1929070],[486,118636431]],[[0,218903376],[2,52759494],[3,3817056],[5,-47388879],[6,-74204771],[13,2162694],[15,2414571],[16,4886370],[17,1432305],[18,1342330],[19,4875123],[20,2128953],[21,2162694],[22,89975],[23,94942],[24,-3580020],[25,2162694],[27,2414571],[28,2162694],[30,-3657435],[31,4280400],[32,2128953],[33,2162694],[34,-22494],[36,-3657435],[37,4302894],[38,2151447],[39,2162694],[42,-3620395],[45,34344],[46,34344],[50,134359],[51,134359],[54,134359],[55,134359],[57,268719],[58,268719],[59,134359],[60,268719],[61,134359],[67,34344],[68,34344],[72,134359],[73,134359],[77,134359],[78,134359],[80,134359],[81,134359],[83,134359],[84,134359],[86,268719],[87,268719],[88,134359],[91,112469],[92,112469],[94,134359],[95,134359],[97,134359],[98,134359],[100,268719],[101,268719],[102,134359],[105,34344],[108,134359],[110,134359],[111,268719],[114,112469],[115,134359],[116,134359],[117,268719],[118,34344],[119,268719],[122,134359],[123,172025],[124,-2423068],[126,153192],[127,134359],[129,268719],[130,134359],[131,268719],[132,172025],[133,-3770188],[137,-2423068],[138,134359],[139,153888],[140,-2423068],[144,134359],[145,134359],[147,153888],[148,173416],[149,-2441535],[150,134359],[151,153888],[152,-3813827],[153,268719],[154,288247],[155,153888],[158,134359],[159,134359],[160,-2441535],[162,134359],[163,134359],[165,268719],[166,268719],[167,134359],[171,-2423068],[172,134359],[176,134359],[178,-2441535],[179,134359],[180,-3857466],[181,134359],[182,268719],[186,-2441535],[187,134359],[191,134359],[192,134359],[193,134359],[194,268719],[197,134359],[199,134359],[200,268719],[202,-181369],[205,-181369],[208,120913],[209,241826],[211,-181369],[214,120913],[222,-56234],[223,-2106459],[224,56234],[225,38708],[226,-1809098],[227,-2106459],[228,56234],[229,-56234],[230,-1809098],[232,100016],[233,100016],[234,234375],[235,234375],[236,256266],[237,100016],[239,100016],[240,100016],[241,100016],[242,100016],[243,234375],[244,234375],[245,256266],[246,100016],[248,21891],[249,21891],[250,156250],[251,156250],[252,178141],[253,21891],[255,100016],[256,100016],[257,234375],[258,100016],[260,21891],[261,21891],[262,156250],[263,21891],[265,78125],[267,30299],[268,169732],[269,304091],[270,266426],[271,186549],[272,150899],[273,100016],[274,119544],[275,80487],[276,100016],[277,234375],[278,214847],[279,236737],[280,100016],[281,21891],[282,21891],[283,156250],[284,156250],[285,178141],[286,21891],[287,100016],[288,100016],[289,100016],[290,100016],[291,234375],[292,100016],[293,21891],[294,21891],[295,21891],[296,21891],[297,156250],[298,21891],[299,-56234],[300,-56234],[301,78125],[302,-56234],[303,143655],[304,143655],[305,37714],[306,-7487896],[307,2010087],[308,143655],[309,37714],[310,-7487896],[311,2010087],[397,112469],[403,-2414571],[404,45484],[405,112469],[406,-2366107],[419,-7646523],[423,-2162694],[428,4325387],[432,-1342330],[437,-650958],[442,43781],[444,100016],[447,112469],[451,-134359],[454,-134359],[472,181369],[474,7404697],[482,-2441535],[485,-2441535],[486,3732864],[487,3657435],[488,3657435],[490,3944745],[491,3857466],[492,-1199123],[493,-7550877]]],"16_3":[[[0,50365965],[1,65070],[6,302066],[11,156250],[12,160602],[14,91180],[16,160705],[106,9716308],[108,75889853],[110,42625986],[116,42721518],[122,42870800],[260,191064],[262,95532],[265,156250],[266,156250],[267,70836],[268,156250],[287,45642],[331,63189],[344,67297],[375,85414],[403,14578],[408,44658],[409,44658],[410,44658],[422,89336],[474,456705],[475,456705],[484,1826819]],[[0,148855652],[2,252023876],[3,-79761156],[6,75475882],[13,442323],[14,505512],[15,-66363770],[19,89336],[20,89336],[22,89336],[24,-20554922],[26,63189],[27,-66869282],[30,-20459390],[31,89336],[32,89336],[34,89336],[36,-20554922],[42,-20554922],[46,-22329],[51,-22329],[55,-22329],[58,-22329],[60,-44658],[61,-22329],[62,182568],[68,-22329],[73,-22329],[78,-22329],[81,-22329],[84,-22329],[85,136926],[87,-22329],[92,-22329],[95,-22329],[98,-22329],[101,-22329],[109,91284],[123,-22329],[127,-22329],[129,-22329],[131,-44658],[132,-22329],[133,182568],[139,-22329],[145,-22329],[148,-22329],[151,-22329],[152,136926],[154,-22329],[159,-22329],[163,-22329],[166,-22329],[180,91284],[202,-201892],[203,-134595],[205,-201892],[206,-134595],[211,-201892],[212,-134595],[216,23837450],[217,23906872],[218,95532],[220,28323731],[222,-95532],[223,23906872],[224,95532],[226,-9407323],[227,23811340],[230,-9529730],[231,78125],[232,156250],[233,312500],[234,312500],[235,334829],[236,312500],[237,357158],[238,78125],[239,156250],[240,312500],[241,156250],[242,-2486461],[243,312500],[244,334829],[245,312500],[246,357158],[248,78125],[249,234375],[250,234375],[251,256704],[252,234375],[253,256704],[254,78125],[255,156250],[256,-2486461],[257,312500],[258,357158],[260,78125],[261,-2564586],[262,234375],[263,256704],[264,-78125],[265,156250],[266,156250],[267,156250],[268,312500],[269,312500],[270,334829],[271,312500],[272,357158],[273,156250],[274,312500],[275,156250],[276,-2486461],[277,312500],[278,334829],[279,312500],[280,357158],[281,78125],[282,234375],[283,234375],[284,256704],[285,234375],[286,256704],[287,156250],[288,312500],[289,156250],[290,-2486461],[291,312500],[292,357158],[293,78125],[294,234375],[295,78125],[296,-2564586],[297,234375],[298,256704],[300,156250],[301,156250],[302,156250],[307,10277461],[311,10277461],[398,66964814],[399,66964814],[400,66964814],[403,33224592],[406,66682140],[409,10479353],[419,-9783274],[421,-23811340],[428,-23811340],[432,-23837450],[435,-95532],[436,505512],[442,7289],[445,-156250],[446,-234375],[447,-156250],[454,22329],[461,-200908],[462,2642711],[471,33341070],[472,201892],[473,-10277461],[474,33341070],[475,134595],[478,33139178],[479,66964814],[486,20554922],[487,10075569],[492,-1892407],[493,-6857593]]],"16_6":[[[0,48186873],[1,65070],[2,89336],[6,302066],[11,156250],[12,160602],[16,110880],[98,75182445],[106,42836055],[108,75981033],[110,42686773],[116,42782305],[122,42931587],[128,85414],[132,85414],[136,44181],[138,86888],[140,86888],[142,86888],[146,86888],[148,86888],[162,11395],[164,56943],[166,99650],[170,99650],[260,191064],[262,95532],[265,156250],[266,156250],[267,70836],[268,156250],[287,45642],[331,63189],[344,67297],[375,85414],[403,14578],[408,44658],[409,44658],[410,44658],[463,49825],[474,456705],[475,456705],[484,1826819]],[[0,148734078],[2,251233646],[3,-78276495],[6,73236003],[13,442323],[14,505512],[15,-66424557],[24,-20433349],[26,63189],[27,-66930069],[30,-20337816],[36,-20433349],[42,-20433349],[43,-99650],[46,-72154],[47,-99650],[49,99650],[50,185064],[51,27496],[55,-22329],[57,85414],[58,-22329],[59,85414],[60,-44658],[61,-22329],[62,182568],[63,-99650],[65,-99650],[66,-99650],[69,-99650],[72,99650],[73,27496],[75,49825],[78,-22329],[79,85414],[80,49825],[81,-22329],[84,-22329],[85,136926],[87,-22329],[88,85414],[89,-43597],[90,6228],[91,6228],[92,-65926],[93,-99650],[94,49825],[95,-22329],[98,-22329],[101,-22329],[103,-99650],[104,-99650],[108,49825],[109,91284],[113,-99650],[118,-99650],[121,99650],[122,99650],[123,27496],[127,-22329],[129,-22329],[131,-44658],[132,-22329],[133,182568],[135,99650],[138,99650],[139,27496],[142,49825],[145,-22329],[147,49825],[148,-22329],[151,-22329],[152,136926],[154,-22329],[157,49825],[158,49825],[159,-22329],[163,-22329],[166,-22329],[169,99650],[172,99650],[174,49825],[179,49825],[180,91284],[184,49825],[187,49825],[202,-201892],[203,-134595],[205,-201892],[206,-134595],[211,-201892],[212,-134595],[216,24331465],[217,23906872],[218,95532],[220,-9252295],[222,-95532],[223,23906872],[224,95532],[226,-9437717],[227,23811340],[230,-9560124],[232,113543],[233,355207],[234,269793],[235,377536],[236,269793],[237,314451],[239,156250],[240,312500],[241,156250],[242,-2480382],[243,312500],[244,334829],[245,227086],[246,270270],[247,20635],[248,78125],[249,234375],[250,234375],[251,256704],[252,234375],[253,256704],[255,156250],[256,-2480382],[257,312500],[258,257508],[259,14407],[260,78125],[261,-2558507],[262,234375],[263,256704],[264,-113543],[265,156250],[266,156250],[267,156250],[268,312500],[269,312500],[270,334829],[271,312500],[272,357158],[273,156250],[274,312500],[275,156250],[276,-2480382],[277,312500],[278,334829],[279,312500],[280,357158],[281,78125],[282,234375],[283,234375],[284,256704],[285,234375],[286,256704],[287,156250],[288,312500],[289,156250],[290,-2480382],[291,312500],[292,357158],[293,78125],[294,234375],[295,78125],[296,-2558507],[297,234375],[298,256704],[300,156250],[301,156250],[302,156250],[307,10216674],[311,10216674],[398,67025601],[399,67025601],[400,67025601],[403,33254986],[406,66742927],[409,10418566],[419,-9722487],[421,-23811340],[428,-23811340],[432,-24331465],[435,-95532],[436,505512],[442,185064],[444,99650],[445,-156250],[446,-170143],[447,-156250],[454,22329],[461,-200908],[462,2636632],[471,33371463],[472,201892],[473,-10216674],[474,33371463],[475,134595],[478,33169571],[479,67025601],[486,20433349],[487,10014782],[492,-1345325],[493,-7404675]]]}
final=[]

print([k for k,h in enumerate(cols) if h[0]==1],flush=True)
for kk,(yy,ms,a,b,cap)in enumerate(cols):
 if yy!=1:continue
 pc=F+kk;Eadd=[];EA=[];Uadd=[];UA=[];width=H.shape[1];nx=5
 def extend(x):return hstack((x,csr_matrix((x.shape[0],nx))))
 def rr(v):return csr_matrix(v)
 for j in range(10):
  ix=20+j;charge=4e-9
  oldrow=H.tocsr()[1+ix]
  fa=[]
  for m in range(5):
   cost=0
   for omit in range(4):
    dy=(m-(omit<m))
    if ts[j]==(0,dy):cost+=1
   fa.append(-cost)
  Uadd.append(hstack((oldrow,rr(fa))));UA.append(zu[1+ix]-cap[ix])
 rr1=np.zeros(width+nx);rr1[-nx:]=1;Uadd.append(rr(rr1));UA.append(10)
 rr1=np.zeros(width+nx);rr1[:F]=site[1];Uadd.append(rr(rr1));UA.append(5*55)
 rr1=np.zeros(width+nx);rr1[F+kk]=-1;Uadd.append(rr(rr1));UA.append(-1)
 HL=vstack((extend(H),*Uadd)).tocsr(); bu=np.r_[zu,UA];EK=vstack((extend(K),extend(q),extend(z))).tocsr()

 for pivot in (3,6):
  certu,certe=prices_by_index[str(kk)+'_'+str(pivot)]
  T=10**7
  def toint(M):
   M=M.copy().tocsr();a=np.rint(12*M.data).astype(np.int64);assert max(abs(a-12*M.data))<1e-7;M.data=a;return M
  def tovec(x):
   a=np.rint(12*x).astype(np.int64);assert max(abs(12*x-a))<1e-7;return a
  mu=np.zeros(HL.shape[0],dtype=np.int64);nu=np.zeros(EK.shape[0],dtype=np.int64)
  for i,j in certu:mu[i]=j
  for i,j in certe:nu[i]=j
  assert min(mu)>=0
  hi,ki=toint(HL),toint(EK)
  assert len(mu)+len(nu)<2000 and max(max(abs(mu)),max(abs(nu)))<10**9 and max(max(abs(hi.data)),max(abs(ki.data)))<20000
  v=12*T*(-np.r_[c2,np.zeros(nx)].astype(np.int64))-hi.T@mu-ki.T@nu
  B=sum(int(a)*int(b)for a,b in zip(mu,tovec(bu)))+sum(int(a)*int(b)for a,b in zip(nu[:-2],tovec(ze)))
  rem=[max(0,int(zv.max()))for zv in [v[:F],v[F:F+Y],v[F+Y:width-ftot],v[width-ftot:width],v[width:]]]
  B+=sum(a*b for a,b in zip(rem,[433,99,8316,70,10]))
  a,b=map(lambda n:-12*int(n),nu[-2:]);assert min(a,b)>0
  print('type/pivot/price 12e7 D′+aL+bL0<=B',kk,pivot,a,b,B,'residues',rem)
  final.append((kk,pivot,a,b,B))
s=120000000
def mbright(d,L):
 return max(min((B-a*L-(d-2)*s)//b for y,j,a,b,B in final if y==k) for k in (15,16))
def mdark(d,L):
 return (46900592004-21710532*L-d*s)//83289468
def proj(d,L):return 4*L-3*min(L,mdark(d,L))-min(L,max(mdark(d,L),mbright(d,L)))
assert mdark(384,16)==5 and mbright(384,16)==3 and proj(384,16)==44
for d in range(384,391):print('N4 D and P lower at L10..20',d,[proj(d,L)for L in range(10,21)])
print('PASS both illuminated-root types in the full rank38 point and triangle domain')
