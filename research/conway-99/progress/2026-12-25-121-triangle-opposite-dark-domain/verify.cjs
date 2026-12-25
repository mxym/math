// Independent replay. Fix only sign labels on the first wing, and label word differences first.
// All 15^4 ordered four-matchings are tried for each distance d = 0,...,6.
'use strict';
const assert=require('node:assert/strict');
function match(a){if(!a.length)return [[]];let t=[];for(let j=1;j<a.length;j++)for(const m of match(a.slice(1).filter(k=>k!=a[j]))) t.push([[a[0],a[j]],...m]);return t;}
const ms=match([0,1,2,3,4,5]), perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], labels=(p,w,neg)=>p.map(([a,b])=>(2*a+(((w>>a)&1)^neg))*12+2*b+(((w>>b)&1)^neg));
const inter=(a,b)=>a.filter(x=>b.includes(x)).length;
const pair=(a,b)=>(a<b?a+256*b:b+256*a);
function hex(a,b,f){let e=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(f[i]!=j)e.push(pair(a[i],b[j]));return e}
let counts={};function add(k){counts[k]=(counts[k]||0)+1}
for(let d=0;d<=6;d++){
 const w=(1<<d)-1;
 let U=ms.map(m=>labels(m,0,0)), V=ms.map(m=>labels(m,0,1)), X=ms.map(m=>labels(m,w,0)),Y=ms.map(m=>labels(m,w,1));
 for(const u of U)for(const v of V)for(const x of X)for(const y of Y){
 const f=inter(u,x),g=inter(v,y),h=inter(u,y),k=inter(v,x);
 const same=f+g,opp=h+k,r=3-d+same-opp;
 if(r<0||r>5||!opp||Math.max(h,k)>1)continue;
 if(same&&Math.max(f,g)>1)continue;
 const tag=[r,d,same,opp].join('/');
 
 const common=[...u,...v].filter(a=>x.includes(a)||y.includes(a));
 const dark=[...new Set([...u,...v,...x,...y])];const p=[...x,...y];
 for(const f1 of perms)for(const f2 of perms){
 let e=hex(u,v,f1),z=hex(x,y,f2);
 if(common.some((a,i)=>common.slice(i+1).some(b=>e.includes(pair(a,b))!=z.includes(pair(a,b)))))continue;
 if(opp==2){let a=u.find(i=>y.includes(i)),b=v.find(i=>x.includes(i));if(!e.includes(pair(a,b)))continue}
 add(tag+':C');
 let old=new Map();function edge(a,b){if(!old.has(a))old.set(a,new Set());if(!old.has(b))old.set(b,new Set());old.get(a).add(b);old.get(b).add(a)}
 for(let i=0;i<12;i+=2)edge(150+i,151+i);
 for(const c of dark){edge(c,150+Math.floor(c/12));edge(c,150+c%12)}
 for(const j of [...e,...z])edge(j%256,Math.floor(j/256))
 let good=true;
 for(const [u,a] of old)for(const [v,b] of old){if(u>=v)continue;let n=0;for(const t of a)if(b.has(t))n++;if(n>2-Number(a.has(v)))good=false;}
 if(good)add(tag+':P');
 }
 }}
console.log(counts);assert.deepEqual(Object.keys(counts).filter(k=>k.endsWith(':P')).sort(),['0/2/0/1:P','0/3/1/1:P','0/3/2/2:P','1/2/1/1:P']);assert.equal(counts['2/2/2/1:C'],1152);assert.equal(counts['1/3/2/1:C'],1296);assert.equal(counts['1/2/1/1:P'],192);

