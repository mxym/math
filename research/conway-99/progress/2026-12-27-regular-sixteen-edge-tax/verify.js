'use strict';const ck=(v,m)=>{if(!v)throw Error(m)};

const pc=x=>{let m=0;for(;x;x&=x-1)m++;return m},fb=x=>31-Math.clz32(x&-x),V=4095;
const cycpars=[[12],[3,9],[4,8],[5,7],[6,6],[3,3,6],[3,4,5],[4,4,4],[3,3,3,3]];
function families(size){let cycles=[],a=0;for(let n of size){cycles.push(Array.from({length:n},(_,i)=>a+i));a+=n}
let NN=Array(12).fill(0),I=Array.from({length:12},(_,i)=>i),gg=[],add=(x,y)=>{NN[x]|=1<<y;NN[y]|=1<<x};for(let C of cycles){let l=C.length;if(l>3){let g=I.slice();for(let i=0;i<l;i++)g[C[i]]=C[(i+1)%l];gg.push(g);g=I.slice();for(let i=0;i<l;i++)g[C[i]]=C[(l-i)%l];gg.push(g)}else{let g=I.slice();for(let i=0;i<l;i++)g[C[i]]=C[(i+1)%l];gg.push(g);g=I.slice();g[C[1]]=C[2];g[C[2]]=C[1];gg.push(g)}for(let i=0;i<l;i++)add(C[i],C[(i+1)%l])}
for(let i=1;i<cycles.length;i++)if(size[i]===size[i-1]){let g=I.slice();cycles[i].forEach((x,j)=>{let y=cycles[i-1][j];g[x]=y;g[y]=x});gg.push(g)}
let ss=new Set(),lu=[];let pairs=[];function pm(v,ms){if(!v){pairs.push(ms);return}let i=fb(v),rem=v^(1<<i),av=rem&~NN[i];while(av){let j=fb(av);av&=av-1;pm(rem^(1<<j),ms.concat((1<<i)|(1<<j)))}}pm(V,[]);
let reps=[];const key=x=>x.slice().sort((a,b)=>a-b).join(','), perm=gg.map(g=>Array.from({length:4096},(_,w)=>pc(w)==2?(1<<g[fb(w)])|(1<<g[fb(w&(w-1))]):0));
for(let mat of pairs){if(ss.has(key(mat)))continue;ss.add(key(mat));let que=[mat];for(let z=0;z<que.length;z++)for(let g of perm){let y=que[z].map(w=>g[w]),k=key(y);if(!ss.has(k)){ss.add(k);que.push(y)}}
let adj=NN.slice();for(let m of mat){let i=fb(m),j=fb(m&(m-1));adj[i]|=1<<j;adj[j]|=1<<i}reps.push({adj,orbit:que.length,mat})}
return [pairs.length,reps]}
function boards(adj,cb){let prs=[],idx=Array(4096).fill(-1);for(let j=1;j<12;j++)for(let i=0;i<j;i++)if(!(adj[i]>>j&1)){let w=(1<<i)|(1<<j);idx[w]=prs.length;prs.push(w)}
let tr=[],tp=[],dom=prs.map(()=>[]);for(let w=1;w<4096;w++)if(pc(w)==3){let pp=[];for(let k=w;k;k&=k-1)pp.push(idx[w^(k&-k)]);if(pp.some(i=>i<0))continue;let t=tr.length;tr.push(w);tp.push(pp);for(let i of pp)dom[i].push(t)}
let use=Array(prs.length).fill(0),ls=[];function rec(){let b=null;for(let i=0;i<prs.length;i++)if(!use[i]){let op=dom[i].filter(t=>tp[t].every(j=>!use[j]));if(!op.length)return false;if(!b||b.length>op.length)b=op}if(!b)return cb(ls);
for(let t of b){ls.push(tr[t]);tp[t].forEach(k=>use[k]=1);let ok=rec();tp[t].forEach(k=>use[k]=0);ls.pop();if(ok)return true}return false}return rec()}

function iso(ls,seedA,seedB){let ar=Array.from({length:12},()=>[]);for(let b of ls){let v=[];for(let t=b;t;t&=t-1)v.push(fb(t));for(let i=0;i<3;i++)ar[v[i]].push([v[(i+1)%3],v[(i+2)%3]])}
function fn(col){let n=3;
while(true){let sig=col.map((k,i)=>k*1e8+0);
let comb=col.map((k,i)=>k+'|'+ar[i].map(([u,v])=>Math.min(col[u],col[v])*16+Math.max(col[u],col[v])).sort((a,b)=>a-b).join(','));
let names=[...new Set(comb)].sort();let next=comb.map(k=>names.indexOf(k));
if(names.length===12){let masks=ls.map(x=>{let m=0;for(let y=x;y;y&=y-1)m|=1<<next[fb(y)];return m}).sort((a,b)=>a-b);return masks.join(',')}
if(new Set(col).size===names.length){let counts=names.map((_,i)=>next.flatMap((s,j)=>s===i?[j]:[])).filter(s=>s.length>1).sort((a,b)=>a.length-b.length);let ks=counts[0].map(j=>{let c=next.slice();c[j]=names.length;return fn(c)});ks.sort();return ks[0]}
col=next}}
let col=Array(12).fill(0);col[seedA]=1;col[seedB]=2;return fn(col)}
function classify(all){let seen=new Set(),reps=[],freq=[];for(let ls of all){let mask=ls[0],u=fb(mask),v=fb(mask&(mask-1)),key=iso(ls,u,v);if(seen.has(key))continue;reps.push(ls);
for(let x=0;x<12;x++)for(let y=0;y<12;y++)if(x!==y&&ls.some(b=>(b>>x&1)&&(b>>y&1)))seen.add(iso(ls,x,y))}return [seen.size,reps]}

function clan(ls,goal){
 const L=ls.length,adj=ls.map((w,i)=>ls.reduce((s,x,j)=>s+((j!=i&&!!(w&x))<<j),0));
 let best=null,score=-1;function rec(P,seq){if(seq.length==goal){let c=ls.reduce((s,w,i)=>s+(seq.includes(i)?0:Math.min(5,seq.filter(t=>ls[t]&w).length)**2),0);if(c>score){score=c;best=seq.slice()}return}
 while(P){if(pc(P)<goal-seq.length)return;let i=fb(P);P&=P-1;rec(P&adj[i],seq.concat(i))}}
rec((1<<L)-1,[]);return best}

function acSetup(m){let blocks=Math.ceil(m.sz/32),step=blocks*m.sz,tab=new Int32Array(step*3);for(let u=0;u<m.sz;u++)for(let v=0;v<m.sz;v++){let z=m.prod[u*m.sz+v],ix=u*blocks+(v>>5);if(z===4)tab[ix+2*step]|=1<<(v&31);if([0,2,4].includes(z)){tab[ix+step]|=1<<(v&31);if(u!==v)tab[ix]|=1<<(v&31)}}
return {blocks,step,tab}}
function AC(m,bb,ds,rr,cc,nr){let {blocks,step,tab}=bb,mat=new Int32Array(ds.length*blocks);let todo=0;for(let i of rr){todo|=1<<i;for(let v of ds[i])mat[i*blocks+(v>>5)]|=1<<(v&31)}
while(todo){let q=31-Math.clz32(todo&-todo);todo&=todo-1;let off=q*blocks;
 for(let i of rr)if(i!==q){let d=ds[i],k=cc[i][q]?2:(nr?1:0),v0=k*step,changed=false;
  for(let a=0;a<d.length;a++){let u=d[a],j=v0+u*blocks,ok=false;for(let t=0;t<blocks;t++)if(mat[off+t]&tab[j+t]){ok=true;break}if(!ok){if(!changed){d=ds[i].slice();ds[i]=d;changed=true}if(a!==d.length-1)d[a]=d[d.length-1];d.pop();a--;if(!d.length)return false}}
 if(changed){let iz=i*blocks;mat.fill(0,iz,iz+blocks);for(let v of d)mat[iz+(v>>5)]|=1<<(v&31);todo|=1<<i}}
 }return true}

function gauge(model0,E,eta){let {items}=model0,I=Array.from({length:items.length},(_,i)=>i),key=x=>x.l+':'+x.z,i2=new Map(items.map((x,i)=>[key(x),i])),out=[];
if(E===5){out=[I,I.map(i=>i2.get(items[i].l+':'+[(7-items[i].z[0])%7]))]}
else{const p=(a,b)=>((a[0]*b[0]-a[1]*b[1]+a[2]*b[2])%7+7)%7;
 let ar=Array.from({length:343},(_,i)=>[i%7,Math.floor(i/7)%7,Math.floor(i/49)]);
 let pos=ar.filter(a=>p(a,a)===1),neg=ar.filter(a=>p(a,a)===6);
 for(let x of pos)for(let y of neg)if(p(x,y)===0&&(!eta||x.every((v,j)=>(v+y[j])%7===(j<2?1:0))))for(let z of pos)if(p(x,z)===0&&p(y,z)===0){
 let tr=new Map();for(let i of ar)tr.set(i.join(','),x.map((_,j)=>(i[0]*x[j]+i[1]*y[j]+i[2]*z[j])%7).join(','));
 out.push(I.map(i=>i2.get(items[i].l+':'+tr.get(items[i].z.join(',')))))}}return out}

function model(baseN,eta){
let items=[],bas=[],p=(x,y)=>{let v=3*x.l.reduce((a,b,i)=>a+b*y.l[i],0)+(baseN===5?4:3)*x.sl*y.sl+x.z.reduce((a,b,i)=>a+(baseN===5||i!==1?1:-1)*b*y.z[i],0);return mod(v)};
const mod=x=>(x%7+7)%7;
let nn=baseN===5?5:3, dim=baseN===5?1:3;for(let i=0;i<nn;i++){let ll=Array.from({length:nn},(_,j)=>i===j?2:4);bas.push({l:ll,sl:ll.reduce((a,b)=>a+b,0),z:Array(dim).fill(0)})}
if(baseN!==5)bas.push({l:[4,4,4],sl:12,z:[eta,eta,0]});
for(let j=0;j<3**nn;j++){let v=j,l=[],sl=0;for(let i=0;i<nn;i++){let e=v%3*2;l.push(e);sl+=e;v=Math.floor(v/3)}
for(let a=0;a<7**dim;a++){let x=a,z=[];for(let i=0;i<dim;i++){z.push(x%7);x=Math.floor(x/7)}let u={l,z,sl};if(p(u,u)!==2)continue;let vvs=bas.map(b=>p(u,b));if(vvs.every(n=>n===0||n===2||n===4)){u.vs=vvs;items.push(u)}}}
let keys=items.map(x=>x.l+':'+x.z), bidx=bas.map(x=>keys.indexOf(x.l+':'+x.z));if(bidx.some(i=>i<0))throw 'missing basis';
let sz=items.length,prod=new Uint8Array(sz*sz);for(let i=0;i<sz;i++)for(let j=0;j<=i;j++)prod[i*sz+j]=prod[j*sz+i]=p(items[i],items[j]);let M={items,bidx,prod,sz,bas};M.sym=gauge(M,baseN,eta);M.ac=acSetup(M);return M}
function assignBoard(ls,base,modl,cap=0,lim=1e8,budget=20,alt=false){let {items,bidx,prod,sz}=modl;let rest=Array.from({length:ls.length},(_,i)=>i).filter(i=>!base.includes(i)).sort((i,j)=>base.filter(t=>ls[j]&ls[t]).length-base.filter(t=>ls[i]&ls[t]).length);let L=rest.length;
let cc=rest.map(i=>rest.map(j=>i===j?false:!!(ls[i]&ls[j])));let use=new Uint8Array(sz);bidx.forEach(v=>use[v]=1);
let dom=rest.map(i=>items.map((u,j)=>j).filter(j=>(cap||!use[j])&&base.every((b,a)=>!(ls[i]&ls[b])||items[j].vs[a]===4)));
let n0=0,res=null,sol=Array(L).fill(-1);const ok=(p,force)=>force?p===4:p===0||p===2||p===4;
function step(ds,rr,remain,sy,bb){if(rr.length>=3&&!AC(modl,modl.ac,ds,rr,cc,remain))return false;if(++n0>lim)throw Error('limit');if(!rr.length){res=sol.slice();return true}
if (rr.length>1){let low=0;for(let ix=0;ix<rr.length;ix++){let i=rr[ix],min=99;for(let u of ds[i]){let v=items[u].vs.reduce((s,h)=>s+(h===2),0);for(let j=0;j<L;j++)if(!rr.includes(j)&&prod[u*sz+sol[j]]===2)v++;if(v<min)min=v;if(!min)break}low+=min;if(low>bb)return false;
for(let iy=0;iy<ix;iy++){let j=rr[iy];if(cc[i][j])continue;let has=false;for(let u of ds[i]){for(let v of ds[j]){let y=prod[u*sz+v];if(y===0||y===4){has=true;break}}if(has)break}if(!has)low++;if(low>bb)return false;}}}

let best=-1,sc=Infinity;for(let i of rr){if(!ds[i].length)return false;if(ds[i].length<sc){best=i;sc=ds[i].length}}
let rem=rr.filter(j=>j!==best);let vis=sy.length>1?new Uint8Array(sz):null;for(let v of ds[best]){if(vis&&vis[v])continue;if(vis)for(let g of sy)vis[g[v]]=1;let cost=use[v];if(cost>remain)continue;
let c2=items[v].vs.filter(z=>z===2).length;
for(let h=0;h<L;h++)if(!rr.includes(h)&&prod[v*sz+sol[h]]===2)c2++;
if(c2>bb)continue;let nr=remain-cost;use[v]++;let nd=ds.slice(),alive=true,total=0;
for(let j of rem){let f=cc[best][j],l=ds[j].filter(u=>use[u]<=nr&&ok(prod[v*sz+u],f));if(!l.length){alive=false;break}nd[j]=l;let mn=255;for(let x of l)if(use[x]<mn)mn=use[x];total+=mn;if(total>nr){alive=false;break}}
sol[best]=v;if(alive&&step(nd,rem,nr,sy.length>1?sy.filter(g=>g[v]===v):sy,bb-c2)){use[v]--;return true}use[v]--}return false}
let yes=step(dom,Array.from({length:L},(_,i)=>i),cap,modl.sym,budget);return {yes,n0,rest,res}}

let counts=[],all=[];for(let p of cycpars){let [nm,ss]=families(p),n=0;ck(nm===ss.reduce((a,s)=>a+s.orbit,0),'marked matching coverage');
for(let q of ss)boards(q.adj,ls=>{ck(ls.length===16&&Array.from({length:12},(_,i)=>ls.filter(w=>w>>i&1).length).every(x=>x===4),'regular packing');n++;all.push(ls.slice());return false});counts.push([p.join('+'),nm,ss.length,n])}
ck(all.length===10832,'triangle decompositions');let [nlabel,reps]=classify(all);ck(reps.length===574,'isomorphic boards');
let mods=[model(5,0),model(4,0),model(4,1)];ck(mods.map(m=>m.sz).join()==='189,252,574','space sizes');
for(let m of mods){for(let g of m.sym)ck(g.length===m.sz&&new Set(g).size===m.sz&&g.every(v=>Number.isInteger(v)&&v>=0&&v<m.sz)&&m.bidx.every(i=>g[i]===i),'stabilizer bijection')}
let used=[0,0,0],stat=[0,0,0];for(let ls of reps){let c=clan(ls,5),rr=c||clan(ls,4);ck(rr&&rr.length>=4,'anchor exists');
for(let h of c?[0]:[1,2]){let o=assignBoard(ls,rr,mods[h],8,1e8,20);ck(!o.yes,'low-tax family');used[h]++;stat[h]+=o.n0}}
ck(used.join()==='363,211,211'&&stat.join()==='9885,2981,21905','exact decisions');
const witness=[14,15,[145,530,1044,2320,1154,290,2114,324,265,1057,577,1096,2084,552,644,2184],[[2,4,4,4,4,0],[4,2,4,4,4,0],[4,4,2,4,4,0],[4,4,4,2,0,0],[4,4,4,2,4,0],[4,4,2,4,4,0],[2,4,4,4,4,0],[4,2,4,4,4,0],[4,4,4,0,4,2],[4,2,4,4,4,0],[4,4,2,4,4,0],[4,4,4,4,2,0],[4,4,4,0,4,2],[2,4,4,4,4,0],[4,4,4,4,2,0],[4,4,2,4,4,0]]];let [cost,i2,ls,lv]=witness;
const g5=(a,b)=>((3*a.slice(0,5).reduce((r,t,k)=>r+t*b[k],0)+4*a.slice(0,5).reduce((r,t)=>r+t,0)*b.slice(0,5).reduce((r,t)=>r+t,0)+a[5]*b[5])%7+7)%7;
let du=0,an=0;for(let i=0;i<16;i++){ck(pc(ls[i])===3&&g5(lv[i],lv[i])===2,'witness point');for(let j=0;j<i;j++){let e=g5(lv[i],lv[j]);ck(pc(ls[i]&ls[j])<=1&&[0,2,4].includes(e)&&(!(ls[i]&ls[j])||e===4),'witness pair');du+=Number(String(lv[i])===String(lv[j]));an+=Number(e===2)}}
ck(cost===du&&i2===an&&du===14&&an===15&&Array.from({length:12},(_,i)=>ls.filter(w=>w>>i&1).length).every(x=>x===4),'witness count');
console.log('PASS',JSON.stringify(counts),'10832 to',reps.length,'boards; pivots',used, 'nodes',stat,'formal higher-tax witness',du,an);
