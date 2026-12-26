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

certu,certe=[(1, 5373), (11, 15625), (12, 16678), (16, 30135), (19, 28324), (21, 15989), (22, 22901), (68, 58620), (87, 711), (98, 128617), (108, 127177), (128, 9457), (130, 9457), (132, 4728), (134, 10689), (137, 20471), (140, 6286), (146, 6286), (162, 2186), (165, 6069), (166, 8116), (168, 2116), (170, 8116), (173, 14185), (216, 14185), (247, 2160), (256, 2160), (260, 28388), (262, 39420), (265, 14185), (266, 14185), (267, 20185), (268, 14185), (269, 14185), (280, 25227), (343, 720), (344, 1440), (356, 14185), (362, 18914), (403, 1440), (410, 28370), (439, 7941)], [(0, 2822839), (1, 5993853), (2, -15027192), (3, -12916107), (4, 367656), (5, 1040989), (6, 1252729), (13, -581933), (14, -573992), (15, -987091), (18, -361568), (21, -336341), (23, -336341), (24, -723135), (25, -573992), (26, -566051), (27, -987091), (28, -361568), (29, -351406), (30, -708942), (33, -336341), (35, -336341), (36, -723135), (39, -361568), (41, -361568), (42, -723135), (47, 6476), (48, 9457), (49, 4728), (50, 4728), (51, 9457), (52, 17205), (56, 6476), (59, 6476), (61, 6476), (62, 12953), (66, 6571), (68, 6286), (69, 12571), (71, 12571), (74, 18571), (82, 18571), (85, 12571), (96, 6000), (99, 6000), (102, 6000), (107, 6000), (109, 12000), (110, 6000), (113, 2963), (116, 14963), (124, 14357), (128, 8357), (130, 8357), (132, 8357), (133, 16714), (140, 14357), (146, 8357), (149, 14357), (152, 8357), (155, 8357), (201, 619018), (202, 720), (204, 619018), (206, -720), (207, -505536), (208, -506976), (209, -508416), (210, 619018), (212, -720), (213, -505536), (214, -506976), (215, 625523), (217, 14194), (218, 14194), (219, 361568), (220, 885980), (221, 625523), (222, 347374), (223, 14194), (224, 14194), (225, 361568), (226, 885980), (229, 361568), (230, 871786), (231, 637523), (232, 646979), (233, 14185), (234, 28370), (235, 28370), (236, 383462), (237, 332742), (238, 631237), (239, 645422), (240, 20471), (241, 645422), (242, 369467), (243, 34656), (244, 34656), (245, 383653), (246, 342199), (247, 630430), (248, 644615), (249, 7093), (250, 21278), (251, 21278), (252, 376846), (253, 335106), (254, 637523), (255, 651708), (256, 369753), (257, 28370), (258, 334083), (259, 630430), (260, 644615), (261, 353698), (262, 21278), (263, 335106), (264, 637523), (265, 14185), (266, 328014), (267, 651708), (268, 14185), (269, 28370), (270, 28370), (271, 381581), (272, 342199), (273, 651708), (274, 14185), (275, 651708), (276, 375753), (277, 28370), (278, 28370), (279, 381581), (280, 342199), (281, 644615), (282, 7093), (283, 21278), (284, 21278), (285, 382846), (286, 335106), (287, 651708), (288, 14185), (289, 651708), (290, 375753), (291, 28370), (292, 342199), (293, 644615), (294, 7093), (295, 644615), (296, 368660), (297, 21278), (298, 335106), (299, 637523), (301, 14185), (302, 328014), (303, 2160), (305, -616858), (306, -617578), (307, -307349), (309, -619018), (310, -617578), (311, -309509), (401, 637523), (402, -619018), (403, 987091), (404, 75044), (406, -1743573), (407, 361568), (409, 723135), (412, 619018), (413, -4319), (414, 343063), (415, -514175), (417, 67108)]
sc=1000000
def mki(a):
 a=a.tocsr(copy=True);v=np.rint(a.data*12).astype('int64')
 assert np.max(np.abs(a.data*12-v))<1e-7
 a.data=v;return a
U=mki(U);E=mki(E)
u=np.array([-int(round(12*x)) for x in rs]+[int(round(12*x))for x in eu],dtype=np.int64);e=np.array([int(round(12*x))for x in rhs+ee],dtype=np.int64)
L=np.zeros(U.shape[0],dtype='int64');M=np.zeros(E.shape[0],dtype='int64')
for i,v in certu:L[i]=v
for i,v in certe:M[i]=v
assert min(L)>=0
# At most 2000 additions per column, each <=2e12 in absolute value (fits int64).
assert U.shape[0]+E.shape[0]<2000
assert max(np.abs(L).max(),np.abs(M).max())<=10**8 and max(np.abs(U.data).max(),np.abs(E.data).max())<=20000
A=U.T@L+E.T@M;target=np.zeros(len(A),dtype=np.int64);target[:F]=12*sc
res=target-A
rem=[max(0,int(z.max()))for z in (res[:F],res[F:F+Y],res[F+Y:])]
# The 016 totals <= 433; actual star totals exactly 99, far assignments total=99*84.
b=sum(int(l)*int(r) for l,r in zip(L,u))+sum(int(l)*int(r)for l,r in zip(M,e));v=b+sum(x*z for x,z in zip([433,99,8316],rem))
print("Integer weighted objective, shortfall allowances, strict upper:",b,rem,Fraction(v,12*sc));assert v<391*12*sc
Fc=12*np.array(tr).T@L
print('Fano payment',FFdata['ct'],ftot,[int(Fc[fsign==s].min())for s in [0,1]], "scaled by",12*sc)
assert [int(Fc[fsign==s].min())for s in [0,1]]==[10499904,1562400] and ftot==51 and FFdata["ct"]==56155
print("PASS every 016 row, every Y-colored matched star and far-cell pair under reversal therefore D<=390")
