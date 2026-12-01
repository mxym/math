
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
function special(n,d,M){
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
 let z=0;
 for(let i=0;i<N;i++){
  const x1=(i>>1)&1,r=((i>>11)&1)^(((i&1)^(x1&((i>>12)&1)))&((i>>14)&1));
  const u=r&((i>>4)&1),j=i^(((i>>6)&1)<<10)^(u<<12)^(x1&u);
  const s=((i>>7)&1)^(r&((i>>2)&1));
  if(i<=j){let a=T[i]*T[j]*(i===j?1:2);if(s)a=-a;z+=a;}
 }
 return [z/2**f,denom,f,w,nk];
}
const [n,d,M]=tups[0],expect=265563071560977371675/2361183241434822606848;
console.log('special',special(n,d,M),'expected',expect);
if(Math.abs(special(n,d,M)[0]-expect)>=2**-37)throw Error('independent value mismatch');
function med(x){return x.sort((a,b)=>a-b)[x.length>>1];}
function bench(){
 const F=[()=>special(n,d,M)[0],...[6758,23816,0,1,2].map(j=>()=>run(n,d,M,j)[0])];
 const out=F.map(()=>[]);
 for(let k=0;k<20;k++)for(const f of F)if(Math.abs(f()-expect)>2**-25)throw Error('warm');
 for(let k=0;k<41;k++)for(let i=0;i<F.length;i++){
  const j=(k+i)%F.length,t=performance.now(),b=F[j]();out[j].push(performance.now()-t);
  if(Math.abs(b-expect)>2**-25)throw Error('mismatch');
 }
 console.log('cold-plan n15 d16 milliseconds: special/same-h/previous-fixed/direct/mixed/fused',out.map(med));
}
if(process.argv.includes('--benchmark'))bench();
