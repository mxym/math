'use strict';function verify(SHAPE){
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

let bvec=base.map((_,i)=>vecs.findIndex(v=>v.z===0&&v.v[i]===2&&v.v.every((x,j)=>i===j||x===4)));
let other=[...new Set(dom.flat())].filter(v=>!bvec.includes(v));let n0=other.length,iq=[];
let adj=other.map((v,i)=>new Set(other.map((u,j)=>v!==u&&[0,2,4].includes(prod[v][u])?j:null).filter(z=>z!==null)));
function bt(r,p,x){if(!p.size&&!x.size){iq.push(r.map(i=>other[i]));return}
let w=[...p,...x].reduce((best,z)=>best===null||[...p].filter(j=>adj[z].has(j)).length>[...p].filter(j=>adj[best].has(j)).length?z:best,null);
for(let v of [...p].filter(j=>!adj[w].has(j))){bt(r.concat(v),new Set([...p].filter(j=>adj[v].has(j))),new Set([...x].filter(j=>adj[v].has(j))));p.delete(v);x.add(v)}}
bt([],new Set(other.map((_,i)=>i)),new Set());

let dist={},tests=[0,0],cls=[];
for(let rec of iq){dist[rec.length+5]=(dist[rec.length+5]||0)+1;let f=(u,i)=>vecs[u].v[i]!==4,def=(u,v)=>prod[u][v]!==4;
 if(rec.length===5){let ok=false;
 for(let s=0;s<5;s++)for(let t=0;t<s;t++){let d=rec.filter(v=>f(v,s)&&f(v,t));for(let x of d)if(d.filter(y=>y!==x&&def(x,y)).length>=2){ok=true}}
 if(!ok)throw Error('missing ten obstruction');tests[0]++}
 else if(rec.length===9){let found=false;
 for(let s=0;s<5;s++)if(rec.every(u=>f(u,s))){for(let b of rec)if(rec.every(v=>v===b||def(v,b))){
 let ds=rec.filter(x=>x!==b);let ns=Array.from({length:5},(_,i)=>i).filter(i=>i!==s);let parts=ns.map(i=>ds.filter(u=>f(u,i)));
 if(parts.every(g=>g.length===2&&def(g[0],g[1]))&&ds.every(v=>parts.filter(g=>g.includes(v)).length===1))found=true
 }}
 if(!found)throw Error('missing large partition');tests[1]++}
}
return [dist,tests]}
for(let s=0;s<2;s++){let [h,t]=verify(s);if(JSON.stringify(h)!=='{"7":15,"8":160,"9":20,"10":20,"14":10}'||String(t)!=='20,10')throw Error('census');console.log('PASS',s,h,'all 20+10 obstruction families')}