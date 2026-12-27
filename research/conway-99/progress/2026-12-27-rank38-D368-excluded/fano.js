'use strict';
const n=14,F=(1<<14)-1,S0=127,S1=16256,pc=new Uint8Array(65536);for(let i=1;i<65536;i++)pc[i]=pc[i>>1]+(i&1);
const id=x=>31-Math.clz32(x&-x),G0=[1,2,3,4,5,6,7],R=G0.map(i=>G0.reduce((s,j,k)=>s|((pc[i&j]&1)<<k),0)),A=R.map(x=>x<<7).concat(R);
const ed=new Uint8Array(F+1),dm=new Uint8Array(F+1);for(let m=1;m<=F;m++){let k=id(m),z=m&(m-1);ed[m]=ed[z]+pc[z&A[k]];dm[m]=Math.max(dm[z],pc[z&A[k]]);for(let t=z&A[k];t;t&=t-1)dm[m]=Math.max(dm[m],pc[m&A[id(t)]])}
const perms=[];for(let a of G0)for(let b of G0)for(let c of G0){if(a==b||a==c||b==c||(a^b)==c)continue;let per=G0.map(x=>((x&1?a:0)^(x&2?b:0)^(x&4?c:0))-1);for(let i=7;i<14;i++){let w=0;for(let s=A[i];s;s&=s-1)w|=1<<per[id(s)];per[i]=A.indexOf(w,7)}if(per.some(i=>i<0))throw Error('invalid');perms.push(per)}
const act=(p,s)=>{let z=0;for(let t=s;t;t&=t-1)z|=1<<p[id(t)];return z};
const ext=[0];for(let i=0;i<7;i++)for(let j=7;j<14;j++)ext.push((1<<i)|(1<<j));
let boards=[];
for(let a of ext)for(let b of ext){if(!a&&!b||pc[a&b]>1)continue;if(perms.some(P=>{let x=act(P,a),y=act(P,b);return x<a||x==a&&y<b}))continue;let c=a&b,ok=true;for(let i=0;i<14;i++)if(pc[A[i]&a]+(b>>i&1)>2-(a>>i&1)||pc[A[i]&b]+(a>>i&1)>2-(b>>i&1)){ok=false;break}if(ok)boards.push([0,0,c,a^c,b^c])}
for(let p=0;p<14;p++)for(let m of ext){if(!(m>>p&1)||perms.some(P=>P[p]<p||P[p]==p&&act(P,m)<m))continue;let c=m&A[p];boards.push([1<<p,0,c,A[p]^c,m^c^(1<<p)])}
for(let p=0;p<14;p++)for(let t=A[p];t;t&=t-1){let q=id(t);if(perms.some(P=>P[p]<p||P[p]==p&&P[q]<q))continue;boards.push([1<<p,1<<q,0,A[p]^(1<<q),A[q]^(1<<p)])}
function ok(P,M,roots){
 let dot=pc[P&S0]+pc[M&S1]-pc[P&S1]-pc[M&S0];if(dot!=0&&Math.abs(dot)!=7)return false;
 if(dot!=0&&pc[P|M]!=7)return false;
 if(!dot){for(let side of [S0,S1]){
  let ss=P&side;if(pc[ss]>2)return false;
  if(pc[ss]==2){let i=id(ss),j=id(ss&(ss-1)),other=(side^F);
   if(M&other&~(A[i]|A[j]) || P&other&A[i]&A[j])return false;
   if(pc[roots]==1&&(ss&roots))return false;
  }
 }}
 if(ed[M]>2||dm[M]>1||pc[P]>6)return false;
 for(let k=0;k<4;k++){let pos=k<2,side=k&1?S1:S0,src=(pos?P:M)&side,opp=pos?M:P,same=pos?P:M;
  let need=(pos?6:2)*pc[src];for(let u=src;u;u&=u-1){let i=id(u);if(pc[opp&A[i]]>(pos?7:3))return false;need+=pc[same&A[i]]-pc[opp&A[i]]}
  if(need>(pos?17:6)-pc[opp])return false
 }
 return true;
}
const Hcand=Array.from({length:F+1},(_,i)=>i).filter(i=>pc[i]<=4&&!ed[i]);
const out=new Map(),keys=[],ids=new Map(),fid=x=>{if(!ids.has(x)){ids.set(x,ids.size);keys.push(x)}return ids.get(x)};
let ct=0;
for(let [p,q,c,a,b]of boards){
 let ws=a|b,far=F^(ws|p|q|c),av=Hcand.filter(v=>(v&far)==v && !((p|q)&&Array.from({length:14},(_,i)=>i).some(i=>v>>i&1&&A[i]&(p|q))));
 for(let i=0;i<av.length;i++)for(let j=i;j<av.length;j++){let hu=av[i],hv=av[j];if(hu&hv)continue;
  let P=p|q|hu,Q=p|q|hv;
  for(let u=ws;;u=(u-1)&ws){let M=c|hv|u,N=c|hu|(ws^u);if(ok(P,M,p|q)&&ok(Q,N,p|q)){
   const get=x=>(p|q)>>x&1?0:c>>x&1?1:ws>>x&1?(M>>x&1?2:3):hu>>x&1?4:hv>>x&1?5:6;
   const fl=[0,1,3,2,5,4,6],arr=[];
   for(let x=0;x<14;x++){let co=[];for(let z=A[x];z;z&=z-1)co.push(get(id(z)));let w='s,'+get(x)+','+co.slice().sort().join(''),w2='s,'+fl[get(x)]+','+co.map(y=>fl[y]).sort().join('');arr.push(fid(w<w2?w:w2))}
   let H=hu|hv,far0=F&~(p|q|c|a|b|H);
 for(let zz=ws;zz;zz&=zz-1){let i=id(zz),A0=A[i],W0=(a>>i&1)?a:b,W1=ws^W0,U=(M>>i&1)?hu:hv,T=U^H;arr.push(fid('w,'+[+(!!(A0&(p|q))),+(!!(A0&W0)),+(!!(A0&W1)),pc[A0&U],pc[A0&T]].join(',')))}
 for(let zz=H;zz;zz&=zz-1){let i=id(zz),A0=A[i],na=pc[A0&a],nb=pc[A0&b];arr.push(fid('h,'+[Math.min(na,nb),Math.max(na,nb),pc[A0&c],pc[A0&H]].join(',')))}
 for(let zz=far0;zz;zz&=zz-1){let i=id(zz),A0=A[i],na=pc[A0&a],nb=pc[A0&b];arr.push(fid('f,'+[Math.min(na,nb),Math.max(na,nb),pc[A0&c]].join(',')))}
 if(c)arr.push(fid('cap'));if(p&&q)arr.push(fid('lock'));
 if(p&&q){if(pc[u&a]>0&&pc[u&a]<3)arr.push(fid('mix'));if(pc[u&b]>0&&pc[u&b]<3)arr.push(fid('mix'))}
 for(let [Y,M0]of [[P,M],[Q,N]]){
 let dot=pc[Y&S0]+pc[M0&S1]-pc[Y&S1]-pc[M0&S0];
 if(dot)arr.push(fid('ticket'));
 else{if(pc[Y&S0]==2)arr.push(fid('ticket'));if(pc[Y&S1]==2)arr.push(fid('ticket'))}
 }
arr.sort((x,y)=>x-y);let key=String.fromCharCode(...arr);if(!out.has(key))out.set(key,arr);ct++;
  }if(!u)break}
 }
}
console.error('Fano boards',boards.length,'colored',ct,'features',keys.length,'cols',out.size);
console.log(require('zlib').deflateSync(JSON.stringify({co:[...out.values()],keys})).toString('base64'));
