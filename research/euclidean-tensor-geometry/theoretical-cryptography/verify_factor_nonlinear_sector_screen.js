
"use strict";
// Exact support-only nonlinear moving-sector screen; no physical endpoint simulation.
const { performance } = require('node:perf_hooks');
const tups = [
 [15,16,[[[2,7,11],[8,6,1],[9,10,4],[5,3,0],[14,12,13]],[[10,7,6],[12,0,1],[2,13,8],[9,3,11],[14,5,4]],[[0,14,11],[9,8,7],[2,4,12],[10,1,5],[6,3,13]]]],
 [18,10,[[[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],[[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],[[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]]]
];

function build(n,h,nb,M,cut){
 const N=1<<n,full=N-1,steps=[];
 for(let j=0;j<nb;j++)for(const t of M[j%3]){
  const d=t.reduce((w,i)=>w|(1<<i),0),f=d&(h^(j&1?full:0));steps.push([j,f,d^f]);
 }
 function init(){return Int32Array.from({length:N},(_,i)=>i);}
 function root(p,x){
  while(p[x]!==x){p[x]=p[p[x]];x=p[x];}return x;
 }
 function join(p,s,x,y){
  let a=root(p,x),b=root(p,y);
  if(a===b)return;
  if(s[a]<s[b]){const w=a;a=b;b=w;}
  p[b]=a;s[a]+=s[b];
 }
 const bank=Array.from({length:nb},()=>init()),wt=Array.from({length:nb},()=>Int32Array.from({length:N},()=>1));
 const T=init();
 for(let j=steps.length-1;j>=cut;j--){
  const [k,F,C]=steps[j],a=F&-F,b=F^a;
  let w=full^(F|C);
  if(b){
   const p=bank[k],s=wt[k];
   for(let x=w;;x=(x-1)&w){
    const z=x|C;
    for(const i of [a,b,F])join(p,s,T[z],T[z^i]);
    if(!x)break;
   }
  }else{
   for(let x=w;;x=(x-1)&w){const z=x|C,t=T[z];T[z]=T[z^F];T[z^F]=t;if(!x)break;}
  }
 }
 const D=bank.map(p=>Int32Array.from({length:N},(_,x)=>root(p,x)));
 function frob(a){let z=0;for(;a;a&=a-1)z^=1;return z;}
 let seed=new Map();
 for(let x=full^h;;x=(x-1)&(full^h)){seed.set(x,1);if(!x)break;}
 for(let i=0;i<cut;i++){
  const [k,F,C]=steps[i],a=F&-F,b=F^a,X=new Map();
  function add(j,v){X.set(j,(X.get(j)||0)+v);}
  for(const [x,v] of seed){
   if(!b)add((x&C)===C?x^F:x,v);
   else if((x&C)!==C)add(x,2*v);
   else for(let y=F;;y=(y-1)&F){add(x^y,v*((y===0?2:0)-(frob(y)?-1:1)));if(!y)break;}
  }
  seed=new Map(Array.from(X).filter(x=>x[1]!==0));
 }
 const alive=Array.from(seed.keys(),x=>T[x]);
 const norm=Array.from(seed.values()).reduce((a,x)=>a+x*x,0);
 if(n===15&&cut===9&&norm!==65536)throw Error('seed norm');
 function test(om,first){
  const p=init(),s=Int32Array.from({length:N},()=>1);
  for(let j=first;j<nb;j++)if(!(om>>j&1)){
   const q=D[j];
   for(let x=0;x<N;x++)if(x!==q[x])join(p,s,x,q[x]);
  }
  let w=0;let u=0;
  for(const x of alive){
   const y=root(p,x);if(s[y]>w){w=s[y];u=x;}
  }
  return [w,u];
 }
 return {test,alive,D};
}

function small(){
 let S=17351211,seen=0;
 function rand(n){S=(Math.imul(S,1664525)+1013904223)>>>0;return (S>>>7)%n;}
 function sub(f){const a=[];for(let z=f;;z=(z-1)&f){a.push(z);if(!z)return a;}}
 function par(z){let a=0;for(;z;z&=z-1)a^=1;return a;}
 for(let k=0;k<48;k++){
  const n=6,N=64,F=N-1,h=7,nb=k&1?3:5,M=[];
  for(let j=0;j<3;j++){
   while(true){
    const p=[0,1,2,3,4,5];
    for(let i=5;i>0;i--){const a=rand(i+1);[p[a],p[i]]=[p[i],p[a]];}
    const B=[p.slice(0,3),p.slice(3)];
    if(B.every(z=>z.some(x=>x<3)&&z.some(x=>x>=3))){M.push(B);break;}
   }
  }
  const got=build(n,h,nb,M,0).D;
  const B=Array.from({length:nb},(_,j)=>M[j%3].map(g=>{
   const z=g.reduce((a,i)=>a|(1<<i),0),f=z&(j&1?F^h:h);return [z,f];}));
  function label(x,j){
   for(;j<nb;j++)for(const [g,f] of B[j])if(!(f&(f-1))&&(x&(g^f))===(g^f))x^=f;
   return x;
  }
  for(let j=0;j<nb;j++){
   const Adj=Array.from({length:N},()=>new Set());
   for(let x=0;x<N;x++){
    let D=new Map([[x,1]]);
    for(const [g,f] of B[j]){
     const Q=new Map();
     for(const [y,v] of D){
      for(const t of sub(f)){
       let z=0;for(const a of sub(f))z+=((+(((y^a)&g)===g))^par((y^a)&t))?-1:1;
       if(z)Q.set(y^t,(Q.get(y^t)||0)+v*z);
      }
     }
     D=Q;
    }
    const a=label(x,j);
    for(const [y,z] of D)if(z){const b=label(y,j+1);Adj[a].add(b);Adj[b].add(a);}
   }
   const cls=new Int32Array(N).fill(-1);
   for(let x=0;x<N;x++)if(cls[x]<0){
    const queue=[x];cls[x]=x;
    for(let i=0;i<queue.length;i++)for(const y of Adj[queue[i]])if(cls[y]<0){
     cls[y]=x;queue.push(y);}
   }
   for(let x=0;x<N;x++)for(let y=0;y<N;y++)if((cls[x]===cls[y])!==(got[j][x]===got[j][y]))
    throw Error("independent full-bank support mismatch");
   seen++;
  }
 }
 console.log("48 independent six-wire programs,",seen,"whole-bank matrix support comparisons");
}

small();
const [n,d,M]=tups[0];
const r=build(n,6758,13,M,9);
let XX=[];
for(let a=2;a<13;a++)for(let b=a+1;b<13;b++)for(let c=b+1;c<13;c++){
 const q=(1<<a)|(1<<b)|(1<<c),x=r.test(q,2);
 XX.push([x[0],a,b,c,x[1]]);
}
XX.sort((a,b)=>a[0]-b[0]);
const hh={};
for(const [l] of XX)hh[l]=(hh[l]||0)+1;
const next=build(n,6758,13,M,10).alive.length;
if(r.alive.length!==3584||next!==4652||XX.length!==165||
 JSON.stringify(XX[0].slice(0,4))!==JSON.stringify([30155,4,7,10]))
 throw Error("actual support mismatch");
console.log("n15",r.alive.length,"next prefix",next,"tested",XX.length,"min",XX[0],"max",XX[XX.length-1],"hist",hh);
const chk=build(18,53186,7,tups[1][2],12);
const con=chk.test((1<<2)|(1<<3)|(1<<5),2);
if(chk.alive.length!==21440||con[0]!==2048)throw Error("18 control mismatch");
console.log("18 existing-plan control",chk.alive.length,con);
