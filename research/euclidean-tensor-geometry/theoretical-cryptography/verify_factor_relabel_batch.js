"use strict";
const { performance } = require("node:perf_hooks");
// Frozen 18-wire fixture in the permanent local chart. The independent
// original-frame Walsh reference is given in FactorTerminalPermutation.md.
const gate = [
 [[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],
 [[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],
 [[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]
];
const n=18,h=53186,N=1<<18,F=N-1,L=1<<16,A=8|16,fp=JSON.stringify(gate);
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
function smallSeed(arena,P){
 const base0=new Uint32Array(arena,0,L/2),base1=new Uint32Array(arena,2*L,L/2);
 let a=base0,b=base1,m=0,q=0;
 const put0=(x,y)=>code(x,y);
 for(let x=F^h;;x=(x-1)&(F^h)){a[m++]=put0(x,1);if(!x)break;}
 const tmp=new Int32Array(4);
 for(let j=0;j<12;j++){
  const [u,c]=P[j];
  if(count(u)===1){
   for(let i=0;i<m;i++)if((a[i]&c)===c)a[i]^=u;
   continue;
  }
  const t=lowmask(u),w=u^t,key=F^u;
  radix(a,0,m,key);
  let i=0,z=0;
  function put(x,y){if(!y)return;if(z>=L/2)throw Error("early sparse slot budget");b[z++]=code(x,y);}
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
    const v0=tmp[0]-tmp[1]-tmp[2]+tmp[3];
    put(v,2*tmp[0]-v0);put(v|t,2*tmp[1]+v0);put(v|w,2*tmp[2]+v0);put(v|u,2*tmp[3]-v0);
   }
   i=j;
  }
  m=z;[a,b]=[b,a];q++;
 }
 if(q!==6||m!==21440)throw Error("two-bank seed census mismatch");
 if(a!==base0)base0.set(a.subarray(0,m));
 return base0.subarray(0,m);
}
const LOCAL=(1<<1)|(1<<3)|(1<<5)|(1<<6)|(1<<7)|(1<<8)|(1<<14)|(1<<15);
function lp(x){
 return ((x>>>1)&1)|(((x>>>3)&1)<<1)|(((x>>>5)&15)<<2)|(((x>>>14)&3)<<6);
}
function lu(i){
 return ((i&1)<<1)|((i&2)<<2)|((i&60)<<3)|((i&192)<<8);
}
function tileR(V,a,c){
 const e=lowmask(a),f=a^e,M=255^(a|c);
 for(let j=M;;j=(j-1)&M){
  const x=j|c,y=x|e,z=x|f,w=x|a;
  const A=V[x],B=V[y],C=V[z],D=V[w],p=0.5*((A-B)-(C-D));
  V[x]=A-p;V[y]=B+p;V[z]=C+p;V[w]=D-p;
  if(!j)break;
 }
}
function tileMid(V,src,P,b,T,X){
 V.fill(0);
 const ext=F^LOCAL;
 let i=0,tiles=0;
 while(i<src.length){
  const a=src[i]&ext;
  T.fill(0);
  let j=i;
  while(j<src.length&&(src[j]&ext)===a){
   const x=src[j++];T[lp(x)]=(x>>18)/64;
  }
  if(a&8192)tileR(T,144,0);
  tileR(T,65,4);
  if(a&4)tileR(T,40,0);
  tileR(T,6,8);
  for(let u=0;u<256;u++){
   const x=a|X[u];
   const m=((x>>>3)&1)|((((x>>>4)&1)^(((x>>>14)&1)&((x>>>15)&1)))<<1);
   if(m===b)V[pack(x)]=T[u];
  }
  i=j;tiles++;
 }
 if(tiles!==expectTiles)throw Error("tile count "+tiles);
 for(const i of [15,17,18,19,20,23,24,25,26,27,28,29])apply(V,P[i],b);
}
const expectTiles=768;
function tailM(x,b){
 if((x&8196)===8196)x^=2048; // index 38: T11 controlled by 2,13
 if((b&1)&&(x&32))x^=64;   // index 39: T6 controlled by 3,5
 if((x&65537)===65537)x^=128; // index 41: T7 controlled by 0,16
 return x;
}
function tailF(V,P,b){
 for(let i=31;i<38;i++)apply(V,P[i],b);
 if(b&2)apply(V,P[40],b);
}
function tailDot(V,b,swap){
 const flags=b<<3,bit=128;let z=0;
 for(let base=0;base<L;base+=2*bit)for(let i=base;i<base+bit;i++){
  const x=unpack(i)|flags,y=pack(tailM(pi(tailM(x,b)),b));
  const a=V[i],c=V[y];z+=a*c;
  if(swap){V[i]=c;V[y]=a;}
 }
 return z;
}
function projectedAdjoint(J,V,mult){
 // Only the x9=1 rows of G37^T are required.
 for(let b=0;b<L;b+=512){
  let i=b+128,j=b+384;
  const o=b>>>1;
  if(b&32768){
   for(let u=0;u<128;u++){
    const x=b+u,y=i+u,z=j+u;
    const a=V[y],c=V[z],d=0.5*((V[x]-a)-(V[x+256]-c));
    J[o+u]+=mult*(a+d);J[o+128+u]+=mult*(c-d);
   }
  }else for(let u=0;u<128;u++){
   J[o+u]+=mult*V[i+u];J[o+128+u]+=mult*V[j+u];
  }
 }
}
function scalar(g=gate){
 const P=prep(g),arena=new ArrayBuffer(14*L),src=smallSeed(arena,P);
 const V=new Float64Array(arena,2*L,L);
 const W=new Int32Array(arena,10*L,L/2),J=new Int32Array(arena,12*L,L/2);
 if(P[38][0]!==2048||P[38][1]!==8196||P[39][0]!==64||P[39][1]!==40||
    P[40][0]!==49152||P[40][1]!==16||P[41][0]!==128||P[41][1]!==65537)
  throw Error("fixed compiled tail changed");
 const off=(4*src.length+7)&~7;
 if(off+3072>2*L)throw Error("source arena tile");
 const T=new Float64Array(arena,off,256),X=new Uint32Array(arena,off+2048,256);
 for(let i=0;i<256;i++)X[i]=lu(i);
 for(let i=0;i<src.length;i++)if((src[i]&24)===24)src[i]^=512;
 radix(src,0,src.length,F^LOCAL);
 const bit=128;let a=0,B=0;
 for(let b=0;b<4;b++){
  tileMid(V,src,P,b,T,X);
  const s=(b===1||b===2)?-1:1;
  let j=0;
  for(let k=0;k<L;k+=2*bit)for(let i=k+bit;i<k+2*bit;i++)W[j++]+=s*32768*V[i];
  tailF(V,P,b);
  a+=tailDot(V,b,true);
  // Only undo the part of this observable that crosses the guard.
  // The common remainder will be placed on the other argument of
  // the scalar product rather than being run once per sector.
  if(b&2)apply(V,P[40],b);
  if(P[37][0]!==1536||P[37][1]!==131072)throw Error("projected adjoint unsupported");
  projectedAdjoint(J,V,s*4194304);
 }
 V.fill(0);
 let j=0;
 for(let k=0;k<L;k+=2*bit)for(let i=k+bit;i<k+2*bit;i++)V[i]=W[j++]/65536;
 for(let i=31;i<37;i++){
  if((P[i][0]|P[i][1])&(512|24))throw Error("common pre-slice does not preserve guard or sector");
  apply(V,P[i],0);
 }
 let C=0;j=0;
 for(let k=0;k<L;k+=2*bit)for(let i=k+bit;i<k+2*bit;i++)C+=V[i]*J[j++];
 C/=2**22;
 if((P[37][0]|P[37][1])&24)throw Error("common crossing tail depends on sector");
 apply(V,P[37],0);
 B=tailDot(V,0,false)+tailDot(V,1,false);
 apply(V,P[40],2);
 B+=tailDot(V,2,false)+tailDot(V,3,false);
 return [(a-C+B)/256,arena.byteLength];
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

const THREE = 8|16|64, NL=1<<15, MASK8=NL-1;
function pack8(x) {
 const y=pack(x);
 return (y&15)|((y>>>1)&~15);
}
function unpack8(y) {return unpack((y&15)|((y&~15)<<1));}
const X9=pack8(512), X16=pack8(65536), HLEN=NL/4, WLEN=NL/2;
const ep=x=>count(x)&1?-1:1;
const early8=[15,17,18,19,20,23,24,26,27,28,29,32];
const late8=[31,33,34,35,36,37,38,40,41];
function apply8(V,p,b,k){
 const [u,c]=p, flags=(b<<3)|(k<<6);
 if((c&THREE&flags)!==(c&THREE))return;
 if(u&THREE)throw Error("invalid sector action");
 const U=pack8(u),C=pack8(c&~THREE),M=MASK8^(U|C),a=lowmask(U),d=U^a;
 if(d){
  for(let r=M;;r=(r-1)&M){
   const i=r|C,j=i|a,l=i|d,m=l|a;
   const A=V[i],B=V[j],F=V[l],G=V[m],s=.5*((A-B)-(F-G));
   V[i]=A-s;V[j]=B+s;V[l]=F+s;V[m]=G-s;
   if(!r)break;
  }
 }else{
  for(let r=M;;r=(r-1)&M){
   const i=r|C,j=i|a,t=V[i];V[i]=V[j];V[j]=t;
   if(!r)break;
  }
 }
}
function tile8(V,S,P,b,k,T,X) {
 V.fill(0);
 const ext=F^LOCAL;
 let i=0,nt=0;
 while(i<S.length){
  const a=S[i]&ext;
  T.fill(0);
  do {
   const x=S[i++];T[lp(x)]=(x>>18)/64;
  } while(i<S.length&&(S[i]&ext)===a);
  if(a&8192)tileR(T,144,0);
  tileR(T,65,4);
  if(a&4)tileR(T,40,0);
  tileR(T,6,8);
  // Tile coordinate 3 is physical x6, coordinate 1 is x3.
  for(let u=(k<<3)|((b&1)<<1);u<256;){
   const x=a|X[u], bb=((x>>>4)&1)^(((x>>>14)&1)&((x>>>15)&1));
   if(bb===(b>>>1))V[pack8(x)]=T[u];
   u=((u|(8|2))+1)&~(8|2);
   u|=(k<<3)|((b&1)<<1);
  }
  nt++;
 }
 if(nt!==768)throw Error("seed tiles");
 for(const i of early8)apply8(V,P[i],b,k);
}
function dot8(V,b,k){
 let z=0;
 const fixed=(b<<3)|(k<<6);
 for(let u=0;u<NL;u+=2*X9)for(let i=u;i<u+X9;i++){
  let x=unpack8(i)|fixed;
  // Absorb the genuine last-bank Toffoli targeting x6;
  // sector x5 is static by this stage and the detector preserves it.
  if((b&1)&&(x&32))x^=64;
  z+=V[i]*V[pack8(pi(x))];
 }
 return z;
}
function permutationPlan(P){
 const dis=(i,j)=>!((P[i][0]|P[i][1])&(P[j][0]|P[j][1]));
 // Move 25 past 26,27,28,29 and 32 left past 31,30,25.
 for(const j of [26,27,28,29,32])if(!dis(25,j))throw Error("invalid g25 scheduling");
 for(const j of [31,30])if(!dis(32,j))throw Error("invalid g32 scheduling");
 if(P[25][0]!==576||P[25][1]!==65536||P[30][0]!==24||P[30][1]!==512||
    P[32][0]!==32||P[32][1]!==16386||P[39][0]!==64||P[39][1]!==40)
  throw Error("unrecognized two-seam plan");
 for(const j of early8)if(P[j][0]&THREE)throw Error("early gate targets a lane label");
 for(const j of late8)if(P[j][0]&(THREE|32))throw Error("late gate changes a lane label");
 if(X9!==64||X16!==8192)throw Error("mispacked guard");
}
function member8(i,x9,x16){ // bit insertions, not a table
 let r=(i&63)|((i&~63)<<1);r=(r&8191)|((r&~8191)<<1);
 return r|(x9?X9:0)|(x16?X16:0);
}
function wIndex(r){return (r&63)|((r>>>1)&~63);}
function hinged(g=gate, cutRef=null){
 const P=prep(g);permutationPlan(P);
 const srcBytes=4*NL, tileBytes=8*NL, hBytes=4*4*HLEN,wBytes=4*2*WLEN;
 const buf=new ArrayBuffer(srcBytes+tileBytes+hBytes+wBytes);
 const S=smallSeed(buf,P),V=new Float64Array(buf,srcBytes,NL);
 const H=Array.from({length:4},(_,b)=>new Int32Array(buf,srcBytes+tileBytes+b*4*HLEN,HLEN));
 const W=Array.from({length:2},(_,k)=>new Int32Array(buf,srcBytes+tileBytes+hBytes+k*4*WLEN,WLEN));
 const off=(4*S.length+7)&~7;
 if(off+3072>srcBytes)throw Error("the tile overlaps source or live lane");
 const T=new Float64Array(buf,off,256),X=new Uint32Array(buf,off+2048,256);
 for(let i=0;i<256;i++)X[i]=lu(i);
 for(let i=0;i<S.length;i++)if((S[i]&24)===24)S[i]^=512;
 radix(S,0,S.length,F^LOCAL);
 for(let b=0;b<4;b++){
  const e=ep(b),H0=H[b];
  for(let k=0;k<2;k++){
   tile8(V,S,P,b,k,T,X);
   const q=ep(k),W0=W[k];
   let j=0;
   for(let x=0;x<NL;x+=2*X9)for(let i=x+X9;i<x+2*X9;i++)
    W0[j++]+=e*32768*V[i]; // .5 at fixed scale 2^16
   for(let i=0;i<HLEN;i++){
    const r=member8(i,0,1);
    H0[i]+=q*16384*(V[r]-V[r|X9]); // .5 at scale 2^15
   }
  }
  for(let i=0;i<HLEN;i++){
   const j=wIndex(member8(i,1,1)),u=e*H0[i];W[0][j]+=u;W[1][j]-=u;
  }
 }
 let z=0;
 for(let b=0;b<4;b++)for(let k=0;k<2;k++){
  tile8(V,S,P,b,k,T,X);
  const q=ep(k), e=ep(b),H0=H[b],W0=W[k];
  for(let i=0;i<HLEN;i++){
   const r=member8(i,0,1),d=q*H0[i]/32768;
   V[r]-=d;V[r|X9]+=d;
  }
  let j=0;
  for(let x=0;x<NL;x+=2*X9)for(let i=x+X9;i<x+2*X9;i++)V[i]-=e*W0[j++]/65536;
  if(cutRef)for(let i=0;i<NL;i++){
    const x=unpack8(i)|(b<<3)|(k<<6);
    if(V[i]!==cutRef[x])throw Error("cut mismatch at "+x+" "+V[i]+" "+cutRef[x]);
  }
  for(const i of late8)apply8(V,P[i],b,k);
  z+=dot8(V,b,k);
 }
 return [z/256,buf.byteLength];
}
function indepCut(g=gate){
 const T=new Float64Array(N);
 for(let x=0;x<N;x++)if(!(h&x))T[x]=1;
 const P=Array.from({length:7},(_,j)=>g[j%3].map(t=>prepFull(n,t,h,j&1))).flat();
 // Literal original order through physical gate 32. Undo only gate 31;
 // it commutes with gate 32 and was deferred in the split solver.
 for(let j=0;j<=32;j++)applyFull(T,P[j],n);
 applyFull(T,P[31],n);
 return T;
}

const FOUR=THREE|32,L4=1<<14,Z4=L4-1;
function pack4(x){
 const y=pack8(x);return (y&7)|((y>>>1)&~7);
}
function un4(y){return unpack8((y&7)|((y&~7)<<1));}
const S9=pack4(512),S16=pack4(65536),MOVE4=pack4(2|16384);
const H4=L4/4,W4=L4/2,early4=early8.filter(i=>i!==32);
function apply4(V,p,b,k,d){
 const [u,c]=p, fl=(b<<3)|(k<<6)|(d<<5);
 if((c&FOUR&fl)!==(c&FOUR))return;
 if(u&FOUR)throw Error("invalid four-label gate");
 const U=pack4(u),C=pack4(c&~FOUR),M=Z4^(U|C),a=lowmask(U),e=U^a;
 if(e){
   for(let r=M;;r=(r-1)&M){
    const x=r|C,y=x|a,z=x|e,w=y|e, A=V[x],B=V[y],C0=V[z],D=V[w];
    const t=.5*((A-B)-(C0-D));
    V[x]=A-t;V[y]=B+t;V[z]=C0+t;V[w]=D-t;
    if(!r)break;
   }
 }else{
   for(let r=M;;r=(r-1)&M){
    const x=r|C,y=x|a,t=V[x];V[x]=V[y];V[y]=t;
    if(!r)break;
   }
 }
}
function tile4(V,S,P,b,k,d,T,X) {
 V.fill(0);
 const ext=F^LOCAL, fixed=(k<<3)|(d<<2)|((b&1)<<1);
 let i=0,nt=0;
 while(i<S.length){
  const a=S[i]&ext;
  T.fill(0);
  do {
   const x=S[i++];T[lp(x)]=(x>>18)/64;
  } while(i<S.length&&(S[i]&ext)===a);
  if(a&8192)tileR(T,144,0);
  tileR(T,65,4);
  if(a&4)tileR(T,40,0);
  tileR(T,6,8);
  for(let u=fixed;u<256;){
   const x=a|X[u],bb=((x>>>4)&1)^(((x>>>14)&1)&((x>>>15)&1));
   if(bb===(b>>>1))V[pack4(x)]=T[u];
   u=((((u|14)+1)&~14)|fixed);
  }
  nt++;
 }
 if(nt!==768)throw Error("seed tiles");
 for(const i of early4)apply4(V,P[i],b,k,d);
}
function joined4(V,S,P,b,k,a,T,X,Q){
 const rem=Z4^MOVE4;
 // The opposite old x5 can contribute only to x1=x14=1;
 // retain that quarter before constructing the larger route.
 tile4(V,S,P,b,k,a^1,T,X);
 let j=0;
 for(let r=rem;;r=(r-1)&rem){Q[j++]=V[r|MOVE4];if(!r)break;}
 tile4(V,S,P,b,k,a,T,X);
 j=0;
 for(let r=rem;;r=(r-1)&rem){V[r|MOVE4]=Q[j++];if(!r)break;}
 if(j!==H4)throw Error("relabel quarter");
}
function hpos4(i,x9){
 let r=(i&31)|((i&~31)<<1); r=(r&4095)|((r&~4095)<<1);
 return r|S16|(x9?S9:0);
}
function wpos4(p){return (p&31)|((p>>>1)&~31);}
function dot4(V,a,b,k){
 let z=0;
 const flags=(a<<5)|(b<<3)|((k^((b&1)&a))<<6);
 for(let r=0;r<L4;r+=2*S9)for(let j=r;j<r+S9;j++){
  const x=un4(j)|flags;
  z+=V[j]*V[pack4(pi(x))];
 }
 return z;
}
function quarter(g=gate, cutRef=null) {
 const P=prep(g);permutationPlan(P);
 for(const j of early4.concat(late8))if(P[j][0]&FOUR)throw Error("new label not static");
 if(S9!==32||S16!==4096||MOVE4!==1026)throw Error("bad four-label packing");
 const sourceBytes=4*NL,laneBytes=8*L4,scratchBytes=8*H4,hbytes=4*H4*4,wbytes=4*W4*2;
 const buf=new ArrayBuffer(sourceBytes+laneBytes+hbytes+wbytes);
 const S=smallSeed(buf,P), V=new Float64Array(buf,sourceBytes,L4);
 const H=Array.from({length:4},(_,b)=>new Int32Array(buf,sourceBytes+laneBytes+b*H4*4,H4));
 const W=Array.from({length:2},(_,k)=>new Int32Array(buf,sourceBytes+laneBytes+hbytes+k*W4*4,W4));
 const off=(4*S.length+7)&~7;
 if(off+3072+scratchBytes>sourceBytes)throw Error("tile/relabel workspaces exceed unused source capacity");
 const T=new Float64Array(buf,off,256),X=new Uint32Array(buf,off+2048,256);
 const Q=new Float64Array(buf,off+3072,H4);
 for(let i=0;i<256;i++)X[i]=lu(i);
 for(let i=0;i<S.length;i++)if((S[i]&24)===24)S[i]^=512;
 radix(S,0,S.length,F^LOCAL);
 let z=0;
 // a is written by the earlier Toffoli and now remains invariant through
 // both coherent seams and the final observable. Its batches share all panels.
 for(let a=0;a<2;a++){
  for(const h0 of H)h0.fill(0);
  for(const w0 of W)w0.fill(0);
  for(let b=0;b<4;b++){
   const e=ep(b), H0=H[b];
   for(let k=0;k<2;k++){
    joined4(V,S,P,b,k,a,T,X,Q);
    const q=ep(k),W0=W[k];
    let j=0;
    for(let r=0;r<L4;r+=2*S9)for(let i=r+S9;i<r+2*S9;i++)W0[j++]+=e*32768*V[i];
    for(let i=0;i<H4;i++){
     const r=hpos4(i,0);
     H0[i]+=q*16384*(V[r]-V[r|S9]);
    }
   }
   for(let i=0;i<H4;i++){
    const j=wpos4(hpos4(i,1)),c=e*H0[i];
    W[0][j]+=c;W[1][j]-=c;
   }
  }
  for(let b=0;b<4;b++)for(let k=0;k<2;k++){
   joined4(V,S,P,b,k,a,T,X,Q);
   const q=ep(k),e=ep(b),H0=H[b],W0=W[k];
   for(let i=0;i<H4;i++){
    const p=hpos4(i,0),v=q*H0[i]/32768;
    V[p]-=v;V[p|S9]+=v;
   }
   let j=0;
   for(let r=0;r<L4;r+=2*S9)for(let i=r+S9;i<r+2*S9;i++)V[i]-=e*W0[j++]/65536;
   if(cutRef)for(let i=0;i<L4;i++){
    const x=un4(i)|(a<<5)|(b<<3)|(k<<6);
    if(V[i]!==cutRef[x])throw Error("cut mismatch "+x+" "+V[i]+" "+cutRef[x]);
   }
   for(const i of late8)apply4(V,P[i],b,k,a);
   z+=dot4(V,a,b,k);
  }
 }
 return [z/256,buf.byteLength];
}
const exact=42647995605099/2**48;
const ref=process.argv.includes("--verify-cut")?indepCut():null;
const result=quarter(gate,ref);
if(result[0]!==exact||result[1]!==393216||hinged()[0]!==exact||scalar()[0]!==exact||full()[0]!==exact)
 throw Error("physical value or arena mismatch "+result);
console.log("actual 18/10 exact bias and main arena",result);
if(ref)console.log("independent exact equality on all",N,"cut amplitudes");
if(process.argv.includes("--benchmark")){
 const q=[quarter,hinged,scalar,full], ts=q.map(()=>[]);
 for(let j=0;j<45;j++)if(full()[0]!==exact)throw Error();
 for(let j=0;j<5;j++)for(const p of q)if(p()[0]!==exact)throw Error();
 for(let j=0;j<17;j++)for(let k=0;k<q.length;k++){
  const p=(j+k)%q.length,t=performance.now();if(q[p]()[0]!==exact)throw Error();ts[p].push(performance.now()-t);
 }
 console.log("median end-to-end ms [384K batch, 640K, 896K, dense]",
             ts.map(x=>x.sort((a,b)=>a-b)[x.length>>1]));
}
