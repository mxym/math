const cnt=x=>{let s=0;for(;x;x&=x-1)s++;return s};const cs=(n,k)=>{let a=[];for(let i=0;i<1<<n;i++)if(cnt(i)==k)a.push(i);return a};const blocks=cs(9,4),pc=Array.from({length:512},(_,i)=>cnt(i));
function canon(fs){
const k=fs.length,n=9+k,nb=Array(n).fill(0);for(let j=0;j<k;j++){let m=fs[j];nb[9+j]=m;for(let i=0;i<9;i++)if(m>>i&1)nb[i]+=1<<(9+j)}
let best=null;
function go(part){
while(1){let nxt=[],more=false;for(const C of part){if(C.length===1){nxt.push(C);continue}let mp=new Map();for(const u of C){let s='';for(const B of part){let z=0;for(const b of B)z+=nb[u]>>b&1;s+=String.fromCharCode(48+z)}if(!mp.has(s))mp.set(s,[]);mp.get(s).push(u)}if(mp.size>1)more=true;for(const s of [...mp.keys()].sort())nxt.push(mp.get(s))}part=nxt;if(!more)break}
let P=null,idx=-1;for(let j=0;j<part.length;j++){let C=part[j];if(C.length>1&&C.some(v=>nb[v]!==nb[C[0]])&&(!P||C.length<P.length)){P=C;idx=j}}
if(P){let seen=new Set();for(const u of P){if(seen.has(nb[u]))continue;seen.add(nb[u]);go([...part.slice(0,idx),[u],P.filter(v=>v!=u),...part.slice(idx+1)])}return}
let v=part.flat().filter(x=>x<9),s=fs.map(m=>v.reduce((a,i,j)=>a+((m>>i&1)<<j),0)).sort((a,b)=>a-b).map(x=>String.fromCharCode(32+x)).join("");if(best===null||s<best)best=s}
go([Array.from({length:9},(_,i)=>i),Array.from({length:k},(_,i)=>9+i)]);return best}
function blue(){let sets=[[]];for(let k=1;k<=9;k++){let next=new Map(),tic=Date.now();for(const fs of sets){let dg=Array(9).fill(0);for(const a of fs)for(let i=0;i<9;i++)dg[i]+=a>>i&1;let ban=0,must=0;for(let i=0;i<9;i++){if(dg[i]===4)ban|=1<<i;if(dg[i]===4-(10-k))must|=1<<i}for(const m of blocks){if((m&ban)||(m&must)!==must||fs.some(b=>pc[b&m]>2))continue;let nf=[...fs,m],kk=canon(nf);if(!next.has(kk))next.set(kk,[...kk].map(t=>t.charCodeAt(0)-32))}}
sets=[...next.values()];console.log("level",k,sets.length,(Date.now()-tic)/1000)}
return sets}


const data=blue(),valid=[];for(const fs of data){const cs=Array.from({length:9},(_,i)=>fs.reduce((v,m,j)=>v|((m>>i&1)<<j),0));if(!cs.some((z,i)=>cs.slice(0,i).some(a=>pc[z&a]>2)))valid.push(fs)}
const A=require('node:assert/strict'),hist={},den={},rows=[];
for(const fs of valid){const ns=fs.map(m=>m<<9).concat(fs.map((_,i)=>fs.reduce((v,m,j)=>v|((m>>i&1)<<j),0)));
 let a=0,b=0;for(let p=0;p<9;p++)for(let q=9;q<18;q++){
 if(ns[p]>>q&1)continue;let d0=0,d1=0,mid=0,outer=0;
 for(let k=0;k<18;k++){
 if(ns[p]>>k&1)d0+=Math.max(0,cnt(ns[k]&ns[q])-1);
 if(ns[q]>>k&1){d1+=Math.max(0,cnt(ns[k]&ns[p])-1);mid+=cnt(ns[k]&ns[p]);}
 if(k<9&&k!=p&&!(ns[q]>>k&1))outer+=cnt(ns[k]&~(ns[p]|(1<<q)));
 }
 A.equal(outer,4+mid);if(Math.max(d0,d1)<=1){A.ok(mid<=5);b++;}
 if(Math.max(d0,d1)==0){A.equal(mid,4);a++;}
 } rows.push([a,b]);hist[a]=(hist[a]||0)+1;den[b]=(den[b]||0)+1;
}
A.equal(data.length,68);A.equal(valid.length,26);
A.deepEqual(hist,{0:17,1:5,3:2,5:1,9:1});A.equal(rows.reduce((s,r)=>s+r[0],0),25);
A.equal(Math.max(...rows.map(r=>r[1])),27);
A.ok(664*17>81*138);A.equal((8*8+12*3)/2,50);
console.log("63 histogram",hist,"61+63 histogram",den,"joint paying coefficient 50 PASS");