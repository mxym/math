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
let count=Array(11).fill(0),nc=Array(11).fill(0),max=0,dem={},good7=[];for(let [fs,cs] of lst){
let loc=[];function cl(ind,I,d){let k=I.length;max=Math.max(max,k);count[k]++;if(k==7){
let ok=d.every(a=>a>=2&&a<=4),z=I.map(i=>cs[i]);if(ok){for(let g=0;g<2;g++){
let a=Array.from({length:9},(_,p)=>z.map(c=>c[g]>>p&1).reduce((a,v,k)=>a+v*(1<<k),0));
for(let i=0;i<9;i++)for(let j=0;j<i;j++){
let ki=pc[a[i]],kj=pc[a[j]],t=pc[a[i]&a[j]];if(ki==4&&t>2||kj==4&&t>2||ki==2&&t>kj-2||kj==2&&t>ki-2)ok=false;}}}
if(ok){good7.push([fs,z]);let mult={};for(let i=0;i<k;i++)for(let j=0;j<i;j++){let t=pc[z[i][0]&z[j][0]]+pc[z[i][1]&z[j][1]];mult[t]=(mult[t]||0)+1;}let sk=[mult[3]||0,mult[4]||0].join(',');dem[sk]=(dem[sk]||0)+1} }
for(let j=ind;j<cs.length;j++){let [a,b]=cs[j];if(I.some(i=>pc[a&cs[i][0]]+pc[b&cs[i][1]]>4||pc[a&cs[i][0]]+pc[b&cs[i][1]]==3))continue;
let dd=d.map((t,p)=>t+(((p<9?a:b)>>(p%9))&1));cl(j+1,[...I,j],dd)}}
cl(0,[],Array(18).fill(0));}
console.log('all cliques',max,count,good7.length,dem);

if(lst.length!==26||count[7]!==3||good7.length||max!==7)throw 'bad star counts';
