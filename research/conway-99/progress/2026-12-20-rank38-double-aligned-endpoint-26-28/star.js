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
   if(!m)continue;const t=(11-base[i]+F[k+a]+F[k+b]+F[k+c]+F[k+d]+F[k+e]+F[k+f])%7;m|=t;pair[off[i]+j]=pair[off[j]+i]=m;
 }}
 console.log('cache',s,n,Math.round(performance.now()-now));
}cache();
const capx=Int8Array.from(D.w,u=>u.includes(caps[0])?1:u.includes(caps[1])?2:0),tails=Array.from({length:n},(_,j)=>j).filter(j=>!capx[j]);
const tailNeighbors=new Array(n);
function capTails(i){if(!tailNeighbors[i]){let a=[];const a0=off[i];for(let j of tails)if(pair[a0+j]&8)a.push(j);tailNeighbors[i]=Uint16Array.from(a);}return tailNeighbors[i];}
const dim=4,order=2401,ip=x=>((x%7)+7)%7,num=(a,b,c,d)=>a+7*b+49*c+343*d;
const vec=Array.from({length:order},(_,i)=>[i%7,Math.floor(i/7)%7,Math.floor(i/49)%7,Math.floor(i/343)]),dot=new Uint8Array(order*order),norm=new Uint8Array(order),I=Array.from({length:order},(_,i)=>i);
for(let i of I){let [a,b,c,d]=vec[i];for(let j of I){const v=vec[j];dot[i*order+j]=(a*v[1]+b*v[0]+c*v[2]+d*v[3])%7;}norm[i]=dot[i*order+i];}
const U=[];for(let c=0;c<7;c++)for(let d=0;d<7;d++)if((c*c+d*d)%7===1)for(const sgn of [1,-1])U.push([c,d,ip(-sgn*d),ip(sgn*c)]);if(U.length!==16)throw Error('O2');
const maps=[];for(const [i,j,k,l]of U)for(let t=0;t<7;t++)for(let u=0;u<7;u++){let f=new Uint16Array(order);for(let v of I){let [a,b,c,d]=vec[v],y=ip(i*c+k*d),z=ip(j*c+l*d);f[v]=num(a,ip(b-t*y-u*z-4*a*(t*t+u*u)),ip(y+a*t),ip(z+a*u));}maps.push(f);}
const charts=Array.from({length:7**5},()=>[]),seenX=new Uint8Array(order);let nc=0;
for(let X of I){if(seenX[X])continue;for(let f of maps)seenX[f[X]]=1;let stab=maps.filter(f=>f[X]===X),seenZ=new Uint8Array(order);for(let Z of I){if(seenZ[Z])continue;for(let f of stab)seenZ[f[Z]]=1;
 let slot=((((X%7*7+norm[X])*7+Z%7)*7+norm[Z])*7+dot[X*order+Z]);charts[slot].push({X,Z,head:null,nx:null});nc++;}}
const op=Uint8Array.from(D.old_extra);console.log('modelA4',s,n,nc,D.classes.length,D.capmin);
function tables(ch){if(ch.head)return;const head=new Int16Array(order),next=new Int16Array(order);head.fill(-1);next.fill(-1);for(let j of I){let slot=(((j%7*7+norm[j])*7+dot[ch.X*order+j])*7+dot[ch.Z*order+j]);next[j]=head[slot];head[slot]=j;}
ch.head=head;ch.nx=next;}
function run(x,z,cap=0){const raw=pair[off[x]+z],g=raw&7;if(!(raw&8))return 0;
 const chs=charts[((((op[x]*7+nr[x])*7+op[z])*7+nr[z])*7+g)];if(!chs.length)return 0;
 const b=K.slice();for(const i of D.w[x])b[i]--;for(const i of D.w[z])b[i]--;if(b.some(a=>a<0))return 0;
 let badl=0,badh=0;for(let i=0;i<39;i++)if(!b[i]){if(i<32)badl|=1<<i;else badh|=1<<(i-32)}
 let sIx=new Int8Array(39);sIx.fill(-1);let count=0;for(let i=3+12*Math.floor((s-3)/12);i<15+12*Math.floor((s-3)/12);i++)if(i!==s&&b[i])sIx[i]=count++;
 if(count!==8)throw Error('slot count');const phys=[],back=[];for(let j of tails){if((ml[j]&badl)||(mh[j]&badh))continue;let u=pair[off[x]+j],v=pair[off[z]+j];if(!(u&8)||!(v&8)||sIx[parAll[j]]<0)continue;
 phys.push(j);back.push((((op[j]*7+nr[j])*7+(u&7))*7+(v&7)));}
 let answer=0;for(const ch of chs){tables(ch);let rows=[],coords=[],slots=[];for(let p=0;p<phys.length;p++){let j=phys[p];for(let v=ch.head[back[p]];v!==-1;v=ch.nx[v]){rows.push(j);slots.push(sIx[parAll[j]]);coords.push(v)}}let k=finish(x,z,cap,b,rows,coords,slots,ch.X,ch.Z);answer=Math.max(answer,k);if(answer>=3)return answer;}return answer;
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
// Positive control: transport one small marked 4-space frame for EVERY chart isometry.
const frame=[num(0,1,0,0),num(1,0,0,0),num(0,0,1,0),num(0,0,0,1),num(2,3,4,6)];
for (const f of maps){if(f[frame[0]]!==frame[0])throw Error('mark moved');for(const i of frame){if(f[i]%7!==i%7)throw Error('a changed');for(const j of frame)if(dot[i*order+j]!==dot[f[i]*order+f[j]])throw Error('dot changed');}}
if(nc!==16975)throw Error('pair chart coverage');
const [first=0,last=D.classes.length,allowLoose=0]=process.argv.slice(2).map(Number);
for(let h=first;h<last&&h<D.classes.length;h++){
 if(!(h%32)&&global.gc)global.gc();let [X,mult]=D.classes[h],x=idx.indexOf(X),tot=[0,0,0,0,0],done=0;
 const zs=Array.from({length:n},(_,i)=>i).filter(i=>capx[i]&&capx[i]!==capx[x]);
 for(let z of zs){const c=run(x,z);tot[c]++;done++;if(c===3&&!allowLoose)break}
 console.log('XCAP',h,X,mult,nr[x],done,zs.length,tot.join('/'),Math.round(performance.now()-now));
 if(!allowLoose&&(done!==zs.length||tot[3]!==0||tot[4]!==0))throw Error('This cap is NOT excluded')
}
