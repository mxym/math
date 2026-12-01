"use strict";
// Exact five-bank product-sandwich scalar. The three dense kernels below
// adapt this branch\'s verify_factor_static_fourier_coloring.js to odd depth.
// No original long-word endpoint is calculated, even under --benchmark.
const {performance}=require("node:perf_hooks");
const fixtures = [
 [15,16,[[[2,7,11],[8,6,1],[9,10,4],[5,3,0],[14,12,13]],[[10,7,6],[12,0,1],[2,13,8],[9,3,11],[14,5,4]],[[0,14,11],[9,8,7],[2,4,12],[10,1,5],[6,3,13]]]],
 [18,10,[[[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],[[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],[[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]]]
];
const I=[1,0,0,1],Z=[1,0,0,-1],X=[0,1,1,0],PZ=[0,0,0,1],PX=[1,-1,-1,1];
const qm=[3,1,1,-1,1,-1,-1,1];
function mm(a,b){
 return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
}
function gcd(x,y){return y?gcd(y,x%y):Math.abs(x);}
function add(cache,vec,c){
 if(!c)return;
 const out=[];
 for(const a of vec){
  let d=gcd(gcd(a[0],a[1]),gcd(a[2],a[3]));
  if(!d)return;
  if(a.find(h=>h!==0)<0)d=-d;
  c*=d;
  out.push(a.map(x=>x/d));
 }
 const k=out.join(';'),p=cache.get(k);
 if(p)p[1]+=c;
 else cache.set(k,[out,c]);
}
function conj(f){
 const nc=[];for(let i=0;i<3;i++)if(mm(f[i],PX).join()!=mm(PX,f[i]).join())nc.push(i);
 if(!nc.length)return [[f,1]];
 const L=f.map(a=>mm(PX,a)),R=f.map(a=>mm(a,PX)),S=L.map(a=>mm(a,PX));
 const j=nc[0],r=new Map();
 if(nc.length===1&&(f[j]===Z||f[j]===PZ)){
  L[j]=Z;add(r,f,1);add(r,L,f[j]===Z?-1/2:1/4);
 }else{
  add(r,f,1);add(r,L,-1/4);add(r,R,-1/4);add(r,S,1/16);
 }
 return [...r.values()].filter(x=>x[1]);
}
function plans(n,M){
 const [A,B,C]=M,t=n>>1, u=B.find(g=>g.includes(t)).filter(w=>w!==t);
 const J=u.map(w=>A.find(g=>g.includes(w)).filter(j=>j!==w));
 const r=new Map(),mats=Array(n).fill(I),local=new Map(),mid=new Map(),idmemo=new WeakMap();
 function id(a){
  let k=idmemo.get(a);
  if(k!==undefined)return k;
  const s=a.join();k=mid.get(s);
  if(k===undefined){k=mid.size;mid.set(s,k);}
  idmemo.set(a,k);return k;
 }
 const mID=new Uint16Array(n);
 for(let z=0;z<4;z++)for(let h=z;;h=(h-1)&z){
  const F=Array(n).fill(I);F[t]=Z;
  let c=z===3?-1/2:1/2;
  for(let j=0;j<2;j++)if(z&(1<<j)){
   F[u[j]]=X;
   if(h&(1<<j)){c*=-2;for(const v of J[j])F[v]=PZ;}
  }
  const cs=C.map(g=>{
   const f=g.map(w=>F[w]),key=f.map(id).join();
   let h=local.get(key);
   if(!h){h=conj(f).map(([m,c])=>[m,c,m.map(id)]);local.set(key,h);}
   return h;
  });
  function accum(i,a){
   if(i===C.length){
    const k=String.fromCharCode(...mID),p=r.get(k);
    if(p)p[1]+=a;
    else r.set(k,[mats.slice(),a,[...mID]]);
    return;
   }
   for(const [f,b,k] of cs[i]){
    for(let j=0;j<3;j++){mats[C[i][j]]=f[j];mID[C[i][j]]=k[j];}
    accum(i+1,a*b);
   }
  }
  accum(0,c);
  if(!h)break;
 }
 const ans=new Map(), trans=new WeakMap();
 for(const [v,c,a] of r.values())if(c){
  const q=v.map(m=>{
   let b=trans.get(m);if(b)return b;
   const t=[m[0],m[2],m[1],m[3]];let s=1;
   if(t.find(x=>x!==0)<0){for(let j=0;j<4;j++)t[j]=-t[j];s=-1;}
   b=[t,id(t),s];trans.set(m,b);return b;
  });
  const u=String.fromCharCode(...a), z=q.map(b=>b[1]), w=String.fromCharCode(...z);
  if(u<=w){const f=ans.get(u);if(f)f[1]+=c;else ans.set(u,[v,c,a]);}
  else{const b=c*q.reduce((p,x)=>p*x[2],1),f=ans.get(w);if(f)f[1]+=b;else ans.set(w,[q.map(x=>x[0]),b,z]);}
 }
 return [...ans.values()].filter(z=>z[1]);
}
function sourceTable(m){
 const s=new Int32Array(64);
 for(let z=0;z<64;z++){
  const a=z&3,b=(z>>2)&3,c=z>>4;
  const x=(a&1)|(b&1)<<1|(c&1)<<2,y=(a>>1)|(b&2)|(c&2)<<1;
  const j=[0,2,1,3];
  s[z]=qm[x]*qm[y]*m[0][j[a]]*m[1][j[b]]*m[2][j[c]];
 }
 for(let h=1;h<64;h*=2)for(let j=0;j<64;j++)if(!(j&h))s[j]+=s[j|h];
 return s;
}
function contract(n,M){
 const A=M[0],B=M[1],P=plans(n,M),ix=new Int32Array(n),cache=new Map();
 const wt=new Float64Array(4**B.length);wt[0]=1;
 for(let j=1;j<wt.length;j++)wt[j]=j&1?-2*wt[j>>1]:wt[j>>1];
 let rr=0,leaves=0,bc=0,abs=0;
 const cs=Int32Array.from({length:B.length+1},()=>0);
 for(const [m,w,codes] of P){
  ix.fill(28);
  let nB=0;
  for(const g of B)if(g.some(i=>m[i][1]||m[i][2])){
   for(const i of g)ix[i]=2*nB;
   nB++;
  }
  const L=4**nB;
  cs[nB]++;leaves+=L;
  let ub=9**nB,den=1;
  while(!Number.isInteger(w*den))den*=2;
  const a0=[],a1=[],a2=[],tabs=[];
  for(const g of A){
   const a=g[0],b=g[1],c=g[2],k=codes[a]+(codes[b]<<8)+(codes[c]<<16);
   let q=cache.get(k);
   if(!q){q=sourceTable([m[a],m[b],m[c]]);cache.set(k,q);}
   const v0=ix[g[0]],v1=ix[g[1]],v2=ix[g[2]];
   const mask=(v0!==28?3:0)|(v1!==28?12:0)|(v2!==28?48:0);
   a0.push(v0);a1.push(v1);a2.push(v2);tabs.push(q);
   let mx=0;
   for(let i=0;i<64;i++)if((i&mask)===i)mx=Math.max(mx,Math.abs(q[i]));
   ub*=mx;
  }
  abs+=Math.abs(w)*ub;
  bc=Math.max(bc,den);
  if(ub>=2**52||abs*bc>=2**52)throw Error("outside certified exact binary64 operation range");
  if(!ub)continue;
  let z=0;
  for(let u=0;u<L;u++){
   let b=wt[u];
   for(let j=0;j<tabs.length&&b;j++)b*=tabs[j][((u>>>a0[j])&3)|(((u>>>a1[j])&3)<<2)|(((u>>>a2[j])&3)<<4)];
   z+=b;
  }
  rr+=w*z;
 }
 return {bias:rr/16**A.length,scaledAbs:abs*bc,leaves,terms:P.length,tables:cache.size,counts:[...cs]};
}
function pc(x) { let n=0; while (x) { x&=x-1; n++; } return n; }

function ch(n,M) {
 const t=n>>1,z0=1<<t;
 const E=M.flat().map(g=>g.reduce((v,i)=>v|(1<<i),0));
 function search(h,z) {
  let best=0,progress=true;
  while(progress){
   progress=false;best=0;
   const mask=h|z;
   for(const e of E){
    const a=e&h,b=e&z;
    if(a&&b) continue;
    const u=e&~mask;
    if(!u)return null;
    if(a||b){
     if(!(u&(u-1))){
      if(a)z|=u;else h|=u;
      progress=true;break;
     }
     if(!best||pc(u)<pc(best))best=u;
    }else if(!best)best=u;
   }
  }
  if(!best)return h;
  const bit=best&-best;
  const trial=search(h,z|bit);
  return trial===null?search(h|bit,z):trial;
 }
 return search(0,z0);
}
function prep(n,g,h,odd){
 const z=g.slice().sort((a,b)=>a-b),a=z[0],b=z[1],c=z[2];
 const m0=(1<<a)-1,m1=((1<<(b-1))-1)^m0,m2=((1<<(c-2))-1)^(m0|m1),m3=((1<<(n-3))-1)^(m0|m1|m2);
 const mask=(1<<a)|(1<<b)|(1<<c);
 let F=odd?mask&~h:mask&h;
 let C=mask^F;
 const q=[];while(F){const z=F&-F;q.push(z);F^=z;}
 return [m0,m1,m2,m3,C,...q];
}
function apply(T,R,n){
 let a,b,c,d,g,i,j,k;
 [a,b,c,d,g,i=0,j=0,k=0]=R;
 const L=1<<(n-3);
 if(k){
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   const u=x|i,v=x|j,z=x|k,p=u|j,q=u|k,r=v|k,s=p|k;
   const A=T[x],B=T[u],C=T[v],D=T[p],E=T[z],F=T[q],G=T[r],H=T[s];
   const h=0.25*(((A-B)-(C-D))-((E-F)-(G-H)));
   T[x]=A-h;T[u]=B+h;T[v]=C+h;T[p]=D-h;
   T[z]=E+h;T[q]=F-h;T[r]=G-h;T[s]=H+h;
  }
 }else if(j){
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   const u=x|i,v=x|j,z=u|j;
   const A=T[x],B=T[u],C=T[v],D=T[z];
   const h=0.5*((A-B)-(C-D));
   T[x]=A-h;T[u]=B+h;T[v]=C+h;T[z]=D-h;
  }
 }else if(i){
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   const y=x|i,s=T[x];T[x]=T[y];T[y]=s;
  }
 }else{
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   T[x]=-T[x];
  }
 }
}
function out(T,R,n,t){
 let [a,b,c,d,g,...F]=R;
 const it=1<<t;
 if(!F.includes(it))throw Error("bad output gauge");
 F=F.filter(h=>h!==it);
 const L=1<<(n-3);
 let z0=0,z1=0,a0=0,a1=0;
 for(let y=0;y<T.length;y+=2*it){
  for(let j=y;j<y+it;j++){
   let q=T[j],r=T[j+it];z0+=q*q;z1+=r*r;
  }
 }
 const i=F[0]||0,k=F[1]||0;
 if(k){
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   let h=(T[x]-T[x|i])-(T[x|k]-T[x|i|k]);
   const v=x|it;
   let f=(T[v]-T[v|i])-(T[v|k]-T[v|i|k]);a0+=h*h;a1+=f*f;
  }
 }else if(i){
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   let h=T[x]-T[x|i];let f=T[x|it]-T[x|it|i];a0+=h*h;a1+=f*f;
  }
 }else{
  for(let w=0;w<L;w++){
   const x=(w&a)|((w&b)<<1)|((w&c)<<2)|((w&d)<<3)|g;
   let h=T[x],f=T[x|it];a0+=h*h;a1+=f*f;
  }
 }
 return (z0-z1)-(2.0/2**F.length)*(a0-a1);
}

function dense(n,M,mode){
 const t=n>>1,it=1<<t,N=1<<n;
 const h=mode===1?N-1-ch(n,M):0;
 const a=new Float64Array(N);
 if(h){for(let j=0;j<N;j++)if(!(j&h))a[j]=1;}
 else a.fill(1);
 const Q=Array.from({length:4},(_,j)=>M[j%3].map(g=>prep(n,g,h,j&1)));
 if(mode===2){
  const tables=[0,2].map(j=>{
   const x=new Float64Array(N);x.fill(1);for(const p of Q[j])apply(x,p,n);return x;
  });
  for(let j=0;j<4;j++){
   if(j&1){for(const p of Q[j])apply(a,p,n);}
   else{const x=tables[j>>1];for(let i=0;i<N;i++)a[i]*=x[i];}
  }
 }else for(let j=0;j<4;j++)for(const p of Q[j])apply(a,p,n);
 const g=M[1].find(g=>g.includes(t));
 if(h)return out(a,prep(n,g,h,0),n,t)/2**(n-pc(h));
 const r=g.filter(i=>i!==t).reduce((v,i)=>v|(1<<i),0);let z=0;
 for(let y=0;y<N;y+=2*it)for(let j=y;j<y+it;j++)z+=((j&r)===r?-1:1)*a[j]*a[j+it];
 return 2*z/N;
}
function exactSmall(n,M){
 const N=1<<n,t=1<<(n>>1),v=Array(N).fill(1n);
 for(let j=0;j<5;j++){
  for(const g of M[j%3]){
   const m=g.reduce((a,i)=>a|(1<<i),0);
   for(let i=0;i<N;i++)if((i&m)===m)v[i]=-v[i];
  }
  if(j!==4)for(let h=1;h<N;h*=2)for(let b=0;b<N;b+=2*h)for(let i=b;i<b+h;i++){
   const a=v[i],c=v[i+h];v[i]=a+c;v[i+h]=a-c;
  }
 }
 let z=0n;for(let i=0;i<N;i++)z+=v[i]*v[i^t];
 return Number(z)/Number(BigInt(N)**5n);
}
function check(){
 let s=14841621;
 const rand=(n)=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s>>>9)%n;};
 function shuf(q){for(let i=q.length-1;i>0;i--){const k=rand(i+1);[q[i],q[k]]=[q[k],q[i]];}return q;}
 const B=[[[0,1,2],[3,4,5],[6,7,8]],[[0,3,6],[1,4,7],[2,5,8]],[[0,4,8],[1,5,6],[2,3,7]]];
 for(let i=0;i<50;i++){
  const p=shuf([0,1,2,3,4,5,6,7,8]),M=shuf(B.map(G=>G.map(g=>g.map(v=>p[v]))));
  if(contract(9,M).bias!==exactSmall(9,M))throw Error("independent exact mismatch");
 }
 console.log("50 independent original-frame checks with BigInt");
}
function bench(n,M,ref){
 const f=[()=>contract(n,M).bias,...[0,1,2].map(k=>()=>dense(n,M,k))];
 const a=f.map(()=>[]);
 for(let q=0;q<20;q++)for(const g of f)if(g()!==ref)throw Error("warm-up mismatch");
 for(let q=0;q<41;q++)for(let i=0;i<f.length;i++){
  const k=(i+q)%f.length,t=performance.now(),v=f[k]();a[k].push(performance.now()-t);
  if(v!==ref)throw Error("measurement mismatch");
 }
 console.log("cold-plan milliseconds [product,dense,dense-mixed,dense-fused]",
   a.map(t=>t.sort((i,j)=>i-j)[t.length>>1].toFixed(3)));
}
check();
for(const [n,d,M] of fixtures){
 const q=contract(n,M),exp=n===15?[75/512,3345,30,18,16032956416]:[22265/131072,34161,48,23,14288655745024];
 if(q.bias!==exp[0]||q.leaves!==exp[1]||q.terms!==exp[2]||q.tables!==exp[3]||q.scaledAbs!==exp[4])throw Error("fixture mismatch "+JSON.stringify(q));
 if(q.leaves>2**(n-2))throw Error("fixture above source-selector budget");
 for(const k of [0,1,2])if(dense(n,M,k)!==q.bias)throw Error("fixture dense prefix mismatch");
 console.log({n,originalDepth:d,testedDepth:5,...q});
 if(process.argv.includes("--benchmark"))bench(n,M,q.bias);
}
