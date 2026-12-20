/* Exact mixed-edge replay, using the enumerated rank-four color tables. */
"use strict";
const R3=[{"words":[[1,2,3],[4,2,6],[6,4,2],[0,0,0],[3,4,7]],"N":[1,1,0,0,1,1,1,0,1,0,2,0,0,0,2,1,0,1,1,0,1,1,1,0,0,0,2,1,1,0,0,1,1,1,1,0,0,1,1,2,0,0,1,1,0,0,1,1,0,1,1,1,0,1,0,2,0,1,0,1,1,0,1,1,0,1,1,1,0,0,0,2,1,1,0,1,1,0,1,1,0,0,1,1,2,0,0,0,1,1,1,1,0,1,1,0,0,1,1,0,0,2,0,1,1,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,1,0,1,1,0,1,1,1,0,0,2,0,1,1,0,0,0,2,0,0,2,0,2,0,2,0,0,0,2,0,2,0,0,2,0,0,0,0,2,0,2,0,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,0,1,1,1,1,0,0,1,1,0,0,2,1,1,0,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,2,0,0,1,0,1,1,1,0,0,2,0,0,1,1]},{"words":[[1,2,3],[4,1,5],[4,6,2],[0,0,0],[1,5,4]],"N":[0,1,1,1,0,1,1,0,1,0,2,0,0,1,1,1,1,0,1,1,0,1,0,1,0,0,2,1,0,1,1,0,1,0,1,1,0,2,0,2,0,0,1,1,0,1,1,0,0,1,1,0,1,1,0,0,2,1,1,0,0,1,1,1,0,1,1,0,1,2,0,0,0,1,1,1,0,1,1,1,0,1,1,0,0,2,0,1,0,1,1,1,0,0,1,1,0,1,1,0,0,2,1,1,0,0,0,2,1,0,1,1,1,0,2,0,0,0,1,1,1,1,0,1,1,0,1,0,1,0,2,0,1,0,1,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,0,0,2,0,0,2,0,2,0,2,0,0,0,2,0,2,0,0,2,0,0,0,0,2,0,2,0,0,1,1,1,0,1,1,0,1,0,2,0,0,1,1,1,0,1,1,1,0,1,1,0,0,0,2,1,0,1,1,1,0,0,1,1,0,1,1,2,0,0,1,1,0]},{"words":[[1,2,3],[4,5,1],[2,6,4],[4,0,4],[3,1,2]],"N":[1,0,1,0,1,1,0,0,2,0,2,0,1,1,0,0,1,1,2,0,0,1,1,0,0,0,2,1,0,1,1,1,0,0,1,1,1,1,0,2,0,0,0,1,1,0,2,0,1,1,0,0,1,1,1,0,1,0,0,2,1,0,1,1,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,1,2,0,0,0,2,0,1,1,0,0,1,1,0,0,2,1,1,0,0,2,0,1,0,1,0,1,1,1,1,0,1,0,1,1,0,1,1,0,1,2,0,0,1,1,0,0,1,1,1,0,1,0,2,0,0,0,2,1,1,0,0,1,1,1,0,1,0,2,0,2,0,0,0,0,2,2,0,0,0,2,0,0,0,2,0,2,0,1,1,0,0,1,1,1,0,1,2,0,0,1,1,0,0,1,1,1,1,0,0,0,2,0,1,1,1,0,1,0,1,1,0,0,2,2,0,0,1,1,0,0,1,1,2,0,0,1,1,0,0,2,0,1,0,1]},{"words":[[1,2,3],[4,3,7],[2,4,6],[4,4,0],[3,1,2]],"N":[0,1,1,0,1,1,1,0,1,0,2,0,1,0,1,1,1,0,2,0,0,1,0,1,0,0,2,0,1,1,1,0,1,0,1,1,0,2,0,2,0,0,1,1,0,0,2,0,1,0,1,0,1,1,1,1,0,0,0,2,1,0,1,0,1,1,2,0,0,0,0,2,1,1,0,1,0,1,1,1,0,0,1,1,1,1,0,1,1,0,1,1,0,0,2,0,1,0,1,0,0,2,0,1,1,0,0,2,1,0,1,0,1,1,1,1,0,2,0,0,1,1,0,1,0,1,1,1,0,1,1,0,0,1,1,0,0,2,1,0,1,0,1,1,1,1,0,0,2,0,2,0,0,1,0,1,0,1,1,1,1,0,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,1,0,1,0,1,1,0,2,0,0,0,2,1,1,0,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,1,1,0,2,0,0,1,0,1,0,2,0,0,1,1]},{"words":[[1,2,3],[4,3,7],[0,2,2],[6,4,2],[3,7,4]],"N":[0,1,1,0,1,1,0,1,1,1,0,1,1,1,0,1,1,0,2,0,0,0,1,1,1,0,1,0,0,2,1,0,1,0,1,1,2,0,0,0,2,0,1,1,0,0,2,0,1,0,1,0,0,2,1,1,0,0,1,1,1,0,1,0,1,1,2,0,0,0,0,2,1,1,0,1,0,1,1,1,0,0,2,0,1,1,0,1,0,1,0,0,2,0,2,0,2,0,0,0,2,0,0,0,2,1,1,0,0,0,2,0,1,1,1,0,1,2,0,0,1,1,0,2,0,0,0,1,1,1,0,1,0,2,0,1,1,0,1,0,1,0,1,1,0,1,1,0,1,1,0,0,2,1,0,1,2,0,0,1,1,0,0,1,1,1,1,0,0,2,0,0,1,1,1,0,1,2,0,0,1,0,1,0,1,1,0,2,0,0,0,2,1,1,0,1,0,1,1,1,0,0,0,2,1,1,0,1,0,1,0,2,0,1,0,1,2,0,0,1,1,0,0,1,1]},{"words":[[1,2,3],[4,7,3],[6,4,2],[0,0,0],[3,1,2]],"N":[0,1,1,0,1,1,1,0,1,0,2,0,1,0,1,1,0,1,1,0,1,1,1,0,0,0,2,1,1,0,1,1,0,1,1,0,0,1,1,2,0,0,0,1,1,0,1,1,1,0,1,0,1,1,0,2,0,1,0,1,1,0,1,0,1,1,2,0,0,0,0,2,1,1,0,1,1,0,1,1,0,0,1,1,2,0,0,0,1,1,1,1,0,0,2,0,1,0,1,0,0,2,0,1,1,0,1,1,1,0,1,0,1,1,2,0,0,1,0,1,1,0,1,1,0,1,1,1,0,0,2,0,1,1,0,0,0,2,0,0,2,0,2,0,2,0,0,0,2,0,2,0,0,2,0,0,0,0,2,0,2,0,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,1,1,0,1,1,0,0,1,1,0,0,2,0,1,1,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,1,0,1,1,0,1,1,1,0,0,2,0,1,1,0]}];
/* Mixed rank-four stripe couplings: core exact assembly helpers. */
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

function mixedDrivers(R3,r4records){
 const P=[],P3=[];
 function make(a,b,target){if(!b.length){target.push(a);return;}for(let i=0;i<b.length;i++)make(a.concat(b[i]),b.filter((_,j)=>i!==j),target);}
 make([],[0,1,2,3,4],P);make([],[0,1,2],P3);
 const id=P.find(p=>p.every((v,i)=>i===v)),id15=P.map(p=>Array.from({length:15},(_,x)=>3*p[x/3|0]+x%3));
 const parity=x=>{let n=0;for(;x;x&=x-1)n^=1;return n};
 const rr=rows=>{const a=rows.slice();let i=0;for(let j=0;j<8;j++){const k=a.findIndex((v,p)=>p>=i&&(v>>j&1));if(k<0)continue;[a[k],a[i]]=[a[i],a[k]];for(let r=0;r<a.length;r++)if(r!==i&&(a[r]>>j&1))a[r]^=a[i];i++;}return a.slice(0,i);};
 const code=r=>r.reduce((x,y)=>256*x+y,0);
 function words(w,p,dim){
  return Array.from({length:dim},(_,k)=>Array.from({length:4},(_,j)=>[0,1].reduce((z,c)=>z|((w[p[j]][c]>>k&1)<<(2*j+c)),0)).reduce((x,y)=>x|y,0));
 }
 const canon3=new Map(),row3=R3.map(t=>P.map(p=>words(t.words,p,3)));
 for(const [t,T]of row3.entries())for(const [p,W]of T.entries()){
  const h=code(rr(W));if(!canon3.has(h))canon3.set(h,[]);canon3.get(h).push([t,p]);
 }
 const compatible=row3.map(a=>row3.map(b=>b.map((v,i)=>rr(a[0].concat(v)).length===4?i:-1).filter(i=>i>=0)));
 const hyperCache=new Map(),normalizeCache=new Map();
 function projections(x){
  const k=x.flat().join(",");if(hyperCache.has(k))return hyperCache.get(k);
  const b=words(x,id,4),p=Array(16).fill(0);
  for(let i=1;i<16;i++){const a=i&-i;p[i]=p[i^a]^b[31-Math.clz32(a)];}
  const out=[];
  for(let l=1;l<16;l++){const k=code(rr(p.filter((_,r)=>!parity(r&l))));out.push(...(canon3.get(k)??[]));}
  hyperCache.set(k,out);return out;
 }
 const equalityCache=new Map();
 function normal(x){
  const k=x.flat().join(",");const z=normalizeCache.get(k);if(z)return z;
  const t=P.map(p=>code(rr(words(x,p,4)))),c=Math.min(...t),inds=t.map((x,i)=>x===c?i:-1).filter(i=>i>=0);
  const w=[c,inds];normalizeCache.set(k,w);return w;
 }
 function reindex(N,p,q){const x=id15[p],y=id15[q];return x.flatMap(i=>y.map(j=>N[15*i+j]));}
 function transpose(N){return Array.from({length:225},(_,k)=>N[(k%15)*15+(k/15|0)]);}
 function decode(x){
  const [,A,B,perms]=x,word=s=>[s&15,s>>4,(s&15)^(s>>4)];let N=[],k=0;
  const AA=A.map(word),BB=B.map(word);
  N=Array(225).fill(0);
  for(let i=0;i<5;i++)for(let j=0;j<5;j++){
   const M=AA[i].map(u=>BB[j].map(v=>parity(u&v))),z=M.flat().reduce((x,y)=>x+y,0);
   if(!z){const p=perms[k++];const r=Array.isArray(p)?p:P3[p];for(let a=0;a<3;a++)M[a][r[a]]=2;}
   else if(z===4){const r=M.findIndex(x=>!x.some(Boolean)),c=[0,1,2].find(c=>!M.some(x=>x[c]));M[r][c]=2;}
   for(let u=0;u<3;u++)for(let v=0;v<3;v++)N[(3*i+u)*15+3*j+v]=M[u][v];
  }
  if(k!==perms.length)throw Error('bad pure-block inventory');
 for(let i=0;i<15;i++){
  for(let p=0;p<5;p++){
   let s=0,t=0;for(let h=0;h<3;h++){s+=N[15*i+3*p+h];t+=N[15*(3*p+h)+i];}
   if(s!==2||t!==2)throw Error('invalid prism quota');
  }
  for(let h=0;h<3;h++){
   let s=0,t=0;for(let p=0;p<5;p++){s+=N[15*i+3*p+h];t+=N[15*(3*p+h)+i];}
   if(s!==(h===i%3?2:4)||t!==(h===i%3?2:4))throw Error('invalid hue quota');
  }
 }
  return [AA,BB,N];
 }
 const H=Array.from({length:8},(_,j)=>{const p=j>>1,c=j&1;return [[3*p+c,1],[3*p+2,-1],[12+c,-1],[14,1]];});
 const G=H.map((_,i)=>H.map((_,j)=>(1+Number((i>>1)===(j>>1)))*(1+Number(i%2===j%2))));
 function desc(N){
  const l=Array.from({length:15},(_,i)=>Array.from({length:15},(_,j)=>BigInt(N[15*i+j]&1)<<BigInt(j)).reduce((x,y)=>x|y,0n));
  const r=Array.from({length:15},(_,i)=>Array.from({length:15},(_,j)=>BigInt(N[15*j+i]&1)<<BigInt(j)).reduce((x,y)=>x|y,0n));
  const z=H.map(v=>H.map(w=>v.reduce((s,[i,a])=>s+a*w.reduce((t,[j,b])=>t+b*N[15*i+j],0),0)));
  return {l,r,z};
 }
 const ec=new Map();
 function edge3(t,p,q){const k=[t,p,q].join(',');if(!ec.has(k))ec.set(k,desc(reindex(R3[t].N,p,q)));return ec.get(k);}
 function fullRank(r){const m=new Map();for(let x of r)while(x){const b=x&-x,y=m.get(b);if(y!==undefined)x^=y;else{m.set(b,x);break;}}return m.size;}
 function screen(AB,AC,BC){
  const rows=AB.l.map((z,i)=>(z<<15n)|(AC.l[i]<<30n)).concat(AB.r.map((z,i)=>z|(BC.l[i]<<30n)),AC.r.map((z,i)=>z|(BC.r[i]<<15n)));
  if(fullRank(rows)!==8)return 0;
  const M=[AB.z,AC.z,BC.z];
  function mat(mult,sign){return Array.from({length:24},(_,i)=>Array.from({length:24},(_,j)=>{
   const a=i>>3,b=j>>3,x=i%8,y=j%8;
   if(a===b)return BigInt(mult*G[x][y]);return a<b?BigInt(sign*M[a===0?b-1:2][x][y]):BigInt(sign*M[b===0?a-1:2][y][x]);
  }));}
  if(inertia(mat(6,-1))[1])return 1;
  if(inertia(mat(8,1))[1])return 2;
  return 3;
 }
 function pattern334(records){
 const stats=[0,0,0,0],left=[];let eligible=0;
 for(let z=0;z<records.length;z++){
  const [B,C,N]=decode(records[z]),b=projections(B),c=projections(C);if(!b.length||!c.length)continue;
  eligible++;const D=desc(N);
  for(const [t,p] of b)for(const [u,q] of c)for(const r of compatible[t][u]){
   const k=screen(edge3(t,0,p),edge3(u,r,q),D);stats[k]++;
   if(k===3)left.push([z,t,p,u,q,r]);
  }
 }
 return {eligible,stats,left};
 }
 return {pattern334,projections,decode,screen,normal,desc,edge3,transpose,reindex,P,P3};
}

function pattern344(c,records){
 const {decode,transpose,desc,reindex,normal,projections,P3}=c;
 function colour(A,B,N,p){
  const m=Array.from({length:15},(_,i)=>3*Math.floor(i/3)+p[i%3]);
  return [A.map(w=>p.map(i=>w[i])),B.map(w=>p.map(i=>w[i])),m.flatMap(i=>m.map(j=>N[15*i+j]))];
 }
 const exact=new Map(),heads=[];let eligibleLeft=0,eligibleRight=0;
 for(const raw of records){
  const [L,R,M]=decode(raw);
  for(const flip of [0,1]){
   const A=flip?R:L,C=flip?L:R,N=flip?transpose(M):M;
   for(const [s,p]of P3.entries()){
    const [B,D,Q]=colour(A,C,N,p),hyp=projections(B);
    if(!hyp.length)continue;
    const [tag,z]=normal(D);
    for(const perm of z){
     const W=desc(reindex(Q,0,perm));
     for(const [t,index]of hyp){
      const k=tag+":"+t,rec={index,W,k};
      let list=exact.get(k);if(!list)exact.set(k,list=[]);list.push(rec);eligibleRight++;
      if(s===0&&perm===z[0]){heads.push(rec);eligibleLeft++;}
     }
    }
   }
  }
 }
 const out=[0,0,0,0];
 for(const A of heads)for(const B of exact.get(A.k)){
  const t=Number(A.k.split(":").at(-1));
  out[c.screen(c.edge3(t,A.index,B.index),A.W,B.W)]++;
 }
 return {eligibleLeft,eligibleRight,out};
}
function run(records){
 if(records.length!==1948)throw Error('incomplete rank-four list');
 const c=mixedDrivers(R3,records);
 const a=c.pattern334(records),b=pattern344(c,records);
 if(a.eligible!==53||String(a.stats)!=='2080,27,0,0')throw Error('334 count mismatch');
 if(b.eligibleLeft!==954||b.eligibleRight!==14016||String(b.out)!=='72832,9372,0,0')throw Error('344 count mismatch');
 console.log({a,b});
}

const fs=require("fs"),path=require("path");
run(JSON.parse(fs.readFileSync(process.argv[2]||path.join(__dirname,"rank-four-color-tables.json"),"utf8")));
