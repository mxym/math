#!/usr/bin/env node
"use strict";
const ck=(p,s)=>{if(!p)throw Error(s);};
const ix=n=>Array.from({length:n},(_,i)=>i);
function wt(a){let n=0;while(a){a&=a-1n;n++;}return n;}
function par(a){let z=0;while(a){a&=a-1;z^=1;}return z;}
const quad=(m)=>ix(1<<(2*m)).reduce((s,k)=>s|(BigInt(par((k&((1<<m)-1))&(k>>m)))<<BigInt(k)),0n);
function bent(f,n){
  const t=Int32Array.from(ix(n),i=>1-2*Number(f>>BigInt(i)&1n));
  for(let k=1;k<n;k*=2)for(let j=0;j<n;j+=2*k)for(let a=j;a<j+k;a++){
    const x=t[a],y=t[a+k];t[a]=x+y;t[a+k]=x-y;
  }
  return t.every(a=>Math.abs(a)===Math.sqrt(n));
}
function affine(A,n){
 const X=ix(n).filter(i=>A>>BigInt(i)&1n),x=X[0];
 return X.every(a=>X.every(b=>A>>BigInt(a^b^x)&1n));
}
function basis(A){
 const H=[],piv={};
 for(let a of A){
   while(a){
    const b=a.toString(2).length-1;
    if(piv[b])a^=piv[b];else{piv[b]=a;H.push(a);break;}
   }
 }return H;
}
function span(B){return B.reduce((r,v)=>r.concat(r.map(x=>x^v)),[0n]);}
function components(L,inter){
 const seen=new Set(),out=[];
 for(const a of L)if(!seen.has(a)){
  const s=[a];seen.add(a);
  for(let i=0;i<s.length;i++)for(const b of L)if(!seen.has(b)&&inter(s[i],b)){seen.add(b);s.push(b);}
  out.push(s);
 }return out;
}
function shape(F,m){
 const a=1<<m,t=a/2,N=1<<(2*m);
 const B=components(F,(u,v)=>(u&v)!==0n),all=basis(F);
 const types=[0,0,0];let seen=0n;
 for(const L of B){
  const S=L.reduce((r,x)=>r|x,0n),d=basis(L).length,k=L.length;
  ck(!(seen&S),"disjoint support blocks");seen|=S;
  const expect=({1:[1,2*t],3:[2,3*t],6:[3,4*t]})[k];
  ck(expect&&d===expect[0]&&wt(S)===expect[1],"local block types");
  types[d-1]++;
  const atom=new Map();
  for(let x=0;x<N;x++)if(S>>BigInt(x)&1n){
    let r=0;for(let j=0;j<L.length;j++)r|=Number(L[j]>>BigInt(x)&1n)<<j;
    atom.set(r,(atom.get(r)||0)+1);
  }
  if(d>1)ck(atom.size===d+1&&[...atom.values()].every(x=>x===t),"equal elementary cells");
  const graph=span(basis(L));
  for(const x of graph)ck(graph.filter(y=>wt(x^y)===a).length===k,"factor graph degree");
 }
 ck(all.length===types.reduce((s,a,i)=>s+(i+1)*a,0),"sum of local dimensions");
 ck(all.length<=3*t,"global dimension bound");
 if(all.length===3*t)ck(wt(seen)===N&&!types[0]&&!types[1],"global equality partition");
 return {types,rank:all.length};
}
function four(){
 const m=2,n=16,F=quad(m),N=1<<n,All=new Set(ix(N).filter(i=>bent(BigInt(i),n)).map(BigInt));
 const s=ix(N).map(BigInt).filter(a=>wt(a)===4&&affine(a,n)&&All.has(a^F));
 ck(s.length===60,"exact four-variable switch count");
 const M=s.map((u,i)=>s.reduce((r,v,j)=>i!==j&&[0,2].includes(wt(u&v))?r|(1n<<BigInt(j)):r,0n));
 const bits=ix(s.length).map(i=>[i,1n<<BigInt(i)]);let max=0,ncl=0,points=0,typ={};
 function clique(R,P,X){
  if(!(P|X)){
   const L=R.map(i=>s[i]),B=basis(L),W=span(B),F1=W.filter(x=>wt(x)===4);
   ck(F1.length===L.length&&F1.every(x=>L.includes(x)),"maximal family closes under shortest");
   ck(W.every(x=>All.has(F^x)),"all simultaneous switches are bent");
   const q=shape(F1,m);typ[q.types.join(",")]=(typ[q.types.join(",")]||0)+1;
   ck(q.rank===B.length,"component dimension computer check");
   ncl++;points+=W.length;max=Math.max(max,B.length);return;
  }
  let cand=P,best=-1;
  for(const [j,b] of bits)if((P|X)&b){const t=wt(P&M[j]);if(t>best){best=t;cand=P&~M[j];}}
  for(const [j,b] of bits)if(cand&b){
   ck(P&b,"split of pending nodes");
   clique([...R,j],P&M[j],X&M[j]);P^=b;X|=b;
  }
 }
 clique([],bits.reduce((r,x)=>r|x[1],0n),0n);
 ck(max===6,"four-variable exact compatible span maximum");
 return {ncl,points,max,typ};
}
let seed=0x627d54e3;
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
function fullCells(m){
 const n=1<<(2*m),q=1<<m;
 return ix(q/2).map(y=>ix(4).map(c=>ix(n).reduce((s,i)=>{
  const x=i&(q-1),Y=i>>m;return (Y>>1)===y&&(((Y&1)<<1)|(x&1))===c?s|(1n<<BigInt(i)):s;
 },0n)));
}
function made(){
 let checks=0,words=0;
 for(const m of [1,2,3,4]){
  const n=1<<(2*m),F=quad(m);
  for(let j=0;j<40;j++){
   const Cs=fullCells(m),ds=Cs.map(c=>j===0?3:rnd(4)),L=[];
   for(let t=0;t<Cs.length;t++)if(ds[t]){
    const C=Cs[t];for(let a=0;a<=ds[t];a++)for(let b=a+1;b<=ds[t];b++)L.push(C[a]|C[b]);
   }
   const B=basis(L),q=shape(L,m);
   ck([1,2,3].every(a=>q.types[a-1]===ds.filter(c=>c===a).length),"mixed family exact factors");
   ck(L.every(x=>affine(x,n)&&bent(F^x,n)),"individual valid switches");
   const want=n<=64&&B.length<=11?span(B):ix(64).map(()=>B.reduce((s,x)=>s^(rnd(2)?x:0n),0n));
   for(const z of want){ck(bent(F^z,n),"mixed family bent combinations");words++;}
   checks++;
  }
 }
 return {checks,words};
}
function triangular(m){
 const n=1<<(2*m),q=1<<m,F=quad(m),o=Array.from({length:q+(q-1)},()=>0n);
 for(let k=0;k<n;k++){
  const x=k&(q-1),y=k>>m,w=1n<<BigInt(k);o[y]|=w;let at=q;
  for(let i=0;i<m;i++){if(x>>i&1)o[at+(y>>(i+1))]|=w;at+=q>>(i+1);}
 }
 const B=basis(o),W=span(B),L=W.filter(x=>wt(x)===q),s=shape(L,m);
 ck(B.length===2*q-1&&s.rank===3*(q/2),"triangular component codimension");
 if(m<=2)ck(W.every(x=>bent(x^F,n)),"full triangular small truth space");
 else for(let j=0;j<180;j++)ck(bent(F^W[rnd(W.length)],n),"triangular sampled truth words");
 return {dimension:B.length,switches:s.rank,affineMembers:W.length,minima:L.length};
}
function main(){
 const out={four:four(),mixed:made(),triangular:[1,2,3].map(triangular)};
 console.log("PASS bent affine component verification:",JSON.stringify(out));return out;
}
main();
