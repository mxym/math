#!/usr/bin/env node
"use strict";
const ck=(p,s)=>{if(!p)throw Error(s);};
const ix=n=>Array.from({length:n},(_,i)=>i);
const par=new Uint8Array(1<<15);
for(let i=1;i<par.length;i++)par[i]=par[i>>1]^(i&1);
const pairs=ix(6).flatMap(i=>ix(6).filter(j=>j>i).map(j=>[i,j]));
const ib=ix(6).map(i=>ix(6).map(j=>pairs.findIndex(([u,v])=>u===Math.min(i,j)&&v===Math.max(i,j))));
const wedge=(u,v)=>pairs.reduce((s,[a,b],i)=>s|(((((u>>a)&1)*((v>>b)&1))^(((u>>b)&1)*((v>>a)&1)))<<i),0);
function rank(a){
 const row=Array(6).fill(0);
 pairs.forEach(([i,j],k)=>{if(a>>k&1){row[i]|=1<<j;row[j]|=1<<i;}});
 let n=0;for(let j=0;j<6;j++){
  const h=row.findIndex((x,i)=>i>=n&&(x>>j&1));if(h<0)continue;
  [row[n],row[h]]=[row[h],row[n]];
  for(let i=n+1;i<6;i++)if(row[i]>>j&1)row[i]^=row[n];
  n++;
 }return n;
}
function* match(L){
 if(!L.length){yield [];return;}
 for(let j=1;j<L.length;j++)for(const T of match(L.filter((_,i)=>i&&i!==j)))yield [ib[L[0]][L[j]],...T];
}
const matches=[...match(ix(6))];
const pencil=(a,b)=>matches.reduce((z,L)=>z^L.reduce((h,k)=>((a>>k&1)?h:0)^((b>>k&1)?h<<1:0),1),0);
const ranks=Uint8Array.from(ix(1<<15),rank),forms=ix(1<<15).filter(x=>ranks[x]===6);
function spaces(){
 const S=new Map();
 for(let a=1;a<64;a++)for(let b=a+1;b<64;b++)for(let c=b+1;c<64;c++)if((a^b)!==c){
  const T=[0,a,b,c,a^b,a^c,b^c,a^b^c],key=T.reduce((s,x)=>s|(1n<<BigInt(x)),0n);if(S.has(key))continue;
  const C=[wedge(a,b),wedge(a,c),wedge(b,c)],K=ix(64).filter(x=>x&&[a,b,c].every(u=>!par[x&u]));
  const D=new Map();for(const x of K)for(const y of K)if(x<y)D.set(wedge(x,y),[x,y]);
  ck(D.size===7,"seven updates for a three-space");
  const W=[];for(const f of forms)if(!(par[C[0]&f]|par[C[1]&f]|par[C[2]&f]))W.push(f);
  S.set(key,{T,C,W,D:[...D].map(([h,[u,v]])=>({h,u,v}))});
 }
 return [...S.values()];
}
let SP, joins=0;
function forest(B){
 const p=Int32Array.from(ix(1<<15)),s=new Int32Array(1<<15).fill(1),P=Array(1<<15);
 const V=forms.filter(x=>ranks[x^B]===6);
 function root(a){while(a!==p[a])a=p[a];return a;}
 for(const {T,C,W,D} of SP)if(!(par[C[0]&B]|par[C[1]&B]|par[C[2]&B])){
  for(const a of W)if(ranks[a^B]===6)for(const {h,u,v} of D){
   const b=a^h;if(b<a)continue;
   let x=root(a),y=root(b);if(x===y)continue;
   ck(ranks[h]===2&&wedge(u,v)===h&&T.every(x=>!par[u&x]&&!par[v&x]),"actual rank-two witness");
   for(const d of T)for(const e of T)ck(!par[a&wedge(d,e)]&&!par[B&wedge(d,e)],"witness entire space isotropic");
   ck(ranks[b]===6&&ranks[b^B]===6&&pencil(a,B)===pencil(b,B),"valid pencil edge");
   if(s[x]<s[y])[x,y]=[y,x];p[y]=x;s[x]+=s[y];joins++;
   (P[a]??=[]).push({to:b,T,u,v});(P[b]??=[]).push({to:a,T,u,v});
  }
 }
 const lab=new Map();for(const a of V){const x=root(a),k=pencil(a,B);if(lab.has(x))ck(lab.get(x)===k,"each component a pencil fiber");else lab.set(x,k);}
 ck(new Set(lab.values()).size===lab.size,"one component per label");
 const size=[...lab.keys()].map(a=>s[a]).sort((a,b)=>b-a),types=[...lab.values()].sort((a,b)=>a-b);
 if(ranks[B]===6)for(const a of V)ck(root(a)!==root(a^B),"full-rank orientation flips components");
 function path(a,b){
  ck(root(a)===root(b),"same component path");
  const Q=[a],seen=new Map([[a,null]]);
  for(let i=0;i<Q.length&&!seen.has(b);i++)for(const e of P[Q[i]]??[])if(!seen.has(e.to)){
   seen.set(e.to,[Q[i],e]);Q.push(e.to);
  }
  const L=[];
  while(b!==a){const [pre,e]=seen.get(b);L.push(e);b=pre;}
  return L.reverse();
 }
 return {B,V,root,path,size,types,count:V.length};
}
function wal(s){
 const f=Int32Array.from(s,u=>1-2*u);
 for(let k=1;k<f.length;k*=2)for(let a=0;a<f.length;a+=2*k)for(let j=a;j<a+k;j++){
  const u=f[j],v=f[j+k];f[j]=u+v;f[j+k]=u-v;
 }return f;
}
function dual(s){
 const W=wal(s);ck(W.every(z=>Math.abs(z)===Math.sqrt(s.length)),"Walsh bent exact");
 return Array.from(W,z=>+(z<0));
}
function anf(s){
 const f=s.slice();for(let b=1;b<f.length;b*=2)for(let j=0;j<f.length;j++)if(j&b)f[j]^=f[j^b];return f;
}
const wt=x=>{let n=0;while(x){x&=x-1;n++;}return n;};
const degree=s=>anf(s).reduce((r,b,i)=>b?Math.max(r,wt(i)):r,-1);
const mask=s=>pairs.reduce((r,[a,b],i)=>{
 const A=1<<a,B=1<<b;return r|((s[0]^s[A]^s[B]^s[A|B])<<i);
},0);
const quad=(a,c)=>ix(64).map(x=>pairs.reduce((r,[i,j],k)=>r^((a>>k&1)*(x>>i&1)*(x>>j&1)),c));
function noM(s){
 const good=ix(256).map(x=>new Uint8Array(256));let pairCount=0,visits=0;
 for(let a=1;a<256;a++)for(let b=a+1;b<256;b++){
  const ok=+s.every((u,x)=>!(u^s[x^a]^s[x^b]^s[x^a^b]));good[a][b]=good[b][a]=ok;pairCount+=ok;
 }
 function ex(L,B,i){
  visits++;if(B.length===4)return true;
  for(let a=i;a<256;a++)if(!L.includes(a)&&B.every(z=>good[a][z]))
   if(ex([...L,...L.map(z=>z^a)],[...B,a],a+1))return true;
  return false;
 }
 ck(!ex([0],[],1),"outside completed MM by exact derivative relation");
 return {pairCount,visits};
}
function replay(G){
 const forms=[4408,3896,31454,25822],q=forms.map((z,i)=>quad(z,i===3?1:0));
 let F=q.map(dual).flat(),n=0;dual(F);ck(degree(F)===4,"degree-four starting fixture");
 const cert=noM(F),steps=[];
 function pair(i,j,target){
  const A=mask(q[i]),B=A^mask(q[j]);if(!G.has(B))G.set(B,forest(B));
  const L=G.get(B).path(A,target);
  for(const {to,T,u,v} of L){
   const seen=new Set();let moved=0;
   for(let a=0;a<64;a++)if(par[a&u]&&par[a&v]&&!seen.has(a)){
    const L=T.map(x=>x^a);for(const x of L){ck(!seen.has(x)&&par[x&u]&&par[x&v],"disjoint cosets of quadratic support");seen.add(x);q[i][x]^=1;q[j][x]^=1;}
    const F1=q.map(dual).flat();dual(F1);
    ck(F1.filter((x,k)=>x!==F[k]).length===16,"actual minimum-distance step");
    F=F1;n++;moved++;
   }
   ck(moved===2&&degree(q[i])===2&&degree(q[j])===2&&mask(q[i])===to&&mask(q[j])===(to^B),"replay reaches advertised polar form");
  }
  steps.push([i,j,target,L.length]);
 }
 let B=mask(q[0])^mask(q[1]);if(!G.has(B))G.set(B,forest(B));let H=G.get(B);
 if(ranks[B]===4&&H.root(mask(q[0]))!==H.root(mask(q[2]))){
  const aa=H.V.filter(x=>H.root(x)===H.root(mask(q[0]))),cc=H.V.filter(x=>H.root(x)===H.root(mask(q[2])));
  let z=null;
  for(const a of aa){const c=cc.find(c=>ranks[a^c]===6);if(c!==undefined){z=[a,c];break;}}
  ck(z,"escape rank-four component");
  pair(0,1,z[0]);pair(2,3,z[1]);
 }
 const A=q.map(mask);
 const i=0,j=ranks[B]===4&&H.root(A[0])!==H.root(A[2])?2:1;
 const K=ix(4).filter(t=>t!==i&&t!==j),D=A[i]^A[j];
 if(!G.has(D))G.set(D,forest(D));H=G.get(D);
 const dest=K.map(t=>A[t]).find(z=>H.root(z)===H.root(A[i]));ck(dest!==undefined,"matched target orientation");
 pair(i,j,dest);
 const R=q.map(mask),b=ix(4).filter(t=>R[t]!==R[0]);
 if(b.length){ck(b.length===2&&R[b[0]]===R[b[1]],"two repeated pairs");pair(b[0],b[1],R[0]);}
 ck(q.map(mask).every(z=>z===mask(q[0]))&&degree(F)===2,"global quadratic endpoint");
 return {...cert,bentSteps:n,steps};
}
function main(){
 ck(matches.length===15&&forms.length===13888,"exact alternating arithmetic sizes");
 for(let j=0;j<ranks.length;j++)ck(pencil(j,0)===(ranks[j]===6?1:0),"Pfaffian vs elimination");
 SP=spaces();ck(SP.length===1395,"all three-spaces");
 const B=[0,1,2,3].map(k=>ix(k).reduce((s,i)=>s^wedge(1<<(2*i),1<<(2*i+1)),0));
 const G=new Map(),label=[[1],[1],[1,7],[11,13]],size=[[13888],[6720],[3072,2880],[2880,2880]];
 const table=B.map((b,i)=>{
  const H=forest(b);G.set(b,H);
  ck(ranks[b]===2*i&&H.size.join()===size[i].join()&&H.types.join()===label[i].join(),"exact pencil components");
  return [ranks[b],H.count,H.size,H.types];
 });
 const f=G.get(513),a=1104,c=16423;
 ck(f.V.includes(a)&&f.V.includes(c)&&f.root(a)!==f.root(c)&&ranks[a^c]===6&&(a^c)===17527,"rank-four escape certificate");
 const out={table,example:replay(G),joins};
 console.log("PASS quadratic four-slice bent connectivity:",JSON.stringify(out));return out;
}
main();
