/* Exact rank-three edge census for the parallel-root problem. Run: node rank-three-replay.js */
"use strict";
const perms=[];
function perm(a,b){if(!b.length){perms.push(a);return}for(let i=0;i<b.length;i++)perm(a.concat(b[i]),b.filter((_,j)=>i!==j));}
perm([],[0,1,2,3,4]);
const reorder=perms.map(p=>Array.from({length:256},(_,w)=>{
 const c=[w&3,(w>>2)&3,(w>>4)&3,w>>6];c.push(c[0]^c[1]^c[2]^c[3]);
 return c[p[0]]|(c[p[1]]<<2)|(c[p[2]]<<4)|(c[p[3]]<<6);
}));
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const parity=Array.from({length:8},(_,x)=>pop(x)%2);
const encode=rows=>rows.reduce((x,y)=>256*x+y,0);
function assert(x,s){if(!x)throw new Error(String(s));}
function rerow(rows){
 const r=rows.slice();let i=0;
 for(let b=0;b<8;b++){
  const j=r.findIndex((x,k)=>k>=i&&((x>>b)&1)); if(j<0)continue;
  [r[j],r[i]]=[r[i],r[j]];
  for(let j=0;j<r.length;j++)if(j!==i&&(r[j]>>b&1))r[j]^=r[i];
  i++;
 }
 return encode(r);
}
function groupTypes(){
 const seen=new Set(),out=[];let total=0;
 function pivots(p){
  if(p.length<3){for(let k=(p.at(-1)??-1)+1;k<8;k++)pivots(p.concat(k));return;}
  const opts=p.map(k=>{
   const b=[];for(let j=k+1;j<8;j++)if(!p.includes(j))b.push(j);
   return Array.from({length:1<<b.length},(_,v)=>b.reduce((w,j,i)=>w|((v>>i&1)<<j),1<<k));
  });
  for(const a of opts[0])for(const b of opts[1])for(const c of opts[2]){
   const r=[a,b,c],tag=encode(r);total++;
   if(seen.has(tag))continue;
   for(const M of reorder)seen.add(rerow(r.map(x=>M[x])));
   const five=[0,1,2,3].map(j=>[0,1].map(h=>r.reduce((v,x,i)=>v|((x>>(2*j+h)&1)<<i),0)));
   five.push([five.reduce((v,t)=>v^t[0],0),five.reduce((v,t)=>v^t[1],0)]);
   const words=five.map(([x,y])=>[x,y,x^y]);
   out.push({tag,words});
  }
 }
 pivots([]);
 assert(total===97155&&seen.size===total&&out.length===1126,'Grassmannian census');
 return out;
}
function columns(tag){return [tag&7,tag>>3&7,tag>>6];}
function linear(tag){
 const a=columns(tag),f=new Uint8Array(8);
 for(let x=1;x<8;x++){const b=x&-x;f[x]=f[x^b]^a[31-Math.clz32(b)];}
 return f;
}
function trans8(f){
 const t=new Uint8Array(8);
 for(let y=1;y<8;y++)for(let k=0;k<3;k++)t[y]|=parity[f[1<<k]&y]<<k;
 return t;
}
function permMask(f){return Array.from({length:256},(_,x)=>f.reduce((z,y,i)=>z|((x>>i&1)<<y),0));}
const G=groupTypes(),L=G.length;
const S=new Uint8Array(3*L),ColorOK=new Uint8Array(3*L);
for(let i=0;i<L;i++)for(let c=0;c<3;c++){
 const h=G[i].words.map(r=>r[c]);
 for(const x of h)S[3*i+c]|=1<<x;
 for(let y=0;y<8;y++)if(h.reduce((z,x)=>z+parity[x&y],0)<=2)ColorOK[3*i+c]|=1<<y;
}
const packed=G.map(r=>r.words.map(([x,y])=>x|(y<<3)));
const words=Array.from({length:64},(_,s)=>[s&7,s>>3,(s&7)^(s>>3)]);
const colorBit=(a,b)=>{if(a>b)[a,b]=[b,a];return a===0?(b===1?1:2):4};
const blocks=[];
for(let s=0;s<64;s++)for(let t=0;t<64;t++){
 const p=words[s].map(x=>words[t].map(y=>parity[x&y]));
 const z=p.flat().reduce((x,y)=>x+y);
 if(!z){blocks.push(null);continue;}
 if(z===6){blocks.push([p.flat(),2,7,7]);continue;}
 assert(z===4,'parity shape');
 const i=p.findIndex(r=>!r.some(Boolean)),j=[0,1,2].find(s=>!p.some(r=>r[s]));
 p[i][j]=2;
 blocks.push([p.flat(),1,colorBit(...[0,1,2].filter(a=>a!==i)),colorBit(...[0,1,2].filter(a=>a!==j))]);
}
const dims=[0,1,1,2,1,2,2,2],P3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const tagDim=(s)=>s.reduce((u,v)=>u+dims[v],0)-dims[s.reduce((u,v)=>u|v,0)];
function table(i,j,f){
 const X=packed[i].map(z=>f[z&7]|(f[z>>3]<<3)),Y=packed[j],N=new Uint8Array(225);
 const a=new Int8Array(45),b=new Int8Array(45);
 for(let z=0;z<45;z++)a[z]=b[z]=(z%9===0||z%9===4||z%9===8)?2:4;
 const changeA=new Uint8Array(5),changeB=new Uint8Array(5),missing=[];
 let m1=0,m2=0;
 for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  const t=blocks[64*X[i]+Y[j]];
  if(!t){missing.push([i,j]);continue;}
  const [e,k,r,s]=t;
  if(k===1)m1++;else m2++;changeA[i]|=r;changeB[j]|=s;
  for(let u=0;u<3;u++)for(let v=0;v<3;v++){
   const x=e[3*u+v];a[9*i+3*u+v]-=x;b[9*j+3*u+v]-=x;N[(3*i+u)*15+3*j+v]=x;
  }
 }
 if(a.some(x=>x<0||x%2)||b.some(x=>x<0||x%2))return null;
 return {a,b,N,missing,m1,m2,k1:tagDim(changeA),k2:tagDim(changeB)};
}
function walk(U,accept){
 const {a,b,N,missing}=U;
 function rec(z){
  if(!z.length)return a.every(x=>!x)&&b.every(x=>!x)&&accept(N);
  let at=-1,opt=null;
  for(let k=0;k<z.length;k++){
   const [i,j]=z[k],c=P3.filter(p=>p.every((t,s)=>a[9*i+3*s+t]>0&&b[9*j+3*s+t]>0));
   if(!c.length)return false;
   if(!opt||c.length<opt.length){opt=c;at=k;if(c.length===1)break;}
  }
  const zz=z.slice(),[i,j]=zz.splice(at,1)[0];
  for(const p of opt){
   for(let s=0;s<3;s++){const t=p[s];a[9*i+3*s+t]-=2;b[9*j+3*s+t]-=2;N[(3*i+s)*15+3*j+t]=2;}
   const ans=rec(zz);
   for(let s=0;s<3;s++){const t=p[s];a[9*i+3*s+t]+=2;b[9*j+3*s+t]+=2;N[(3*i+s)*15+3*j+t]=0;}
   if(ans)return true;
  }
  return false;
 }
 return rec(missing);
}
function positive(a){
 const n=a.length;let prev=1n;
 for(let k=0;k<n;k++){
  const p=a[k][k];if(p<=0n)return false;
  for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++)a[i][j]=(p*a[i][j]-a[i][k]*a[k][j])/prev;
  prev=p;
 }
 return true;
}
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;for(;b;){const r=a%b;a=b;b=r;}return a;}
function inertia(a){
 let plus=0,minus=0;
 while(a.length){
  let p=a.findIndex((r,i)=>r[i]!==0n);
  if(p<0){
   const k=a.findIndex(r=>r.some(v=>v!==0n));if(k<0)break;
   const j=a[k].findIndex(v=>v!==0n);
   for(let l=0;l<a.length;l++)a[k][l]+=a[j][l];
   for(let l=0;l<a.length;l++)a[l][k]+=a[l][j];
   p=k;
  }
  [a[0],a[p]]=[a[p],a[0]];
  for(const r of a)[r[0],r[p]]=[r[p],r[0]];
  const b=a[0][0];if(b>0n)plus++;else minus++;
  const s=b>0n?1n:-1n,C=[];let g=0n;
  for(let i=1;i<a.length;i++){const r=[];for(let j=1;j<a.length;j++){
   const v=s*(b*a[i][j]-a[i][0]*a[0][j]);r.push(v);if(g!==1n)g=gcd(g,v);
  }C.push(r);}
  if(g>1n)for(const r of C)for(let j=0;j<r.length;j++)r[j]/=g;
  a=C;
 }
 return [plus,minus];
}
const H=Array.from({length:8},(_,j)=>{const p=j>>1,c=j&1;return [[3*p+c,1],[3*p+2,-1],[12+c,-1],[14,1]];});
const gram=H.map((_,i)=>H.map((_,j)=>(1+Number((i>>1)===(j>>1)))*(1+Number(i%2===j%2))));
const work=H.map(()=>new Int8Array(15));
const inner=H.map(()=>new Int32Array(8));
function products(N){
 for(let a=0;a<8;a++){const p=3*(a>>1),s=a%2;for(let j=0;j<15;j++)work[a][j]=N[(p+s)*15+j]-N[(p+2)*15+j]-N[(12+s)*15+j]+N[210+j];}
}
function spectra(N,k1,k2){
 products(N);
 for(let i=0;i<8;i++)for(let j=0;j<=i;j++){
  let v=0;for(let t=0;t<15;t++)v+=work[i][t]*work[j][t];inner[i][j]=inner[j][i]=v;
 }
 if(!positive(gram.map((r,i)=>r.map((v,j)=>BigInt(36*v-inner[i][j])))))return false;
 const [a,b]=inertia(gram.map((r,i)=>r.map((v,j)=>BigInt(inner[i][j]-4*v))));
 return a<=k1+k2&&b<=Math.min(k1,k2);
}
const count={linear:0,parity:0,numerical:0,frob:0,filled:0,spectral:0};
const kept=[];
for(let c=0;c<512;c++){
 const f=linear(c);if(f.slice(1).some(x=>!x))continue;
 count.linear++;
 const mf=permMask(f),mt=permMask(trans8(f)),sf=S.map(x=>mf[x]),st=S.map(x=>mt[x]);
 for(let i=0;i<L;i++)for(let j=0;j<L;j++){
  const a=3*i,b=3*j;
  if((sf[a]&~ColorOK[b])||(sf[a+1]&~ColorOK[b+1])||(sf[a+2]&~ColorOK[b+2])
    ||(st[b]&~ColorOK[a])||(st[b+1]&~ColorOK[a+1])||(st[b+2]&~ColorOK[a+2]))continue;
  count.parity++;
  const T=table(i,j,f);if(!T)continue;
  count.numerical++;
  const k=T.k1+T.k2,LHS=100-2*T.m1-3*T.m2,RHS=20+16*k;
  if(LHS>RHS||(k>0&&LHS===RHS))continue;
  count.frob++;
  if(!walk(T,()=>true))continue;
  count.filled++;
  if(!walk(T,N=>spectra(N,T.k1,T.k2)))continue;
  count.spectral++;kept.push([i,j,c]);
 }
}
console.log(count);
assert(JSON.stringify(Object.values(count))===JSON.stringify([168,869868,97324,97324,21995,6]),'edge counts');
for(const [i,j,c]of kept){
 assert(i===j&&linear(c).every((x,k)=>x===trans8(linear(c))[k]),'same-type symmetric edge');
}
assert(new Set(kept.map(e=>e[0])).size===6,'one map per type');
for(const [i,j,c]of kept){
 const T=table(i,j,linear(c)),blocks=[];
 let n=0;
 walk(T,N=>{
  n++;if(spectra(N,T.k1,T.k2)){
   products(N);
   blocks.push(H.map((r,i)=>H.map(v=>v.reduce((z,[j,t])=>z+work[i][j]*t,0))));
  }
  return false; // Now enumerate every completion, not just the first.
 });
 assert(blocks.length===1&&n===1,'unique physical-color table');
 const B=blocks[0];
 const A=Array.from({length:24},(_,i)=>Array.from({length:24},(_,j)=>{
  const a=i>>3,b=j>>3,x=i%8,y=j%8;
  return BigInt(a===b?6*gram[x][y]:a<b?-B[x][y]:-B[y][x]);
 }));
 const [p,m]=inertia(A);
 assert(m===2,'negative directions in full simultaneous even compression');
 console.log({type:G[i].tag, words:G[i].words,map:columns(c),colorTables:n,negative:m});
}
console.log("No all-rank-three triple.");
