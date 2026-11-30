"use strict";
const b=i=>1n<<BigInt(i),hit=(a,i)=>(a&b(i))!==0n, tgl=(s,k)=>s.has(k)?s.delete(k):s.add(k);
const pc=a=>{let t=0;while(a){a&=a-1n;t++}return t},check=x=>{if(!x)throw Error("check failed")};
function plus(f,g){let r=new Set(f);for(let q of g)tgl(r,q);return r}
function mul(f,g){let r=new Set();for(let q of f)for(let z of g)tgl(r,q|z);return r}
function subst(f,V){let r=new Set();for(let m of f){let t=new Set([0n]);for(let i=0;i<V.length;i++)if(hit(m,i))t=mul(t,V[i]);r=plus(r,t)}return r}
const val=(f,x)=>{let s=0;for(let m of f)if((m&x)===m)s^=1;return s};
const deg=f=>{let d=0;for(let m of f)d=Math.max(d,pc(m));return d};
function inverse(P){
 const n=P.length,B=new Map();const top=v=>{let h=-1n;for(let x of v)if(x>h)h=x;return h};
 function red(f,g){let v=new Set(f),w=new Set(g),h;while(v.size&&B.has(h=top(v))){let [a,c]=B.get(h);v=plus(v,a);w=plus(w,c)}return [v,w]}
 function add(v,w){let [f,g]=red(v,new Set([w]));if(f.size)B.set(top(f),[f,g])}
 add(new Set([0n]),0n);for(let i=0;i<n;i++){add(P[i],b(i));for(let j=0;j<i;j++)add(mul(P[i],P[j]),b(i)|b(j))}
 let A=[];for(let i=0;i<n;i++){let [v,w]=red(new Set([b(i)]),new Set());if(v.size)return null;A.push(w)}
 return A;
}
const lift=(P,h,n)=>{let f=new Set([...h].map(t=>t<<BigInt(n)));
 P.forEach((p,i)=>{for(let t of p)tgl(f,b(i)|(t<<BigInt(n)))});return f};
function swap(m,n){let M=b(n)-1n;return ((m&M)<<BigInt(n))|(m>>BigInt(n))}
function unpack(f,n){let M=b(n)-1n,P=Array.from({length:n},()=>new Set()),h=new Set();
 for(let m of f){let x=m&M,y=m>>BigInt(n);if(!x){h.add(y);continue}
 if(pc(x)!==1)return null;P[x.toString(2).length-1].add(y)}
 return [P,h];
}
function chart(n,banks){
 let f=new Set(),reversed=false,k=0,largest=0;
 for(let bank of banks){for(let z of bank)tgl(f,reversed?swap(z,n):z);
  let A=unpack(f,n);if(!A)return null;let [P,h]=A;if(P.some(p=>deg(p)>2)||deg(h)>3)return null;
  let V=inverse(P);if(!V)return null;let d=subst(h,V);if(deg(d)>3)return null;
  f=lift(V,d,n);largest=Math.max(largest,f.size);reversed=!reversed;k++;
 }
 return {f:reversed?new Set([...f].map(z=>swap(z,n))):f,k,largest};
}
function diff(f,a){let R=new Set();for(let m of f){let x=m&a;for(let t=x;t;t=(t-1n)&x)tgl(R,m^t)}return R}
function gauss(f){let Q=new Set(f),e=0;
 for(;;){let t=null;for(let x of Q)if(pc(x)===2){t=x;break}
 if(t===null){for(let x of Q)if(x)return [0,0];return [Q.has(0n)?-1:1,e]}
 let i=t&-t,j=t^i,A=new Set(),B=new Set(),R=new Set();for(let m of Q){if(m===t)continue;
  if(m&i)A.add(m^i);else if(m&j)B.add(m^j);else R.add(m)}
 Q=plus(R,mul(A,B));e++;
 }
}
function read(f,a,z){let q=diff(f,a);for(let t=z;t;t&=t-1n)tgl(q,t&-t);return gauss(q)}
function direct(n,banks,a,z){
 let N=1<<(2*n),A=Array(N).fill(1n),den=BigInt(N);
 for(let F of banks){for(let x=0;x<N;x++)if(val(F,BigInt(x)))A[x]=-A[x];
 for(let i=0;i<2*n;i++)for(let x=0;x<N;x++)if(!(x&(1<<i))){let y=x^(1<<i),u=A[x],v=A[y];A[x]=u+v;A[y]=u-v}den*=BigInt(N)}
 let u=0n;for(let x=0;x<N;x++)u+=BigInt(1-2*(pc(BigInt(x)&z)%2))*A[x]*A[x^Number(a)];
 return [u,den];
}
function triangular(n,seed,final=false){
 // An invertible quadratic map mixing two blocks by distinct linear
 // substitutions and adding quadratic functions of the first block.
 let l=Math.floor(n/2),P=Array.from({length:n},(_,i)=>new Set([b(i)]));let s=seed>>>0;
 const rnd=a=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return Math.floor(s/4294967296*a)};
 for(let q=0;q<3*n;q++){
 let off=q%2?0:l,w=off?n-l:l,i=rnd(w),j=(i+1+rnd(w-1))%w;
 if(w>1)P[off+i]=plus(P[off+i],P[off+j]);}
 for(let i=l;i<n;i++){if(final&&i===l){P[i].add(b(0)|b(1));continue}
 for(let q=0;q<l;q++){let j=rnd(l),k=(j+1+rnd(l-1))%l;tgl(P[i],b(j)|b(k))}}
 return P;
}
function make(n,T,seed=1,offset=false){
 let f=new Set(),banks=[],end,query;for(let j=0;j<T;j++){
  let A=triangular(n,seed+9277*j,j===T-1),P=inverse(A);check(P);
  // Plant the *after* Fourier chart, so a fixed-gap end test can be used.
  let h=new Set();if(offset){h.add(b((j+seed)%n));h.add(b(0)|b(1));if(n>=6)h.add(b(0)|b(1)|b(2));if(j%3===1)h.add(0n)}
  let after=subst(h,A);check(deg(after)<=3);let before=lift(P,h,n),bank=plus(before,f);
  banks.push(j%2?new Set([...bank].map(m=>swap(m,n))):bank);
  f=lift(A,after,n);end=f;
  if(j===T-1){let i=Math.floor(n/2),z=0n;for(let m of A[i])if(pc(m)===1)z|=m<<BigInt(n);
   query=[b(i),z].map(v=>T%2?swap(v,n):v)}
 }
 return {banks,query,end};
}
function nonflat(){
 let out=[];for(let m of [5,6]){const F=new Set(Array.from({length:m},(_,i)=>7n<<BigInt(3*i)));let S0=0,S1=0;
 for(let x=0;x<2**(3*m);x++){let sign=1-2*val(F,BigInt(x));S0+=sign;S1+=(1-2*(x&1))*sign}
 check(S0===6**m&&Math.abs(S1)===2*6**(m-1));out.push({wires:3*m,zeroAndSingleWalsh:[S0,S1]})}return out;
}
function tests(){
 let out=[],s=91877;const rd=n=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return Math.floor(s/4294967296*n)};
 for(let i=0;i<120;i++){
  let n=3+rd(3),P=Array.from({length:n},()=>new Set());
  for(let a=0;a<n;a++){for(let k=0;k<9;k++)tgl(P[a],b(rd(n))|b(rd(n)));if(rd(2))P[a].add(0n)}
  let tab=[];for(let x=0;x<1<<n;x++)tab.push(P.reduce((s,f,i)=>s+(val(f,BigInt(x))<<i),0));
  let V=inverse(P);let expect=new Set(tab).size===1<<n;
  if(expect){let I=Array(1<<n);tab.forEach((v,x)=>I[v]=x);
   for(let j=0;j<n;j++){let g=I.map(z=>(z>>j)&1);for(let h=0;h<n;h++)for(let k=0;k<g.length;k++)if(k>>h&1)g[k]^=g[k^(1<<h)];
    if(g.some((x,k)=>x&&pc(BigInt(k))>2))expect=false}}
  check(Boolean(V)===expect);
 }
 let p=Array.from({length:5},(_,i)=>new Set([b(i)]));p[2].add(b(0)|b(1));p[4].add(b(2)|b(3));check(inverse(p)===null);
 let changed=null;
 for(let i=0;i<55;i++){let n=4,T=2+i%6,{banks,query}=make(n,T,10+i,i%2===0),A=chart(n,banks);
  const a=i%3?query[0]:BigInt(rd(256)),z=i%3?query[1]:0n,[y,e]=read(A.f,a,z),[v,d]=direct(n,banks,a,z);
  check(v*(1n<<BigInt(e))===BigInt(y)*d);
  if(!changed&&i%3){let perm=banks.slice();[perm[0],perm[1]]=[perm[1],perm[0]];
    let [w,h]=direct(n,perm,a,z);if(w*d!==v*h)changed={seed:10+i,T,bias:Number(v)/Number(d),swapped:Number(w)/Number(h)}}
 }
 check(changed);out.push({inverseExhaustive:120,densePhysical:55,chronologicalSwap:changed});
 for(let [n,T] of [[6,8],[10,16],[16,24],[24,32]]){
  let {banks,query}=make(n,T,474,true);let time=Date.now(),A=chart(n,banks);check(A);let [v,k]=read(A.f,...query);
  check(v===1&&k===1);let ms=Date.now()-time,denseMS=null;if(n<=6){time=Date.now();let [u,d]=direct(n,banks,...query);check(2n*u===d);denseMS=Date.now()-time}
  out.push({wires:2*n,fullHadamards:T,diagonalMonomials:banks.reduce((a,c)=>a+c.size,0),ms,denseMS,peakChartMonomials:A.largest,bias:"1/2"})}
 out.push({frozenFirstLayer:nonflat()});return out;
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(tests(),null,2));
