'use strict';
const assert=require('node:assert/strict');
const U=Array.from({length:8},(_,i)=>i), col=[53,77,83,106,154,166,169,212];
const row=U.map(i=>U.reduce((t,j)=>t|((col[j]>>i&1)<<j),0));
const pc=m=>{let t=0;while(m){m&=m-1;t++;}return t;};
function perm(a){return a.length?a.flatMap(v=>perm(a.filter(x=>x!==v)).map(p=>[v,...p])):[[]];}
const img=(m,p)=>p.reduce((a,j,i)=>a+((m>>i&1)<<j),0);
let maps=[];for(const p of perm(U))for(let flip=0;flip<2;flip++){
 const loc=flip?row:col,h=col.map(x=>loc.indexOf(img(x,p)));if(h.includes(-1))continue;
 maps.push(U.map(i=>p[i]+(flip?8:0)).concat(U.map(i=>h[i]+(flip?0:8))));
}
assert.equal(maps.length,16);
let own=[];for(let p=0;p<256;p++)if(!(p&1)&&pc(p)===4)for(let n=0;n<256;n++)if(pc(n)===4){
 let e=U.reduce((s,i)=>s+(p>>i&1)*pc(row[i]&(255^n)),0);if(e>=11&&e<=12)own.push(p+256*n);
}
assert.deepEqual(own,[25434,57690,19350,20118,34730,7860,20148,19410,25554]);
const ds=new Set();let types=[],seen=new Set(),np=0;
function key(v){
 let best=null; for(const p of maps)for(const sw of [0,1]){
  let im=[];v.forEach((t,i)=>im[p[i]]=Math.sign(t)*(sw?5-Math.abs(t):Math.abs(t)));
  const f={};im=im.map(t=>{let a=Math.abs(t);if(!(a in f))f[a]=Math.sign(t);return 3+t*f[a];});
  let s=im.join('');if(best===null||best>s)best=s;
 }return best;
}
for(let i=0;i<own.length;i++)for(let j=0;j<i;j++){
 const a=own[i],b=own[j];ds.add(a^b);if(pc(a^b)!==8)continue;np++;
 let v=Array.from({length:16},(_,t)=>{let c=a>>t&1,d=b>>t&1;return (c===d?2:3)*(c?1:-1);});
 let k=key(v);if(!seen.has(k)){seen.add(k);types.push({v});}
}
assert.deepEqual([ds.size,np,types.length],[36,12,4]);
console.log('root masks / distinct XORs / distance8 pairs / prototype roots',own.length,ds.size,np,types.length);

const C4s=Array.from({length:16},(_,i)=>Array.from({length:4},(_,j)=>i>>j&1?-1:1)),C4h=C4s.filter((_,i)=>!(i&1)),bit=Array.from({length:36},(_,i)=>1n<<BigInt(i));
const stC=[0,0,0,0,0,0];let examples=[],reason={};
function form(t,idx,fl=0,ord=0){return t.v.map((v,x)=>{const r=[0,0,0,0];r[idx]=x<8?1:-1;r[ord?(5-Math.abs(v)):Math.abs(v)]=Math.sign(v);return r.map((u,i)=>u*C4s[fl][i]);});}
function parent36(a,b,si,ord){
 const v=[...form(a,0),...form(b,1,si,ord),...[[-1,-1],[-1,1],[1,-1],[1,1]].map(([u,v])=>[0,0,u,v])];
 let im=v.map((q,x)=>v.flatMap((r,y)=>x>>4===y>>4&&x<32&&y<32&&((x&8)!==(y&8))&&((x&8?col:row)[x&7]>>(y&7)&1)?[y]:[]));let raw=im.map(l=>l.reduce((a,y)=>a|bit[y],0n));
 const layer=v.map((z,x)=>z.map((w,i)=>w?i:-1).filter(i=>i>=0));
 const vv=C4h.map(s=>v.map(y=>y.reduce((n,u,j)=>n+u*s[j],0)/2));
 const neigh=v.map((q,x)=>v.flatMap((r,y)=>x!==y&&(x>=32||y>=32||x>>4!==y>>4)&&layer[x].some(i=>r[i]===-q[i])?[y]:[]));
 const compatible=(x,y,knownM,mask)=>{
  let adj=Boolean(mask&bit[y]),cm=mask&knownM;if(cm)cm&=cm-1n;if(adj&&cm||cm&&(cm&(cm-1n)))return false;return true;
 }
 const cx=(z,x)=>{for(let i=0;i<z.length;i++)for(let j=0;j<i;j++){
   const y=z[i],u=z[j];if(im[x].includes(y)&&im[x].includes(u))continue;let cm=raw[y]&raw[u];
   if(raw[y]&bit[u]&&cm||cm&&(cm&(cm-1n)))return false;
  }return true;};
 const star=(x,extra,out)=>{
  const ns=[...im[x],...extra],total=z=>ns.reduce((m,y)=>m+z[y],0), m=ns.reduce((m,y)=>m|bit[y],0n);
  if(v[x].some((u,i)=>ns.reduce((s,y)=>s+v[y][i],0)!==-4*u))return;
  if([0,1].some(i=>!v[x][i]&&ns.filter(y=>v[y][i]>0).length>2))return;
  if(vv.some(w=>w[x]===0&&(ns.filter(y=>w[y]>0).length>3||ns.filter(y=>w[y]<0).length>3)))return;
  if(!cx(ns,x))return;for(let y=0;y<36;y++)if(x!==y&&!compatible(x,y,raw[y],m))return;
  const h2=[0,1].map(i=>!v[x][i]&&ns.filter(y=>v[y][i]>0).length===2);
  const hs=[0,1].map(i=>h2[i]?[1,-1].map(s=>ns.filter(y=>v[y][i]===s).sort((a,b)=>a-b).join(',')):[]);
  const h3=vv.reduce((k,w,i)=>k|(!w[x]&&ns.filter(y=>w[y]>0).length===3?(1<<i):0),0);
  out.push({m,h2,hs,h3});
 }
 let ds=[];for(let x=0;x<36;x++){
  let tar=neigh[x].filter(y=>x>=32||y>=32||compatible(x,y,raw[y],raw[x]|bit[y]));
  if(x>=32)tar=tar.filter(y=>y>=32||ds[y].some(d=>d.m&bit[x]));
  const s=v[x].findIndex((v,i)=>i>=2&&v), sign=v[x][s], need=-4*sign-im[x].reduce((m,y)=>m+v[y][s],0),res=[];
  let lo=Array(tar.length+1).fill(0),hi=lo.slice();
  for(let i=tar.length-1;i>=0;i--){let t=v[tar[i]][s];lo[i]=lo[i+1]+Math.min(t,0);hi[i]=hi[i+1]+Math.max(t,0);}
  const rec=(j,t,z)=>{if(need-t<lo[j]||need-t>hi[j])return;if(j===tar.length){star(x,z,res);return;}rec(j+1,t,z);if(z.length<14-im[x].length)rec(j+1,t+v[tar[j]][s],[...z,tar[j]]);};
  rec(0,0,[]);if(!res.length){let k=x<16?'core0':x<32?'core1':'Y';reason[k]=(reason[k]||0)+1;return;}ds.push(res);
 }
 stC[1]++;
 const comp=(x,y,s,t)=>{
  const adj=Boolean(s.m&bit[y]);if(adj!==Boolean(t.m&bit[x])||!compatible(x,y,t.m,s.m))return false;
  for(let i=0;i<2;i++)if(s.h2[i]&&t.h2[i]&&(adj||s.hs[i][0]===t.hs[i][0]||s.hs[i][1]===t.hs[i][1]))return false;
  if(s.h3&t.h3)return false;return true;
 };
 const ac=ds=>{let ch=true;while(ch){ch=false;for(let x=0;x<36;x++)for(let y=0;y<x;y++){
  const aa=ds[x].filter(s=>ds[y].some(t=>comp(x,y,s,t)));if(!aa.length)return false;if(aa.length<ds[x].length){ds[x]=aa;ch=true;}
  const bb=ds[y].filter(t=>aa.some(s=>comp(x,y,s,t)));if(!bb.length)return false;if(bb.length<ds[y].length){ds[y]=bb;ch=true;}
 }}return true;};
 if(!ac(ds))return;stC[2]++;

}
for(const a of types)for(const b of types)for(const si of [0,4,8,12])for(let ord=0;ord<2;ord++){stC[0]++;parent36(a,b,si,ord);}
console.log('C COMMON PHYSICAL 36 ALL',stC, 'reason',reason,'examples',examples.slice(0,12));

assert.deepEqual(stC.slice(0,3),[128,112,0]);console.log('PASS no physical C four-axis cube');