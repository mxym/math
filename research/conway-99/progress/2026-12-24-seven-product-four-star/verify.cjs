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
function blue(){let expected=[1,3,10,41,188,777,1746,981,68],sets=[[]];for(let k=1;k<=9;k++){let next=new Map(),tic=Date.now();for(const fs of sets){let dg=Array(9).fill(0);for(const a of fs)for(let i=0;i<9;i++)dg[i]+=a>>i&1;let ban=0,must=0;for(let i=0;i<9;i++){if(dg[i]===4)ban|=1<<i;if(dg[i]===4-(10-k))must|=1<<i}for(const m of blocks){if((m&ban)||(m&must)!==must||fs.some(b=>pc[b&m]>2))continue;let nf=[...fs,m],kk=canon(nf);if(!next.has(kk))next.set(kk,[...kk].map(t=>t.charCodeAt(0)-32))}}
sets=[...next.values()];if(sets.length!==expected[k-1])throw Error("blue canonical layer");console.log("blue",k,sets.length)}
return sets}

// A and B are not quotiented simultaneously. For each canonical blue side
// we enumerate every red nine-block set on these named labels that can
// attain the specified cutoff, once. We do not identify its automorphisms.
function red(A,weight4,cut,each) {
  let deg=Array(9).fill(0);
  let universe=blocks.map(m=>({m, v:A.reduce((s,a)=>s+(pc[m&a]===3)+weight4*(pc[m&a]===4),0),
    ix:Array.from({length:9},(_,i)=>i).filter(i=>m>>i&1)})).sort((a,b)=>b.v-a.v||a.m-b.m);
  function go(C,S,sc) {
    let left=9-S.length;
    if(!left){if(sc>=cut&&deg.every(x=>x===4))each(A,S.map(v=>v.m),sc);return}
    if(C.length<left||C.slice(0,left).reduce((s,x)=>s+x.v,sc)<cut)return;
    let ban=0,must=0;for(let i=0;i<9;i++){if(deg[i]===4)ban|=1<<i;if(deg[i]===4-left)must|=1<<i}
    for(let i=0;i<=C.length-left;i++) {
      let v=C[i];if(sc+v.v*left<cut)break;if(v.m&ban||(v.m&must)!==must)continue;
      for(let j of v.ix)deg[j]++;
      let nc=C.slice(i+1).filter(w=>pc[w.m&v.m]<=2);
      go(nc,[...S,v],sc+v.v);for(let j of v.ix)deg[j]--;
    }
  } go(universe,[],0);
}
let B=blue();
for(let w of [0,2]) {
 let counts=Array(37).fill(0),witness=null,max=-1;
 for(let A of B)red(A,w,24,(A,B,s)=>{
   let v=0;for(let a of A)for(let b of B){let j=pc[a&b];v+=(j===3)+w*(j===4)}if(v!==s)throw Error("score mismatch");
   if(s>max){max=s;witness=[A,B]}
   counts[s]++;
 });
 let exact=w===0?[1229,115,0]:[1346,115,4];
 if(exact.some((v,i)=>counts[24+i]!==v)||counts.slice(27).some(Boolean))throw Error("red count");
 console.log("red weight",w,"histogram 24..26",exact,"max",max,"witness",JSON.stringify(witness));
}

