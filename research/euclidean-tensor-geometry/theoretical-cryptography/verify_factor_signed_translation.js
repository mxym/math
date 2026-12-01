
"use strict";
// Fixed 15/16 signed detector, one guarded physical factor, and shared baseline.
// Baseline kernels adapted from verify_factor_static_fourier_coloring.js.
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
 const h=choice>2 ? choice : choice===1 ? ch(n,M):0;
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


const h0=6758;
const fingerprint=JSON.stringify(tups[0][2]);
const resid=new Set([16432]);
function special(n,d,M,group=0){
 if(n!==15||d!==16||JSON.stringify(M)!==fingerprint)throw Error("unverified case");
 const h=h0,N=1<<n,f=n-pc(h),T=new Float64Array(N);
 for(let i=0;i<N;i++)if(!(i&h))T[i]=1;
 const P=Array.from({length:6},(_,j)=>M[j%3].map(g=>prep(n,g,h,j&1)));
 let denom=0,w=0,nk=0;
 function step(g){apply(T,g,n);const b=g.length-5;denom+=Math.max(0,b-1);w+=1<<b;nk++;}
 for(let j=0;j<13;j++)for(const g of P[j%6])step(g);
 for(let k=0;k<5;k++){
  const g=M[1][k].reduce((a,b)=>a|(1<<b),0);
  if(resid.has(g)){
   const rr=P[13%6][k],i=rr[5],j=rr[6],m0=rr[0],m1=rr[1],m2=rr[2],m3=rr[3],guard=rr[4];
   let work=0;
   if(i!==16||j!==16384||guard!==32)throw Error("not the audited guarded reflector");
   for(let y=0;y<1<<(n-3);y++){
    const x=(y&m0)|((y&m1)<<1)|((y&m2)<<2)|((y&m3)<<3)|guard;
    const al=(x&1)^(((x>>1)&1)&((x>>12)&1));
    if(!(al|((x>>11)&1)))continue;
    const u=x|i,v=x|j,z=u|j;
    const a=T[x],b=T[u],c=T[v],d=T[z],t=0.5*((a-b)-(c-d));
    T[x]=a-t;T[u]=b+t;T[v]=c+t;T[z]=d-t;work++;
   }
   if(work!==3072)throw Error("active projector count");
   denom++;w+=3;nk++;
  }
 }
 if(denom+Math.ceil(f/2)+3>52)throw Error("prefix precision");
 if(group)return [(group===3?maxDot(T,false):group===2?oldGroupedDot(T):groupedDot(T,false))/2**f,denom,f,w,nk];
 let z=0;
 for(let i=0;i<N;i++){
  const x1=(i>>1)&1,r=((i>>11)&1)^(((i&1)^(x1&((i>>12)&1)))&((i>>14)&1));
  const u=r&((i>>4)&1),j=i^(((i>>6)&1)<<10)^(u<<12)^(x1&u);
  const s=((i>>7)&1)^(r&((i>>2)&1));
  if(i<=j){let a=T[i]*T[j]*(i===j?1:2);if(s)a=-a;z+=a;}
 }
 return [z/2**f,denom,f,w,nk];
}

const [n,d,M]=tups[0], exact=265563071560977371675/2361183241434822606848;
const fixture=JSON.stringify(M);
function bits(x,i){return (x>>>i)&1;}
function t11(x) {
 const a=((bits(x,2)&bits(x,12))<<4)|((bits(x,1)&bits(x,5))<<10);
 return x^a;
}
function t12(x) {
 return x^((bits(x,4)&bits(x,10))<<9)^((bits(x,0)&bits(x,3))<<5)^((bits(x,13)&bits(x,14))<<12);
}
function acted(x) {
 const x1=bits(x,1),x2=bits(x,2),x3=bits(x,3),x6=bits(x,6);
 const a=bits(x,4)^(x2&bits(x,12)),v=bits(x,12)^(bits(x,13)&bits(x,14));
 const r=bits(x,11)^((bits(x,0)^(x1&v))&bits(x,14)), f=r&a, h=x1&x3&f;
 const mask=(x1&f)^((x2&f)<<4)^(h<<5)^((a&x6)<<9)^((x6^h)<<10)^(f<<12);
 const s=bits(x,7)^(x2&r);
 return [x^mask,s];
}
function flipper(T,x,a,b){
 const y=x^a,z=x^b,w=y^b,A=T[x],B=T[y],C=T[z],D=T[w],s=.5*((A-B)-(C-D));
 T[x]=A-s;T[y]=B+s;T[z]=C+s;T[w]=D-s;
}
function after11C(T,P){
 for(const i of [0,1,4])apply(T,P[5][i],15);
}
function stubs(T,P){
 const A=P[0][0],B=P[0][1],L=1<<12;
 {
  const [m0,m1,m2,m3,g,p,q]=A;
  for(let i=0;i<L;i++){
   const x=(i&m0)|((i&m1)<<1)|((i&m2)<<2)|((i&m3)<<3)|g;
   flipper(T,x,p^((x&4096)>>>8),q);
  }
 }
 {
  const [m0,m1,m2,m3,g,p,q]=B;
  for(let i=0;i<L;i++){
   const x=(i&m0)|((i&m1)<<1)|((i&m2)<<2)|((i&m3)<<3)|g;
   flipper(T,x,p^((x&32)<<5),q);
  }
 }
}
function residual(T,literal=false){
 // Original residual has x4=x14=0, x5=1 as anchors.
 const L=1<<12;let r=0;
 for(let i=0;i<L;i++){
  const x=(i&15)|32|((i&4080)<<2);
  if(!(bits(x,11)|(bits(x,0)^(bits(x,1)&bits(x,12)))))continue;
  if(literal)flipper(T,x,16,16384);
  else{
   const y=t11(t12(x)),a=16^((x&1024)>>>1),b=16384^((x&8192)>>>1)^((bits(x,2)&bits(x,13))<<4);
   flipper(T,y,a,b);
  }
  r++;
 }
 if(r!==3072)throw Error("residual active rank");
}
function makePlan(n,d,M) {
 if(n!==15||d!==16||JSON.stringify(M)!==fixture)throw Error("unverified input");
 const h=h0;
 const P=Array.from({length:6},(_,j)=> M[j%3].map(g=>prep(n,g,h,j&1)));
 const spec=(j,k)=> {
  const R=P[j][k],u=R.slice(5).reduce((a,b)=>a|b,0);return [u,R[4]];
 };
 const chk=[[5,2,16,4100],[5,3,1024,34],[0,2,512,1040],[0,3,32,9],[0,4,4096,24576],[0,0,2052,128],[0,1,66,256]];
 for(const [a,b,x,y] of chk){
  const [p,q]=spec(a,b);if(p!==x||q!==y)throw Error("incorrect declared plan");
 }
 return P;
}
function literalP(x){
 const x1=bits(x,1),r=bits(x,11)^((bits(x,0)^(x1&bits(x,12)))&bits(x,14));
 const f=r&bits(x,4);
 return [x^((bits(x,6)<<10)^(f<<12)^(x1&f)),bits(x,7)^(bits(x,2)&r)];
}
function groupedDot(T,ss){
 // Quotient by translations in 5,7,8,9; x7 is a sign character.
 // Original P has additional spectators but is given the same group
 // in this matched benchmark (the separate baseline below goes further).
 let z=0;
 for(let i=0;i<2048;i++){
  const x=(i&31)|((i&32)<<1)|((i&~63)<<4);
  const x1=(x>>>1)&1,x2=(x>>>2)&1,x3=(x>>>3)&1,x6=(x>>>6)&1;
  const x12=(x>>>12)&1,x14=(x>>>14)&1;
  const a=((x>>>4)&1)^(ss?(x2&x12):0),v=x12^(ss?(((x>>>13)&1)&x14):0);
  const r=((x>>>11)&1)^(((x&1)^(x1&v))&x14),w=r&a,h0=ss?(x1&x3&w):0;
  if(w ? x12 : (x6 && (x&1024)))continue;
  let mask=(x1&w)^(x6<<10)^(w<<12);
  if(ss)mask^=((x2&w)<<4)^(h0<<5)^((a&x6)<<9)^(h0<<10);
  const y=x^mask, p=x|128,b=y|128;
  let c=(T[x]*T[y]-T[p]*T[b])+(T[x^32]*T[y^32]-T[p^32]*T[b^32]);
  c+=(T[x^256]*T[y^256]-T[p^256]*T[b^256])+(T[x^288]*T[y^288]-T[p^288]*T[b^288]);
  c+=(T[x^512]*T[y^512]-T[p^512]*T[b^512])+(T[x^544]*T[y^544]-T[p^544]*T[b^544]);
  c+=(T[x^768]*T[y^768]-T[p^768]*T[b^768])+(T[x^800]*T[y^800]-T[p^800]*T[b^800]);
  if(mask)c*=2;
  z+=x2&r?-c:c;
 }
 return z;
}
function oldGroupedDot(T){
 // Stronger old-chart comparison: additionally fold unused x3,x13.
 let z=0;
 const masks=[0,8,32,40,256,264,288,296,512,520,544,552,768,776,800,808];
 for(let i=0;i<512;i++){
  const x=(i&7)|((i&8)<<1)|((i&16)<<2)|((i&224)<<5)|((i&256)<<6);
  const x1=(x>>>1)&1,x2=(x>>>2)&1,x6=(x>>>6)&1,x12=(x>>>12)&1;
  const r=((x>>>11)&1)^(((x&1)^(x1&x12))&((x>>>14)&1)),w=r&((x>>>4)&1);
  if(w?x12:(x6&&(x&1024)))continue;
  const y=x^(x1&w)^(x6<<10)^(w<<12),p=x|128,b=y|128;
  let c=0;
  for(let k=0;k<masks.length;k++){
   const t=masks[k],u=t|8192;
   c+=(T[x^t]*T[y^t]-T[p^t]*T[b^t])+(T[x^u]*T[y^u]-T[p^u]*T[b^u]);
  }
  z+=(y===x?1:2)*(x2&r?-c:c);
 }
 return z;
}

const oldMask=[0,8,32,40,256,264,288,296,512,520,544,552,768,776,800,808];
const newMask=[0,32,256,288,512,544,768,800];
function maxDot(T,ss){
 // x10 is a translation too; a quotient-fixed 2-cycle uses
 // one representative from that internal x10 pair if x6=1.
 let z=0;
 const L=ss?1024:256;
 for(let i=0;i<L;i++){
  const x=ss?((i&31)|((i&32)<<1)|((i&~63)<<5)):
                    ((i&7)|((i&8)<<1)|((i&16)<<2)|((i&96)<<6)|((i&128)<<7));
  const x1=(x>>>1)&1,x2=(x>>>2)&1,x3=(x>>>3)&1,x6=(x>>>6)&1;
  const x12=(x>>>12)&1,x14=(x>>>14)&1;
  const a=((x>>>4)&1)^(ss?(x2&x12):0),v=x12^(ss?(((x>>>13)&1)&x14):0);
  const r=((x>>>11)&1)^(((x&1)^(x1&v))&x14),w=r&a,h0=ss?(x1&x3&w):0;
  if(w&&x12)continue;
  let f=(x1&w)^(x6<<10)^(w<<12);
  if(ss)f^=((x2&w)<<4)^(h0<<5)^((a&x6)<<9)^(h0<<10);
  const y=x^f;
  let c=0;
  const M=ss?newMask:oldMask;
  const bit=w||!x6;
  for(let j=0;j<M.length;j++){
   const k=M[j];
   for(let p=0,hi=ss?1:2;p<hi;p++){
    const h=k|(p<<13),u=x^h,v=y^h;
    c+=T[u]*T[v]-T[u^128]*T[v^128];
    if(bit){
     c+=T[u^1024]*T[v^1024]-T[u^1152]*T[v^1152];
    }
   }
  }
  z+=(w||x6?2:1)*(x2&r?-c:c);
 }
 return z;
}
function fast(n,d,M,verify=false,group=1) {
 const P=makePlan(n,d,M),N=1<<n,T=new Float64Array(N),h=h0,f=n-pc(h);
 for(let x=0;x<N;x++)if(!(x&h))T[x]=1;
 for(let j=0;j<11;j++)for(const p of P[j%6])apply(T,p,n);
 const ref=verify?T.slice():null;
 after11C(T,P);stubs(T,P);residual(T);
 if(ref){
  for(const b of [5,0])for(const p of P[b])apply(ref,p,n);
  residual(ref,true);
  for(let x=0;x<N;x++){
   const y=t12(t11(x)),[r,s]=literalP(y),[j,z]=acted(x);
   if(T[x]!==ref[y]||j!==t11(t12(r))||z!==s)throw Error("exact reconciling failure at "+x);
  }
 }
 if(group)return (group===3?maxDot(T,true):groupedDot(T,true))/2**f;
 let z=0;
 for(let x=0;x<N;x++){
  const x1=(x>>>1)&1,x2=(x>>>2)&1,x3=(x>>>3)&1,x6=(x>>>6)&1;
  const a=((x>>>4)&1)^(x2&((x>>>12)&1)),v=((x>>>12)&1)^(((x>>>13)&1)&((x>>>14)&1));
  const r=((x>>>11)&1)^(((x&1)^(x1&v))&((x>>>14)&1)),w=r&a,h0=x1&x3&w;
  const y=x^(x1&w)^((x2&w)<<4)^(h0<<5)^((a&x6)<<9)^((x6^h0)<<10)^(w<<12);
  const s=((x>>>7)&1)^(x2&r);
  if(x<=y){const c=T[x]*T[y]*(x===y?1:2);z+=s?-c:c;}
 }
 return z/2**f;
}
const z=fast(n,d,M,process.argv.includes("--verify"));
if(Math.abs(z-exact)>=2**-37)throw Error('physical value mismatch '+z);
console.log('15/16 two-bank compiler and fraction check',z,exact);

if(process.argv.includes("--benchmark")){
 const labels=['shear maximal','shear 16','shear bare','old maximal','old 64','old 16','old bare','23816','6758','uniform','auto','fused'];
 const F=[()=>fast(n,d,M,false,3),()=>fast(n,d,M),()=>fast(n,d,M,false,0),
          ...[3,2,1,0].map(g=>()=>special(n,d,M,g)[0]),...[23816,6758,0,1,2].map(j=>()=>run(n,d,M,j)[0])];
 const es=F.map(()=>[]);
 for(let j=0;j<45;j++)for(const f of F)if(Math.abs(f()-exact)>2**-37)throw Error('warm');
 for(let j=0;j<43;j++)for(let i=0;i<F.length;i++){
  const k=(j+i)%F.length,t=performance.now(),b=F[k]();es[k].push(performance.now()-t);
  if(Math.abs(b-exact)>2**-37)throw Error('mismatch '+ labels[k]);
 }
 for(let k=0;k<F.length;k++)console.log(labels[k],es[k].sort((a,b)=>a-b)[es[k].length>>1]);
}
