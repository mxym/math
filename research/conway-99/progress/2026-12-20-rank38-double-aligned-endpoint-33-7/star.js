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
const order=16807,op=Uint8Array.from(D.old_extra),ip=x=>((x%7)+7)%7,gam=D.disc,
  num=(a,b,t,c,d)=>a+7*b+49*t+343*c+2401*d;
const I=Array.from({length:order},(_,j)=>j),vec=I.map(i=>[i%7,(i/7|0)%7,(i/49|0)%7,(i/343|0)%7,(i/2401|0)%7]);
function dp(x,y){let i=vec[x],j=vec[y];return (i[0]*j[3]+i[3]*j[0]+i[1]*j[4]+i[4]*j[1]+gam*i[2]*j[2])%7}
const norm=Uint8Array.from(I,i=>dp(i,i)),type=i=>(i%49)*7+norm[i], by=Array.from({length:343},()=>[]);for(let i of I)by[type(i)].push(i);
const maps=[];for(let sign of [-1,1])for(let l=0;l<7;l++)for(let m=0;m<7;m++)for(let f=0;f<7;f++){
 let g=new Uint16Array(order);for(let i of I){let [a,b,t,c,d]=vec[i],j=l*a+m*b,z=gam*(sign*t+4*j);g[i]=num(a,b,ip(sign*t+j),ip(c-z*l+f*b),ip(d-z*m-f*a));}
 const frame=[1,7,49,343,2401,11535];for(let i of frame)for(let j of frame)if(dp(g[i],g[j])!==dp(i,j)||g[i]%49!==i%49)throw Error('bad isometry');maps.push(g);}
const orbits=by.map(ar=>{let R=[],s=new Set(ar);for(const X of ar)if(s.has(X)){for(const t of maps)s.delete(t[X]);R.push({X,stab:maps.filter(t=>t[X]===X)});}return R;});
const cacheCharts=new Map();
function getchs(t1,t2,g){let key=(t1*343+t2)*7+g;if(cacheCharts.has(key))return cacheCharts.get(key);
 let ca=[];for(let {X,stab} of orbits[t1]){let seen=new Set();for(let Z of by[t2]){if(seen.has(Z)||dp(X,Z)!==g)continue;for(let f of stab)seen.add(f[Z]);ca.push({X,Z});}}cacheCharts.set(key,ca);return ca;}
console.log('modelA5',s,n,gam,D.classes.length,D.capmin);
function run(x,z,cap=0){const raw=pair[off[x]+z],g=raw&7;if(!(raw&8))return 0;
 const chs=getchs(op[x]*7+nr[x],op[z]*7+nr[z],g);if(!chs.length)return 0;
 const b=K.slice();for(const i of D.w[x])b[i]--;for(const i of D.w[z])b[i]--;if(b.some(a=>a<0))return 0;
 let badl=0,badh=0;for(let i=0;i<39;i++)if(!b[i]){if(i<32)badl|=1<<i;else badh|=1<<(i-32)}
 let sIx=new Int8Array(39);sIx.fill(-1);let count=0;for(let i=3+12*Math.floor((s-3)/12);i<15+12*Math.floor((s-3)/12);i++)if(i!==s&&b[i])sIx[i]=count++;
 if(count!==8)throw Error('slot count');const phys=[],back=[];for(let j of tails){if((ml[j]&badl)||(mh[j]&badh))continue;let u=pair[off[x]+j],v=pair[off[z]+j];if(!(u&8)||!(v&8)||sIx[parAll[j]]<0)continue;
 phys.push(j);back.push((((op[j]*7+nr[j])*7+(u&7))*7+(v&7)));}
 let answer=0;for(const ch of chs){const options=new Map();let rows=[],coords=[],slots=[];for(let p=0;p<phys.length;p++){let j=phys[p],k=back[p],ar=options.get(k);if(!ar){ar=by[op[j]*7+nr[j]].filter(i=>dp(ch.X,i)===((k/7|0)%7)&&dp(ch.Z,i)===k%7);options.set(k,ar);}for(let v of ar){rows.push(j);slots.push(sIx[parAll[j]]);coords.push(v)}}let k=finish(x,z,cap,b,rows,coords,slots,ch.X,ch.Z);answer=Math.max(answer,k);if(answer>=3)return answer;}return answer;
}
function finish(x,z,cap,b,rows,coords,slots,cx,cz){
 const c=rows.length;if(c<8)return 1;
 const nt=new Int32Array(8),cnt=new Int32Array(39);for(let a=0;a<c;a++){nt[slots[a]]++;for(const i of D.w[rows[a]])cnt[i]++}
 if(nt.some(q=>q===0)||b.some((q,i)=>q>cnt[i]))return 1;
 const vv=Int8Array.from(b),picked=[],sr=Int32Array.from(rows,j=>off[j]),sc=Uint32Array.from(coords,z=>z*order);
 let nodes=0;function link(i,j){let q=pair[sr[i]+rows[j]];if(!q)return 0;const e=(7+(q&7)-dp(coords[i],coords[j]))%7;return e===0&&(q&8)?1:e===1&&(q&16)?2:0}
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
const first=0,last=D.classes.length,allowLoose=0; const receipts=[],zlib=require('zlib');
for(let h=first;h<last&&h<D.classes.length;h++){
 if(!(h%32)&&global.gc)global.gc();let [X,mult]=D.classes[h],x=idx.indexOf(X),tot=[0,0,0,0,0],done=0;
 const zs=Array.from({length:n},(_,i)=>i).filter(i=>capx[i]&&capx[i]!==capx[x]);
 for(let z of zs){const c=run(x,z);tot[c]++;done++;if(c===3&&!allowLoose)break}
 receipts.push([h,X,mult,nr[x],done,zs.length,tot]);if(h%25===0)console.log('step',h);
 if(!allowLoose&&(done!==zs.length||tot[3]!==0||tot[4]!==0))break;
}
console.log('AXREPORT',D.classes.length,receipts.length,D.s,D.capmin,zlib.deflateSync(Buffer.from(JSON.stringify(receipts))).toString('base64'));