/* Exact rank-four, three rank-three edge check. Node.js; no external packages. */
"use strict";
const T=[{"type":72244,"words":[[1,2,3],[4,2,6],[6,4,2],[0,0,0],[3,4,7]],"map":[3,5,2],"N":[1,1,0,0,1,1,1,0,1,0,2,0,0,0,2,1,0,1,1,0,1,1,1,0,0,0,2,1,1,0,0,1,1,1,1,0,0,1,1,2,0,0,1,1,0,0,1,1,0,1,1,1,0,1,0,2,0,1,0,1,1,0,1,1,0,1,1,1,0,0,0,2,1,1,0,1,1,0,1,1,0,0,1,1,2,0,0,0,1,1,1,1,0,1,1,0,0,1,1,0,0,2,0,1,1,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,1,0,1,1,0,1,1,1,0,0,2,0,1,1,0,0,0,2,0,0,2,0,2,0,2,0,0,0,2,0,2,0,0,2,0,0,0,0,2,0,2,0,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,0,1,1,1,1,0,0,1,1,0,0,2,1,1,0,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,2,0,0,1,0,1,1,1,0,0,2,0,0,1,1]},{"type":598580,"words":[[1,2,3],[4,1,5],[4,6,2],[0,0,0],[1,5,4]],"map":[6,7,3],"N":[0,1,1,1,0,1,1,0,1,0,2,0,0,1,1,1,1,0,1,1,0,1,0,1,0,0,2,1,0,1,1,0,1,0,1,1,0,2,0,2,0,0,1,1,0,1,1,0,0,1,1,0,1,1,0,0,2,1,1,0,0,1,1,1,0,1,1,0,1,2,0,0,0,1,1,1,0,1,1,1,0,1,1,0,0,2,0,1,0,1,1,1,0,0,1,1,0,1,1,0,0,2,1,1,0,0,0,2,1,0,1,1,1,0,2,0,0,0,1,1,1,1,0,1,1,0,1,0,1,0,2,0,1,0,1,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,0,0,2,0,0,2,0,2,0,2,0,0,0,2,0,2,0,0,2,0,0,0,0,2,0,2,0,0,1,1,1,0,1,1,0,1,0,2,0,0,1,1,1,0,1,1,1,0,1,1,0,0,0,2,1,0,1,1,1,0,0,1,1,0,1,1,2,0,0,1,1,0]},{"type":602732,"words":[[1,2,3],[4,5,1],[2,6,4],[4,0,4],[3,1,2]],"map":[1,2,4],"N":[1,0,1,0,1,1,0,0,2,0,2,0,1,1,0,0,1,1,2,0,0,1,1,0,0,0,2,1,0,1,1,1,0,0,1,1,1,1,0,2,0,0,0,1,1,0,2,0,1,1,0,0,1,1,1,0,1,0,0,2,1,0,1,1,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,1,2,0,0,0,2,0,1,1,0,0,1,1,0,0,2,1,1,0,0,2,0,1,0,1,0,1,1,1,1,0,1,0,1,1,0,1,1,0,1,2,0,0,1,1,0,0,1,1,1,0,1,0,2,0,0,0,2,1,1,0,0,1,1,1,0,1,0,2,0,2,0,0,0,0,2,2,0,0,0,2,0,0,0,2,0,2,0,1,1,0,0,1,1,1,0,1,2,0,0,1,1,0,0,1,1,1,1,0,0,0,2,0,1,1,1,0,1,0,1,1,0,0,2,2,0,0,1,1,0,0,1,1,2,0,0,1,1,0,0,2,0,1,0,1]},{"type":596708,"words":[[1,2,3],[4,3,7],[2,4,6],[4,4,0],[3,1,2]],"map":[2,3,4],"N":[0,1,1,0,1,1,1,0,1,0,2,0,1,0,1,1,1,0,2,0,0,1,0,1,0,0,2,0,1,1,1,0,1,0,1,1,0,2,0,2,0,0,1,1,0,0,2,0,1,0,1,0,1,1,1,1,0,0,0,2,1,0,1,0,1,1,2,0,0,0,0,2,1,1,0,1,0,1,1,1,0,0,1,1,1,1,0,1,1,0,1,1,0,0,2,0,1,0,1,0,0,2,0,1,1,0,0,2,1,0,1,0,1,1,1,1,0,2,0,0,1,1,0,1,0,1,1,1,0,1,1,0,0,1,1,0,0,2,1,0,1,0,1,1,1,1,0,0,2,0,2,0,0,1,0,1,0,1,1,1,1,0,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,1,0,1,0,1,1,0,2,0,0,0,2,1,1,0,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,1,1,0,2,0,0,1,0,1,0,2,0,0,1,1]},{"type":617156,"words":[[1,2,3],[4,3,7],[0,2,2],[6,4,2],[3,7,4]],"map":[2,3,4],"N":[0,1,1,0,1,1,0,1,1,1,0,1,1,1,0,1,1,0,2,0,0,0,1,1,1,0,1,0,0,2,1,0,1,0,1,1,2,0,0,0,2,0,1,1,0,0,2,0,1,0,1,0,0,2,1,1,0,0,1,1,1,0,1,0,1,1,2,0,0,0,0,2,1,1,0,1,0,1,1,1,0,0,2,0,1,1,0,1,0,1,0,0,2,0,2,0,2,0,0,0,2,0,0,0,2,1,1,0,0,0,2,0,1,1,1,0,1,2,0,0,1,1,0,2,0,0,0,1,1,1,0,1,0,2,0,1,1,0,1,0,1,0,1,1,0,1,1,0,1,1,0,0,2,1,0,1,2,0,0,1,1,0,0,1,1,1,1,0,0,2,0,0,1,1,1,0,1,2,0,0,1,0,1,0,1,1,0,2,0,0,0,2,1,1,0,1,0,1,1,1,0,0,0,2,1,1,0,1,0,1,0,2,0,1,0,1,2,0,0,1,1,0,0,1,1]},{"type":596540,"words":[[1,2,3],[4,7,3],[6,4,2],[0,0,0],[3,1,2]],"map":[2,5,6],"N":[0,1,1,0,1,1,1,0,1,0,2,0,1,0,1,1,0,1,1,0,1,1,1,0,0,0,2,1,1,0,1,1,0,1,1,0,0,1,1,2,0,0,0,1,1,0,1,1,1,0,1,0,1,1,0,2,0,1,0,1,1,0,1,0,1,1,2,0,0,0,0,2,1,1,0,1,1,0,1,1,0,0,1,1,2,0,0,0,1,1,1,1,0,0,2,0,1,0,1,0,0,2,0,1,1,0,1,1,1,0,1,0,1,1,2,0,0,1,0,1,1,0,1,1,0,1,1,1,0,0,2,0,1,1,0,0,0,2,0,0,2,0,2,0,2,0,0,0,2,0,2,0,0,2,0,0,0,0,2,0,2,0,0,0,2,0,2,0,0,2,0,2,0,0,0,0,2,2,0,0,1,1,0,1,1,0,0,1,1,0,0,2,0,1,1,0,1,1,0,1,1,1,0,1,2,0,0,1,0,1,1,0,1,1,0,1,1,1,0,0,2,0,1,1,0]}];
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

const P=[];
function gen(a,b){if(!b.length){P.push(a);return;}for(let i=0;i<b.length;i++)gen(a.concat(b[i]),b.filter((_,j)=>i!==j));}
gen([],[0,1,2,3,4]);
const id=P.findIndex(p=>p.every((v,i)=>v===i));
const phys=P.map(p=>Array.from({length:15},(_,x)=>3*p[Math.floor(x/3)]+x%3));
function rank(rows){
 const b=new Map();let z=0;
 for(let x of rows)while(x){const p=x&-x,r=b.get(p);if(r!==undefined)x^=r;else{b.set(p,x);z++;break;}}
 return z;
}
function ensure(a,s){if(!a)throw new Error(s);}
function checkTable(t){
 const f=[0];for(let x=1;x<8;x++){const b=x&-x;f[x]=f[x^b]^t.map[31-Math.clz32(b)];}
 const par=[0,1,1,0,1,0,0,1], W=t.words.flat(),N=t.N;
 for(let i=0;i<15;i++)for(let j=0;j<15;j++){
  const e=N[15*i+j];ensure(e===0||e===1||e===2,'entries');
  ensure((e&1)===par[f[W[i]]&W[j]],'pair parity');
  ensure(e===N[15*j+i],'symmetric form');
 }
 for(let i=0;i<15;i++)for(let k=0;k<5;k++){
  ensure([0,1,2].reduce((z,y)=>z+N[15*i+3*k+y],0)===2,'prism quota');
 }
 for(let i=0;i<15;i++)for(let c=0;c<3;c++){
  let z=0;for(let k=0;k<5;k++)z+=N[15*i+3*k+c];
  ensure(z===(i%3===c?2:4),'hue quota');
 }
}
for(const t of T)checkTable(t);
function enc(w,p,k){
 let z=0;for(let j=0;j<4;j++)for(let c=0;c<2;c++)z|=((w[p[j]][c]>>k)&1)<<(2*j+c);
 return BigInt(z);
}
const basis=T.map(t=>P.map(p=>[0,1,2].map(k=>enc(t.words,p,k))));
const K=basis.map(a=>basis.map(b=>b.map((v,i)=>rank(a[id].concat(v))===4?i:-1).filter(i=>i>=0)));
const H=Array.from({length:8},(_,j)=>{const a=j>>1,c=j&1;return [[3*a+c,1],[3*a+2,-1],[12+c,-1],[14,1]];});
const G=H.map((_,i)=>H.map((_,j)=>(1+Number((i>>1)===(j>>1)))*(1+Number(i%2===j%2))));
const cache=new Map();
function edge(a,p,q){
 const key=[a,p,q].join(','),prior=cache.get(key);if(prior)return prior;
 const x=phys[p],y=phys[q],rows=x.map(i=>y.map(j=>T[a].N[15*i+j]));
 const l=rows.map(r=>r.reduce((v,z,i)=>v|(BigInt(z%2)<<BigInt(i)),0n));
 const r=Array.from({length:15},(_,i)=>rows.reduce((v,row,j)=>v|(BigInt(row[i]%2)<<BigInt(j)),0n));
 const m=H.map(v=>H.map(w=>v.reduce((s,[i,a])=>s+a*w.reduce((t,[j,b])=>t+b*rows[i][j],0),0)));
 const made={l,r,m};cache.set(key,made);return made;
}
let reached=0,binary=0,fail3=0,fail5=0;
for(let a=0;a<6;a++)for(let b=0;b<6;b++)for(let c=0;c<6;c++){
 const AB=edge(a,id,id);
 for(const p of K[a][b])for(const q of K[a][c])for(const r of K[b][c]){
  reached++;
  const AC=edge(b,p,id),BC=edge(c,q,r),M=[AB.m,AC.m,BC.m];
  const rows=AB.l.map((z,i)=>(z<<15n)|(AC.l[i]<<30n)).concat(AB.r.map((z,i)=>z|(BC.l[i]<<30n)),AC.r.map((z,i)=>z|(BC.r[i]<<15n)));
  if(rank(rows)!==8)continue;
  binary++;
  const W=Array.from({length:24},(_,i)=>Array.from({length:24},(_,j)=>{
   const a=i>>3,b=j>>3,s=i%8,t=j%8;
   if(a===b)return BigInt(6*G[s][t]);
   if(a<b)return BigInt(-M[a===0?b-1:2][s][t]);
   return BigInt(-M[b===0?a-1:2][t][s]);
  }));
  const [u,v]=inertia(W);
  if(v===3)fail3++;else if(v===5)fail5++;else throw new Error('unexpected inertia');
 }
}
ensure(reached===5046&&binary===12&&fail3===6&&fail5===6,'census');
console.log({reached,binary,fail3,fail5,remaining:binary-fail3-fail5});
