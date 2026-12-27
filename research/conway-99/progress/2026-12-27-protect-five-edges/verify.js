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

let bvec=base.map((_,i)=>vecs.findIndex(v=>v.z===0&&v.v[i]===2&&v.v.every((x,j)=>i===j||x===4)));
let other=[...new Set(dom.flat())].filter(v=>!bvec.includes(v));let n0=other.length,iq=[];
let adj=other.map((v,i)=>new Set(other.map((u,j)=>v!==u&&[0,2,4].includes(prod[v][u])?j:null).filter(z=>z!==null)));
function bt(r,p,x){if(!p.size&&!x.size){iq.push(r.map(i=>other[i]));return}
let w=[...p,...x].reduce((best,z)=>best===null||[...p].filter(j=>adj[z].has(j)).length>[...p].filter(j=>adj[best].has(j)).length?z:best,null);
for(let v of [...p].filter(j=>!adj[w].has(j))){bt(r.concat(v),new Set([...p].filter(j=>adj[v].has(j))),new Set([...x].filter(j=>adj[v].has(j))));p.delete(v);x.add(v)}}
bt([],new Set(other.map((_,i)=>i)),new Set());

function priceOne(others,m=17,bound=100){
const cl=bvec.concat(others),k=cl.length, cp=(x)=>pc(x), num=Array.from({length:k},(_,i)=>i), isB=num.map(i=>i<5?1:0),allow=cl.map(id=>vecs[id].v.reduce((s,w,i)=>s+((w===4)<<i),0));
let sets=[],single=[];for(let mask=1;mask<1<<k;mask++){let iii=num.filter(i=>(mask>>i)&1);if(iii.some((i,a)=>iii.slice(0,a).some(j=>prod[cl[i]][cl[j]]===4)))continue;let bits=0;for(let i of iii)bits|=allow[i];let cap=Math.floor((1+2*pc(bits))/3);
sets.push([iii,cap]);if((mask&(mask-1))===0)single[iii[0]]=cap}
let rows=num.map(()=>[]),rsv=sets.map(q=>q[1]);sets.forEach(([u],i)=>u.forEach(j=>rows[j].push(i)));
let x=Array(k).fill(0),best=99,ex=null,excount=0,ns=0;
function rec(j,n,price){
 if(price>=Math.min(bound,best))return;if(j===k){if(n===0){best=price;ex=x.slice();excount++}return}ns++;
 let mx=rows[j].reduce((b,i)=>Math.min(b,rsv[i]),Math.min(single[j],n));
 for(let w=0;w<=mx;w++){let co=(w+isB[j])*(w+isB[j]-1)/2;if(price+co>=Math.min(best,bound))break;x[j]=w;for(let i of rows[j])rsv[i]-=w;let rs=0;for(let jj=j+1;jj<k;jj++)rs+=rows[jj].reduce((b,i)=>Math.min(b,rsv[i]),single[jj]);if(rs>=n-w)rec(j+1,n-w,price+co);for(let i of rows[j])rsv[i]+=w}}
rec(0,m-5,0);return [best,ns,ex]}

let bins={14:{},15:{}},large=0;for(let rec of iq){
 if(rec.length===9){let found=false;for(let s=0;s<5;s++)if(rec.every(u=>vecs[u].v[s]!==4)){for(let b of rec)if(rec.every(v=>v===b||prod[v][b]!==4)){
 let ds=rec.filter(x=>x!==b),ps=[0,1,2,3,4].filter(i=>i!==s).map(i=>ds.filter(u=>vecs[u].v[i]!==4));
 if(ps.every(g=>g.length===2&&prod[g[0]][g[1]]!==4)&&ds.every(x=>ps.filter(g=>g.includes(x)).length===1))found=true}}
 ck(found,'14-vertex clique shape');large++;continue}
 for(let m of [14,15]){let [v]=priceOne(rec,m);let k=rec.length+5;bins[m][k]=Math.min(v,bins[m][k]??99)}
}ck(large===10&&iq.length===225,'all maximal groups');
ck(JSON.stringify(bins[14])==='{"7":9,"8":6,"9":7,"10":5}','fourteen stocks');
ck(JSON.stringify(bins[15])==='{"7":11,"8":7,"9":9,"10":7}','fifteen stocks');
return [bins,large]}
for(let s=0;s<2;s++)console.log('PASS saturated edge',s,census(s));
for(let [m,cost] of [[14,3],[15,6],[16,8],[17,10]])if(5*(m-13)>2*cost)throw Error('saturated correction');
if(6*10395+33264!==6*15939||6*32+96!==6*48)throw Error('elimination');
console.log('PASS 48D <= 15939 + (17/6) O + (2/5) Zpair.');