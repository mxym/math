
"use strict";
// Exact rank-one seam factorization, and unchanged replay/dense controls.
const { performance } = require('node:perf_hooks');
const tups = [
 [15,16,[[[2,7,11],[8,6,1],[9,10,4],[5,3,0],[14,12,13]],[[10,7,6],[12,0,1],[2,13,8],[9,3,11],[14,5,4]],[[0,14,11],[9,8,7],[2,4,12],[10,1,5],[6,3,13]]]],
 [18,10,[[[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],[[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],[[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]]]
];

const n=18,h=53186,N=1<<18,F=(1<<18)-1,L=1<<16,A=8|16,gate=tups[1][2];
const fp=JSON.stringify(gate);
function lowmask(x){return x&-x;}
function count(x){let z=0;for(;x;x&=x-1)z++;return z;}
function pack(x){return (x&7)|((x>>>2)&~7);}
function unpack(x){return (x&7)|((x&~7)<<2);}
function code(x,y){
 if(y<-(1<<13)||y>=1<<13)throw Error("packed sparse coefficient overflow");
 return x|(y<<18);
}
function pi(x){
 const u=(x>>>6)&1,v=(x>>>14)&1;
 const s=((x>>>16)&1)^(u&((x>>>9)&1)),t=((x>>>12)&1)^(((x>>>11)&1)&v);
 const g=((x>>>10)&1)^(s&t),f=g&((x&1)^(((x>>>1)&1)&((x>>>15)&1)));
 return x^512^(f<<11)^((f&v)<<12)^(u<<16)^(g<<17);
}
function radix(a,l,r,key){
 if(r-l<2||!key)return;
 const bit=1<<(31-Math.clz32(key)),k=key^bit;
 let i=l,j=r-1;
 while(i<=j){
  while(i<=j&&!(a[i]&bit))i++;
  while(i<=j&&(a[j]&bit))j--;
  if(i<j){const u=a[i];a[i++]=a[j];a[j--]=u;}
 }
 radix(a,l,i,k);radix(a,i,r,k);
}
function seed(arena,P){
 const base0=new Uint32Array(arena,0,L), base1=new Uint32Array(arena,4*L,L);
 let a=base0,b=base1,m=0,q=0;
 for(let x=F^h;;x=(x-1)&(F^h)){a[m++]=code(x,1);if(!x)break;}
 const tmp=new Int32Array(4);
 for(let j=0;j<18;j++){
  const [u,c]=P[j];
  if(count(u)===1){
   for(let j=0;j<m;j++)if((a[j]&c)===c)a[j]^=u;
   continue;
  }
  const t=lowmask(u),w=u^t,key=F^u;
  radix(a,0,m,key);
  let i=0,z=0;
  function put(x,y){if(!y)return;if(z>=L)throw Error("sparse slot budget");b[z++]=code(x,y);}
  while(i<m){
   const v=a[i]&key;
   let j=i;
   if((v&c)!==c){
    while(j<m&&(a[j]&key)===v){put(a[j]&F,2*(a[j]>>18));j++;}
   }else{
    tmp.fill(0);
    while(j<m&&(a[j]&key)===v){
     const x=a[j];
     tmp[(x&t?1:0)+(x&w?2:0)]=x>>18;j++;
    }
    const s=tmp[0]-tmp[1]-tmp[2]+tmp[3];
    put(v,2*tmp[0]-s);put(v|t,2*tmp[1]+s);put(v|w,2*tmp[2]+s);put(v|u,2*tmp[3]-s);
   }
   i=j;
  }
  m=z;[a,b]=[b,a];q++;
 }
 if(q!==9||m!==58654)throw Error("frozen seed census mismatch");
 if(a!==base0)base0.set(a.subarray(0,m));
 return base0.subarray(0,m);
}
function prep(g){
 if(JSON.stringify(g)!==fp)throw Error("uncertified instance");
 const P=[];
 for(let j=0;j<7;j++)for(const gg of g[j%3]){
  let z=0;for(const i of gg)z|=1<<i;
  const u=z&(h^(j&1?F:0));P.push([u,z^u]);
 }
 if(P[21][0]!==(8|32)||P[21][1]!==64||P[22][0]!==16||P[22][1]!==49152||
     P[30][0]!==24||P[30][1]!==512)throw Error("seam gates");
 return P;
}
function apply(V,p,s){
 const [u,c]=p;
 const cut=((s&1)<<3)|((s&2)<<3);
 if((cut&c&A)!==(c&A))return;
 if(u&A)throw Error("unplanned crossing");
 const U=pack(u),C=pack(c&~A),M=(L-1)^(U|C);
 const b=lowmask(U),d=U^b;
 if(d){
  for(let r=M;;r=(r-1)&M){
   const i=r|C,j=i|b,k=i|d,l=k|b;
   const a=V[i],b0=V[j],c=V[k],d0=V[l],t=0.5*((a-b0)-(c-d0));
   V[i]=a-t;V[j]=b0+t;V[k]=c+t;V[l]=d0-t;
   if(!r)break;
  }
 }else{
  for(let r=M;;r=(r-1)&M){
   const i=r|C,j=i|b,t=V[i];V[i]=V[j];V[j]=t;
   if(!r)break;
  }
 }
}
function cross21(V,flip){
 const b=pack(32),c=pack(64);
 for(let r=0;r<L;r++)if(!(r&b)){
  const j=r|b;
  if(r&c){
   let q=flip?0.5*(V[r]-V[j]):0.5*(V[r]+V[j]);
   V[r]=q;V[j]=flip?-q:q;
  }else if(flip){V[r]=0;V[j]=0;}
 }
}
function cross30(W,V,si,so){
 const r=si^so,w=pack(512);
 if(!r){
  for(let i=0;i<L;i++)W[i]+=(i&w)?0.5*V[i]:V[i];
 }else{
  const s=r===3?-0.5:0.5;
  for(let i=0;i<L;i++)if(i&w)W[i]+=s*V[i];
 }
}
function replay(g=gate){
 const P=prep(g),arena=new ArrayBuffer(20*L),src=seed(arena,P);
 const V=new Float64Array(arena,4*L,L),W=new Float64Array(arena,12*L,L);
 let z=0;
 for(let so=0;so<4;so++){
  W.fill(0);
  for(let si=0;si<4;si++)for(let t=0;t<2;t++){
   const mid=si^t;V.fill(0);
   for(let j=0;j<src.length;j++){
    const r=src[j],x=r&F;
    const sf=((x>>>3)&1)|((((x>>>4)&1)^(((x>>>14)&1)&((x>>>15)&1)))<<1);
    if(sf===si)V[pack(x)]=(r>>18)/512;
   }
   for(let i=18;i<21;i++)apply(V,P[i],si);
   cross21(V,t);
   for(let i=23;i<30;i++)apply(V,P[i],mid);
   cross30(W,V,mid,so);
  }
  for(let i=31;i<42;i++)apply(W,P[i],so);
  const flags=so<<3;
  for(let j=0;j<L;j++){
   const x=unpack(j)|flags;
   if(!(x&512))z+=W[j]*W[pack(pi(x))];
  }
 }
 return [z/256,arena.byteLength];
}


function phi(V,src,P,m){
 // The earlier three gates in bank 3 are disjoint from the first seam and
 // from the relabel gate. Form the sum across that seam directly from the seed.
 V.fill(0);
 const x5=pack(32);
 for(let i=0;i<src.length;i++){
  const r=src[i],x=r&F;
  const f=((x>>>4)&1)^(((x>>>14)&1)&((x>>>15)&1));
  if(f!==(m>>>1))continue;
  const same=((x>>>3)&1)===(m&1),k=pack(x),v=(r>>18)/512;
  if(x&64){
   const d=0.5*v;
   V[k]+=d;V[k^x5]+=(same?d:-d);
  }else if(same)V[k]+=v;
 }
 for(let i=18;i<21;i++)apply(V,P[i],m);
 for(let i=23;i<30;i++)apply(V,P[i],m);
}
function solve(g=gate){
 const P=prep(g),arena=new ArrayBuffer(16*L),src=seed(arena,P);
 const V=new Float64Array(arena,4*L,L),q=new Float64Array(arena,12*L,L/2);
 const mid=pack(512);
 if(mid!==128)throw Error("unaligned seam guard");
 for(let m=0;m<4;m++){
  phi(V,src,P,m);
  const mult=(m===1||m===2)?-0.5:0.5;
  let p=0;
  for(let b=0;b<L;b+=2*mid)for(let i=b+mid;i<b+2*mid;i++)q[p++]+=mult*V[i];
 }
 let z=0;
 for(let b=0;b<4;b++){
  phi(V,src,P,b);
  const mult=(b===1||b===2)?1:-1;
  let p=0;
  for(let base=0;base<L;base+=2*mid)for(let i=base+mid;i<base+2*mid;i++)V[i]+=mult*q[p++];
  for(let i=31;i<42;i++)apply(V,P[i],b);
  const flags=b<<3;
  for(let i=0;i<L;i++){
   const x=unpack(i)|flags;
   if(!(x&512))z+=V[i]*V[pack(pi(x))];
  }
 }
 return [z/256,arena.byteLength];
}

function prepFull(n,g,h,odd){
 const z=g.slice().sort((a,b)=>a-b),a=z[0],b=z[1],c=z[2];
 const m0=(1<<a)-1,m1=((1<<(b-1))-1)^m0,m2=((1<<(c-2))-1)^(m0|m1),m3=((1<<(n-3))-1)^(m0|m1|m2);
 const mask=(1<<a)|(1<<b)|(1<<c);
 let F=odd?mask&~h:mask&h;
 let C=mask^F;
 const q=[];while(F){const z=F&-F;q.push(z);F^=z;}
 return [m0,m1,m2,m3,C,...q];
}
function applyFull(T,R,n){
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

function full(g=gate){
 if(JSON.stringify(g)!==fp)throw Error("uncertified instance");
 const V=new Float64Array(N);
 for(let i=0;i<N;i++)if(!(i&h))V[i]=1;
 const plan=Array.from({length:6},(_,j)=>g[j%3].map(t=>prepFull(n,t,h,j&1)));
 for(let j=0;j<7;j++)for(const f of plan[j%6])applyFull(V,f,n);
 let z=0;
 for(let i=0;i<N;i+=1024)for(let x=i;x<i+512;x++)z+=V[x]*V[pi(x)];
 return [z/256,V.byteLength];
}
const exact=42647995605099/2**48;
const r=solve(),r1=replay(),r0=full();
if(r0[0]!==exact||r0[1]!==2097152)throw Error("full control mismatch");
if(r[0]!==exact||r[1]!==1048576||r1[0]!==exact||r1[1]!==1310720)throw Error("exact or memory mismatch "+r);
console.log("actual 18/10 exact bias, arena bytes [factor,replay,dense]",r,r1,r0);
if(process.argv.includes("--benchmark")){
 const f=[solve,replay,full],ts=[[],[],[]];
 for(let j=0;j<45;j++)if(full()[0]!==exact)throw Error();
 for(let j=0;j<5;j++)for(const p of f)if(p()[0]!==exact)throw Error();
 for(let j=0;j<17;j++)for(let k=0;k<f.length;k++){
  const q=(k+j)%f.length,t=performance.now();if(f[q]()[0]!==exact)throw Error();ts[q].push(performance.now()-t);
 }
 console.log("median end-to-end ms [factor,replay,dense]",ts.map(x=>x.sort((a,b)=>a-b)[x.length>>1]));
}
