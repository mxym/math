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

jv=np.zeros(H.shape[1])
for k,(ys,m,a,b,co)in enumerate(cols):
 if ys==1:jv[F+k]=m.count(0)
Ek=vstack((K,q,z,csr_matrix(jv))).tocsr()
certu,certe=[[[0,45016447],[1,156250],[2,205592],[6,257820],[11,156250],[12,139803],[16,331348],[22,30553],[87,142517],[128,28831],[130,197368],[132,127515],[144,1211405],[150,1211405],[154,168538],[162,1577311],[166,365906],[176,3617284],[185,7174],[200,48893],[202,2570],[206,81420],[216,152718],[224,54034],[260,197368],[262,92871],[265,98684],[266,98684],[267,272909],[268,152718],[287,318446],[343,31640],[344,31640],[356,168538],[389,11626],[403,98684],[410,337076],[429,29874],[434,76178],[465,121453]],[[0,247962374],[2,-31241386],[3,-82283900],[6,92173691],[13,1978531],[15,-4180537],[16,1984344],[17,5813],[18,5813],[19,3957061],[20,1978531],[21,1978531],[24,6818047],[25,1978531],[27,-4180537],[28,1978531],[30,6910918],[31,3957061],[32,1978531],[33,1978531],[36,6818047],[37,3957061],[38,1978531],[39,1978531],[42,6806421],[47,1803490],[53,337076],[54,168538],[56,1516840],[59,1516840],[61,1481913],[66,-2326022],[69,-2296148],[76,1516840],[77,197368],[79,1516840],[81,-34927],[83,1516840],[84,1481913],[86,197368],[88,1516840],[93,-2447474],[94,267222],[95,197368],[97,267222],[98,197368],[99,1516840],[100,435760],[101,365906],[102,1516840],[104,-462782],[110,1516840],[111,563275],[113,-2477348],[116,1516840],[117,98684],[120,7174],[123,-34927],[124,-2088462],[127,-34927],[128,1516840],[129,-34927],[130,1574460],[131,-69854],[132,1539534],[133,-3657418],[135,2570],[137,-2293577],[139,-34927],[140,-2143512],[141,5141],[142,2570],[143,1516840],[145,-32357],[146,1516840],[148,-34927],[149,-2264965],[150,1516840],[151,1484484],[152,-3975864],[154,-34927],[155,1516840],[159,-34927],[160,-2417600],[163,-34927],[164,1516840],[166,-34927],[167,1516840],[171,-2296148],[175,1516840],[178,-2417600],[180,-4294310],[181,1516840],[186,-2447474],[190,1516840],[193,1516840],[201,168538],[202,732624],[203,189840],[204,168538],[205,700984],[206,158200],[208,-466606],[209,-933212],[210,168538],[211,700984],[212,158200],[214,-466606],[215,11133647],[217,-1879846],[218,98684],[219,-174351],[220,5875930],[221,-519529],[222,-267222],[223,-1879846],[224,98684],[225,-174351],[227,-1978531],[229,-168538],[230,-98684],[233,197368],[234,365906],[235,296053],[237,84269],[240,197368],[243,365906],[244,330979],[246,182953],[254,-365906],[257,365906],[261,2307195],[262,267222],[263,133611],[265,168538],[266,84269],[267,98684],[268,102271],[269,267222],[270,232295],[271,-1160958],[272,186540],[273,98684],[274,96114],[275,98684],[276,-1258626],[277,269792],[278,232295],[279,-1105908],[280,182953],[281,49342],[282,49342],[283,217880],[284,182953],[285,-1206713],[286,133611],[287,98684],[288,98684],[289,98684],[290,-1256055],[291,267222],[292,182953],[293,49342],[294,49342],[295,49342],[296,-1359431],[297,217880],[298,133611],[301,168538],[302,84269],[303,4708226],[304,4708226],[305,-1228673],[306,-5607462],[307,1389284],[308,4708226],[309,-1228673],[310,-5607462],[311,1389284],[354,98684],[404,3486658],[406,-5239406],[409,-6806421],[419,-3836005],[423,-1978531],[428,3957061],[433,-5813],[434,-7899296],[435,420844],[442,267222],[450,-69854],[454,34927],[466,-31640],[472,-511144],[474,4921573],[478,4180537],[479,4453573],[482,-2477348],[483,168538],[485,-900037],[486,-6469345],[489,-1516840],[490,4931203],[491,1308227],[492,-1809211],[493,-6940789],[494,-1117876]]]
T=10**7
def toint(M):
 M=M.copy().tocsr();a=np.rint(12*M.data).astype(np.int64);assert max(abs(12*M.data-a))<1e-7;M.data=a;return M
def tovec(x):
 a=np.rint(12*x).astype(np.int64);assert max(abs(12*x-a))<1e-7;return a
mu=np.zeros(H.shape[0],dtype=np.int64);nu=np.zeros(Ek.shape[0],dtype=np.int64)
for i,j in certu:mu[i]=j
for i,j in certe:nu[i]=j
assert (mu>=0).all()
hi,ki=toint(H),toint(Ek)
assert len(mu)+len(nu)<2000 and max(max(abs(mu)),max(abs(nu)))<10**9 and max(max(abs(hi.data)),max(abs(ki.data)))<20000
v=12*T*(-c2.astype(np.int64))-hi.T@mu-ki.T@nu
ub0=sum(int(a)*int(b)for a,b in zip(mu,tovec(zu)))+sum(int(a)*int(b)for a,b in zip(nu[:-3],tovec(ze)))
rem=[max(0,int(a.max()))for a in (v[:F],v[F:F+Y],v[F+Y:-ftot],v[-ftot:])]
assert rem==[0,648,24,0] and ub0==46900328268 and list(nu[-3:])==[-1809211,-6940789,-1117876]
scale=12*T;B=ub0+433*rem[0]+99*rem[1]+8316*rem[2]+70*rem[3]
import fractions
print('scaled upper coefficients',B,*[12*int(t) for t in nu[-3:]],scale)
print('conditional P lower table by D, L; column values in L=10..20')
def fmax(d,l):
 return min(l,(B+12*int(nu[-3])*l-scale*d)//(-12*int(nu[-2])))
def plow(d,l):
 return 4*l-3*fmax(d,l)-fmax(d-2,l)
for d in range(384,391):
 print(d,[plow(d,l) for l in range(10,21)])
assert [plow(384,l)for l in (15,16,17)]==[37,41,45]
print('PASS original full finite domain and all exact integral coefficients; no division in LP certificate')