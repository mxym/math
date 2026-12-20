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
function run(x,z,cap=0){
 const raw=pair[off[x]+z],g=raw&7;
 if(!(raw&8))return 0;
 if(nr[x]===0&&nr[z]!==0){const tmp=x;x=z;z=tmp}
 const m=nr[x],h=nr[z],det=N7(m*h-g*g);
 if(!sq[det]||(!m&&!h&&g))return 0;
 const b=K.slice();for(const i of D.w[x])b[i]--;for(const i of D.w[z])b[i]--;if(b.some(a=>a<0))return 0;
 let badl=0,badh=0;for(let i=0;i<39;i++)if(!b[i]){if(i<32)badl|=1<<i;else badh|=1<<(i-32)}
 const pp=Array.from({length:7},()=>Array(7));
 // residues represented by paired coordinates in independent or dependent anchor basis.
 const dt=[0,0,0,0];
 if(det){const iv=sip[det];dt[0]=N7(iv*h);dt[3]=N7(iv*m);dt[1]=dt[2]=N7(-iv*g)}
 else if(m){dt[0]=dt[3]=sip[m]}else dt[0]=dt[3]=1;
 const dot=new Uint8Array(49*49);for(let a=0;a<49;a++)for(let bb=0;bb<49;bb++){
  let u=(a/7)|0,v=a%7,uu=(bb/7)|0,vv=bb%7;
  dot[49*a+bb]=(u*(dt[0]*uu+dt[1]*vv)+v*(dt[2]*uu+dt[3]*vv))%7;
 }
 const rows=[],coords=[],slots=[],ms=[];
 let sIx=new Int8Array(39);sIx.fill(-1);let count=0;
 for(let i=3+12*Math.floor((s-3)/12);i<15+12*Math.floor((s-3)/12);i++)if(i!==s&&b[i])sIx[i]=count++;
 if(count!==8)throw Error('slot count');
 for(const j of tails){
  if((ml[j]&badl)||(mh[j]&badh))continue;
  const p=pair[off[x]+j],q=pair[off[z]+j];if(!(p&8)||!(q&8))continue;
  const a=p&7,bb=q&7,rr=nr[j],t=sIx[parAll[j]];if(t<0)continue;
  if(det){const u=7*a+bb;if(dot[49*u+u]!==rr)continue;rows.push(j);coords.push(u);slots.push(t)}
  else if(m){if((g*sip[m]*a)%7!==bb)continue;for(const vv of roots[N7(m*rr-a*a)]){rows.push(j);coords.push(7*a+vv);slots.push(t)}}
  else{if(a||bb)continue;for(let u=0;u<49;u++)if(dot[49*u+u]===rr){rows.push(j);coords.push(u);slots.push(t)}}
 }
 const c=rows.length;if(c<8)return 1;
 const nt=new Int32Array(8),cnt=new Int32Array(39);for(let a=0;a<c;a++){nt[slots[a]]++;for(const i of D.w[rows[a]])cnt[i]++}
 if(nt.some(q=>q===0)||b.some((q,i)=>q>cnt[i]))return 1;
 const vv=Int8Array.from(b),picked=[],sr=Int32Array.from(rows,j=>off[j]),sc=Uint16Array.from(coords,z=>z*49);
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

const ids=[157,11966,23179,24656,25628,27454,30946,29866,32327,28821],ii=ids.map(x=>idx.indexOf(x)),x=ii[0],z=ii[1];
if(ii.some(i=>i<0))throw Error('missing physical control');
const exact=Array.from({length:10},(_,a)=>Array.from({length:10},(_,b)=>{if(a===b)return 0;const e=a>=2&&b>=2&&(a^1)===b?1:0,src=pair[off[ii[a]]+ii[b]];if(!(src&(e===1?16:8)))throw Error('old control gate');return (e===1?16:8)}));
for(let y=0;y<n;y++)if(!ii.includes(y))pair[off[x]+y]=pair[off[y]+x]=0;
for(const [name,cap1,cap2] of [['independent',[1,0],[0,1]],['rank1',[1,0],[2,0]],['rank1zero',[1,0],[0,0]],['bothzero',[0,0],[0,0]]]){
 const P=[cap1,cap2,[1,3],[2,1],[3,4],[0,0],[0,5],[1,1],[4,5],[6,3]];
 for(let a=0;a<10;a++){nr[ii[a]]=(P[a][0]**2+P[a][1]**2)%7;for(let b=0;b<a;b++){
  const ep=a>=2&&b>=2&&(a^1)===b?1:0,ip=(P[a][0]*P[b][0]+P[a][1]*P[b][1]+ep)%7;
  pair[off[ii[a]]+ii[b]]=pair[off[ii[b]]+ii[a]]=exact[a][b]|ip
 }}
 let v=run(x,z);if(v!==3)throw Error('failed '+name+' '+v);console.log('synthetic finite chart + exact physical 10-label control',name,'admitted');
}
