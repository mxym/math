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
const capx=Int8Array.from(D.w,u=>u.includes(caps[0])?1:u.includes(caps[1])?2:0),tails=Array.from({length:n},(_,j)=>j).filter(j=>!capx[j]);
const dim=38-D.rank,eps=[1,2,4].includes(D.disc)?1:3,order=7**dim;
const vvAll=Array.from({length:order},(_,i)=>Array.from({length:dim},(_,j)=>Math.floor(i/7**j)%7)),ds=Array(dim).fill(1);ds[dim-1]=eps;
const dot=new Uint8Array(order*order);for(let i=0;i<order;i++)for(let j=0;j<order;j++)dot[i*order+j]=vvAll[i].reduce((s,v,h)=>s+v*vvAll[j][h]*ds[h],0)%7;
const norm=vvAll.map((_,i)=>dot[i*order+i]),I=Array.from({length:order},(_,i)=>i);
const maps=[];function orth(cols){if(cols.length===dim){maps.push(Uint16Array.from(I,i=>{let t=0;for(let j=0;j<dim;j++)t+=7**j*(cols.reduce((a,v,h)=>a+vvAll[i][h]*vvAll[v][j],0)%7);return t}));return;}for(let v of I)if(norm[v]===ds[cols.length]&&cols.every(w=>dot[w*order+v]===0))orth(cols.concat([v]));}orth([]);
const represented=new Uint8Array(order*order),charts=Array.from({length:343},()=>[]);
for(let x of I)for(let z of I){if(represented[x*order+z])continue;for(let f of maps)represented[f[x]*order+f[z]]=1;
 let bank=Array.from({length:343},()=>[]);for(let y of I)bank[(dot[x*order+y]*7+dot[z*order+y])*7+norm[y]].push(y);
 charts[(norm[x]*7+norm[z])*7+dot[x*order+z]].push({x,z,bank});}
const el=Uint8Array.from(D.old_extra),proj=(x,y)=>dot[x*order+y];console.log('model',D.rank,D.disc,D.capmin,D.classes.length,D.classes.reduce((s,r)=>s+r[1],0));
function run(x,z,cap=0){
 const raw=pair[off[x]+z],g=raw&7;if(!(raw&8))return 0;
 const v=charts[(nr[x]*7+nr[z])*7+g];if(!v.length)return 0;
 const b=K.slice();for(const i of D.w[x])b[i]--;for(const i of D.w[z])b[i]--;if(b.some(a=>a<0))return 0;
 let badl=0,badh=0;for(let i=0;i<39;i++)if(!b[i]){if(i<32)badl|=1<<i;else badh|=1<<(i-32)}
 let sIx=new Int8Array(39);sIx.fill(-1);let count=0;
 for(let i=3+12*Math.floor((s-3)/12);i<15+12*Math.floor((s-3)/12);i++)if(i!==s&&b[i])sIx[i]=count++;
 if(count!==8)throw Error('slot count');
 const phys=[];for(const j of tails){
 if((ml[j]&badl)||(mh[j]&badh))continue;const p=pair[off[x]+j],q=pair[off[z]+j];if(!(p&8)||!(q&8))continue;const t=sIx[parAll[j]];if(t>=0)phys.push([j,t,(7*(p&7)+(q&7))*7+nr[j]]);}
 let answer=0;
 for(const ch of v){
  // When one old radical dependence is not one of the three global root stars,
  // it is an unknown isotropic vector in the residual space. Also allow it to vanish.
  let tags=D.rank===35?I.filter(t=>norm[t]===0&&proj(ch.x,t)===el[x]&&proj(ch.z,t)===el[z]):[0];
  const fix=maps.filter(f=>f[ch.x]===ch.x&&f[ch.z]===ch.z),seen=new Set();
  for(let t of tags){if(seen.has(t))continue;for(let f of fix)seen.add(f[t]);const rows=[],coords=[],slots=[];
   for(let [j,h,code]of phys)for(let y of ch.bank[code])if(D.rank!==35||proj(t,y)===el[j]){rows.push(j);slots.push(h);coords.push(y);}
   let test=finish(x,z,cap,b,rows,coords,slots,ch.x,ch.z);answer=Math.max(answer,test);if(answer>=3)return answer;}}
 return answer;
}
function finish(x,z,cap,b,rows,coords,slots,cx,cz){
 const c=rows.length;if(c<8)return 1;
 const nt=new Int32Array(8),cnt=new Int32Array(39);for(let a=0;a<c;a++){nt[slots[a]]++;for(const i of D.w[rows[a]])cnt[i]++}
 if(nt.some(q=>q===0)||b.some((q,i)=>q>cnt[i]))return 1;
 const vv=Int8Array.from(b),picked=[],sr=Int32Array.from(rows,j=>off[j]),sc=Uint32Array.from(coords,z=>z*order);
 let nodes=0;function link(i,j){let q=pair[sr[i]+rows[j]];if(!q)return 0;const e=(7+(q&7)-dot[sc[i]+coords[j]])%7;return e===0&&(q&8)?1:e===1&&(q&16)?2:0}
 function add(a,v){const j=6*rows[a];vv[w[j]]+=v;vv[w[j+1]]+=v;vv[w[j+2]]+=v;vv[w[j+3]]+=v;vv[w[j+4]]+=v;vv[w[j+5]]+=v}
 function fits(a){let j=6*rows[a];return vv[w[j]]&&vv[w[j+1]]&&vv[w[j+2]]&&vv[w[j+3]]&&vv[w[j+4]]&&vv[w[j+5]]}
 function rec(av,mask,dep){
  nodes++;if(cap&&nodes>cap)return -1;if(dep===4){if(vv.some(y=>y))throw Error('bq');const yy=[cx,cz,...picked.map(i=>coords[i])],u0=yy.find(t=>t);if(u0===undefined||!yy.some(t=>(vvAll[t][0]*vvAll[u0][1]-vvAll[t][1]*vvAll[u0][0])%7))return 0;for(let k=0;k<2;k++)if(yy.reduce((a,t)=>a+vvAll[t][k],0)%7)throw Error('full-star zero sum failed');console.log('LOOSE49',idx[x],idx[z],picked.map(i=>idx[rows[i]]).join(','));return 1}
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
const [first=0,last=D.classes.length,allowLoose=0]=process.argv.slice(2).map(Number);
for(let h=first;h<last&&h<D.classes.length;h++){
 let [X,mult]=D.classes[h],x=idx.indexOf(X),tot=[0,0,0,0,0],done=0;
 const zs=Array.from({length:n},(_,i)=>i).filter(i=>capx[i]&&capx[i]!==capx[x]);
 for(let z of zs){const c=run(x,z);tot[c]++;done++;if(c===3&&!allowLoose)break}
 console.log('XCAP',h,X,mult,nr[x],done,zs.length,tot.join('/'),Math.round(performance.now()-now));
 if(!allowLoose&&(done!==zs.length||tot[3]!==0||tot[4]!==0))throw Error('This cap is NOT excluded')
}
