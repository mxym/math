const fs=require("fs"), P=511,N=511<<9;
const pc=m=>{let n=0;while(m){m&=m-1;n++}return n},loc=(m)=>{let a=[];for(let i=0;m;m>>>=1,i++)if(m&1)a.push(i);return a};
function canon(A,X){let best=null;function go(part){
 while(true){let nxt=[],chg=false;for(let C of part){if(C.length===1){nxt.push(C);continue}let gp=new Map();
 for(let a of C){let key=part.map(B=>B.reduce((t,j)=>t+(A[a]>>j&1),0)).join(",");if(!gp.has(key))gp.set(key,[]);gp.get(key).push(a)}
 if(gp.size>1)chg=true;for(let key of Array.from(gp.keys()).sort())nxt.push(gp.get(key))}part=nxt;if(!chg)break}
 let nc=0,idx=-1;for(let j=0;j<part.length;j++){let C=part[j];if(C.length>1&&(!nc||C.length<nc)&&C.some(a=>A[a]!==A[C[0]])){nc=C.length;idx=j}}
 if(nc){let C=part[idx],seen=new Set();for(let a of C){if(seen.has(A[a]))continue;seen.add(A[a]);go([...part.slice(0,idx),[a],C.filter(j=>j!==a),...part.slice(idx+1)])}return}
 let gg=part.flat(),stk=gg.map(a=>gg.map(j=>A[a]>>j&1).join('')).join('/');if(best==null||stk<best)best=stk}
 go([loc(P&X),loc(P&~X),loc(N&X),loc(N&~X)]);return best;}
function build(fs){let a=fs.map(v=>v<<9);for(let i=0;i<9;i++){let m=0;fs.forEach((v,j)=>{if(v>>i&1)m|=1<<j});a.push(m)}return a}

const [A,halves,pack,allfans]=JSON.parse(fs.readFileSync(process.argv[2])),L=[0,1,3,4,5];let valid=new Set(L.map(i=>canon(A,halves[i][0])));let classes=new Set(),tot=0,kept=0;
for(let z of [0,4]){let X=halves[z][0];for(let [f,g] of pack[z]){
 let Q=Array.from(A).concat(f);for(let a=18;a<26;a++)for(let u of loc(f[a-18]))Q[u]|=1<<a;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(g[i]>>j&1){Q[18+i]|=1<<(22+j);Q[22+j]|=1<<(18+i)}
 let vs=loc(P&~X).concat([22,23,24,25],loc(N&~X),[18,19,20,21]);
 let B=vs.map(v=>vs.reduce((t,j,i)=>t+((Q[v]>>j&1)<<i),0));let key=canon(B,480|(480<<9));classes.add(key);tot++;if(valid.has(key))kept++;
}}
console.log("reverse signed charts",tot,classes.size,kept);if(tot!=448||kept)throw Error("uncertified reverse chart");
