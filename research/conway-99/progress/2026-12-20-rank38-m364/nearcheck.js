'use strict';
const fs=require('node:fs'),D=JSON.parse(fs.readFileSync(0,'utf8'));
const s=D.s,K=D.K,idx=D.idx,n=idx.length,caps=D.caps,parAll=D.w.map(w=>w.find(q=>q!==s&&Math.floor((q-3)/12)===Math.floor((s-3)/12)));
const flat=(a,T)=>T.from(a.flat()),w=flat(D.w,Uint8Array),F=flat(D.Y,Uint8Array),nr=Uint8Array.from(D.nr),base=Uint8Array.from(D.base);
const [ml,mh]=D.mask.map(v=>Uint32Array.from(v)),[sl,sh]=D.sat.map(v=>Uint32Array.from(v)),[kl,kh]=D.one.map(v=>v[0]);
const sls=s<32?(1<<s):0,shs=s>=32?(1<<(s-32)):0,lo=Uint32Array.from(ml,a=>a^sls),hi=Uint32Array.from(mh,a=>a^shs);
const Z=D.forms.map(d=>[Int32Array.from(d.z0),Int32Array.from(d.z1),flat(d.f,Int32Array),Int32Array.from(d.q),d.eps]);
const N7=x=>((x%7)+7)%7;const sqn=[0,1,4,2,2,4,1],sip=[0,1,4,5,2,3,6],sq=[1,1,1,0,1,0,0], roots=Array.from({length:7},(_,i)=>sqn.map((a,j)=>a===i?j:-1).filter(v=>v!==-1));
const pair=new Uint8Array(n*n),off=Array.from({length:n},(_,i)=>n*i); // low 3: 4-old dot, 8 and 16 = possible nonedge/edge
const now=performance.now();function cache(){
 for(let i=0;i<n;i++){for(let j=0;j<i;j++){
   let l=lo[i]&lo[j],h=hi[i]&hi[j],m=8;
   if((l&kl)||(h&kh)||(l&&h)||(l&(l-1))||(h&(h-1)))continue;
   if(!l&&!h&&!((ml[j]&sl[i])||(mh[j]&sh[i])||(ml[i]&sl[j])||(mh[i]&sh[j])))m|=16;
   const j6=6*j,a=w[j6],b=w[j6+1],c=w[j6+2],d=w[j6+3],e=w[j6+4],f=w[j6+5],k=i*39;
   for(const [z0,z1,F0,Q,ep] of Z){const z=F0[k+a]+F0[k+b]+F0[k+c]+F0[k+d]+F0[k+e]+F0[k+f],pr=Q[i]*Q[j];if(m&8){const ll=z0[i]+z,dist=Math.max(0,ll,-ll-ep);if(dist*dist>pr)m&=~8}if(m&16){const ll=z1[i]+z,dist=Math.max(0,ll,-ll-ep);if(dist*dist>pr)m&=~16}if(!m)break}
   if(!m)continue;const t=(11-base[i]+F[k+a]+F[k+b]+F[k+c]+F[k+d]+F[k+e]+F[k+f])%7;m|=t;pair[off[i]+j]=pair[off[j]+i]=m;
 }}
 console.log('cache',s,n,Math.round(performance.now()-now));
}cache();
const closed=!!D.transversal,capx=Int8Array.from(D.w,u=>closed?Number(u.includes(D.capmin)):u.includes(caps[0])?1:u.includes(caps[1])?2:0),tails=Array.from({length:n},(_,j)=>j).filter(j=>closed||!capx[j]);
const dim=38-D.rank,dD=D.diag,sz=7**dim,xy=Array.from({length:sz},(_,i)=>{let c=[],t=i;for(let j=0;j<dim;j++){c.push(t%7);t=(t/7)|0}return c}), dot=new Uint8Array(sz*sz),norm=new Uint8Array(sz);
for(let a=0;a<sz;a++)for(let b=0;b<sz;b++){let v=0;for(let j=0;j<dim;j++)v+=xy[a][j]*xy[b][j]*(j===dim-1?dD:1);dot[a*sz+b]=v%7;if(a===b)norm[a]=v%7}
const arity=D.oldarity??(36-D.rank),nkey=7**arity,oldb=D.oldpair,addEnc=(a,b,k)=>xy[a].reduceRight((acc,q,j)=>7*acc+(q+k*xy[b][j])%7,0);
function span(gs){let set=new Set([0]);for(const g of gs){const zz=new Set();for(const u of set)for(let k=0;k<7;k++)zz.add(addEnc(u,g,k));set=zz}return set}
function orbits(Q,sp){let outside=false,list=[];for(const v of Q)if(sp.has(v))list.push(v);else if(!outside){outside=true;list.push(v)}return list}
let OF=[[]];for(let h=0;h<arity;h++){
 let next=[];for(const f of OF){
  const sp=span(f),vs=[];for(let v=0;v<sz;v++)if(!norm[v]&&f.every(u=>!dot[u*sz+v]))vs.push(v);
  for(const v of orbits(vs,sp))next.push(f.concat(v))
 }OF=next
}
const BK=OF.map(f=>Uint8Array.from({length:sz},(_,v)=>f.reduceRight((a,u)=>7*a+dot[u*sz+v],0)));
const possible=BK.map(K=>new Set(K)),SP=OF.map(f=>span(f)),zmap=new Map();
if(OF.length!==(arity===0?1:arity===1?2:dD===1?10:9))throw Error('bad old-frame classification');
function table(O,m,b,g,n,l){
 const key=((((O*7+m)*nkey+b)*7+g)*7+n)*nkey+l;if(zmap.has(key))return zmap.get(key);
 const zb=BK[O],xs=[];for(let i=0;i<sz;i++)if(norm[i]===m&&zb[i]===b)xs.push(i);
 const states=[];for(const px of orbits(xs,SP[O])){const sp2=span(OF[O].concat(px)),zs=[];for(let i=0;i<sz;i++)if(norm[i]===n&&zb[i]===l&&dot[sz*px+i]===g)zs.push(i);
  for(const pz of orbits(zs,sp2)){
   const tt=Object.create(null);for(let i=0;i<sz;i++){const k=(((norm[i]*nkey+zb[i])*7+dot[sz*px+i])*7+dot[sz*pz+i]);(tt[k]??=[]).push(i)}states.push(tt)
  }
 }
 zmap.set(key,states);return states
}
let lastX=-1;
function run(x,z,cap=0){
 if(arity===2&&x!==lastX){lastX=x;zmap.clear()}
 const raw=pair[off[x]+z],g=N7((raw&7)-Number(closed));if(!(raw&(closed?16:8)))return 0;let worst=0;
 for(let O=0;O<OF.length;O++){if(!possible[O].has(oldb[x])||!possible[O].has(oldb[z]))continue;
  const charts=table(O,nr[x],oldb[x],g,nr[z],oldb[z]);
  for(const tab of charts){const w=runframe(x,z,tab,cap);if(w===3||w===4)return w;worst=Math.max(worst,w)}
 }return worst
}
function runframe(x,z,tab,cap){
 const b=K.slice();for(const i of D.w[x])b[i]--;for(const i of D.w[z])b[i]--;if(b.some(a=>a<0))return 0;
 let badl=0,badh=0;for(let i=0;i<39;i++)if(!b[i]){if(i<32)badl|=1<<i;else badh|=1<<(i-32)}
 const rows=[],coords=[],slots=[],ms=[];
 let sIx=new Int8Array(39);sIx.fill(-1);let count=0;
 for(let i=3+12*Math.floor((s-3)/12);i<15+12*Math.floor((s-3)/12);i++)if(i!==s&&b[i])sIx[i]=count++;
 if(count!==8)throw Error('slot count');
 for(const j of tails){
  if((ml[j]&badl)||(mh[j]&badh))continue;
  const p=pair[off[x]+j],q=pair[off[z]+j];if(!(p&8)||!(q&8))continue;
  const a=p&7,bb=q&7,rr=nr[j],t=sIx[parAll[j]];if(t<0)continue;
  const options=tab[(((rr*nkey+oldb[j])*7+a)*7+bb)];if(!options)continue;for(const v of options){rows.push(j);coords.push(v);slots.push(t)}
 }
 const c=rows.length;if(c<8)return 1;
 const nt=new Int32Array(8),cnt=new Int32Array(39);for(let a=0;a<c;a++){nt[slots[a]]++;for(const i of D.w[rows[a]])cnt[i]++}
 if(nt.some(q=>q===0)||b.some((q,i)=>q>cnt[i]))return 1;
 const vv=Int8Array.from(b),picked=[],sr=Int32Array.from(rows,j=>off[j]),sc=Int32Array.from(coords,z=>z*sz);
 let nodes=0;function link(i,j){let q=pair[sr[i]+rows[j]];if(!q)return 0;const e=(7+(q&7)-dot[sc[i]+coords[j]])%7;return e===0&&(q&8)?1:e===1&&(q&16)?2:0}
 function add(a,v){const j=6*rows[a];vv[w[j]]+=v;vv[w[j+1]]+=v;vv[w[j+2]]+=v;vv[w[j+3]]+=v;vv[w[j+4]]+=v;vv[w[j+5]]+=v}
 function fits(a){let j=6*rows[a];return vv[w[j]]&&vv[w[j+1]]&&vv[w[j+2]]&&vv[w[j+3]]&&vv[w[j+4]]&&vv[w[j+5]]}
 function rec(av,mask,dep){
  nodes++;if(cap&&nodes>cap)return -1;if(dep===4){if(vv.some(y=>y))throw Error('bq');console.log('LOOSE49',idx[x],idx[z],picked.map(i=>idx[rows[i]]).join(','));return 1}
  const counts=new Int32Array(8);for(const i of av)counts[slots[i]]++;
  let slot=-1,cm=1e5;for(let j=0;j<8;j++)if(mask&(1<<j)){if(!counts[j])return 0;if(counts[j]<cm){cm=counts[j];slot=j}}
  for(const a of av)if(slots[a]===slot){
   add(a,-1);const n1=[],d1=[];for(const j of av)if(slots[j]!==slot&&fits(j)){const l=link(a,j);if(l===1)n1.push(j);else if(l===2)d1.push(j)}
   for(const b0 of d1){const sb=slots[b0];add(b0,-1);let mask1=mask^(1<<slot)^(1<<sb),n2=[],cov=0;
    for(const o of n1)if(slots[o]!==sb&&fits(o)&&link(b0,o)===1){n2.push(o);cov|=1<<slots[o]}
    if(cov===mask1){picked.push(a,b0);const r=rec(n2,mask1,dep+1);picked.pop();picked.pop();if(r)return r}
    add(b0,1)
   }add(a,1)
  }return 0
 }
 let ans=rec(Array.from({length:c},(_,i)=>i),255,0);
 return ans===-1?4:ans===1?3:2
}
const [first=0,last=D.classes.length,allowLoose=0]=process.argv.slice(2).map(Number);console.log("model",D.rank,dD,D.capmin,D.classes.length,D.classes.reduce((a,q)=>a+q[1],0));
for(let h=first;h<last&&h<D.classes.length;h++){
 let [X,mult]=D.classes[h],x=idx.indexOf(X),tot=[0,0,0,0,0],done=0;
 const zs=Array.from({length:n},(_,i)=>i).filter(i=>closed?!capx[i]:capx[i]&&capx[i]!==capx[x]);
 for(let z of zs){const c=run(x,z);tot[c]++;done++;if(c===3&&!allowLoose)break}
 console.log('XCAP',h,X,mult,nr[x],done,zs.length,tot.join('/'),Math.round(performance.now()-now));if(!allowLoose&&(done!==zs.length||tot[3]||tot[4]))throw Error('Unresolved cap representative')
}
