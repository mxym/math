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

const data=blue();let dt={},valid=0,lst=[];for(let fs of data){
let z=Array(9).fill(0);for(let j=0;j<9;j++)fs.forEach((a,i)=>{if(a>>j&1)z[j]|=1<<i});
if(z.some((a,i)=>z.slice(0,i).some(b=>pc[a&b]>2)))continue;valid++;
let dst=[0,0],cs=[];for(let aa of blocks)for(let bb of blocks){let row=fs.map((m,i)=>aa>>i&1?pc[m&bb]:0),col=z.map((m,i)=>bb>>i&1?pc[m&aa]:0),e=row.reduce((s,i)=>s+i,0);if([11,12].includes(e)&&Math.max(...row,...col)<=3){dst[e-11]++;cs.push([aa,bb,e])}}
let k=dst.join(",");dt[k]=(dt[k]||0)+1;lst.push([fs,cs]);}
console.log("e11/e12",valid,dt);

const assert=require('node:assert/strict'),G={},W={},P={},allHist={};
for(const [fs,hs] of lst){
 const X=fs.map(m=>m<<9).concat(fs.map((_,i)=>fs.reduce((r,m,j)=>r+(((m>>i)&1)<<j),0)));
 const ids=Array.from({length:18},(_,i)=>i),us=[];
 for(const [a,b,e] of hs){let H=a|b<<9,A=ids.filter(i=>!(H>>i&1));
 if(A.some(i=>cnt(X[i]&H)>2))continue;
 const J=A.filter(i=>!(X[i]&H)),m=J.reduce((v,k)=>v|(1<<k),0);
 if(e==11&&J.length>1||e==12&&J.length!=2)continue;
 us.push([H,m]);}
 let g=0,v=0;const ed={};
 function step(c,rt,n){g=Math.max(g,n);v=Math.max(v,cnt(rt));ed[n+','+cnt(rt)]=(ed[n+','+cnt(rt)]||0)+1;
 for(let k=0;k<c.length;k++){let [h,m]=us[c[k]];step(c.slice(k+1).filter(i=>{const [q,s]=us[i],r=cnt(h&q);return r>=1&&r<=4&&!(s&m)}),rt|m,n+1);}}
 step(us.map((_,i)=>i),0,0);G[g]=(G[g]||0)+1;W[v]=(W[v]||0)+1;
 for(const [k,t] of Object.entries(ed))allHist[k]=(allHist[k]||0)+t;
}
assert.equal(data.length,68); assert.equal(lst.length,26);
assert.deepStrictEqual(G,{0:4,1:1,2:2,3:3,4:5,5:6,6:5});assert.deepStrictEqual(W,{0:7,2:8,4:9,6:2});
console.log('PASS all 26 support types, degree',G,'shared-root weight',W,'six-degree / six-root',allHist['6,0'],allHist['6,4'],allHist['6,6'],allHist['5,6']);
for(let t=1;t<=4;t++){let mmax=0,emax=0;for(let m=0;m<=44;m++){let z=(18+2*t)*(12*m+4*m*m)-(8+t)**2*m*m;
if(z<0)continue; mmax=m; const e=Math.min(m*(m-1)/2,t==4?1e9:Math.floor(z/(2*(4-t)*(18+2*t)))); emax=Math.max(emax,e);}
console.log('shell',18+2*t,'m<=',mmax,'e<=',emax);assert.equal(emax,[0,71,16,16,21][t]);}

