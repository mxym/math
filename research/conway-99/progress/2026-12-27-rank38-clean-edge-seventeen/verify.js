'use strict';const ck=(v,m)=>{if(!v)throw Error(m)};function census(SHAPE){
const pc=x=>{let r=0;for(;x;x&=x-1)++r;return r}, mod=x=>(x%7+7)%7;
let O=SHAPE===0? [[2,11],[3,4],[5,6],[7,8],[9,10]]:[[2,5],[3,4],[6,11],[7,8],[9,10]];
let base=O.map(([x,y])=>(1|(1<<x)|(1<<y)));let tails=[];
for(let w=0;w<4096;w++){if(pc(w)!==3||(w&1)||base.some(x=>pc(x&w)>1))continue;
if([0,2,4,6,8,10].some(x=>((w>>x)&3)===3))continue;tails.push(w)}
let vecs=[];for(let k=0;k<243;k++){let u=k,v=[],s=0,t=0;for(let a=0;a<5;a++){let x=(u%3)*2;u=Math.floor(u/3);v.push(x);s+=x;t+=x*x}let d=mod(2-3*t-4*s*s);for(let z=0;z<7;z++)if(z*z%7==d)vecs.push({v,z,s})}
let prod=vecs.map(a=>vecs.map(b=>mod(3*a.v.reduce((r,x,i)=>r+x*b.v[i],0)+4*a.s*b.s+a.z*b.z)));let vm=vecs.length;
let dom=tails.map(w=>vecs.map((v,i)=>[v,i]).filter(([v])=>base.every((x,i)=> !(x&w)||v.v[i]===4)).map(u=>u[1]));
let pairs=[];for(let j=1;j<12;j++)for(let i=0;i<j;i++)if((i>>1)!=(j>>1))pairs.push((1<<i)|(1<<j));
let pdom=pairs.map(k=>tails.flatMap((w,i)=>(k&w)===k?[i]:[]));let fix=pairs.map(k=>+base.some(w=>(k&w)===k));let unused=pairs.flatMap((w,i)=>!fix[i]?[i]:[]);
let tps=tails.map(w=>unused.filter(k=>(w&pairs[k])===pairs[k]));

const perms=a=>a.length?a.flatMap(x=>perms(a.filter(y=>y!=x)).map(b=>[x,...b])):[[]];
const win=p=>w=>p.reduce((u,j,i)=>u+(((w>>i)&1)<<j),0);
let autos=[];for(let p of perms([1,2,3,4,5]))for(let mask=0;mask<32;mask++){let im=[0,1];p.forEach((j,i)=>im.push(2*j+(mask>>i&1),2*j+1-(mask>>i&1)));let f=win(im);if(base.every(w=>base.includes(f(w))))autos.push(f)}

function nearBoards(){let ok=new Set(unused.map(k=>pairs[k])),adj=Array.from({length:12},(_,i)=>Array.from({length:12},(_,j)=>j).filter(j=>j!=i&&ok.has((1<<i)|(1<<j))));
let tri=[];for(let x of ok)for(let i=0;i<12;i++)if(!(x&(1<<i))&&(x&(x-1))<(1<<i)&&adj[i].filter(j=>x>>j&1).length==2){let ls=adj[i].filter(j=>x>>j&1);tri.push([x,(1<<ls[0])|(1<<i),(1<<ls[1])|(1<<i)])}
let all=[];for(let i=0;i<tri.length;i++)for(let j=0;j<i;j++)if(!tri[i].some(x=>tri[j].includes(x)))all.push(tri[i].concat(tri[j]));
function c6(v){if(v.length==6){if(v[1]>v[5]||!adj[v[0]].includes(v[5]))return;all.push(v.map((j,k)=>(1<<j)|(1<<v[(k+1)%6])));return}
for(let x of adj[v[v.length-1]])if(x>v[0]&&!v.includes(x))c6(v.concat(x))}for(let i=0;i<12;i++)c6([i]);
let seen=new Set(),rep=[];for(let w of all){let key=w.slice().sort((a,b)=>a-b).join(',');if(seen.has(key))continue;let images=autos.map(f=>w.map(f).sort((a,b)=>a-b).join(','));for(let im of images)seen.add(im);rep.push({w:w.map(x=>pairs.indexOf(x)),orbit:new Set(images).size})}
return [all.length,seen.size,rep]}

let cp=new Int32Array(85*19*85);
for(let i=0;i<85;i++)for(let xi=0;xi<dom[i].length;xi++)for(let j=0;j<85;j++)if(i!==j&&pc(tails[i]&tails[j])<=1){let mask=0;for(let y=0;y<dom[j].length;y++){let v=prod[dom[i][xi]][dom[j][y]];if(v===4||(!(tails[i]&tails[j])&&(v===0||v===2)))mask|=1<<y}cp[(i*19+xi)*85+j]=mask}
const fb=x=>31-Math.clz32(x&-x), ALL=t=>((1<<dom[t].length)-1);
let stat={geo:0,runs:0},found=null;
function solveFast(ls){let L=ls.length,dd=ls.map(ALL);
function ac(ds,wk){while(wk){let j=fb(wk);wk^=1<<j;let mv=ds[j];for(let i=0;i<L;i++)if(i!==j){let old=ds[i],v=old,ok=0,offset=ls[i]*19*85+ls[j];while(v){let ix=fb(v);if(cp[offset+85*ix]&mv)ok|=(1<<ix);v&=v-1}if(ok!==old){if(!ok)return false;ds[i]=ok;wk|=1<<i}}}return true}
function rec(ds){stat.runs++;let b=-1,ct=40;for(let i=0;i<L;i++){let m=ds[i];if(!(m&(m-1)))continue;let n=pc(m);if(n<ct){b=i;ct=n}}if(b<0){found=ls.map((t,i)=>[tails[t],vecs[dom[t][fb(ds[i])]]]);return true}
 let m=ds[b];while(m){let x=fb(m),sub=ds.slice();sub[b]=1<<x;let ok=true;for(let i=0;i<L;i++)if(i!==b){sub[i]&=cp[(ls[b]*19+x)*85+ls[i]];if(!sub[i]){ok=false;break}}if(ok&&ac(sub,(1<<L)-1)&&rec(sub))return true;m&=m-1}return false}
return ac(dd,(1<<L)-1)&&rec(dd)}
function fill(ex){let is=fix.slice(),ls=[],ct=0;for(let k of ex)is[k]=1;
function go(){let b=null;for(let k of unused)if(!is[k]){let op=[];for(let t of pdom[k]){let [i,j,l]=tps[t];if(!is[i]&&!is[j]&&!is[l])op.push(t)}if(!op.length)return false;if(!b||b.length>op.length)b=op}if(!b){stat.geo++;return solveFast(ls)}
 for(let t of b){let [i,j,l]=tps[t];is[i]=is[j]=is[l]=1;ls.push(t);let y=go();is[i]=is[j]=is[l]=0;ls.pop();if(y)return true}return false}return go()}

const [raw,nmark,reps]=nearBoards();ck(nmark===raw&&reps.reduce((s,x)=>s+x.orbit,0)===raw,'orbit cover');
ck(vecs.length===189&&tails.length===85&&Math.max(...dom.map(x=>x.length))===19,'vector domains');
for(let {w}of reps)ck(!fill(w),'18-block assignment');
return [raw,reps.length,stat.geo,stat.runs]}
let out=[census(0),census(1)];ck(JSON.stringify(out.map(x=>x.slice(0,3)))===JSON.stringify([[10560,1095,7378],[10551,502,3636]]),'census');
const w17=[[292,{"v":[4,4,4,4,2],"z":0,"s":18}],[1092,{"v":[4,2,4,0,4],"z":0,"s":14}],[644,{"v":[4,4,2,4,4],"z":0,"s":18}],[322,{"v":[2,4,4,4,4],"z":0,"s":18}],[2320,{"v":[4,4,2,4,4],"z":0,"s":18}],[530,{"v":[4,4,4,0,4],"z":2,"s":16}],[1168,{"v":[2,4,4,4,4],"z":0,"s":18}],[552,{"v":[2,4,4,4,4],"z":0,"s":18}],[162,{"v":[4,2,4,4,4],"z":0,"s":18}],[1034,{"v":[4,4,2,4,4],"z":0,"s":18}],[2184,{"v":[4,4,4,4,2],"z":0,"s":18}],[2624,{"v":[4,0,4,2,4],"z":0,"s":14}]];const bb=[(1|4|2048),(1|8|16),(1|32|64),(1|128|256),(1|512|1024)];
const r=bb.map((w,i)=>[w,{v:bb.map((_,j)=>i===j?2:4),z:0,s:18}]).concat(w17);const q=x=>(x%7+7)%7,pc=x=>x.toString(2).replaceAll('0','').length;let collisions=0;
for(let i=0;i<r.length;i++){let [w,x]=r[i];ck(pc(w)===3&&[0,2,4,6,8,10].every(k=>((w>>k)&3)!==3),'witness block');
for(let j=0;j<=i;j++){let [z,y]=r[j],p=q(3*x.v.reduce((a,c,k)=>a+c*y.v[k],0)+4*x.s*y.s+x.z*y.z);
if(i===j)ck(p===2,'norm');else{ck(pc(w&z)<=1&&([0,2,4].includes(p))&&(!(w&z)||p===4),'witness incompatibility');collisions+=Number(JSON.stringify([x.v,x.z])===JSON.stringify([y.v,y.z]))}}}
ck(collisions===16,'17-block witness');console.log('PASS',JSON.stringify(out),'clean edge <=17; a relaxed 17-system exists (16 original equal-residue pairs).');
