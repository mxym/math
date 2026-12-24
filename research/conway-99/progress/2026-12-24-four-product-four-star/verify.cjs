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
const pp=[{"plus0":1,"plus3":1,"minus0":1,"o0,2,1":-1,"o0,2,-1":-1,"o0,3,1":-1,"o0,3,-1":-1,"o2,3,-1":-1,"w0,10":-1,"w0,13":1,"w0,14":-1,"w0,15":1,"w0,16":1,"w2,14":-1,"w3,10":-1,"w3,14":-1,"w3,17":-1},{"plus4":1,"o0,4,-1":-1,"o2,4,-1":-1,"o3,4,-1":-1,"w4,11":-1},{"minus0":1,"o0,1,-1":-1,"o0,2,-1":-1,"o0,3,-1":-1,"w0,6":1},{"minus2":1,"o0,2,1":-1,"o1,2,1":-1,"o2,3,-1":-1,"o2,4,-1":-1,"w0,7":1,"w2,7":1},{"minus0":1,"o0,1,-1":-1,"o0,2,-1":-1,"o0,3,-1":-1,"o0,4,-1":-1,"w0,17":1},{"plus2":1,"o0,2,-1":-1,"o1,2,-1":-1,"o2,3,1":-1,"o2,4,1":-1,"w2,6":-1},{"minus4":1,"o0,4,1":-1,"o1,4,1":-1,"o2,4,1":-1,"w4,14":1,"w4,17":1},{"plus0":1,"o0,1,1":-1,"o0,2,1":-1,"o0,3,1":-1,"o0,4,1":-1,"w0,6":-1},{"minus1":1,"o0,1,1":-1,"o1,2,-1":-1,"o1,3,-1":-1,"o1,4,-1":-1,"w1,10":1},{"plus2":1,"o0,2,-1":-1,"o1,2,-1":-1,"o2,3,1":-1,"o2,4,1":-1,"w2,4":-1},{"minus1":1,"o0,1,1":-1,"o1,2,-1":-1,"o1,3,-1":-1,"o1,4,-1":-1,"w1,10":1},{"plus3":1,"o1,3,-1":-1,"o2,3,-1":-1,"o3,4,1":-1,"w3,0":-1,"w3,4":-1},{"p2,11":1,"plus0":1,"plus4":1,"o0,1,1":-1,"o0,3,1":-1,"o0,4,1":-1,"o0,4,-1":-1,"o1,4,-1":-1,"o2,4,-1":-1,"o3,4,-1":-1,"w0,2":-1,"w0,11":-1,"w2,11":-1,"w3,11":-1,"w4,2":-1,"w4,11":-1},{"plus2":1,"o0,2,-1":-1,"o2,3,1":-1,"o2,4,1":-1,"w2,2":-1,"w2,4":-1},{"plus2":1,"o0,2,-1":-1,"o2,3,1":-1,"o2,4,1":-1,"w2,14":-1},{"p7,13":1,"plus2":1,"minus1":1,"minus4":1,"o0,1,1":-1,"o0,2,-1":-1,"o1,2,-1":-1,"o1,3,-1":-1,"o1,4,1":-1,"o1,4,-1":-1,"o2,3,1":-1,"o2,4,1":-1,"o3,4,1":-1,"w0,7":1,"w1,7":1,"w1,13":1,"w2,2":-1,"w2,4":-1,"w4,7":1,"w4,13":1},{"minus3":1,"o0,3,1":-1,"o3,4,-1":-1,"w0,8":1,"w3,7":1,"w3,8":1},{"minus2":1,"o0,2,1":-1,"o1,2,1":-1,"o2,4,-1":-1,"w2,9":1,"w2,13":1},{"minus2":2,"minus4":1,"o0,2,1":-1,"o1,2,1":-1,"o2,3,-1":-1,"o2,4,1":-1,"o2,4,-1":-1,"o3,4,1":-1,"w2,1":2,"w2,2":1,"w2,3":1,"w2,6":1,"w3,1":1,"w4,1":1,"w4,6":1},{"minus3":1,"o1,3,1":-1,"o2,3,1":-1,"o3,4,-1":-1,"w3,2":1,"w4,2":1},{"p2,6":1,"plus0":1,"minus0":1,"minus2":1,"minus3":1,"minus4":1,"o0,1,1":-1,"o0,1,-1":-1,"o0,3,1":-1,"o0,3,-1":-1,"o0,4,1":-1,"o0,4,-1":-1,"o1,2,1":-1,"o2,3,1":-1,"o2,4,1":-1,"o2,4,-1":-1,"w0,2":1,"w0,7":-1,"w0,8":-1,"w1,2":1,"w2,2":1,"w2,6":1,"w3,2":1,"w3,4":1,"w4,2":1,"w4,6":1},{"p2,3":1,"plus1":1,"minus0":1,"minus1":1,"minus3":1,"minus4":1,"o0,1,1":-1,"o0,1,-1":-1,"o0,3,-1":-1,"o1,2,1":-1,"o1,2,-1":-1,"o1,4,1":-1,"o1,4,-1":-1,"o2,3,1":-1,"o3,4,1":-1,"w0,2":1,"w0,3":1,"w1,3":1,"w1,5":-1,"w1,8":-1,"w2,3":1,"w3,2":1,"w3,3":1,"w3,4":1,"w4,3":1,"w4,7":1},{"p3,6":1,"plus3":1,"minus1":1,"minus2":1,"minus3":1,"minus4":1,"o0,1,1":-1,"o0,3,1":-1,"o0,3,-1":-1,"o1,2,1":-1,"o1,4,1":-1,"o2,3,1":-1,"o2,3,-1":-1,"o3,4,1":-1,"o3,4,-1":-1,"w0,6":1,"w1,0":1,"w1,3":1,"w1,6":1,"w2,1":1,"w2,6":1,"w3,4":-1,"w3,6":1,"w3,7":-1,"w4,3":1,"w4,6":1},{"p2,3":1,"plus4":1,"minus0":1,"minus1":1,"minus2":1,"minus4":1,"o0,1,1":-1,"o0,2,1":-1,"o0,2,-1":-1,"o0,3,-1":-1,"o1,4,1":-1,"o1,4,-1":-1,"o2,4,1":-1,"o2,4,-1":-1,"o3,4,1":-1,"o3,4,-1":-1,"w0,2":1,"w0,3":1,"w1,0":1,"w1,3":1,"w2,2":1,"w2,3":1,"w3,3":1,"w4,1":-1,"w4,3":1,"w4,4":-1},{"p2,6":1,"plus2":1,"minus0":1,"minus1":1,"minus2":1,"minus3":1,"o0,2,1":-1,"o0,2,-1":-1,"o0,3,-1":-1,"o1,2,1":-1,"o1,2,-1":-1,"o1,3,1":-1,"o1,3,-1":-1,"o2,4,1":-1,"o2,4,-1":-1,"o3,4,-1":-1,"w0,2":1,"w0,5":1,"w1,2":1,"w1,6":1,"w2,0":-1,"w2,1":-1,"w2,2":1,"w3,2":1,"w3,6":1,"w4,2":1},{"p10,15":1,"plus0":1,"plus1":1,"plus3":1,"plus4":1,"minus4":1,"o0,1,1":-1,"o0,4,1":-1,"o0,4,-1":-1,"o1,2,1":-1,"o1,3,1":-1,"o1,3,-1":-1,"o2,4,1":-1,"o2,4,-1":-1,"o3,4,1":-1,"o3,4,-1":-1,"w0,11":-1,"w0,15":-1,"w1,10":-1,"w1,15":-1,"w2,15":-1,"w3,10":-1,"w3,15":-1,"w4,9":1,"w4,12":1,"w4,15":-1},{"plus1":1,"plus4":1,"minus5":1,"o0,4,-1":-1,"o1,2,1":-1,"o1,5,1":-1,"o2,4,-1":-1,"o3,5,1":-1,"o4,5,1":-1,"w1,11":-1,"w1,15":-1,"w4,10":-1,"w5,9":1,"w5,12":1}];
const labels=m=>Array.from({length:9},(_,i)=>i).filter(i=>m>>i&1);
let C5=[],C6=[],dist=Array(7).fill(0),md=0;
for(let [fs,hs] of lst){md=Math.max(md,hs.reduce((c,h)=>c+(h[2]==12?2:1),0));
function enumerate(I,idx){dist[I.length]++;if(I.length==5)C5.push([fs,I.map(i=>hs[i])]);if(I.length==6)C6.push([fs,I.map(i=>hs[i])]);
for(let j=idx;j<hs.length;j++){let g=hs[j];if(!I.every(i=>[2,4].includes(pc[g[0]&hs[i][0]]+pc[g[1]&hs[i][1]])))continue;enumerate([...I,j],j+1)}}
enumerate([],0);}
if(JSON.stringify(dist)!==JSON.stringify([26,306,1035,1018,277,26,1])||md!==22)throw "coverage";
let cc=0;
for(let [ix,[fs,hs]] of [...C5,...C6].entries()){
let n=hs.length,priced=Object.entries(pp[ix]).map(([k,v])=>{const m=/^([a-z]+)(.*)$/.exec(k);return [m[1],m[2].split(',').map(Number),v]});
let g=fs.map(m=>m<<9);for(let i=0;i<9;i++){let t=0;for(let j=0;j<9;j++)t+=(fs[j]>>i&1)<<j;g.push(t)}
const cb=m=>pc[m&511]+pc[m>>9],q=hs.map(([a,b])=>Array.from({length:18},(_,p)=>p<9?(a>>p&1):-(b>>(p-9)&1)));
let cross=q.map((a,i)=>q.map((b,j)=>a.reduce((s,v,p)=>s+v*b[p],0)));
const pCap=(i,j)=>2-(g[i]>>j&1)-cb(g[i]&g[j]);
let rs=0;for(let [key,[i,j,s],v] of priced){let r;
if(key=="p")r=pCap(i,j);else if(key=="plus"||key=="minus")r=4;else if(key=="o"){if(cross[i][j]!==4)throw "bad oriented cost";r=1}else if(key=="w"){r=-4*q[i][j]-q[i].reduce((a,w,p)=>a+w*(g[j]>>p&1),0)}else throw key;
rs+=r*v;}if(rs>=0)throw "nonnegative budget";
let words=0,min=Infinity,sub=Array.from({length:4},(_,k)=>Array.from({length:512},(_,a)=>a).filter(a=>pc[a]==k));
for(let k=0;k<4;k++)for(let U of sub[k])for(let V of sub[k]){
let S=U|V<<9,L=[...labels(U),...labels(V).map(x=>x+9)];if(L.some((i,a)=>L.slice(0,a).some(j=>pCap(i,j)<=0)))continue;
let Z=hs.map(([a,b])=>{let u=pc[U&a],v=pc[V&b];return [...(Math.max(u,v)<=2?[0]:[]),...(u==0&&v==k?[1]:[]),...(u==k&&v==0?[-1]:[])]});
function evalWord(z){let i=z.length;if(i<n){for(let t of Z[i]){if(t&&z.some((s,j)=>s&&(cross[i][j]==4?s==t:true)))continue;evalWord([...z,t])}return}
words++;let ev=0;for(let [key,[a,b,t],v] of priced){let u;if(key=="p")u=(S>>a&1)*(S>>b&1);else if(key=="plus")u=+(z[a]==1);else if(key=="minus")u=+(z[a]==-1);else if(key=="o")u=+(z[a]==t&&z[b]==-t);else u=z[a]*(S>>b&1);ev+=v*u}min=Math.min(min,ev);if(ev<0)throw JSON.stringify(["negative price",ix,S,z,ev]);}
evalWord([]);
}
console.log('case',ix,'size',hs.length,'outside columns',words,'min',min,'rhs',rs);
if(!words||ix==26&&words!==880)throw "word count";cc+=words;
}
console.log('PASS',dist,'max local degree',md,'all priced words',cc);
