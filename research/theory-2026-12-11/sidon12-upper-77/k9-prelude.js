/* Pinned binary Sidon source atlas; see README.md for certification and exact digests. */

const zlib=require('node:zlib');
const data=zlib.inflateRawSync(Buffer.from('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','base64')).toString().trim().split(/\n/).map(s=>s.trim().split(/\s+/).map(Number));
const D=512,Z=1n,FULL=(1n<<512n)-1n;
const BIT=Array.from({length:1024},(_,i)=>1n<<BigInt(i)),ix=new Map(BIT.map((b,i)=>[b,i]));
const lo=s=>s&-s;
const each=(s,f)=>{while(s){let a=lo(s);s^=a;f(ix.get(a))}};
const short=(p,n)=>{while(p&&n>0){p^=lo(p);n--;}return n>0;};
const pc=s=>{let n=0;while(s){s^=lo(s);n++}return n};
const po=(p)=>{p^=p>>>8;p^=p>>>4;return (0x6996>>>(p&15))&1};
const SG=Array.from({length:1024},(_,i)=>Int8Array.from({length:1024},(_,j)=>1-2*po(i&j)));
const NEG=Array.from({length:512},(_,x)=>{let b=0n;for(let j=1;j<512;j++)if(SG[x][j]<0)b|=BIT[j];return b;});

function genOld(C,K,cap=2*C.length-30) {
 let ban=1n;for(let i=0;i<C.length;i++)for(let j=0;j<i;j++)ban|=BIT[C[i]^C[j]];
 const n=Array.from({length:512},(_,x)=>!(ban&BIT[x])),m=cap;
 const w=Int8Array.from({length:512},(_,i)=>C.reduce((t,y)=>t+SG[y][i],0));
 const bad=Array.from({length:K+1},(_,k)=>Array.from({length:k+1},(_,p)=>{let b=0n;const v=Math.abs(k-2*p)-(K-k);if(v>0)for(let u=1;u<512;u++)if(Math.abs(w[u])+v>m)b|=BIT[u];return b;}).map((m,p)=>[m,p]).filter(([m])=>m!==0n));
 function fits(r,k){let [a,b,c,d]=r;for(let [m,p] of bad[k])if(m&(p&1?a:~a)&(p&2?b:~b)&(p&4?c:~c)&(p&8?d:~d))return false;return true;}
 function advance(v,x,k) {
  let [a,b,c,d]=v,h=NEG[x],y=a&h,z=b&y,qq=c&z;
  const r=[a^h,b^y,c^z,d^qq];return fits(r,k)?r:null;
 }
 let graph=Array.from({length:512},(_,x)=>{let g=0n;for(let y=0;y<512;y++)if(n[x^y])g|=BIT[y];return g;});
 let sols=[],pts=[],nodes=0,leaf=0;
 function look(P,l,r) {
  nodes++;
  if(!l){
   leaf++;const A=pts.slice().sort((a,b)=>a-b),B=pts.map(x=>x^pts[1]).sort((a,b)=>a-b);for(let j=0;j<K;j++){if(A[j]<B[j])break;if(A[j]>B[j])return;}sols.push(A);return;
  }
  if(short(P,l))return;
  const E=[],cl=[];let c=0,v=P;
  while(v){c++;let u=v;while(u){let b=u&-u,x=ix.get(b);u^=b;v^=b;u&=~graph[x];E.push(x);cl.push(c);}}
  for(let j=E.length-1;j>=0;j--){
   if(cl[j]<l)return;
   const x=E[j];P^=BIT[x];const reg=advance(r,x,K-l+1);if(!reg)continue;
   let T=P&graph[x];for(let i=0;i<pts.length;i++)for(let j=0;j<i;j++)T&=~BIT[x^pts[i]^pts[j]];
   pts.push(x);look(T,l-1,reg);pts.pop();
  }
 }
 for(let d=1;d<512;d++)if(n[d]){
  let P=graph[d]&~((1n<<BigInt(d+1))-1n)&~ban;
  if(P){const reg=[NEG[d],0n,0n,0n];if(fits(reg,2)){pts=[0,d];look(P,K-2,reg);}}
  for(let x=d+1;x<512;x++){let y=x^d;if(y>d)graph[x]&=~BIT[y];}
 }
 return {sols,nodes,leaf};
}

function numericalGen(C,K,cap=2*C.length-30) {
 const forb=new Uint8Array(512);forb[0]=1;
 for(let i=0;i<C.length;i++)for(let j=0;j<i;j++)forb[C[i]^C[j]]=1;
 const w=Int8Array.from({length:512},(_,i)=>C.reduce((t,y)=>t+SG[y][i],0));
 const bad=Array.from({length:K+1},(_,k)=>Array.from({length:k+1},(_,p)=>{
   let b=0n;const v=Math.abs(k-2*p)-(K-k);
   if(v>0)for(let u=1;u<512;u++)if(Math.abs(w[u])+v>cap)b|=BIT[u];
   return [b,p];
 }).filter(([m])=>m!==0n));
 function fits(r,k){let [a,b,c,d]=r;for(let [m,p] of bad[k])if((m&(p&1?a:~a)&(p&2?b:~b)&(p&4?c:~c)&(p&8?d:~d))!==0n)return false;return true;}
 function advance(v,x,k) {
  const [a,b,c,d]=v,h=NEG[x],y=a&h,z=b&y,qq=c&z;
  const r=[a^h,b^y,c^z,d^qq];return fits(r,k)?r:null;
 }
 const G=new Uint32Array(8192);
 for(let x=0;x<512;x++)for(let y=0;y<512;y++)if(!forb[x^y])G[(x<<4)+(y>>>5)]|=1<<(y&31);
 function bitcount(p){let r=0;for(let i=0;i<16;i++)r+=pop32(p[i]);return r;}
 let sols=[],pts=[],nodes=0,leaf=0,hh=Object.create(null),low=[],seen=0,verified=0;
 const doRank=C.length===21&&K===9&&cap===12;
 const peak=doRank?Array.from({length:K+1},(_,p)=>{let Z=0n;for(let u=1;u<512;u++)if(Math.abs(w[u])+Math.abs(K-2*p)===cap)Z|=BIT[u];return Z;}):[];
 const Bse=new Uint16Array(9);
 function rankLeaf(reg,A){
   let Z=0n;
   for(let p=0;p<=K;p++)if(peak[p]){
     let z=peak[p];for(let i=0;i<4&&z;i++)z&=((p>>i)&1)?reg[i]:~reg[i];Z|=z;
   }
   Bse.fill(0);let rr=1;
   for(let T=Z;T;){
     const b=lo(T);T^=b;let x=ix.get(b);
     for(let i=8;i>=0&&x;i--)if(x&(1<<i)){
       if(Bse[i])x^=Bse[i];else{Bse[i]=x;rr++;break;}
     }
   }
   hh[rr]=(hh[rr]||0)+1;
   const direct=process.env.CHECK==='1'&&(rr<10||seen<100||seen%250===0);
   if(direct){
     let Q=0n;
     for(let u=1;u<512;u++){
       let j=0;for(const x of A)j+=SG[x][u];
       if(Math.abs(w[u])+Math.abs(j)===cap)Q|=BIT[u];
     }
     if(Q!==Z)throw Error('count planes rank input mismatch');
     verified++;
   }
   if(rr<10)low.push([seen,rr,A]);
   seen++;
 }
 const pp=Array.from({length:K+1},()=>new Uint32Array(16)), vv=pp.map(()=>new Uint32Array(16)),uu=pp.map(()=>new Uint32Array(16));
 const xx=pp.map(()=>new Uint16Array(512)), cc=pp.map(()=>new Uint16Array(512));
 function hit(x,reg){
   leaf++;pts.push(x);
   const A=pts.slice().sort((a,b)=>a-b),B=pts.map(x=>x^pts[1]).sort((a,b)=>a-b);
   pts.pop();
   for(let j=0;j<K;j++){if(A[j]<B[j])break;if(A[j]>B[j])return;}
   if(doRank)rankLeaf(reg,A);
   sols.push(A);
 }
 function look(l,r) {
  nodes++;
  const P=pp[l],p=K-l+1;
  if(bitcount(P)<l)return;
  const E=xx[l],cl=cc[l],v=vv[l],u=uu[l];v.set(P);
  let c=0,n=0,start=0;
  for(;;){
   while(start<16&&!v[start])start++;
   if(start===16)break;
   c++;
   for(let j=start;j<16;j++)u[j]=v[j];
   for(let j=start;j<16;j++)while(u[j]){
    const b=u[j]&-u[j],x=(j<<5)+31-Math.clz32(b),base=x<<4;
    u[j]^=b;v[j]^=b;
    for(let k=j;k<16;k++)u[k]&=~G[base+k];
    E[n]=x;cl[n]=c;n++;
   }
  }
  for(let j=n-1;j>=0;j--){
   if(cl[j]<l)return;
   const x=E[j];P[x>>>5]^=1<<(x&31);
   const reg=advance(r,x,p);if(!reg)continue;
   if(l===1){hit(x,reg);continue;}
   const T=pp[l-1],base=x<<4;
   for(let b=0;b<16;b++)T[b]=P[b]&G[base+b];
   for(let i=0;i<pts.length;i++)for(let j=0;j<i;j++){
    const z=x^pts[i]^pts[j];T[z>>>5]&=~(1<<(z&31));
   }
   pts.push(x);look(l-1,reg);pts.pop();
  }
 }
 for(let d=1;d<512;d++)if(!forb[d]){
  const P=pp[K-2],base=d<<4,dp=d>>>5;
  P.fill(0);
  for(let y=d+1;y<512;y++)if(!forb[y]&&(G[base+(y>>>5)]&(1<<(y&31))))P[y>>>5]|=1<<(y&31);
  if(bitcount(P)){const reg=[NEG[d],0n,0n,0n];if(fits(reg,2)){pts=[0,d];look(K-2,reg);}}
  for(let x=d+1;x<512;x++){let y=x^d;if(y>d)G[(x<<4)+(y>>>5)]&=~(1<<(y&31));}
 }
 return {sols,nodes,leaf,hh,low,seen,verified};
}

function gen(C,K,...rest){
 const first=process.env.OLDGEN==='1'?genOld(C,K,...rest):numericalGen(C,K,...rest);
 if(process.env.CHECKGEN==='1'){
   const second=(process.env.OLDGEN==='1'?numericalGen:genOld)(C,K,...rest);
   if(first.sols.length!==second.sols.length||!first.sols.every((p,i)=>p.every((a,j)=>a===second.sols[i][j])))throw Error('original generator index mismatch');
   console.log('GENORDER EXACT',C.length,K,first.sols.length);
 }
 return first;
}
const N=30,DC=1024;
const ID=Array.from({length:N},(_,i)=>1<<i);
function bin(x){let a=[];while(x){let t=x&-x;x^=t;a.push(31-Math.clz32(t));}return a;}
function canon(A){
 const sums=Array.from({length:DC},()=>[]),pairW=Array.from({length:N},()=>new Uint16Array(N));
 for(let i=0;i<N;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++)sums[A[i]^A[j]^A[k]].push(ID[i]|ID[j]|ID[k]);
 const supports=new Set;
 for(const x of sums)for(let i=0;i<x.length;i++)for(let j=0;j<i;j++){if(x[i]&x[j])throw 'Sidon assumption';supports.add(x[i]|x[j]);}
 const edges=[...supports].map(bin), deg=new Uint16Array(N);
 for(let z of edges)for(let i of z){deg[i]++;for(let j of z)pairW[i][j]++;}
 let cols=Array.from(deg);
 function colorsFrom(t){const e=[...new Set(t)].sort(),ix=new Map(e.map((x,i)=>[x,i]));return t.map(x=>ix.get(x));}
 cols=colorsFrom(cols);
 for(let t=0;t<8;t++){
  const ec=edges.map(z=>z.map(j=>cols[j]).sort((a,b)=>a-b).join(','));
  let vf=Array.from({length:N},()=>[]);
  for(let i=0;i<edges.length;i++)for(let j of edges[i])vf[j].push(ec[i]);
  const nc=colorsFrom(vf.map((z,j)=>[cols[j],z.sort().join(';'),[...pairW[j]].map((n,i)=>cols[i]+'@'+n).sort().join(',')].join('/')));
  let a=new Set(cols).size,b=new Set(nc).size;cols=nc;if(a===b)break;
 }
 const ord=Array.from({length:N},(_,i)=>i).sort((i,j)=>cols[i]-cols[j]||A[i]-A[j]);
 const zero=A[ord[0]], image=new Int16Array(DC).fill(-1), known=[0];image[0]=0;
 for(let i of ord){const x=A[i]^zero;if(image[x]>=0)continue;
  const n=known.length;for(let j=0;j<n;j++){let y=x^known[j];image[y]=n+j;known.push(y);}
 }
 const norm=A.map(x=>image[x^zero]).sort((a,b)=>a-b);
 return [norm.join(','),new Set(cols).size,edges.length];
}

function fastcanon(A){
 const n=A.length,D=1024,H=new Int32Array(D);
 const diff=Array.from({length:n},()=>new Int16Array(n));
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){const d=A[i]^A[j];if(H[d])throw Error('not Sidon');H[d]=1;diff[i][j]=diff[j][i]=d;}
 function fwt(x){for(let h=1;h<D;h*=2)for(let i=0;i<D;i+=2*h)for(let j=i;j<i+h;j++){const a=x[j],b=x[j+h];x[j]=a+b;x[j+h]=a-b;}}
 fwt(H);for(let i=0;i<D;i++)H[i]*=H[i];fwt(H);
 const pairW=Array.from({length:n},()=>new Uint16Array(n)),deg=new Int16Array(n);
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){const k=(H[diff[i][j]]/D-2*(n-2))/6;if(k<0||!Number.isInteger(k))throw Error('pair formula');pairW[i][j]=pairW[j][i]=k;deg[i]+=k;deg[j]+=k;}
 function colorsFrom(t){const e=[...new Set(t)].sort((a,b)=>a<b?-1:a>b?1:0),ix=new Map(e.map((x,i)=>[x,i]));return t.map(x=>ix.get(x));}
 let cols=colorsFrom(Array.from(deg));
 for(let h=0;h<n;h++){
  const mx=new Set(cols).size;
  if(mx===n)break;
  const r=colorsFrom(pairW.map((z,i)=>cols[i]+'/' + Array.from(z,(k,j)=>1024*cols[j]+k).sort((a,b)=>a-b).join(',')));
  cols=r;if(new Set(cols).size===mx)break;
 }
 const ord=Array.from({length:n},(_,i)=>i).sort((i,j)=>cols[i]-cols[j]||A[i]-A[j]);
 const origin=A[ord[0]],image=new Int16Array(D).fill(-1),known=[0];image[0]=0;
 for(let j of ord){const x=A[j]^origin;if(image[x]>=0)continue;const k=known.length;for(let i=0;i<k;i++){const y=x^known[i];image[y]=k+i;known.push(y);}}
 if(known.length!==D)throw Error('not full-dimensional fixed A30');
 return [A.map(x=>image[x^origin]).sort((a,b)=>a-b).join(','),new Set(cols).size];
}
const XO=Object.fromEntries(Array.from({length:9},(_,i)=>{const b=1<<i;let m=0n;for(let j=0;j<512;j++)if(!(j&b))m|=BIT[j];return [b,m];}));
function perm(p,x){while(x){const b=x&-x,m=XO[b],s=BigInt(b);x^=b;p=((p&m)<<s)|((p&~m)>>s);}return p;}
function makeHole(S){let b=FULL;for(let x of S)b&=~BIT[x];let q=[b];for(let x=1;x<512;x++){const a=x&-x;q[x]=perm(q[x^a],a);}return q;}
function invSetup(S){
 const n=S.length,words=(n+31)>>>5,inv=Array.from({length:512},()=>new Uint32Array(words)),pcnt=new Uint32Array(512),delta=[];
 for(let j=0;j<n;j++){const A=S[j];let b=0n;
  for(let i=0;i<A.length;i++)for(let k=0;k<i;k++){const d=A[i]^A[k];if(b&BIT[d])throw Error('not Sidon inverted companion');b|=BIT[d];inv[d][j>>>5]|=1<<(j&31);pcnt[d]++;}
  delta.push(b);
 }
 const byword=new Uint32Array(words*512);
 for(let d=0;d<512;d++)for(let i=0;i<words;i++)byword[(i<<9)+d]=inv[d][i];
 return {S,delta,inv,words,pcnt,byword,last:n%32?2**(n%32)-1:0xffffffff};
}
function invWalkOld(z,U,close){
 const dirs=U.flatMap((u,i)=>U.slice(0,i).map(v=>u^v)).sort((a,b)=>z.pcnt[b]-z.pcnt[a]).map(d=>z.inv[d]);
 for(let i=0;i<z.words;i++){
  let v=i===z.words-1?z.last:-1;
  for(let j=0;j<dirs.length&&v;j++)v&=~dirs[j][i];
  while(v){let lo=v&-v,k=(i<<5)+31-Math.clz32(lo);v^=lo;close(z.S[k],z.delta[k],k);}
 }
}


function invWalk(z,U,close,minIndex=0){
 const d=U.flatMap((u,i)=>U.slice(0,i).map(v=>u^v)).sort((a,b)=>z.pcnt[b]-z.pcnt[a]),w=z.byword;
 const k=d.length&~7; const ck=process.env.CHECK_WORD==='1', old=ck?[]:null;
 if(ck)invWalkOld(z,U,(_,__,j)=>old.push(j),minIndex);
 let observed=0;
 for(let i=minIndex>>>5;i<z.words;i++){
  let v=i===z.words-1?z.last:-1;
  if(i===(minIndex>>>5))v&=~(2**(minIndex&31)-1);
  const z0=i<<9;
  let j=0;
  for(;j<k&&v;j+=8){
   const b0=w[z0+d[j]]|w[z0+d[j+1]]|w[z0+d[j+2]]|w[z0+d[j+3]];
   const b1=w[z0+d[j+4]]|w[z0+d[j+5]]|w[z0+d[j+6]]|w[z0+d[j+7]];
   v&=~(b0|b1);
  }
  for(;j<d.length&&v;j++)v&=~w[z0+d[j]];
  while(v){const lo=v&-v,h=(i<<5)+31-Math.clz32(lo);v^=lo;
   if(ck&&h!==old[observed++])throw Error('inverse sets differ');close(z.S[h],z.delta[h]);
  }
 }
 if(ck&&observed!==old.length)throw Error('inverse counts differ');
}

const masks32=Object.fromEntries(Array.from({length:5}, (_,i)=>{const b=1<<i;let m=0;for(let j=0;j<32;j++)if(!(j&b))m|=1<<j;return [b,m];}));
function genTranslations32(v) {
 const T=new Uint32Array(8192);
 for(let j=0;j<16;j++) {T[j]=Number(v&0xffffffffn);v>>=32n;}
 for(let i=1;i<512;i++){
  const b=i&-i,D=i<<4,S=(i^b)<<4;
  if(b>=32){const a=b>>5; for(let j=0;j<16;j++)T[D+j]=T[S+(j^a)];}
  else {const m=masks32[b];for(let j=0;j<16;j++){const u=T[S+j];T[D+j]=(u&m)<<b|(u&~m)>>>b;}}
 }
 return T;
}
const A32=new Uint32Array(16), W32=new Uint32Array(16);
const pop32=x=>{x-= (x>>>1)&0x55555555;x=(x&0x33333333)+((x>>>2)&0x33333333);x=(x+(x>>>4))&0x0f0f0f0f;return Math.imul(x,0x01010101)>>>24;};
function load32(T,a) {
 if(a.length===8){const a0=a[0]<<4;const a1=a[1]<<4;const a2=a[2]<<4;const a3=a[3]<<4;const a4=a[4]<<4;const a5=a[5]<<4;const a6=a[6]<<4;const a7=a[7]<<4;for(let j=0;j<16;j++)A32[j]=T[a0+j]&T[a1+j]&T[a2+j]&T[a3+j]&T[a4+j]&T[a5+j]&T[a6+j]&T[a7+j];return;}
if(a.length===9){const a0=a[0]<<4;const a1=a[1]<<4;const a2=a[2]<<4;const a3=a[3]<<4;const a4=a[4]<<4;const a5=a[5]<<4;const a6=a[6]<<4;const a7=a[7]<<4;const a8=a[8]<<4;for(let j=0;j<16;j++)A32[j]=T[a0+j]&T[a1+j]&T[a2+j]&T[a3+j]&T[a4+j]&T[a5+j]&T[a6+j]&T[a7+j]&T[a8+j];return;}
 throw Error('unexpected bank length');
}
function short32(n) {for(let j=0;j<16;j++){n-=pop32(A32[j]);if(n<=0)return false;}return true;}
function color32(T,n) {
 let c=0,start=0;
 while(true){
  while(start<16 && !A32[start])start++;
  if(start===16)return false;
  if(++c===n)return true;
  for(let j=start;j<16;j++)W32[j]=A32[j];
  for(let j=start;j<16;j++)while(W32[j]){
   const b=W32[j]&-W32[j], x=(j<<9)+(31-Math.clz32(b))*16;
   A32[j]^=b;W32[j]^=b;
   for(let k=j;k<16;k++)W32[k]&=T[x+k];
  }
 }
}


function solve(C,loK=8,hiK=10,IX=null){
 const L=C.filter(x=>x<512),R=C.filter(x=>x>=512).map(x=>x^512);
 if(L.length!==21||C.length!==30)throw C;
 let ban=1n; for(let P of [L,R])for(let i=0;i<P.length;i++)for(let j=0;j<i;j++)ban|=BIT[P[i]^P[j]];
 const allowed=Int8Array.from({length:512},(_,i)=>+(!(ban&BIT[i])));
 let aW=null;
 const wL=Int8Array.from({length:512},(_,i)=>L.reduce((q,x)=>q+SG[x][i],0));
 let AU=new Set;for(let x of L)for(let y of R)AU.add(x^y);
 const hole=makeHole(AU);
 if(process.env.CHECKHOLES==='1')for(let x=0;x<512;x++){let h=FULL;for(let y of AU)h&=~BIT[x^y];if(h!==hole[x])throw Error('hole permutation');}
 const searchAdj=(!IX||process.env.OLD==='1')?Array.from({length:512},(_,x)=>{let g=0n;for(let y=0;y<512;y++)if(allowed[x^y])g|=BIT[y];return g;}):[];
 let entries=new Map(), counts=[],op=[];
 for(let K=loK;K<=hiK;K++){
  let nodes=0, leaves=0, both=0,tailsteps=0,legal=0,graph=searchAdj.slice(),A=[],B=[],goal=16-K,cap=21-K,t0=Date.now();
  const bad=Array.from({length:K+1},(_,k)=>Array.from({length:k+1},(_,p)=>{let b=0n;const v=Math.abs(k-2*p)-(K-k);if(v>0)for(let u=1;u<512;u++)if(Math.abs(wL[u])+v>cap)b|=BIT[u];return b;}).map((m,p)=>[m,p]).filter(([m])=>m!==0n));
  function regOK(v,k) {
   let [a,b,c,d]=v;
   for(let [m,p] of bad[k]){
    if((m&(p&1?a:~a)&(p&2?b:~b)&(p&4?c:~c)&(p&8?d:~d))!==0n)return false;
   }
   return true;
  }
  function advance(v,x,k) {
   let [a,b,c,d]=v,h=NEG[x],k1=a&h,k2=b&k1,k3=c&k2;
   let r=[a^h,b^k1,c^k2,d^k3];
   return regOK(r,k)?r:null;
  }
  let fixedBans=null;
  function goodColor(p,need,u,cache){
   let v=p,col=0;
   while(v&&++col<need){
    let q=v;
    while(q){const b=lo(q),x=ix.get(b);v^=b;q^=b;q&=cache?cache[x]:perm(u,x);}
   }
   return col>=need;
  }
  const num32=process.env.COLOR32==='1'&&process.env.COLOR_BASE==='1'&&process.env.OLD!=='1',chk32=num32&&process.env.CHECK32==='1';
  if(process.env.COLOR_BASE==='1'&&(!num32||chk32)){fixedBans=Array(512).fill(0n);fixedBans[0]=ban;}
  if(fixedBans)for(let x=1;x<512;x++){const a=x&-x;fixedBans[x]=perm(fixedBans[x^a],a);}
  let h32=null,d32=null;
  if(num32){h32=genTranslations32(hole[0]);d32=genTranslations32(ban);}
  if(chk32&&process.env.CHECK32SETS==='1'){
   for(let x=0;x<512;x++){
    let hp=0n,dp=0n;
    for(let i=15;i>=0;i--){hp=(hp<<32n)|BigInt(h32[(x<<4)+i]);dp=(dp<<32n)|BigInt(d32[(x<<4)+i]);}
    if(hp!==hole[x]||dp!==fixedBans[x])throw Error('numeric translated set disagreement');
   }
  }
  let precolor=0, coarsePrune=0;
  const workR=(p,need,ud)=>{
   tailsteps++; if(!need){
    both++;if(aW===null)aW=Int8Array.from({length:1024},(_,i)=>C.reduce((q,x)=>q+SG[x][i],0));for(let u=1;u<512;u++){let w=0;for(let x of B)w+=SG[x][u];if(Math.abs(w)+Math.abs(wL[u])>21-goal)return;}let pts=[...A,...B.map(x=>512+x)];
    for(let u=1;u<1024;u++){
     let w=0;for(let y of pts)w+=SG[y][u];
     if(Math.abs(w)+Math.abs(aW[u])>14)return;
    }
    let d=0n;for(let i=0;i<pts.length;i++)for(let j=0;j<i;j++)d|=BIT[pts[i]^pts[j]];
    if(pc(d)!==120)throw 'double';
    if((d&ban)!==0n)throw 'bad';
    legal++;if(!entries.has(d))entries.set(d,pts);
    return;
   }
   while(p){
    if(short(p,need))break;
    const v=lo(p),x=ix.get(v);p^=v;let d=ud,ok=true;
    for(let y of B){const b=BIT[x^y]; if(d&b){ok=false;break}d|=b;}
    if(!ok)continue;
    let nP=process.env.FAST_TAIL==='1'?p&~perm(ud,x):0n;
    if(process.env.FAST_TAIL!=='1'||process.env.CHECK_TAIL_EQ==='1'){
      let n=0n;each(p,z=>{if((BIT[x^z]&d)!==0n)return;for(let y of B)if((BIT[y^z]&d)!==0n)return;n|=BIT[z]});
      if(process.env.CHECK_TAIL_EQ==='1'&&nP!==n)throw Error('tail mask not identical');
      nP=n;
    }
    B.push(x);workR(nP,need-1,d);B.pop();
   }
  };
  const dfs=(p,left,hp,reg,dif)=>{
   nodes++;
   if(!left){leaves++;if(A[1]!==0){
     let tx=A.map(x=>x^A[1]).sort((a,b)=>a-b);let ys=[...A].sort((a,b)=>a-b);
     for(let i=0;i<ys.length;i++)if(ys[i]!==tx[i]){if(ys[i]>tx[i])return;else break;}
    }
    workR(hp,goal,ban|dif);return;}
   if(!p||short(p,left)||short(hp,goal))return;
   const Ls=[],cs=[];let av=p,color=0;
   while(av){
    color++;let q=av;
    while(q){
     let b=lo(q),x=ix.get(b);av^=b;q^=b;q&=~graph[x];
     Ls.push(x);cs.push(color)
    }
   }
   for(let i=Ls.length-1;i>=0;i--){
    if(cs[i]<left)return;
    const x=Ls[i],bit=BIT[x];p^=bit;
    let nh=hp&hole[x];if(short(nh,goal))continue;
    const r=advance(reg,x,K-left+1);if(!r)continue;
    let q=p&graph[x],diff=dif;
    for(let j=0;j<A.length;j++){
     diff|=BIT[x^A[j]];
     for(let k=0;k<j;k++)q&=~BIT[x^A[j]^A[k]];
    }
    A.push(x);dfs(q,left-1,nh,r,diff);A.pop();
   }
  };
  if(IX&&process.env.OLD!=='1'){
   invWalk(IX[K],R,(u,d)=>{nodes++;
let p=FULL, h, base32;
if(num32){
 load32(h32,u);h=short32(goal);base32=!h&&color32(d32,goal);
 if(!chk32){if(h)return;leaves++;if(!base32){coarsePrune++;return;}}
}
for(let x of u)p&=hole[x];const baseShort=short(p,goal);
if(num32&&baseShort!==h)throw Error('numeric short disagreement');
if(baseShort)return;
if(!num32||chk32)leaves++;A=u;const ud=ban|d;const baseCoarse=!!(fixedBans&&!goodColor(p,goal,ud,fixedBans));
if(chk32&&baseCoarse===base32)throw Error('numeric color disagreement');
if(baseCoarse){coarsePrune++;return;}
if(process.env.COLOR_ROOT==='1'&&!goodColor(p,goal,ud,null)){precolor++;return;}workR(p,goal,ud);});
  }else for(let d=1;d<512;d++)if(allowed[d]){
   let p=graph[d]&~((1n<<BigInt(d+1))-1n)&~ban;
   if(p){
    let h=hole[0]&hole[d],reg=[NEG[d],0n,0n,0n];
    if(regOK(reg,2)){A=[0,d];dfs(p,K-2,h,reg,BIT[d]);}
   }
   for(let x=d+1;x<512;x++){let y=x^d;if(y>d)graph[x]&=~BIT[y];}
  }
  counts.push({K,nodes,leaves,both,tailsteps,legal,precolor,coarsePrune,ms:Date.now()-t0,entries:entries.size});
 }
 let v=[...entries.keys()], triangle=false;
 for(let i=0;i<v.length&&!triangle;i++)for(let j=0;j<i&&!triangle;j++)if(!(v[i]&v[j]))for(let k=0;k<j&&!triangle;k++)if(!((v[i]|v[j])&v[k]))triangle=[entries.get(v[i]),entries.get(v[j]),entries.get(v[k])];
 return {counts,triangle};
}


function sig(A, depth=2){
 const n=A.length;
 const D=1024,t=new Uint16Array(D),d=new Uint16Array(n),q=new Uint16Array(n*n);
 const entries=[];
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){let x=A[i]^A[j]^A[k];t[x]++;entries.push([i,j,k,x]);}
 for(let [i,j,k,x] of entries){let g=t[x]-1;if(!g)continue;d[i]+=g;d[j]+=g;d[k]+=g;q[n*i+j]+=g;q[n*i+k]+=g;q[n*j+k]+=g;}
 let base=new Int16Array(8);for(let x of t)if(x)base[x]++;
 const nos=Array.from({length:n},(_,i)=>i);
 let C=Array.from(d),cols=[];let from;
 for(let h=0;h<depth;h++){
  cols=nos.map(i=>C[i]+'>'+nos.map(j=>C[j]+'@'+q[n*Math.max(i,j)+Math.min(i,j)]).sort().join(','));
  let order=[...new Set(cols)].sort();let f=new Map(order.map((x,i)=>[x,i]));C=cols.map(x=>f.get(x));from=(from??base.join(','))+'#'+cols.slice().sort().join(';');
 }
 return from;
}
const c21Census=new Map;
const sources21=data.filter(x=>x.length===21);
for(const [i,z] of sources21.entries()){const a=sig(z,1);if(c21Census.has(a))throw Error('finite pointed invariant collision');c21Census.set(a,i);}
if(c21Census.size!==738)throw Error('wrong census');
const closed21=new Set([...Array.from({length:53},(_,i)=>i),88,185,250,259,276,284,325,372,380,383,716,717,718,719,720,721]);
if(process.env.PINNED_ATLAS_ONLY==='1'){console.log('CENSUS_COLLISION_FREE',c21Census.size);process.exit(0);}
const W30=new Int16Array(1024);
const altSigMemo=new Map;
function pivotSignature(P){
 const y=P[0],z=P.map(x=>x^y).sort((a,b)=>a-b);
 const k=z.join(',');if(altSigMemo.has(k))return altSigMemo.get(k);
 const value=c21Census.get(sig(z,1));
 if(value===undefined)throw Error('true 21-cut absent from complete census');
 if(altSigMemo.size>100000)altSigMemo.clear();altSigMemo.set(k,value);return value;
}
function C21Profile(idx,A){
 W30.fill(0);for(let x of A)W30[x]=1;
 for(let d=1;d<1024;d*=2)for(let i=0;i<1024;i+=d*2)for(let j=i;j<i+d;j++){
  const a=W30[j],b=W30[j+d];W30[j]=a+b;W30[j+d]=a-b;
 }
 let sources=[],cnt=0;
 for(let u=1;u<1024;u++){
  let v=W30[u];if(Math.abs(v)!==12)continue;
  let i;
  if(u===512&&v===12)i=idx;
  else{
   const P=A.filter(x=>po(x&u)===(v<0?1:0));
   if(P.length!==21)throw Error('Walsh cut sign');
   i=pivotSignature(P);
  }
  sources.push(i);cnt++;
 }
 if(cnt<1||!sources.includes(idx))throw Error('missing original true C21');
 return sources;
}


const IDs=(process.env.SOURCES||'54').split(',').flatMap(x=>{const a=x.split(':').map(Number);return a.length===1?a:Array.from({length:a[1]-a[0]+1},(_,j)=>a[0]+j);});
