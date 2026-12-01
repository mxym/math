
"use strict";
// Projective leaf-count screen at true intermediate checkpoints. No endpoint bias.
const { performance } = require('node:perf_hooks');
const tups = [
 [15,16,[[[2,7,11],[8,6,1],[9,10,4],[5,3,0],[14,12,13]],[[10,7,6],[12,0,1],[2,13,8],[9,3,11],[14,5,4]],[[0,14,11],[9,8,7],[2,4,12],[10,1,5],[6,3,13]]]],
 [18,10,[[[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],[[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],[[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]]]
];

const p=524287;
function sp(x,p) {return x>=p?x-p:x<0?x+p:x;}
function had(A,f,p=524287){
 for(let k=f;k;k&=k-1){
  const h=k&-k;
  for(let x=0;x<A.length;x+=2*h)for(let j=x;j<x+h;j++){
   const a=A[j],b=A[j+h];A[j]=sp(a+b,p);A[j+h]=sp(a-b,p);
  }
 }
}
function state(n,M,d,p=524287){
 const N=1<<n,F=N-1,A=new Int32Array(N).fill(1);
 for(let j=0;j<d;j++){
  const G=M[j%3].map(g=>g.reduce((a,i)=>a|(1<<i),0));
  for(const m of G){
   const c=F^m;
   for(let x=c;;x=(x-1)&c){
    const i=x|m;if(A[i])A[i]=p-A[i];if(!x)break;
   }
  }
  if(j+1<d)had(A,F,p);
 }
 return A;
}
const inv=new Int32Array(p);inv[1]=1;
for(let i=2;i<p;i++)inv[i]=p-Math.floor(p/i)*inv[p%i]%p;
function level1(A,n){
 const N=1<<n,F=N-1;
 const out=[];
 for(let i=0;i<n;i++){
  const r=new Set(),b=1<<i,M=F^b;
  for(let x=M;;x=(x-1)&M){
   const a=A[x],z=A[x|b];
   if(a&&z&&a!==z&&a+z!==p)r.add(z*inv[a]%p);
   if(!x)break;
  }
  out.push(r.size);
 }
 return out;
}
function level2(A,n,n1){
 const N=1<<n,F=N-1;
 let min=Infinity,mut=Infinity,pair=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const R=new Set(),a=1<<i,b=1<<j,M=F^(a|b);
  for(let x=M;;x=(x-1)&M){
   const u=A[x],w=A[x|a],z=A[x|b],v=A[x|a|b];
   if(u&&w&&z&&v&&u!==w&&u!==z){
    const q=inv[u];
    const s=(w*q%p)+p*(z*q%p);
    R.add(s);
   }
   if(!x)break;
  }
  const r=R.size;
  if(r<min)min=r;
  const L=r+Math.min(n1[i],n1[j]);
  if(L<mut){mut=L;pair=[i,j,r,n1[i],n1[j]];}
 }
 return [min,mut,pair];
}

const p2=524269;
for(const r of [p,p2])for(let j=2;j*j<=r;j++)if(r%j===0)throw Error("not prime");
const i2=new Int32Array(p2);i2[1]=1;
for(let i=2;i<p2;i++)i2[i]=p2-Math.floor(p2/i)*i2[p2%i]%p2;

function colorFloor(A,B,n){
 const N=1<<n,F=N-1,H=new Map(),S=N>>>1;
 let bad=0,distinct=0;
 const degree=new Uint16Array(n*S);
 const T=new Float64Array(S);
 const D=1<<20,low=new Int32Array(N).fill(D);
 function address(x,b){return (x&(b-1))|((x>>>1)&~(b-1));}
 for(let i=0;i<n;i++){
  const K=new Map(),b=1<<i,M=F^b;
  for(let x=M;;x=(x-1)&M){
   const a=A[x],z=A[x|b],c=B[x],d=B[x|b],j=address(x,b);
   if(a&&z&&c&&d&&((a!==z&&a+z!==p)||(c!==d&&c+d!==p2))){
    const key=(z*inv[a]%p)+p*(d*i2[c]%p2);
    K.set(key,(K.get(key)||0)+1);T[j]=key;
   }else{bad++;T[j]=-1;}
   if(!x)break;
  }
  distinct+=K.size;
  for(const z of K.values())H.set(z,(H.get(z)||0)+1);
  for(let x=M;;x=(x-1)&M){
   const j=address(x,b),key=T[j],m=key<0?0:K.get(key);
   if(m>65535)throw Error("multiplicity width");
   degree[i*S+j]=m;
   const w=m?Math.floor(D/m):0,y=x|b;
   if(low[x]>w)low[x]=w;
   if(low[y]>w)low[y]=w;
   if(!x)break;
  }
 }
 const high=new Int32Array(N).fill(D),par=new Uint8Array(N);
 for(let x=1;x<N;x++)par[x]=par[x&(x-1)]^1;
 for(let i=0;i<n;i++){
  const b=1<<i,M=F^b;
  for(let x=M;;x=(x-1)&M){
   const t=degree[i*S+address(x,b)],y=x|b,w=t?Math.floor(D/t):0;
   if(high[x]>w-low[y])high[x]=w-low[y];
   if(high[y]>w-low[x])high[y]=w-low[x];
   if(!x)break;
  }
 }
 let P0=0,P1=0;
 for(let i=0;i<N;i++){
  if(high[i]<0)throw Error("dual infeasible");
  if(par[i]){P0+=high[i];P1+=low[i];}
  else{P0+=low[i];P1+=high[i];}
 }
 const weighted=Math.ceil(Math.max(P0,P1)/D);
 let remaining=Math.max(0,N/2-bad);
 const hist=[...H.entries()].sort((a,b)=>b[0]-a[0]);
 let k=0;
 for(const [q,sets] of hist){
  if(remaining<=0)break;
  const a=Math.min(sets,Math.ceil(remaining/q));
  k+=a;remaining-=a*q;
 }
 if(remaining>0)throw Error("edge coverage not exhausted");
 return {nodes:Math.max(k,weighted),capacity:k,dual:weighted,bad,distinct,maxRepeat:hist[0]?.[0]};
}

function checks(){
 let q=299641;
 const rnd=(n)=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return (q>>>6)%n;};
 function exactWal(A,f){
  for(let k=f;k;k&=k-1){
   const h=k&-k;
   for(let i=0;i<A.length;i+=2*h)for(let j=i;j<i+h;j++){
    const x=A[j],y=A[j+h];A[j]=x+y;A[j+h]=x-y;
   }
  }
 }
 for(let k=0;k<48;k++){
  const n=3+3*rnd(2),N=1<<n,F=N-1,d=1+rnd(11),M=[],h=rnd(N);
  for(let j=0;j<3;j++){
   const w=Array.from({length:n},(_,a)=>a);
   for(let i=n-1;i>0;i--){const t=rnd(i+1);[w[i],w[t]]=[w[t],w[i]];}
   M.push(Array.from({length:n/3},(_,x)=>w.slice(3*x,3*x+3)));
  }
  const exact=Array(N).fill(1n);
  for(let j=0;j<d;j++){
   for(const g of M[j%3]){
    const m=g.reduce((a,i)=>a|(1<<i),0);
    for(let x=0;x<N;x++)if((x&m)===m)exact[x]=-exact[x];
   }
   if(j+1<d)exactWal(exact,F);
  }
  exactWal(exact,h);
  for(const prime of [p,p2]){
   const raw=state(n,M,d,prime),P=BigInt(prime);
   had(raw,h,prime);
   for(let j=0;j<N;j++)if(BigInt(raw[j])!==(exact[j]%P+P)%P)
    throw Error("literal small Walsh mismatch");
  }
 }
 function gcd(a,b){return b?gcd(b,a%b):a;}
 for(let k=0;k<32;k++){
  const n=4,N=1<<n,F=(1<<N)-1;
  const x=Array.from({length:N},()=>rnd(43)-21);
  const A=Int32Array.from(x,v=>v<0?v+p:v),B=Int32Array.from(x,v=>v<0?v+p2:v);
  let best=N;const v=new Map();
  function go(dec){
   if(dec===F){best=Math.min(best,v.size);return;}
   const f=(dec^F)&-(dec^F),i=31-Math.clz32(f);
   for(let j=0;j<n;j++){
    const b=1<<j,y=i^b,t=1<<y;
    if(dec&t)continue;
    let a=x[i&~b],c=x[i|b];
    if(!a||!c||Math.abs(a)===Math.abs(c)){go(dec|f|t);continue;}
    const d=gcd(Math.abs(a),Math.abs(c))*Math.sign(a);
    const tag=[j,a/d,c/d].join(","),m=v.get(tag)||0;
    v.set(tag,m+1);go(dec|f|t);
    if(m)v.set(tag,m);else v.delete(tag);
   }
  }
  go(0);
  if(colorFloor(A,B,n).nodes>best)throw Error("exhaustive exact edge-color matching mismatch");
 }
 console.log("48 independently integer-Walsh checked programs and 32 exhaustive four-wire matching checks");
}

const expected={
 "15:8:Z":[24283,16383],
 "15:8:X":[24294,16382],
 "15:8:mixed":[23430,14187],
 "18:5:Z":[179200,83303],
 "18:5:X":[181279,128645],
 "18:5:mixed":[55008,5597],
 "18:6:mixed":[129962,37537]
};
function checkData(n,j,label,l,u){
 const v=expected[n+":"+j+":"+label];
 if(!v||v[0]!==l||v[1]!==u)throw Error("checkpoint mismatch "+[n,j,label,l,u].join(","));
}
function run(){
 for(const [n,d,M] of tups){
  const j=d>>1,F=(1<<n)-1;
  const r=state(n,M,j,p),t=state(n,M,j,p2);
  const h=n===15?6758:53186;
  for(const [label,mask] of [["Z",0],["X",F],["mixed",h^(j%2===0?F:0)]]){
   const A=r.slice(),B=t.slice();
   had(A,mask,p);had(B,mask,p2);
   const v=level1(A,n),l=level2(A,n,v);
   const U=colorFloor(A,B,n);
   checkData(n,j,label,l[1],U.nodes);
   console.log(n,d,j,label,"fixed",Math.min(...v),l,"adaptive",U);
  }
  if(n===18){
   const A=state(n,M,6,p),B=state(n,M,6,p2);
   had(A,h^F,p);had(B,h^F,p2);
   const v=level1(A,n),l=level2(A,n,v),U=colorFloor(A,B,n);
   checkData(n,6,"mixed",l[1],U.nodes);
   console.log(n,d,6,"mixed","fixed",Math.min(...v),l,"adaptive",U);
  }
 }
}
checks();run();
