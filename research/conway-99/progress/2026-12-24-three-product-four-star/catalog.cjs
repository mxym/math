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
let D4=[]; for(let [fs,hs] of lst){function rec(I,k){if(I.length==4){D4.push([fs,I.map(i=>hs[i])]);return}for(let j=k;j<hs.length;j++)if(I.every(i=>[2,4].includes(pc[hs[i][0]&hs[j][0]]+pc[hs[i][1]&hs[j][1]])))rec([...I,j],j+1)}rec([],0);}
const rem=(mask,pi)=>pi.reduce((r,a,j)=>r+((mask>>j&1)<<a),0);
function group(fs){let pc=a=>{let n=0;for(;a;a&=a-1)n++;return n},cts=Array.from({length:9},(_,j)=>fs.reduce((v,a,i)=>v+((a>>j&1)<<i),0));
let G=[];for(let rev of [0,1]){let dst=rev?cts:fs,srcT=rev?fs:cts;function rec(pi,ma){let j=pi.length;if(j==9){let col=cts.map(c=>srcT.indexOf(rem(c,pi)));if(col.every(x=>x>=0))G.push([pi,col,rev]);return}
for(let t=0;t<9;t++)if(!((ma>>t)&1)&&pi.every((v,k)=>pc(fs[k]&fs[j])==pc(dst[v]&dst[t])))rec([...pi,t],ma|1<<t)}
rec([],0);}return G}
function orbitC(data){
let seen=new Set(),good=[],mp=new Map();for(let [ix,[fs,cs]] of data.entries()){
let f=fs.join('.');if(!mp.has(f))mp.set(f,group(fs));let gg=mp.get(f),key=gg.map(([p,b,inv])=>cs.map(([a,c])=>{let u=rem(a,p),v=rem(c,b);return inv?v*512+u:u*512+v}).sort((a,b)=>a-b).join(',')).sort()[0];
key=f+'|'+key;if(!seen.has(key)){good.push(ix);seen.add(key)}}
return good}
function endpoints(){let hist={},total=0,cap=0;for(let [fs,hs] of lst){let X=fs.map(a=>a<<9);for(let i=0;i<9;i++)X.push(fs.reduce((v,a,j)=>v+((a>>i&1)<<j),0));let valid=hs.filter(([a,b,e])=>{let h=a|b<<9,cd=X.map((m,i)=>h>>i&1?-1:(pc[(m&h)&511]+pc[(m&h)>>9]));if(cd.some(v=>v>2))return false;let bp=cd.slice(0,9).filter(t=>t==0).length,bn=cd.slice(9).filter(t=>t==0).length;return e==11?!(bp&&bn):(bp===1&&bn===1);});total+=valid.length;let na=valid.filter(h=>h[2]==11).length, nb=valid.length-na;let t=na+2*nb;cap=Math.max(cap,t);hist[t]=(hist[t]||0)+1;}console.log("degree tally",total,cap,hist);if(total!==148||cap!==12)throw 'degree tally';} endpoints();
const reps=orbitC(D4);if(D4.length!==277||reps.length!==108)throw "master orbit counts";module.exports={D4,reps,pc,lst};
