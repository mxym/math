#!/usr/bin/env node
"use strict";
const ck=(p,m)=>{if(!p)throw new Error(m);};
const ix=n=>Array.from({length:n},(_,i)=>i);
const sum=(a,b)=>a+b;
let seed=0xf4c80d17;
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
function rows(a,T){
  const M=a.map(v=>v.map(BigInt));let r=0;
  for(let j=0;j<T&&r<M.length;j++){
    const b=M.findIndex((v,i)=>i>=r&&v[j]!==0n);if(b<0)continue;
    [M[r],M[b]]=[M[b],M[r]];
    for(let i=r+1;i<M.length;i++)while(M[i][j]){
      const q=M[r][j]/M[i][j];
      if(q)for(let t=j;t<T;t++)M[r][t]-=q*M[i][t];
      [M[r],M[i]]=[M[i],M[r]];
    }
    if(M[r][j]<0n)for(let t=j;t<T;t++)M[r][t]=-M[r][t];
    r++;
  }
  return M.slice(0,r);
}
function has(H,v){
  const u=v.map(BigInt);
  for(const r of H){
    const j=r.findIndex(x=>x!==0n);
    if(u[j]%r[j])return false;
    const q=u[j]/r[j];if(q)for(let k=j;k<u.length;k++)u[k]-=q*r[k];
  }
  return u.every(x=>!x);
}
function prune(C,T,m){
  const K=[];let H=[];
  for(const c of C){
    const H1=rows([...H,c.v],T);
    if(H1.length>H.length){K.push(c);H=H1;}
  }
  const rank=H.length;
  for(const c of C)if(!has(H,c.v)){K.push(c);H=rows([...H,c.v],T);}
  ck(K.length<=rank+Math.floor(rank*Math.log2(m)/2+1e-10),"number of real prefixes");
  return K;
}
function profile(stage,sizes,ini){
  const T=sizes.reduce(sum,0),moves=(s,a)=>a.map((L,i)=>L[s[i]]);
  const v=s=>s.flatMap((a,i)=>ix(sizes[i]).map(j=>+(j===a)));
  let X=[{w:[],s:ini,v:v(ini)}];
  for(const A of stage){
    const C=X.flatMap(({w,s})=>A.map((a,j)=>{const t=moves(s,a);return {w:[...w,j],s:t,v:v(t)};}));
    X=prune(C,T,sizes.length);
  }
  return X;
}
function machineCheck(){
  let words=0,termChecks=0,kept=0,max=0;
  for(let z=0;z<115;z++){
    const m=1+rnd(5),sz=ix(m).map(()=>1+rnd(4)),T=sz.reduce(sum,0),ini=sz.map(rnd);
    const stage=ix(rnd(8)).map(()=>ix(2+rnd(2)).map(()=>sz.map(k=>ix(k).map(()=>rnd(k)))));
    const P=profile(stage,sz,ini),H=rows(P.map(x=>x.v),T);
    let S=[ini];
    for(const C of stage)S=S.flatMap(s=>C.map(a=>a.map((L,i)=>L[s[i]])));
    for(const s of S)ck(has(H,s.flatMap((a,i)=>ix(sz[i]).map(j=>+(j===a)))),"exhaustive integer word coverage");
    for(const p of [0,2,3,4,6,12]){
      const fin=sz.map(u=>ix(u).map(()=>rnd(7)-3)),lin=s=>s.reduce((a,x,i)=>a+fin[i][x],0);
      const b=s=>p?!(lin(s)%p):!lin(s);
      ck(P.every(x=>b(x.s))===S.every(b),"any terminal abelian group");
      termChecks++;
    }
    words+=S.length;kept+=P.length;max=Math.max(max,P.length);
  }
  const e=profile([0,1,2].map(j=>[0,1].map(a=>[0,1,2].map(i=>[0,1].map(b=>b^(i===j?a:0))))),[2,2,2],[0,0,0]);
  ck(e.some(({s})=>s.reduce(sum,0)%2),"integer list detects parity");
  const even=[[0,0,0],[1,1,0],[1,0,1],[0,1,1]],v=s=>s.flatMap(a=>[1-a,a]);
  const H=rows(even.map(v),6);
  ck(H.length===4&&!has(H,v([1,0,0])),"rational basis misses parity");
  return {words,termChecks,kept,max};
}
function* divisors(q){for(let j=1;j<=q;j++)if(q%j===0)yield j;}
function divide(a,b){
  const z=a.slice(),quo=Array(Math.max(0,a.length-b.length+1)).fill(0n);
  for(let i=z.length-b.length;i>=0;i--){
    const c=z[i+b.length-1];quo[i]=c;
    for(let j=0;j<b.length;j++)z[i+j]-=c*b[j];
  }
  return {quo,rem:z};
}
function phi(q){
  const K={};
  for(const d of divisors(q)){
    let v=ix(d+1).map(i=>i===0?-1n:i===d?1n:0n);
    for(const k of divisors(d))if(k<d){
      const {quo,rem}=divide(v,K[k]);ck(rem.every(x=>!x),"cyclotomic division");v=quo;
    }
    K[d]=v;
  }
  return K[q];
}
function group(q,d){
  const n=q**d,ids=ix(n),X=ids.map(a=>ix(d).map(i=>Math.floor(a/q**i)%q));
  const idx=x=>x.reduce((s,y,i)=>s+((y%q+q)%q)*q**i,0);
  const a=(x,y)=>idx(X[x].map((z,i)=>z+X[y][i]));
  const sc=(k,x)=>idx(X[x].map(z=>k*z));
  const dot=(x,y)=>X[x].reduce((s,z,i)=>s+z*X[y][i],0)%q;
  return {q,d,n,ids,X,idx,a,sc,dot};
}
const mass=A=>A.reduce(sum,0n);
function circular(a,b){
  const q=a.length;return ix(q).map(z=>ix(q).reduce((r,x)=>r+a[x]*b[(z-x+q)%q],0n));
}
function lookup(local,x){
  const f=Array(local.H.q).fill(0n);
  for(const y of local.H.ids)f[local.H.dot(x,y)]+=local.w[y];
  return f;
}
function zero(f,P){return divide(f,P).rem.every(a=>a===0n);}
function chart(G,r,mode){
  const H=group(G.q,r),A=H.X[0].map(()=>rnd(G.n)),embed=x=>H.X[x].reduce((s,z,i)=>G.a(s,G.sc(z,A[i])),0);
  const pull=x=>H.idx(A.map(a=>G.dot(x,a)));
  const K=mode===0?[0]:[...new Set(ix(G.q).map(i=>H.sc(i,mode)))];
  const z=H.ids.map(i=>BigInt(rnd(4)+Number(i===0)*(10*H.n)));
  const w=H.ids.map(x=>K.reduce((s,h)=>s+z[H.a(x,H.sc(-1,h))],0n));
  return {H,K,w,embed,pull,amt:mass(w)};
}
function deterministicShift(G,b){
  const H=group(G.q,1),w=ix(G.q).map(i=>i===1?1n:0n); 
  return {H,K:[0],w,embed:x=>G.sc(x,b),pull:x=>G.dot(x,b),amt:1n};
}
function support(G,L,P){
  for(const X of L)for(const a of X.H.ids){
    ck(zero(lookup(X,a),P)===X.K.some(x=>X.H.dot(a,x)!==0),"local mask equals annihilator");
  }
  return G.ids.filter(a=>L.every(X=>X.K.every(k=>G.dot(a,X.embed(k))===0)));
}
function full(G,L,b){
  let x=G.ids.map(a=>a===b?1n:0n);
  for(const C of L){
    const y=G.ids.map(()=>0n);for(const a of C.H.ids)y[C.embed(a)]+=C.w[a];
    x=G.ids.map(z=>G.ids.reduce((r,a)=>r+x[a]*y[G.a(z,G.sc(-1,a))],0n));
  }
  return x;
}
function deps(G,D){
  const zero=[0];let S=zero,H=new Set(S),out=[];
  for(const a of D)if(!H.has(a)){
    out.push(a);
    S=[...new Set(S.flatMap(x=>ix(G.q).map(k=>G.a(x,G.sc(k,a)))))];H=new Set(S);
  }
  ck(D.every(u=>H.has(u))&&D.length===H.size,"supplied finite subgroup");
  return out;
}
function fourierCmp(G,L,bG,R,c,dem){
  const D=support(G,L,dem),E=support(G,R,dem);
  if(D.join(",")!==E.join(","))return {equal:false,count:0,dim:D.length};
  const S=[...L,...R],q=G.q,sz=[...S.map(x=>x.H.n),q],T=sz.reduce(sum,0),gens=deps(G,D);
  const A=gens.flatMap(g=>ix(Math.ceil(Math.log2(q))).map(t=>[0,1].map(b=>{
    const u=G.sc(b*(2**t),g);
    return [...S.map(X=>X.H.ids.map(x=>X.H.a(x,X.pull(u)))),
            ix(q).map(x=>(x+G.dot(u,G.a(bG,G.sc(-1,c))))%q)];
  })));
  function power(L,a,b){
    let x=ix(q).map(i=>i===G.dot(a,b)?1n:0n),p=1n;
    for(const X of L){x=circular(x,lookup(X,X.pull(a)));p*=X.amt;}
    return {x,p};
  }
  const P=profile(A,sz,sz.map(()=>0)),words=P.map(k=>{
    let a=0,j=0;
    for(const g of gens)for(let t=0;t<Math.ceil(Math.log2(q));t++)a=G.a(a,G.sc(k.w[j++]*(2**t),g));
    return a;
  });
  ck(words.every(a=>D.includes(a)),"actual supported characters");
  const equal=words.every(a=>{
    const x=power(L,a,bG),y=power(R,a,c);
    return zero(x.x.map((v,j)=>v*y.p-y.x[j]*x.p),dem);
  });
  return {equal,count:words.length,dim:D.length};
}
function convolutionCheck(){
  let yes=0,no=0,tests=0,universe=0;
  for(const q of [2,3,4,6])for(let j=0;j<44;j++){
    const G=group(q,1+rnd(2)),P=phi(q),b=rnd(G.n),c=rnd(G.n);
    const make=()=>ix(rnd(4)).map(()=>{const r=1+rnd(2);return chart(G,r,rnd(q**r));});
    const L=make(),R=j%3===0?[...L].reverse().concat([deterministicShift(G,G.a(b,G.sc(-1,c)))]):make();
    const X=full(G,L,b),Y=full(G,R,c),x=mass(X),y=mass(Y);
    const truth=X.every((a,i)=>a*y===Y[i]*x),t=fourierCmp(G,L,b,R,c,P);
    ck(t.equal===truth,"exact convolution pushforward");
    if(truth)yes++;else no++;tests+=t.count;universe+=t.dim;
  }
  const G=group(3,2),x=1,y=2;
  const f=deterministicShift(G,x),g=deterministicShift(G,y),P=phi(3);
  ck(!fourierCmp(G,[f],0,[g],0,P).equal,"local genuinely complex characteristic phase");
  ck(fourierCmp(G,[f,g],0,[],G.a(x,y),P).equal,"exact cancellation of local complex phases");
  return {yes,no,tests,universe};
}
function main(){
  const out={...machineCheck(),...convolutionCheck()};
  console.log("PASS reachable integer span and exact forward convolution:",JSON.stringify(out));return out;
}
main();
