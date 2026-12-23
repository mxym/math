// Node.js standard library only. Deliberately does not use the further 28-site filters.
'use strict';const assert=require('node:assert/strict');
function boxbase(){
const pc=Array.from({length:65536},(_,x)=>{let n=0;while(x){x&=x-1;n++}return n}),M=[53,77,83,106,154,166,169,212],T=Array.from({length:8},(_,i)=>M.reduce((s,m,j)=>s+((m>>i&1)<<j),0));
const bits=(x)=>{let r=[];while(x){let b=x&-x;r.push(31-Math.clz32(b));x^=b}return r};
const def=A=>Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>(i<j&&pc[A[i]&A[j]]==1)?(1<<i)|(1<<j):0)).flat().filter(Boolean);let dr=def(M),dc=def(T),ls=[];
function rec(a,left){if(a.length==8){ls.push([...a]);return}let e=dr[a.length];for(let i of bits(left)){let h=dc[i];if(bits(e).some(r=>pc[M[r]&h]>1)||bits(h).some(c=>pc[T[c]&e]>1))continue;
if(a.some((j,k)=>pc[e&dr[k]]+pc[h&dc[j]]>2))continue;
let ok=true;for(let r of bits(e))for(let c of bits(h)){let na=1+a.filter((j,k)=>(dr[k]>>r&1)&&(dc[j]>>c&1)).length;if(na>2-(M[r]>>c&1))ok=false}if(ok)rec([...a,i],left^(1<<i))}}
rec([],255);return {pc,M,T,bits,dr,dc,ls}}

function five_nonadj(){const B=boxbase(),{M,T,bits,pc,dr,dc,ls}=B,out={},mx={},arr=[];
for(let ro=0;ro<8;ro++)for(let co=0;co<8;co++)if(!(M[ro]>>co&1)){let fp=255^(T[co]|(1<<ro)),fm=255^(M[ro]|(1<<co)),a=dr.filter(x=>(x&fp)==x),b=dc.filter(x=>(x&fm)==x);if(a.length!=1||b.length!=1)continue;let i=dr.indexOf(a[0]),j=dc.indexOf(b[0]);for(let p of ls){
let H=dr.map((v,h)=>v|(dc[p[h]]<<8)),cnt=new Int8Array(64);for(let h of H)for(let x of bits(h&255))for(let y of bits(h>>8))cnt[x*8+y]++;let h1=H[i],h2=H[p.indexOf(j)],mandatory=h1==h2?[h1]:[h1,h2],F=fp|(fm<<8),no=(1<<ro)|(1<<(8+co));if(mandatory.some(w=>(w&no)||!(w&fp)||!((w>>8)&fm)))continue;let G=[];for(let v of H)if(!(v&no)&&(!mandatory.includes(v))&&(v&fp)&&((v>>8)&fm))G.push(v);for(let x of bits(fp))for(let y of bits(fm))for(let d=0;d<2-(M[x]>>y&1)-cnt[8*x+y];d++)G.push(1<<x|1<<(8+y));let cs=Array(16).fill(0);for(let m of mandatory)for(let j of bits(m&F))cs[j]++;let stay=bits(F),tot=0,improved=0,par=Array.from(mandatory);
function go(s,k){if(!k){if(stay.some(j=>cs[j]!=2))return;tot++;if(par.some((v,i)=>par.slice(i+1).some(w=>!(v&w))))improved++;return}for(let l=s;l<=G.length-k;l++){let v=G[l],b=bits(v&F);if(b.some(j=>cs[j]>=2))continue;b.forEach(j=>cs[j]++);par.push(v);go(l+1,k-1);par.pop();b.forEach(j=>cs[j]--)}}go(0,5-mandatory.length);let label=mandatory.length;if(!out[label])out[label]={};out[label][improved]=(out[label][improved]||0)+1;arr.push([ro,co,ls.indexOf(p),tot,improved]);}}
return {out,arr}}
const r=five_nonadj(),by=Array(1820).fill(0);for(const [ro,co,k,tot,used] of r.arr) by[k]+=used;
assert.equal(boxbase().ls.length,1820);assert.deepEqual(r.out,{1:{6:2000},2:{4:1576,5:2456}});assert.equal(Math.max(...by),72);assert.equal(Math.max(...r.arr.map(t=>t[4])),6);
console.log('matchings',by.length,'surviving signature multiplicities',r.out,'max across 32 root pairs',Math.max(...by));

