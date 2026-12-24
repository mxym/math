const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const Bm=[[7,11,21,26]];const seq=n=>Array.from({length:n},(_,j)=>j);const pop=v=>{let n=0;for(;v;v&=v-1)++n;return n};
const pc=Uint8Array.from({length:512},(_,i)=>pop(i));const tr=(r,n)=>seq(n).map(j=>r.reduce((m,v,i)=>m+((v>>j&1)<<i),0));
function permutations(n){const rec=a=>a.length?a.flatMap(i=>rec(a.filter(u=>u!==i)).map(z=>[i,...z])):[[]];return rec(seq(n));}
function margins(a,b){let out=[];function f(i,t,x){if(i===a.length){if(t.every(k=>!k))out.push(x);return}
 for(let m=0;m<(1<<b.length);m++)if(pc[m]===a[i]){const y=t.map((z,j)=>z-(m>>j&1));if(y.every(v=>v>=0&&v<=a.length-i-1))f(i+1,y,x.concat(m));}
 }f(0,b,[]);return out;}
const R=Bm[0],RT=tr(R,5),d=R.map(m=>4-pc[m]),e=RT.map(m=>4-pc[m]),SS=margins(d,d),LL=margins(e,e);
const s9=(S,L)=>S.concat(L.map(m=>m<<4));const T9=R.map(m=>m<<4).concat(RT);let links=[];
function inv9(Q){return tr(Q,9)}
for(const s of SS)for(const l of LL){const t=s9(s,l),v=inv9(t),G=T9.map((m,i)=>m+(t[i]<<9)).concat(T9.map((m,i)=>(m<<9)+v[i]));let ok=true;
 for(let i=0;i<18&&ok;i++)for(let j=0;j<i;j++)if(pop(G[i]&G[j])>2-(G[i]>>j&1)){ok=false;break}
 if(ok)links.push(t);}
function asKey(t){return t.map((m,i)=>String.fromCharCode(33+(i<4?m:m>>>4))).join("")}
links.sort((a,b)=>asKey(a)<asKey(b)?-1:asKey(a)>asKey(b)?1:0);assert.equal(links.length,352);
const dic=new Map(links.map((s,i)=>[asKey(s),i])),inverse=links.map(s=>dic.get(asKey(inv9(s))));
const lab=[];for(const p of permutations(4))for(const v of permutations(5))if(p.every((j,i)=>v.reduce((m,k,t)=>m+((R[j]>>k&1)<<t),0)===R[i]))lab.push(p.concat(v.map(i=>i+4)));assert.equal(lab.length,2)
const maps=links.map(t=>lab.map(la=>lab.map(lb=>dic.get(asKey(la.map(i=>lb.reduce((m,v,k)=>m+((t[i]>>v&1)<<k),0)))))));
const orb=links.map((v,i)=>Math.min(...maps[i].flat(),...maps[inverse[i]].flat()));const NP=links.length;
const bitc=links.map(t=>seq(9).flatMap((j)=>seq(j).map(i=>pc[t[i]&t[j]])));
const bound=seq(9).flatMap(j=>seq(j).map(i=>2-(T9[i]>>j&1)-pc[T9[i]&T9[j]]));
const compat=bitc.map(r=>Uint8Array.from(bitc,v=>r.every((q,j)=>q+v[j]<=bound[j])));
const pi=permutations(3);
function key3(a,b,c){const t=[[0,a,b],[inverse[a],0,c],[inverse[b],inverse[c],0]];let best=1e12;for(const [i,j,k]of pi)for(let x=0;x<2;x++)for(let y=0;y<2;y++)for(let z=0;z<2;z++){
 let s=maps[t[i][j]][x][y];if(s>Math.floor(best/NP/NP))continue;
 best=Math.min(best,((s*NP+maps[t[i][k]][x][z])*NP+maps[t[j][k]][y][z]));}return best;}
function between(A,B,C){for(let i=4;i<9;i++)for(let j=4;j<9;j++)if((A[i]>>j&1)&&pc[B[i]&C[j]]>1)return false;return true}
function make27(a,b,c){const L=links,V=inverse;return T9.map((v,i)=>v+512*L[a][i]+262144*L[b][i]).concat(T9.map((v,i)=>L[V[a]][i]+512*v+262144*L[c][i]),T9.map((v,i)=>L[V[b]][i]+512*L[V[c]][i]+262144*v));}
function enumerate(fn){let h=0,labTotal=0,total=0;
 for(let a=0;a<NP;a++)if(a===orb[a])for(let b=0;b<NP;b++)if(orb[b]>=a&&compat[a][b])for(let c=0;c<NP;c++){
  if(orb[c]<a||!compat[inverse[a]][c]||!compat[inverse[b]][inverse[c]])continue;
  if(!between(links[a],links[b],links[c])||!between(links[b],links[a],links[inverse[c]])||!between(links[c],links[inverse[a]],links[inverse[b]]))continue;
  ++h;const id=((a*NP+b)*NP+c);if(key3(a,b,c)!==id)continue;++total;fn?.(id,make27(a,b,c));}
 console.log("raw canonical-first link gauges",h,"full S3 x C2^3 orbits",total);assert.equal(total,8527);}

function idOf(G){const f=(i,j)=>dic.get(asKey(seq(9).map(k=>(G[9*i+k]>>>(9*j))&511)));const a=f(0,1),b=f(0,2),c=f(1,2);assert.deepEqual(make27(a,b,c),G);return (a*NP+b)*NP+c;}
module.exports={enumerate,idOf};
