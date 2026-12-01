
"use strict";
const { performance } = require('node:perf_hooks');
const tups = [
 [15,16,[[[2,7,11],[8,6,1],[9,10,4],[5,3,0],[14,12,13]],[[10,7,6],[12,0,1],[2,13,8],[9,3,11],[14,5,4]],[[0,14,11],[9,8,7],[2,4,12],[10,1,5],[6,3,13]]]],
 [18,10,[[[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],[[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],[[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]]]
];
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
function run(n,d,M,choice){
 if (n<3||n>18||n%3||d<2||d>20||d%2||M.length!==3)throw Error("outside certified size");
 const h=choice===1 ? ch(n,M):0;
 if(h===null)return null;
 const t=n>>1,N=1<<n;
 const T=new Float64Array(N);
 if(h){for(let j=0;j<N;j++) if(!(j&h))T[j]=1;}
 else T.fill(1);
 const P=Array.from({length:6},(_,j)=> M[j%3].map(g=>prep(n,g,h,j&1)));
 const G=M[(d-1)%3].find(g=>g.includes(t));
 const y=prep(n,G,h,1);
 const tab=choice===2?M.map((bank,j)=>{
  const a=new Float64Array(N);a.fill(1);
  for(const q of P[(2*((2*j)%3))%6]) apply(a,q,n);
  return a;
 }):null;
 let q=0,k=0,touch=0;
 for(let j=0;j<d-1;j++){
  if(tab && !(j&1)) {
   const a=tab[j%3];for(let i=0;i<N;i++)T[i]*=a[i];
   touch+=8;k+=n/3;continue;
  }
  for(const s of P[j%6]){
   apply(T,s,n);k++;
   const b=s.length-5;
   q+=Math.max(0,b-1);
   touch+=1<<b;
  }
 }
 const gain=out(T,y,n,t)/(1<<(n-pc(h)));
 const exact=q+Math.ceil((n-pc(h))/2)+4<=52;
 return [gain,h,q,exact,touch*(1<<(n-3)),k];
}

const err=2**-25;
function round(x){return Math.round(x*1000)/1000;}
function median(x){return x.slice().sort((a,b)=>a-b)[x.length>>1];}
function bench(){
 for(const [n,d,M] of tups){
  const bb=run(n,d,M,0),rb=run(n,d,M,1);
  console.log(n,d,bb,rb);
  if(Math.abs(bb[0]-rb[0])>2*err)throw Error("mismatch");
  for(let j=0;j<8;j++) for(let k=0;k<3;k++)run(n,d,M,k);
  const tt=[[],[],[]];
  for(let j=0;j<27;j++)for(let i=0;i<3;i++){
   const k=(j+i)%3,t=performance.now();let a=run(n,d,M,k);tt[k].push(performance.now()-t);
   if(Math.abs(a[0]-bb[0])>2*err)throw Error("mismatch");
  }
  const m=tt.map(median);
  console.log("milliseconds direct/mixed/fused",m.map(round),"gain vs faster same-frame baseline",round(1-m[1]/Math.min(m[0],m[2])));
 }
}
function rawExact(n,d,M) {
 const N=1<<n, t=n>>1;
 const v=Array(N).fill(1n);
 for(let j=0;j<d;j++){
  for(const g of M[j%3]){
   const m=g.reduce((v,i)=>v|(1<<i),0);
   for(let i=0;i<N;i++)if((i&m)===m)v[i]=-v[i];
  }
  for(let h=1;h<N;h*=2)for(let b=0;b<N;b+=2*h)for(let i=b;i<b+h;i++){
   const a=v[i],c=v[i+h];v[i]=a+c;v[i+h]=a-c;
  }
 }
 let q=0n;for(let j=0;j<N;j++)q+=(j&(1<<t)?-1n:1n)*v[j]*v[j];
 return Number(q)/Number(BigInt(N)**BigInt(d+1));
}
function checks(){
 const eq=(r,q,e=err)=>Math.abs(r-q)<=e;
 const expected=[265563071560977371675/2361183241434822606848,42647995605099/281474976710656];
 let s=5513111;
 const rand=(q)=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s>>>5)%q;};
 let trials=0;
 for(const n of [3,6,9])for(let j=0;j<16;j++){
  const M=Array.from({length:3},()=>{const q=Array.from({length:n},(_,j)=>j);
   for(let i=n-1;i>0;i--){const k=rand(i+1);[q[i],q[k]]=[q[k],q[i]];}
   return Array.from({length:n/3},(_,i)=>q.slice(3*i,3*i+3));});
  const d=2+2*rand(7),b=rawExact(n,d,M);
  for(const k of [0,1,2]){const r=run(n,d,M,k);if(r!==null&&!eq(r[0],b))throw Error("independent exact mismatch");}
  trials++;
 }
 console.log("independent original-frame BigInt checks",trials);
 tups.forEach(([n,d,M],i)=>{
  const x=run(n,d,M,1);
  if(x===null||!x[3]||!eq(x[0],expected[i]))throw Error("frozen target mismatch");
  console.log("actual support-touch and exact prefix",n,d,x.slice(1),x[0],"bias error bound",err);
 });
}
checks();
if(process.argv.includes("--benchmark"))bench();
