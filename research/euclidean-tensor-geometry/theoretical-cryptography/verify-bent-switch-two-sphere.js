#!/usr/bin/env node
"use strict";
const ck=(b,s)=>{if(!b)throw Error(s);};
const ran=n=>Array.from({length:n},(_,i)=>i);
const weight=(x)=>{let r=0;while(x){x&=x-1;r++;}return r;};
const parity=x=>weight(x)&1;
function wt(a,b){let n=0;for(let i=0;i<a.length;i++)n+=a[i]!==b[i];return n;}
function walsh(s){
  const x=Int32Array.from(s,v=>1-2*v);
  for(let h=1;h<x.length;h*=2)for(let j=0;j<x.length;j+=2*h)for(let i=j;i<j+h;i++){
    const a=x[i],b=x[i+h];x[i]=a+b;x[i+h]=a-b;
  }return x;
}
function bent(s){const w=walsh(s),q=Math.sqrt(s.length);return w.every(x=>Math.abs(x)===q);}
const flat16=s=>{const p=ran(16).filter(i=>s>>i&1);if(!p.length||(p.length&(p.length-1)))return false; const a=p[0];return p.every(x=>p.every(y=>s>>(x^y^a)&1));};
function* combination3(a){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)for(let k=j+1;k<a.length;k++)yield[a[i],a[j],a[k]];}
function brute4(){
  const F=ran(65536).filter(t=>bent(ran(16).map(i=>t>>i&1)));
  ck(F.length===896,"four variable count");
  const P=ran(1<<16).map(weight),adj=(a,b)=>P[a^b]===4;
  const S=new Set(F),neighbors=new Map(F.map(a=>[a,F.filter(b=>adj(a,b))]));
  const rec={pairs:0,adjacent:0,blocks:0,counts:{}};
  for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){
    const a=F[i],b=F[j],d=P[a^b];
    const h=neighbors.get(a).filter(x=>adj(x,b)),n=h.length;
    rec.pairs++;rec.counts[d+"/"+n]=(rec.counts[d+"/"+n]||0)+1;
    if(d===4){
      rec.adjacent++;ck(n===12,"four-variable edge-link size");
      const seen=new Set();
      for(const x of h)if(!seen.has(x)){
        const todo=[x];seen.add(x);
        for(let t=0;t<todo.length;t++){
          const h1=h.filter(y=>adj(todo[t],y));ck(h1.length===2,"square degree");
          for(const z of h1)if(!seen.has(z)){seen.add(z);todo.push(z);}
        }
        ck(todo.length===4,"square component");
        const T=todo.reduce((r,x)=>r|(a^x),a^b);ck(P[T]===8&&flat16(T),"square affine support");
        const block=[a,b,...todo,a^T,b^T];
        ck(new Set(block).size===8&&block.every(x=>S.has(x)),"all block vertices");
        for(const v of block)ck(block.filter(w=>adj(v,w)).length===6,"block degree");
        for(const v of block)ck(block.filter(w=>v!==w&&!adj(v,w)).every(w=>(v^w)===T),"opposite differences");
        rec.blocks++;
      }
    }else if(d===6)ck(n===10,"second Hamming sphere in 4 variables");
    else if(d===8&&n)ck(n===(flat16(a^b)?6:2),"disjoint support count");
    else ck(n===0,"triangle inequality");
  }
  return rec;
}
const PP=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const D0=[1,2,3,4,8,12],isD=w=>D0.includes(w);
function pattern(p,w){
  const u=w&3,v=w>>2;
  return !v?0:!u?1:+(p[u-1]===v-1);
}
const plus=(a,b)=>a^b;
function* multisets(n,k,s=0,p=[]){
  if(!k){yield p;return;}
  for(let i=s;i<n;i++)yield* multisets(n,k-1,i,[...p,i]);
}
function testBirkhoff(k,order,zero=false){
  const Q=1<<k,LL=Q*Q*16,L=Array.from({length:LL},(_,i)=>i),f=new Uint8Array(LL),g=new Uint8Array(LL),center=Array(16).fill(0);
  for(const i of L){
    const w=i&15,x=(i>>4)&(Q-1),y=i>>(4+k),p=PP[order[x]],h=pattern(p,w)^+(zero&&x>=Q/2&&!isD(w));
    f[i]=parity(x&y)^h;g[i]=f[i]^+(y===0&&isD(w));
    if(!y)center[w]+=h;
  }
  ck(bent(f)&&bent(g),"lifted bent endpoints");ck(wt(f,g)===6*Q,"lifted endpoint distance");
  let n=0;
  for(const tr of combination3(D0)){
    const E=[...tr,tr[0]^tr[1]^tr[2]],h=f.slice();
    for(let x=0;x<Q;x++)for(const w of E)h[(x<<4)|w]^=1;
    if(bent(h)){n++;ck(wt(h,f)===4*Q&&wt(h,g)===4*Q,"lift true common neighbor");}
  }
  const bound=zero?0:ran(16).filter(w=>!isD(w)&&(center[w]===0||center[w]===Q)).length;
  ck(n===bound,"bistochastic formula");
  return n;
}
function smallLifts(){
  const out=[];
  for(const k of [0,1,2]){
    const z={},Q=1<<k;
    for(const p of multisets(6,Q)){const b=testBirkhoff(k,p);z[b]=(z[b]||0)+1;}
    const predicted=[[10],[4,6,10],[1,2,3,4,6,10]][k];
    ck(Object.keys(z).map(Number).join(",")===predicted.join(","),"possible counts");
    if(k)for(let p=0;p<6;p++)ck(testBirkhoff(k,Array(Q).fill(p),true)===0,"zero intermediate example");
    out.push(z);
  }
  return out;
}
function qfamilies(){
  let n=0;
  for(let m=1;m<=6;m++){
    const Q=1<<m,L=ran(Q*Q),q=Uint8Array.from(L,x=>parity((x&(Q-1))&(x>>m)));
    ck(bent(q),"standard quadratic");
    const f=Uint8Array.from(q,(v,x)=>v^(+(x<Q)));
    ck(bent(f),"first quadratic switch");
    for(let k=0;k<=m-3;k++){
      const M=(1<<k)-1,g=Uint8Array.from(q,(v,x)=>v^(+(!(x&(Q-1)&~M)&&!((x>>m)&M))));
      ck(bent(g)&&wt(f,g)===2*Q-(2<<k),"quadratic family with unique intermediate geometry");n++;
    }
    const par=Uint8Array.from(q,(v,x)=>v^(+((x>>m)===1)));
    ck(bent(par)&&wt(f,par)===2*Q,"parallel switches");n++;
    if(m>1){
      const non=Uint8Array.from(q,(v,x)=>v^(+(!(x&(1<<(m-1)))&&((x>>m)&((Q>>1)-1))===1)));
      ck(bent(non)&&wt(f,non)===2*Q,"nonparallel disjoint switches");n++;
    }
  }
  return n;
}
function main(){
  const out={fourVariables:brute4(),lifts:smallLifts(),quadratic:qfamilies()};
  console.log("PASS bent link and intermediate verification:",JSON.stringify(out));return out;
}
main();
