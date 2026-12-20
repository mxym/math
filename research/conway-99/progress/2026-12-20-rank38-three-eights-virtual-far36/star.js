'use strict';
const fs=require('node:fs'),D=JSON.parse(fs.readFileSync(0,'utf8'));
const s=D.s,K=D.K,idx=D.idx,n=idx.length,caps=D.caps,parAll=D.w.map(w=>w.find(q=>q!==s&&Math.floor((q-3)/12)===Math.floor((s-3)/12)));
const flat=(a,T)=>T.from(a.flat()),w=flat(D.w,Uint8Array),F=flat(D.Y,Uint8Array),nr=Uint8Array.from(D.nr),base=Uint8Array.from(D.base);
const [ml,mh]=D.mask.map(v=>Uint32Array.from(v)),[sl,sh]=D.sat.map(v=>Uint32Array.from(v)),[kl,kh]=D.one.map(v=>v[0]);
const sls=s<32?(1<<s):0,shs=s>=32?(1<<(s-32)):0,lo=Uint32Array.from(ml,a=>a^sls),hi=Uint32Array.from(mh,a=>a^shs);
const Z=D.forms.map(d=>[Int32Array.from(d.z0),Int32Array.from(d.z1),flat(d.f,Int32Array),Int32Array.from(d.q),d.eps]);
const N7=x=>((x%7)+7)%7;const sqn=[0,1,4,2,2,4,1],sip=[0,1,4,5,2,3,6],sq=[1,1,1,0,1,0,0], roots=Array.from({length:7},(_,i)=>sqn.map((a,j)=>a===i?j:-1).filter(v=>v!==-1));
const pair=new Uint8Array(n*n),off=Array.from({length:n},(_,i)=>n*i); // low 3: 4-old dot, 8 and 16 = possible nonedge/edge
D.forms=[];D.Y=[];D.mask=[];D.sat=[];if(global.gc)global.gc();const now=performance.now();function cache(){
 for(let i=0;i<n;i++){for(let j=0;j<i;j++){
   let l=lo[i]&lo[j],h=hi[i]&hi[j],m=8;
   if((l&kl)||(h&kh)||(l&&h)||(l&(l-1))||(h&(h-1)))continue;
   if(!l&&!h&&!((ml[j]&sl[i])||(mh[j]&sh[i])||(ml[i]&sl[j])||(mh[i]&sh[j])))m|=16;
   const j6=6*j,a=w[j6],b=w[j6+1],c=w[j6+2],d=w[j6+3],e=w[j6+4],f=w[j6+5],k=i*39;
   for(const [z0,z1,F0,Q,ep] of Z){const z=F0[k+a]+F0[k+b]+F0[k+c]+F0[k+d]+F0[k+e]+F0[k+f],pr=Q[i]*Q[j];if(m&8){const ll=z0[i]+z,dist=Math.max(0,ll,-ll-ep);if(dist*dist>pr)m&=~8}if(m&16){const ll=z1[i]+z,dist=Math.max(0,ll,-ll-ep);if(dist*dist>pr)m&=~16}if(!m)break}
   if(!m)continue;const t=(11-base[i]+F[k+a]+F[k+b]+F[k+c]+F[k+d]+F[k+e]+F[k+f]-D.k3[i]*D.om[j]+343)%7;m|=t;pair[off[i]+j]=pair[off[j]+i]=m;
 }}
 console.log('cache',s,n,Math.round(performance.now()-now));
}cache();
const capx=Int8Array.from(D.w,u=>u.includes(caps[0])?1:u.includes(caps[1])?2:0),tails=Array.from({length:n},(_,j)=>j).filter(j=>!capx[j]);
const tailNeighbors=new Array(n);
function capTails(i){if(!tailNeighbors[i]){let a=[];const a0=off[i];for(let j of tails)if(pair[a0+j]&8)a.push(j);tailNeighbors[i]=Uint16Array.from(a);}return tailNeighbors[i];}

const mv=D.mu.map(a=>a[0]+7*a[1]+49*a[2]),vec=Array.from({length:343},(_,i)=>[i%7,Math.floor(i/7)%7,Math.floor(i/49)]),dp=new Uint8Array(343**2),cr=new Uint16Array(343**2),iv=[0,1,4,5,2,3,6];function v3(a,b,c){return N7(a)+7*N7(b)+49*N7(c)}
for(let i=0;i<343;i++){let x=vec[i];for(let j=0;j<343;j++){let y=vec[j];dp[i*343+j]=(x[0]*y[0]+x[1]*y[1]+x[2]*y[2])%7;cr[i*343+j]=v3(x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])}}

function coords(ua,ub,uc){
 let n1=cr[343*ub+uc],n2=cr[343*uc+ua],n3=cr[343*ua+ub],det=dp[n3*343+uc];if(!det)return null;
 const id=iv[det],ht=new Uint16Array(343);
 for(let t=0;t<343;t++)ht[t]=v3(dp[343*n1+t]*id,dp[343*n2+t]*id,dp[343*n3+t]*id);
 return ht;
}
const CW=new Map();function cc(u,v){let k=343*u+v;if(CW.has(k))return CW.get(k);let B=null,r=2;
 for(let e of [1,7,49]){B=coords(u,v,e);if(B)break}
 if(!B){r=1;for(let e of [1,7,49]){for(let f of [1,7,49]){B=coords(u,e,f);if(B)break}if(B)break}}
 if(!B)throw Error('first zero mark in small12 chart');
 let z=[r,B];CW.set(k,z);return z
}
function run(x,z){
 const raw=pair[off[x]+z],g=raw&7;if(!(raw&8))return 0;
 const b=K.slice();for(const i of D.w[x])b[i]--;for(const i of D.w[z])b[i]--;if(b.some(a=>a<0))return 0;
 let badl=0,badh=0;for(let i=0;i<39;i++)if(!b[i]){if(i<32)badl|=1<<i;else badh|=1<<(i-32)}
 let sIx=new Int8Array(39);sIx.fill(-1);let count=0;for(let i=3+12*Math.floor((s-3)/12);i<15+12*Math.floor((s-3)/12);i++)if(i!==s&&b[i])sIx[i]=count++;
 if(count!==8)throw Error('slot');const [r,B]=cc(mv[x],mv[z]),l=B[mv[z]]%7;
 let b1=4*nr[x]%7, b2=r===1?N7(g-l*b1):4*g%7;if(r===1&&2*l*b2%7!==nr[z])return 0;
 let physical=[],ct=new Int16Array(39);
 for(let j of capTails(x)){if((ml[j]&badl)||(mh[j]&badh))continue;let a=pair[off[x]+j],v=pair[off[z]+j];if(!(a&8)||!(v&8)||sIx[parAll[j]]<0)continue;
 physical.push([j,B[mv[j]],a&7,v&7,sIx[parAll[j]]]);for(let k of D.w[j])ct[k]++}
 if(b.some((t,k)=>ct[k]<t))return 1;
 let high=0;for(let rr=0;rr<(r===1?7:1);rr++){
  let dx=r===2?v3(b1,b2,0):v3(b1,0,0),dz=r===2?v3(b2,4*nr[z],0):v3(b2,rr%7,rr/7|0);
  let rows=[],cs=[],ds=[],slots=[];
  for(let t of physical){let [j,c,nx,nz,slot]=t,cv=vec[c],a=N7(nx-dp[dx*343+c]),bb=N7(nz-dp[dz*343+c]),h=4*nr[j]-cv[0]*a;
   if(r===2){let h2=h-cv[1]*bb;
    if(cv[2]){rows.push(j);cs.push(c);ds.push(v3(a,bb,h2*iv[cv[2]]));slots.push(slot)}
    else if(!N7(h2)){rows.push(j);cs.push(c);ds.push(v3(a,bb,0));slots.push(slot)}
   }else if(l*a%7===bb){
     if(cv[2]){for(let k=0;k<7;k++){rows.push(j);cs.push(c);ds.push(v3(a,k,(h-cv[1]*k)*iv[cv[2]]));slots.push(slot)}}
     else if(cv[1]){let b0=N7(h*iv[cv[1]]);rows.push(j);cs.push(c);ds.push(v3(a,b0,0));slots.push(slot)}
     else if(!N7(h)){for(let k=0;k<7;k++){rows.push(j);cs.push(c);ds.push(a+7*k);slots.push(slot)}}
   }
  }
  let v=finish(x,z,0,b,rows,cs,ds,slots);high=Math.max(high,v);if(v>=3)return v;
 }
 return high
}
function finish(x,z,cap,b,rows,cs,ds,slots){
 const c=rows.length;if(c<8)return 1;
 const nt=new Int32Array(8),cnt=new Int32Array(39);for(let a=0;a<c;a++){nt[slots[a]]++;for(const i of D.w[rows[a]])cnt[i]++}
 if(nt.some(q=>q===0)||b.some((q,i)=>q>cnt[i]))return 1;
 const vv=Int8Array.from(b),picked=[],sr=Int32Array.from(rows,j=>off[j]);
 let nodes=0;function link(i,j){let q=pair[sr[i]+rows[j]];if(!q)return 0;const e=(14+(q&7)-dp[cs[i]*343+ds[j]]-dp[cs[j]*343+ds[i]])%7;return e===0&&(q&8)?1:e===1&&(q&16)?2:0}
 function add(a,v){const j=6*rows[a];vv[w[j]]+=v;vv[w[j+1]]+=v;vv[w[j+2]]+=v;vv[w[j+3]]+=v;vv[w[j+4]]+=v;vv[w[j+5]]+=v}
 function fits(a){let j=6*rows[a];return vv[w[j]]&&vv[w[j+1]]&&vv[w[j+2]]&&vv[w[j+3]]&&vv[w[j+4]]&&vv[w[j+5]]}
 function rec(av,mask,dep){
  nodes++;if(cap&&nodes>cap)return -1;if(dep===4){if(vv.some(y=>y))throw Error('bq');console.log('TR6STAR',JSON.stringify([D.w[x],D.w[z],...picked.map(i=>D.w[rows[i]])]));return 1}
  let mustl=0,musth=0;if(dep>=2){for(let k=3;k<39;k++)if(k!==s&&vv[k]===4-dep){if(k<32)mustl|=1<<k;else musth|=1<<(k-32)}}
  const counts=new Int32Array(8);for(const i of av)counts[slots[i]]++;
  let slot=-1,cm=1e5;for(let j=0;j<8;j++)if(mask&(1<<j)){if(!counts[j])return 0;if(counts[j]<cm){cm=counts[j];slot=j}}
  for(const a of av)if(slots[a]===slot){
   const al=mustl&~lo[rows[a]],ah=musth&~hi[rows[a]];add(a,-1);const n1=[],d1=[];for(const j of av)if(slots[j]!==slot&&fits(j)){const l=link(a,j);if(l===1)n1.push(j);else if(l===2&&(al&~lo[rows[j]])===0&&(ah&~hi[rows[j]])===0)d1.push(j)}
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


let Fst=D.classes.map(a=>idx.indexOf(a[0])),ports=Array.from({length:n},(_,i)=>i).filter(i=>capx[i]&&D.w[i].includes(caps.find(z=>z!==D.capmin)));let gates=[0,0,0,0,0],cnt=0;const T0=performance.now();
console.log('TR6BEGIN',s,D.capmin,Fst.length,ports.length);const arg=process.argv.slice(2).map(Number),first=arg[0]||0,end=arg[1]||Fst.length,lim=arg[2]||1e9;
const receipt=[];for(let i=first;i<Math.min(end,Fst.length);i++){let gg=[0,0,0,0,0];for(let j=0;j<ports.length;j++){let a=run(Fst[i],ports[j]);gates[a]++;gg[a]++;cnt++;if(a===3||cnt===lim){console.log('TR6END',cnt,gates,Math.round(performance.now()-T0));process.exit(0)}}receipt.push([i,...D.classes[i],ports.length,gg]);if(i%25===0)console.log('TR6CAP',i,gg,Math.round(performance.now()-T0))}

console.log('V4DONE',D.s,D.capmin,Fst.length,ports.length,cnt,gates.join('/'));
