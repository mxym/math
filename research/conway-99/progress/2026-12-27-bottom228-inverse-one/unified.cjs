'use strict';
const assert=require('node:assert/strict');
function passesPSD(A){for(let z=0;z<2;z++){let d=1n,m=A.length,B=A.map((r,i)=>r.map((v,j)=>BigInt(z?44*(i==j)+11*v-2:27*(i==j)-9*v+1)));for(let k=0;k<m;k++){let u=k;while(u<m&&B[u][u]==0n){if(B[u].slice(k).some(v=>v!=0n))return false;u++}if(u==m)break;if(u!=k){[B[u],B[k]]=[B[k],B[u]];for(let r of B)[r[k],r[u]]=[r[u],r[k]]}let a=B[k][k];if(a<0n)return false;for(let i=k+1;i<m;i++)for(let j=i;j<m;j++){let num=a*B[i][j]-B[i][k]*B[k][j];if(num%d)throw Error('nonintegral Schur pivot');let p=num/d;if(i==j&&p<0n)return false;B[i][j]=B[j][i]=p}d=a}}return true}


function partials(){const src=[[101,[8064,942472,1541664,15239682,18949248,30429444,129024,2067,32803,16397,8213,201,65633,1106,610,332,4180,6,6,10,36,24,40,40,48]],[160,[8064,942468,7505410,11610272,21055744,25989640,128000,32779,1043,8229,325,16409,65633,586,2130,228,4184,6,34,34,12,12,20,40,48]],[211,[135040,291200,3846160,29397664,13190404,20253704,125440,2059,8211,16457,32817,225,65550,326,594,1100,4208,5,34,20,36,36,24,24,40]]].map(([i,r])=>[i,r.map(m=>Array.from({length:25},(_,j)=>m>>j&1))]),seq=n=>Array.from({length:n},(_,i)=>i),n0=seq(25);function info(M){let S=seq(7).filter(i=>M[i].slice(0,7).includes(1)),T=n0.filter(i=>i>=7&&S.filter(j=>M[i][j]).length==2),X=T.filter(i=>T.some(j=>M[i][j])),C=S.concat(X),D=n0.filter(i=>!C.includes(i)),sg=(i)=>C.filter(j=>M[i][j]);return {S,T,X,C,D,sg,M}}
const list=src.map(([q,M])=>[q,info(M)]),deg=(v,w)=>v<7?1:-1;
function maps(a,b,co=true){let C=b.C,im=Array(25).fill(-1),res=[];function rec(k){if(k==8){res.push(im.slice());return};let v=C[k];for(let w of a.C)if(!im.includes(w)&&(!co||(v<7)!=(w<7))&&C.slice(0,k).every(t=>b.M[v][t]==a.M[w][im[t]])){im[v]=w;rec(k+1);im[v]=-1}}rec(0);return res}
function* overlaps(a,b,im){let bin=b.D.slice();let mask=z=>z.reduce((s,i)=>s+(1<<i),0);let pool=bin.map(v=>{let sg=b.sg(v).map(w=>im[w]),aa=a.D.filter(t=>mask(a.sg(t))==mask(sg));let must=sg.length==2&&sg[0]<7&&sg[1]<7&&!a.M[sg[0]][sg[1]]; // all physical gates for first Y positive diag already represented
return aa.concat(must?[]:[-1]);});
// any unused positive mark on a must be represented if it is a gate of true b-positive opposite pair
let req=a.D.filter(i=>{let sg=a.sg(i);return sg.length==2&&sg.every(j=>j>=7)&&!a.M[sg[0]][sg[1]]});
function* rec(k){if(k===bin.length){if(req.every(i=>im.includes(i)))yield im.slice();return}let v=bin[k];for(let w of pool[k]){if(w>=0){if(im.includes(w)||n0.some(vv=>im[vv]>=0&&b.M[v][vv]!=a.M[w][im[vv]]))continue;im[v]=w;}yield* rec(k+1);im[v]=-1}}yield* rec(0)}
function need3(aa,W,G){
 const n=aa.length,I=seq(n),ut=I.filter(i=>W[i]&& !G[i]),vt=I.filter(i=>G[i]&&!W[i]),ct=I.filter(i=>W[i]*G[i]),pc=x=>{let s=0;while(x){x&=x-1;s++}return s};
 function domain(lx,other,f){const l=other.length,full=1<<l;let pop=new Uint8Array(full),z=new Int8Array(full);for(let m=1;m<full;m++){let bit=m&-m,j=31-Math.clz32(bit);pop[m]=1+pop[m^bit];z[m]=z[m^bit]+f[other[j]]}
 let nbit=I.map(i=>other.reduce((m,j,k)=>m|((aa[i][j]==1)<<k),0)),masks=[];for(let i of lx){
 let fx=other.reduce((m,j,k)=>m|((aa[i][j]==0)<<k),0),targ=-2-ct.reduce((a,j)=>a+aa[i][j]*f[j],0),con=[];for(let j of ct){let fix=I.reduce((s,k)=>s+(aa[i][k]==1&&aa[j][k]==1),0);con.push([nbit[j],2-aa[i][j]-fix])}for(let h=0;h<l;h++){let j=other[h],fix=ct.reduce((s,k)=>s+(aa[i][k]==1&&aa[j][k]==1),0);con.push([nbit[j]|1<<h,2-fix]);}
 for(let h=0;h<l;h++)for(let z=h+1;z<l;z++){let j=other[h],k=other[z],base=I.reduce((s,v)=>s+(aa[j][v]==1&&aa[k][v]==1),0);if(base>=2-aa[j][k])con.push([(1<<h)|(1<<z),1]);}
 let res=[];for(let x=0;x<full;x++){if((x&fx)||z[x]!=targ)continue;if(con.some(([m,h])=>pop[m&x]>h))continue;res.push(x)}if(!res.length)return null;masks.push(res)}return masks}
 let rd=domain(ut,vt,G),cd=domain(vt,ut,W);if(!rd||!cd)return false;
 // Arc consistency: same bit, pairwise capacity with one boundary witness. Both shores retain every feasible value only.
 let own=(A,B,as,bs,other,offset)=>{let ch=0;
 for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++){let a=as[i],b=bs[j],aN=as.reduce((m,k,t)=>m+(aa[a][k]<<t),0),bN=bs.reduce((m,k,t)=>m+(aa[b][k]<<t),0),max=2-ct.reduce((s,k)=>s+(aa[a][k]==1&&aa[b][k]==1),0),mins=[99,99];for(let y of B[j]){let bit=y>>i&1;mins[bit]=Math.min(mins[bit],pc(y&aN))}let ok=A[i].filter(x=>{let bit=x>>j&1;return bit+pc(x&bN)+mins[bit]<=max});if(!ok.length)return -1;if(ok.length!=A[i].length){A[i]=ok;ch++}}
for(let i=0;i<A.length;i++){let req=0,ban=0;for(let j=0;j<B.length;j++){if(B[j].every(z=>z&(1<<i)))req|=1<<j;if(B[j].every(z=>!(z&(1<<i))))ban|=1<<j}
  let ok=A[i].filter(z=>!(z&ban)&&!(req&~z));if(ok.length!=A[i].length){A[i]=ok;ch++}if(!ok.length)return -1;}
 for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){let a=as[i],b=as[j],base=I.reduce((s,v)=>s+(aa[a][v]==1&&aa[b][v]==1),0),max=2-aa[a][b]-base,ok=A[i].filter(x=>A[j].some(y=>pc(x&y)<=max));if(ok.length!=A[i].length){A[i]=ok;ch++}if(!ok.length)return -1;ok=A[j].filter(y=>A[i].some(x=>pc(x&y)<=max));if(ok.length!=A[j].length){A[j]=ok;ch++}if(!ok.length)return -1};return ch}
 for(let h=0;h<200;h++){let p=own(rd,cd,ut,vt),q=own(cd,rd,vt,ut);if(p<0||q<0)return false;if(!p&&!q)break};return [rd,cd,ut,vt,ct]}
function check(a,b,im,need=false){let ix=25,j2=im.map(i=>i<0?ix++:i),n=ix,aa=Array.from({length:n},()=>Array(n).fill(-1));for(let i=0;i<25;i++)for(let j=0;j<25;j++)aa[i][j]=a.M[i][j];for(let i=0;i<25;i++)for(let j=0;j<25;j++)aa[j2[i]][j2[j]]=b.M[i][j];let W=seq(n).map(i=>(i<25?(i<7?1:-1):0)),G=Array(n).fill(0);j2.forEach((t,i)=>G[t]=i<7?1:-1);let H=W.map((f,i)=>f+G[i]),norm=H.reduce((s,x)=>s+x*x,0),nu=H.some(x=>x*x>1);
let cc=0;for(let i=0;i<n;i++)for(let j=0;j<i;j++){let s=0;for(let t=0;t<n;t++)if(aa[i][t]==1&&aa[j][t]==1)++s;if(s>2-(aa[i][j]==1))return [false,norm,nu];if(s==2&&aa[i][j]<0)aa[i][j]=aa[j][i]=0;}
// necessary integral 125 rows constraints with prospective shared-station capacities (exact enumeration)
let ut=seq(n).filter(i=>W[i]!=0&&G[i]==0),vt=seq(n).filter(i=>W[i]==0&&G[i]!=0),ct=seq(n).filter(i=>W[i]*G[i]!=0),sizes=[];
for(let [lx,other,field]of [[ut,vt,G],[vt,ut,W]])for(let i of lx){let un=other.filter(j=>aa[i][j]<0),targ=-2-ct.reduce((s,j)=>s+field[j]*aa[i][j],0);if(un.filter(j=>field[j]<0).length< -targ|| un.filter(j=>field[j]>0).length<targ)return [false,norm,nu];let cs=0;for(let k=0;k<(1<<un.length);k++){let tot=0,ok=true;for(let h=0;h<un.length;h++)if(k>>h&1)tot+=field[un[h]];if(tot!=targ)continue;for(let j of ct){let cn=0;for(let s=0;s<n;s++)if(aa[i][s]==1&&aa[j][s]==1)cn++;for(let h=0;h<un.length;h++)if((k>>h&1)&&aa[j][un[h]]==1)cn++;if(cn>2-aa[i][j]){ok=false;break}}if(ok){cs++;break}}if(!cs)return [false,norm,nu]}let zz=need3(aa,W,G);if(!zz)return [false,norm,nu];return [true,norm,nu,j2,aa,zz]}
const pc=x=>{let s=0;while(x){x&=x-1;s++}return s};
function finish(A,Z,limit=100000,store12=false){let [rd,cd,ut,vt,ct]=Z,n=A.length,I=seq(n),nr=ut.length,nc=vt.length,res=Array(nr).fill(-1),nodes=0,limitHit=false,pass=0,sav=[];
 let ord=seq(nr).sort((i,j)=>rd[i].length-rd[j].length),
 rmax=ut.map(i=>ut.map(j=>2-A[i][j]-I.reduce((s,k)=>s+(A[i][k]==1&&A[j][k]==1),0))),
 cross=ut.map(i=>vt.map(j=>2-ct.reduce((s,k)=>s+(A[i][k]==1&&A[j][k]==1),0))),
 vn=vt.map(j=>vt.reduce((s,k,h)=>s+((A[j][k]==1)<<h),0));
 function go(d,ds){if(++nodes>limit){limitHit=true;return false}if(d==nr){pass++;if(store12)sav.push(res.slice());return true}let i=ord[d],orig=ut[i];
 for(let x of rd[i]){let okay=true;for(let h=0;h<d;h++){let t=ord[h];if(pc(x&res[t])>rmax[i][t]){okay=false;break}}if(!okay)continue;res[i]=x;
 for(let h=0;h<=d&&okay;h++){let l=ord[h],m=res[l];for(let j=0;j<nc&&okay;j++){let c=(m>>j&1)+pc(vn[j]&m);for(let e=0;e<=d;e++){let s=ord[e];if(A[ut[l]][ut[s]])c+=(res[s]>>j&1)}if(c>cross[l][j])okay=false}}if(!okay)continue;
 let next=ds.map((ls,h)=>ls.filter(z=>(z>>i&1)==(x>>h&1)));if(next.some(ls=>ls.length<1))continue;if(go(d+1,next)&&!store12)return true;if(limitHit)return false;}res[i]=-1;return false;}
 go(0,cd);return [pass,limitHit,nodes,sav]}
function aut(a){let M=a.M,colors=seq(25).map(i=>i<7?0:1);for(let h=0;h<25;h++){let c=colors.map((k,i)=>JSON.stringify([k,...seq(25).filter(j=>M[i][j]).map(j=>colors[j]).sort((a,b)=>a-b)])),ord=[...new Set(c)].sort(),d=c.map(k=>ord.indexOf(k));if(new Set(colors).size==ord.length)break;colors=d}let pm=Array(25).fill(-1),rec=(i)=>{if(i==25){ret.push(pm.slice());return}for(let j=0;j<25;j++)if(!pm.includes(j)&&colors[i]==colors[j]&&seq(i).every(k=>M[i][k]==M[j][pm[k]])){pm[i]=j;rec(i+1);pm[i]=-1}},ret=[];rec(0);return ret}
function key(im,aa,bb){let s=null;for(let g of aa)for(let h of bb){let k=h.map(j=>im[j]>=0?g[im[j]]:-1).join('.');if(s==null||k<s)s=k}return s}

let C=[],dfs=[];for(let[n,a]of list)for(let[m,b]of list)if(n<=m){let seen=new Set,aa=aut(a),bb=aut(b);assert.equal(aa.length,8);assert.equal(bb.length,8);for(let x of maps(a,b))for(let im of overlaps(a,b,x)){let sig=key(im,aa,bb);if(seen.has(sig))continue;seen.add(sig);let r=check(a,b,im);if(!r[0]||r[1]!=28)continue;assert.equal(r[2],false);if(n==211){let z=finish(r[4],r[5],1e7,true);assert.equal(z[1],false);assert.equal(z[0],550);let L=r[5],cnt=0;for(let rr of z[3]){let M=r[4].map(q=>q.slice());L[2].forEach((i,k)=>L[3].forEach((j,h)=>M[i][j]=M[j][i]=rr[k]>>h&1));assert.ok(M.every(r=>r.every(x=>x==0||x==1)));if(passesPSD(M))cnt++}assert.equal(cnt,0);dfs.push(z[2]);continue}
let A=r[4],j2=r[3],W=seq(A.length).map(i=>i<25?(i<7?1:-1):0),G=seq(A.length).map(()=>0);j2.forEach((i,h)=>G[i]=h<7?1:-1);let H=W.map((x,i)=>x+G[i]),V=seq(A.length).filter(i=>H[i]),D=seq(A.length).filter(i=>!H[i]);assert.equal(D.length,11);assert.equal(V.length,28);let hit=[0,1,7,8,11,13,9,14].map(k=>V.indexOf(j2[k])).concat(V.findIndex(i=>H[i]==1&&W[i]==1));C.push({n,m,A:V.map(i=>V.map(j=>A[i][j])),dv:V.map(i=>D.reduce((s,j,k)=>s+(A[i][j]<<k),0)),ddd:D.map(i=>D.reduce((s,j,k)=>s+(A[i][j]<<k),0)),sig:V.map(i=>H[i]),hit});}}
assert.deepEqual(dfs,[2725,4042]);assert.equal(C.length,4);console.log('complement shapes:',C.length,'; double-211 completions: 550+550, PSD survivors 0');return C;}
function census(){const ps=[0,1,2],seq=n=>Array.from({length:n},(_,i)=>i),pc=n=>((n&1)>0)+((n&2)>0)+((n&4)>0),rng=n=>seq(n+1);
let danger=[];let ncase=0,cores=0,rels=0,hcount=0,best=0,bmat=null,by=[0,0],hist={},vps=0,fac={},want=0;
function calc(a,masks,adj){let k=25,ns=seq(k),mask=masks.concat(Array(25-masks.length).fill(0)),es=ns.flatMap(i=>ns.filter(j=>j<i&&adj[i][j]).map(j=>[i,j])),count=0,rrs=[];const bit=i=>1<<i, pcount=x=>{let a=0;while(x){x&=x-1;a++}return a}, nb=ns.map(i=>ns.reduce((s,j)=>s+(adj[i][j]<<j),0)),full=2**25-1;
for(let r=0;r<3;r++)for(let s=r+1;s<3;s++){if(a&&r==0&&s==1)continue;let R=1<<r,S=1<<s,T=ns.filter(i=>(mask[i]&R)&&(mask[i]&S));if(T.length!=2)continue;
for(let h of [0,1]){let t=T[h],u=T[1-h],rr=ns.filter(i=>adj[t][i]&&(mask[i]&R)&&!(mask[i]&S)),ss=ns.filter(i=>adj[u][i]&&(mask[i]&S)&&!(mask[i]&R));if(rr.length!=1||ss.length!=1)continue;let j=rr[0],l=ss[0];if(j==l||adj[t][u]||adj[t][l]||adj[u][j]||adj[j][l])continue;
let an=[t,u,j,l],use=ns.filter(i=>!an.includes(i)&&an.every(x=>!adj[i][x])),z0=use.filter(i=>(mask[i]&R)&&!(mask[i]&S)),z1=use.filter(i=>(mask[i]&S)&&!(mask[i]&R));
for(let x of z0)for(let y of z1){if(!adj[x][y])continue;
let e=z0.filter(i=>i!=x&&!adj[i][x]&&!adj[i][y]);let f=z1.filter(i=>i!=y&&!adj[i][x]&&!adj[i][y]);if(!e.length||!f.length)continue;
let bb=3-r-s,BB=1<<bb,stock=ns.reduce((z,i)=>z+((mask[i]&BB?1:0)<<i),0),Z=ns.filter(i=>!(mask[i]&(R|S))),n0=mask.filter(x=>!x).length,Zplus=Z.filter(i=>mask[i]),zminus=Z.filter(i=>!mask[i]);
function passes(kill){let sel=full^kill;if(pcount(sel&stock)!=6)return false;let edges=0,deg=0,dbl=0,zero=0;
for(let q=sel;q;){let bit=q&-q,i=31-Math.clz32(bit);q^=bit;let yy=nb[i]&sel;if(yy&(yy-1))return false;if(yy>bit){edges++;let a=Boolean(stock&bit),b=Boolean(stock&yy);if(!a&&!b)zero++;if(a&&b)dbl++;}}
return edges==3&&dbl==1&&zero==0 }
let any=false;for(let q of e)for(let t0 of f){if(adj[q][t0]||any)continue;let used=an.concat([x,y,q,t0]).reduce((v,i)=>v|(1<<i),0);let eligible=Zplus.filter(z=>!(nb[z]&used));
 function extend(ii,set,num){if(num+Math.min(zminus.length,4)>=4){let add=0;for(let z=0;z<4-num;z++)add|=1<<zminus[z];if(passes(used|set|add))return true}
 if(num>=4)return false;for(let i=ii;i<eligible.length;i++){let k=eligible[i];if(!(nb[k]&set)&&extend(i+1,set|1<<k,num+1))return true}return false}
 if(extend(0,0,0))any=true;
}if(any){count++;rrs.push([r,s,t+3,u+3,j+3,l+3,x+3,y+3,bb])}}
}}
if(count>=2)danger.push([count,a,mask.slice(),es,rrs]);if(count){hcount++;hist[count]=(hist[count]||0)+1;if(count>best){best=count;bmat=[a,mask,es];void 0}by[a]=Math.max(by[a],count)}}
for(let a of [0,1])for(let n7=0;n7<=2;n7++)for(let n3=0;n3<=2-n7-a;n3++)for(let n5=0;n5<=2-n7;n5++)for(let n6=0;n6<=2-n7;n6++){
let nums=[n3,n5,n6];if(!nums.some((n,h)=>n+n7==2&&(!a||h!=0)))continue;if(!a&&(n3>n5||n5>n6)||a&&n5>n6)continue;
let mask=[...Array(n3).fill(3),...Array(n5).fill(5),...Array(n6).fill(6),...Array(n7).fill(7)],k=mask.length,ci=seq(k),lim=ps.map(i=>8+(a&&i<2?1:0)-mask.filter(m=>m>>i&1).length);if(k+lim.reduce((a,b)=>a+b,0)>25)continue;
let cntc=ncase++;if(want&&want!=cntc+1)continue;
let adj=seq(25).map(()=>new Uint8Array(25)),ed=ci.flatMap(i=>ci.filter(j=>j<i&&pc(mask[i]&mask[j])<=1).map(j=>[i,j])),ds=Array(k).fill(0);
function cm(e){
if(e<ed.length){cm(e+1);let [i,j]=ed[e];if(ds[i]>=pc(mask[i])||ds[j]>=pc(mask[j]))return;adj[i][j]=adj[j][i]=1;ds[i]++;ds[j]++;cm(e+1);ds[i]--;ds[j]--;adj[i][j]=adj[j][i]=0;return}
for(let i of ci)for(let j=0;j<i;j++)if(pc(mask[i]&mask[j])+ci.reduce((s,l)=>s+adj[i][l]*adj[j][l],0)>2-adj[i][j])return;
let caps=ci.map(i=>ps.map(j=>2-(mask[i]>>j&1)-(a&&j<2?(mask[i]>>(1-j)&1):0)-ci.reduce((s,h)=>s+adj[i][h]*(mask[h]>>j&1),0)));if(caps.flat().some(x=>x<0))return;
let pat=ci.map(i=>{let c=pc(mask[i])-ds[i],ls=[];for(let x=0;x<=Math.min(c,caps[i][0]);x++)for(let y=0;y<=Math.min(c-x,caps[i][1]);y++)if(c-x-y<=caps[i][2])ls.push([x,y,c-x-y]);return ls});if(pat.some(ls=>!ls.length))return;
let cc=mask.slice(),L=lim.slice(),allocate=ci.map(()=>null);cores++;
function wings(i){if(i<k){for(let v of pat[i]){if(ps.some(c=>v[c]>L[c]))continue;
// If identical core color and identical core neighborhood, order the leaf triples to avoid permutations.
if(ci.some(j=>j<i&&mask[i]==mask[j]&&ci.every(h=>h==i||h==j||adj[i][h]==adj[j][h])&&allocate[j]!=null&&allocate[j].join('')>v.join('')))continue;
allocate[i]=v;for(let c of ps)L[c]-=v[c];wings(i+1);for(let c of ps)L[c]+=v[c];allocate[i]=null;}return}
let total=cc.length,ends=ps.map(()=>[]);for(let j of ci)for(let c of ps)for(let u=0;u<allocate[j][c];u++){let h=cc.length;cc.push(1<<c);adj[j][h]=adj[h][j]=1;ends[c].push(h)}
let free=ps.map(c=>[]);for(let c of ps)for(let u=0;u<L[c];u++){free[c].push(cc.length);cc.push(1<<c)}
for(let e01=0;e01<=Math.min(L[0],L[1]);e01++)for(let e02=0;e02<=Math.min(L[0]-e01,L[2]);e02++)for(let e12=0;e12<=Math.min(L[1]-e01,L[2]-e02);e12++){let d0=L[0]-e01-e02,d1=L[1]-e01-e12,d2=L[2]-e02-e12;if((d0|d1|d2)&1)continue;
let sz=[0,0,0],E=[];for(let [x,y,n]of[[0,1,e01],[0,2,e02],[1,2,e12],[0,0,d0/2],[1,1,d1/2],[2,2,d2/2]])for(let z=0;z<n;z++){let j=free[x][sz[x]++],h=free[y][sz[y]++];adj[j][h]=adj[h][j]=1;E.push([j,h])}
rels++;calc(a,cc,adj);for(let [j,h]of E)adj[j][h]=adj[h][j]=0}
for(let j of ci)for(let h=total;h<cc.length;h++)adj[j][h]=adj[h][j]=0;cc.length=total;
}
wings(0)}
cm(0);void 0}
assert.equal(ncase,18);assert.equal(cores,397);assert.equal(rels,75625);assert.equal(hcount,48502);assert.deepEqual(by,[16,12]);console.log('H support census',ncase,cores,rels,hcount,hist);return danger;}

function fill(H,pm,dv,ddd){let M=Array.from({length:39},()=>Array(39).fill(0));for(let i=0;i<28;i++){for(let j=0;j<28;j++)M[i][j]=H[pm[i]][pm[j]];for(let d=0;d<11;d++)M[d+28][i]=M[i][d+28]=dv[i]>>d&1}for(let i=0;i<11;i++)for(let j=0;j<11;j++)M[28+i][28+j]=ddd[i]>>j&1;return M}
const seq=n=>Array.from({length:n},(_,i)=>i),ns=seq(28),pop=x=>{let k=0;while(x){x&=x-1;k++}return k},isNeg=i=>i>=3;
function mk(a,m,E){let A=ns.map(()=>Array(28).fill(0)),add=(i,j)=>A[i][j]=A[j][i]=1;if(a)add(0,1);m.forEach((x,i)=>seq(3).forEach(k=>{if(x>>k&1)add(k,i+3)}));E.forEach(([x,y])=>add(3+x,3+y));return A}
function recs(H){let out=[];for(let r=0;r<3;r++)for(let s=r+1;s<3;s++){if(H[r][s])continue;let t=ns.filter(i=>i>=3&&H[i][s]&&H[i][r]);if(t.length!=2)continue;for(let z of [0,1]){let t1=t[z],t2=t[z^1],k1=ns.find(i=>i>=3&&H[i][t1]&&H[i][r]&&!H[i][s]),k2=ns.find(i=>i>=3&&H[i][t2]&&H[i][s]&&!H[i][r]);if(k1==null||k2==null)continue;let L=[t1,t2,k1,k2];if(H[t1][t2]||H[t1][k2]||H[t2][k1]||H[k1][k2])continue;let V=ns.filter(i=>i>=3&&!L.includes(i)&&L.every(j=>!H[j][i]));for(let x of V)for(let y of V)if(H[x][r]&&!H[x][s]&&H[y][s]&&!H[y][r]&&H[x][y])out.push([r,s,t1,t2,k1,k2,x,y,3-r-s]);}}return out}
const Schurs=new WeakMap;
function sch(H){if(Schurs.has(H))return Schurs.get(H);let rr=[0,1].map(k=>{
let a=k?-2:1,b=k?11:-9,di=k?44:27;
let B=ns.map(i=>ns.map(j=>(di+1e-8)*(i==j)+a+b*H[i][j]).concat(ns.map(j=>+(i==j))));
for(let i of ns){let j=i;for(let t=i+1;t<28;t++)if(Math.abs(B[t][i])>Math.abs(B[j][i]))j=t;if(Math.abs(B[j][i])<1e-12)return null;[B[i],B[j]]=[B[j],B[i]];let d=B[i][i];for(let u=i;u<56;u++)B[i][u]/=d;for(let t of ns){if(t==i)continue;let z=B[t][i];for(let u=i;u<56;u++)B[t][u]-=z*B[i][u]}}
let K=B.map(r=>r.slice(28)),sum=K.map(r=>r.reduce((s,t)=>s+t,0)),total=sum.reduce((s,t)=>s+t,0),M=new Map,diag=new Map;
function get(u){let z=M.get(u);if(z)return z;let rows=[],ss=0;for(let t=u;t;t&=t-1){let i=31-Math.clz32(t&-t);rows.push(i);ss+=sum[i]}let ts=Float64Array.from(ns,j=>rows.reduce((s,i)=>s+K[i][j],0));M.set(u,z=[rows,ss,ts]);return z}
function dp(u,v){let [R,s,n]=get(u),[T,t,m]=get(v);return a*(1-a*total-b*(s+t))-b*b*R.reduce((z,i)=>z+m[i],0)}
function dd(u){if(!diag.has(u))diag.set(u,di+dp(u,u));return diag.get(u)}
return{dp,dd,a,b,di};});Schurs.set(H,rr);return rr}
function quick(H,GG,nd,ddd,ready){if(GG.some(k=>!k))return true;
for(let g of GG){let d=ready.map(i=>g.dd(nd[i]));if(d.some(z=>z < -1e-5))return false;let A=d.map((z,i)=>[z]);for(let i=0;i<d.length;i++)for(let j=0;j<i;j++){let bij=g.dp(nd[ready[i]],nd[ready[j]])+g.b*(ddd[ready[i]]>>ready[j]&1);if(bij*bij>d[i]*d[j]+1e-4*Math.max(1,Math.abs(bij)**2,Math.abs(d[i]*d[j])))return false;}
if(ready.length==11){let B=ready.map((u,i)=>ready.map((v,j)=>i==j?d[i]+1e-7:g.dp(nd[u],nd[v])+g.b*(ddd[u]>>v&1)));for(let i=0;i<11;i++){let t=B[i][i];if(t< -1e-4)return false;if(t<1e-7)break;for(let l=i+1;l<11;l++)for(let h=l;h<11;h++)B[l][h]=B[h][l]=B[l][h]-B[l][i]*B[h][i]/t;}}}return true}
const EQ=new WeakMap;function esch(H){if(EQ.has(H))return EQ.get(H);let L=1048576n,aa=[0,1].map(k=>{let a=k?-2n:1n,b=k?11n:-9n,di=k?44n:27n;
let B=ns.map(i=>ns.map(j=>L*(di*BigInt(i==j)+a+b*BigInt(H[i][j]))+BigInt(i==j)).concat(ns.map(j=>BigInt(i==j))));let prev=1n;
for(let i=0;i<28;i++){let q=B[i][i];if(q===0n)return null;if(q<0n)return {bad:true};for(let j=0;j<28;j++)if(j!==i){let h=B[j][i];for(let z=0;z<56;z++)if(z!==i)B[j][z]=(q*B[j][z]-h*B[i][z])/prev;B[j][i]=0n}prev=q}
let det=prev,K=B.map(r=>r.slice(28)); for(let i of ns)for(let j of ns){let x=0n;for(let v of ns)x+=(L*(di*BigInt(i===v)+a+b*BigInt(H[i][v]))+BigInt(i===v))*K[v][j];assert.equal(x,det*BigInt(i===j))}let sum=K.map(r=>r.reduce((s,t)=>s+t,0n)),total=sum.reduce((s,t)=>s+t,0n),M=new Map,diag=new Map;
function get(u){let z=M.get(u);if(z)return z;let rows=[],ss=0n;for(let t=u;t;t&=t-1){let i=31-Math.clz32(t&-t);rows.push(i);ss+=sum[i]}let ts=ns.map(j=>rows.reduce((s,i)=>s+K[i][j],0n));M.set(u,z=[rows,ss,ts]);return z}
function dp(u,v){let [R,s,n]=get(u),[T,t,m]=get(v);return a*det-L*(a*a*total+a*b*(s+t)+b*b*R.reduce((z,i)=>z+m[i],0n))}
function dd(u){if(!diag.has(u))diag.set(u,di*det+dp(u,u));return diag.get(u)}
return {dp,dd,a,b,det,di}});EQ.set(H,aa);return aa}
function ePSD(B){let n=B.length,prev=1n;for(let k=0;k<n;k++){let i=k;while(i<n&&B[i][i]==0n){if(B[i].slice(k).some(x=>x))return false;i++}if(i===n)return true;if(i!==k){[B[i],B[k]]=[B[k],B[i]];for(let r of B)[r[i],r[k]]=[r[k],r[i]]}let q=B[k][k];if(q<0n)return false;for(let u=k+1;u<n;u++)for(let v=u;v<n;v++){let val=(q*B[u][v]-B[u][k]*B[k][v])/prev;if(u===v&&val<0n)return false;B[u][v]=B[v][u]=val}prev=q}return true}
function equick(H,nd,ddd,R){let G=esch(H);for(let g of G){if(!g)continue;if(g.bad)return false;let d=R.map(i=>g.dd(nd[i]));if(d.some(x=>x<0n))return false;let B=R.map((u,i)=>R.map((v,j)=>i===j?d[i]:g.dp(nd[u],nd[v])+g.det*g.b*BigInt(ddd[u]>>v&1)));for(let i=0;i<R.length;i++)for(let j=0;j<i;j++)if(B[i][j]*B[i][j]>d[i]*d[j])return false;if(!ePSD(B))return false}return true}
function emb(O,H,rec,limit=100000,PSD=false){let {A,dv,ddd,hit,sig}=O,mat=ns.map(i=>ns.reduce((m,j)=>m+(H[i][j]<<j),0)),hc=ns.map(i=>ns.map(j=>pop(mat[i]&mat[j]))),
cap=ns.map(i=>ns.map(j=>pop(dv[i]&dv[j]))),G=ns.map(i=>Array(28).fill(0).map((_,j)=>A[i][j])),
pm=Array(28).fill(-1),rev=Array(28).fill(-1),used=0,ord=[],nodes=0,leaves=0,found=false;
let twins=ns.map(i=>ns.reduce((z,j)=>(i!=j&&(i<3)==(j<3)&&((mat[i]^mat[j]) &~(1<<i|1<<j))==0)?z|1<<j:z,0));
let compatible=(i,j,h,k)=>(A[i][j]<0||A[i][j]==H[h][k])&&(cap[i][j]+hc[h][k]<=2-H[h][k]);
let idds=seq(11),nd=Array(11).fill(0);function validVertex(i,h){
 if((sig[i]==1)!=(h<3)||rev[h]!=-1)return false;
 for(let j of ord)if(!compatible(i,j,h,pm[j]))return false;
 for(let d=0;d<11;d++)if(pop(dv[i]&ddd[d])+pop(mat[h]&nd[d])>2-(dv[i]>>d&1))return false;
 for(let j of ord)if(H[h][pm[j]]){let v=dv[i];while(v){let b=v&-v,d=31-Math.clz32(b);v^=b;if(pop(dv[j]&ddd[d])+pop(mat[pm[j]]&nd[d])+1>2-(dv[j]>>d&1))return false}}
 return true}
function add(i,h,plus){if(plus){pm[i]=h;rev[h]=i;ord.push(i)}else{pm[i]=rev[h]=-1;ord.pop()}used^=1<<h;let v=dv[i];while(v){let b=v&-v,d=31-Math.clz32(b);v^=b;nd[d]^=1<<h}}
 for(let z=0;z<hit.length;z++){let i=hit[z],h=rec[z];if(!validVertex(i,h))return [0,0,0];add(i,h,true)}
 let full=seq(11).map(d=>ns.reduce((s,j)=>s+((dv[j]>>d&1)<<j),0)),g=sch(H);function walk(){if(++nodes>limit)return 2;if(ord.length>15){let usedI=ord.reduce((s,i)=>s|(1<<i),0),ready=idds.filter(d=>(full[d]&~usedI)==0);if(ready.length&&!quick(H,g,nd,ddd,ready)&&!equick(H,nd,ddd,ready))return 0}if(ord.length==28){let M=fill(H,pm,dv,ddd);leaves++;return passesPSD(M)?1:0}let bv=-1,bl;
 for(let i=0;i<28;i++)if(pm[i]==-1){let ls=ns.filter(h=>validVertex(i,h));if(!ls.length)return 0;if(bv<0||ls.length<bl.length){bv=i;bl=ls;if(ls.length==1)break}}
 let seen=0;for(let h of bl){if((twins[h]&seen))continue;seen|=1<<h;add(bv,h,true);let status=walk();add(bv,h,false);if(status)return status}return 0}
 let ok=walk();return[ok,nodes,leaves]}

function canonRec(H,r){let neg=ns.slice(3),P=[r[0],r[1],r[8]],ps=P.map((j,i)=>P.slice(i+1).map(h=>H[j][h]).join('')).join(''),lab=neg.map(i=>{let m=P.reduce((s,k,j)=>s+(H[k][i]<<j),0),q=r.slice(2,8).indexOf(i);return m*7+q+1}),ls=i=>lab[i-3],reach=i=>neg.filter(j=>H[i][j]),core=neg.filter(i=>reach(i).length>=2),leaves=neg.filter(i=>reach(i).length==1),res=[];for(let u of leaves){let v=reach(u)[0];if(u<v&&reach(v).length==1)res.push([ls(u),ls(v)].sort((a,b)=>a-b).join('.'))}res.sort();let iso=neg.filter(i=>reach(i).length===0).map(ls).sort((i,j)=>i-j);assert(iso.every(x=>x===0));let groups=new Map;for(let k of core){let v=ls(k);if(!groups.has(v))groups.set(v,[]);groups.get(v).push(k)}let pp=[...groups.keys()].sort((a,b)=>a-b).map(x=>groups.get(x));let best=null;function go(o,ix){if(ix==pp.length){let ar=o.map((i,h)=>ls(i)+':'+o.slice(0,h).map(j=>H[i][j]).join('')+':'+reach(i).filter(v=>leaves.includes(v)).map(ls).sort((a,b)=>a-b).join('.')).join(';');if(best==null||ar<best)best=ar;return}let g=pp[ix];if(g.length>2)throw Error('too many');go(o.concat(g),ix+1);if(g.length==2)go(o.concat(g.slice().reverse()),ix+1)}go([],0);return ps+'|'+best+'|'+res.join(',')+'|'+iso.length}
const N=seq(25);function compare(A,B,starts,stop=100000){
 let I=N,deg=(i,j)=>2-A[i][j],ca=A.map((r,i)=>r.map((e,j)=>I.filter(k=>r[k]&&A[j][k]))),cb=B.map((r,i)=>r.map((e,j)=>I.filter(k=>r[k]&&B[j][k]))),pm=N.map(i=>-1),inverse=N.map(i=>-1),O=[];
 function valid(i,k){return pm[i]<0&&inverse[k]<0&&O.every(u=>A[i][u]===B[k][pm[u]])}
 function add(i,k){pm[i]=k;inverse[k]=i;O.push(i)}
 function undo(){let i=O.pop(),k=pm[i];inverse[k]=pm[i]=-1}
 for(let [i,k]of starts){if(!valid(i,k))return [0,[],0];add(i,k)}
 let out=[],nodes=0;
 function dfs(){if(++nodes>stop)throw Error('stop');let branch=null;
 for(let i of O)for(let j of O)if(j<i){let U=ca[i][j],V=cb[pm[i]][pm[j]],common=U.filter(u=>V.includes(pm[u])).length,need=U.length+V.length-common-deg(i,j);if(need<=0)continue;
 let choices=U.filter(u=>pm[u]<0).flatMap(u=>V.filter(v=>valid(u,v)).map(v=>[u,v]));if(!choices.length)return;if(!branch||branch.length>choices.length)branch=choices;}
 if(!branch){out.push(pm.slice());return}for(let [u,v] of branch){add(u,v);dfs();undo()}}
 dfs();let unique=[...new Map(out.map(z=>[z.join(','),z])).values()];return[nodes,unique,0]}



const M211=[135040,291200,3846160,29397664,13190404,20253704,125440,2059,8211,16457,32817,225,65550,326,594,1100,4208,5,34,20,36,36,24,24,40].map(k=>N.map(i=>k>>i&1));
let l=[0,1,7,8,11,13,9,14],M=M211,cache=new Map;
function sw(r){return[r[1],r[0],r[3],r[2],r[5],r[4],r[7],r[6],r[8]]}
function gl(v,w){let m=l.map((x,i)=>w.slice(0,8).indexOf(v[i])),key=m.join(',');if(!cache.has(key)){let S=l.flatMap((q,i)=>m[i]>=0?[[q,l[m[i]]]]:[]),[n,a]=compare(M,M,S);let legal=a.some(p=>l.every((x,i)=>l.every((y,j)=>p[x]!=y||v[i]==w[j])));cache.set(key,legal)}return cache.get(key)}
const P=partials(),D=census().sort((x,y)=>y[0]-x[0]),C=new Map;assert.equal(D.length,40525); const [lo,hi]=process.argv.slice(2).map(Number);let L=lo||0,R=hi||D.length;assert(L>=0&&R<=D.length&&L<R);let exact=0,countBy={},survived=0;for(let k=L;k<R;k++){let [c,a,m,E,rs]=D[k];assert.equal(c,rs.length);let H=mk(a,m,E),cand=rs.map((r,i)=>rs.flatMap((v,j)=>j!==i&&[r,sw(r)].some(x=>[v,sw(v)].some(y=>gl(x,y)))?[j]:[]));let tested=Array(c).fill(null);function test(i){if(tested[i]!==null)return tested[i];let r=rs[i],sr=sw(r),key=[canonRec(H,r),canonRec(H,sr)].sort()[0];if(!C.has(key)){let yes=false;all:for(let x of [r,sr])for(let p of P){let [ok,n,v]=emb(p,H,x,1e7);assert.notEqual(ok,2);exact+=v;if(ok){yes=true;break all}}C.set(key,yes)}return tested[i]=C.get(key)}
for(let i=0;i<c;i++){let js=cand[i].filter(j=>j>i);if(js.length&&test(i)){for(let j of js)if(test(j)){console.log('BAD',k,i,j);throw Error('surviving pair')}}}countBy[c]=(countBy[c]||0)+1;if((k+1)%500===0)console.log('CHECK',k+1,'/',R,'cache',C.size,'direct full PSD',exact)}
console.log('PASS slice',L,R,'no compatible pair of actual distinct marks',countBy,C.size,exact);