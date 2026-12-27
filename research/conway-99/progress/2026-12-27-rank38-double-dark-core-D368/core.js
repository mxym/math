'use strict';
const F=65535, S0=255, S1=65280,R=[53,77,83,106,154,166,169,212],A=R.map(x=>x<<8).concat(R.map((v,j)=>R.reduce((s,x,i)=>s|((x>>j&1)<<i),0)));
const pc=new Uint8Array(65536),ed=new Uint8Array(65536),dm=new Uint8Array(65536),df=new Uint8Array(65536),id=x=>31-Math.clz32(x&-x);
for(let m=1;m<=F;m++){let i=id(m),r=m&(m-1);pc[m]=pc[r]+1;ed[m]=ed[r]+pc[A[i]&r];let d=Math.max(dm[r],pc[A[i]&r]),y=A[i]&r;for(;y;y&=y-1)d=Math.max(d,pc[m&A[id(y)]]);dm[m]=d;df[m]=df[r];for(let z=r;z;z&=z-1)df[m]+=pc[A[i]&A[id(z)]]==1}
const ext=[];
for(let s=0;s<=F;s++){
 if(pc[s&S0]!=pc[s&S1]||pc[s]>4)continue;
 let ok=true;for(let i=0;i<16;i++){if(pc[A[i]&s]>2-(s>>i&1)){ok=false;break} if(s>>i&1)for(let z=s&((1<<i)-1);z;z&=z-1)if(pc[A[i]&A[id(z)]]>1){ok=false;break}}
 if(ok)ext.push(s)
}
const p8=[0,3,7,6,2,5,1,4], GG=[];
for(let off=0;off<8;off++)for(let sg of [-1,1]){
 let t=Array(16);for(let k=0;k<8;k++)t[p8[k]]=p8[(off+sg*k+8)%8];
 for(let i=8;i<16;i++){let w=0;for(let z=A[i];z;z&=z-1)w|=1<<t[id(z)];t[i]=A.indexOf(w,8)}
 if(t.some(x=>x<0))continue;GG.push(t)
}
const act=(P,s)=>{let z=0;for(let u=s;u;u&=u-1)z|=1<<P[id(u)];return z};
let pairs=[];
for(let a of ext)for(let b of ext){
 let c=a&b;if(pc[c]>1)continue;
 if(GG.some(P=>{let x=act(P,a),y=act(P,b);return x<a || x==a&&y<b}))continue;
 let ok=true;for(let i=0;i<16;i++)if(pc[A[i]&a]+(b>>i&1)>2-(a>>i&1)||pc[A[i]&b]+(a>>i&1)>2-(b>>i&1)){ok=false;break}
 if(!ok)continue;
 pairs.push([0,0,c,a^c,b^c]);
}
for(let p=0;p<16;p++)for(let z=A[p];z;z&=z-1){let q=id(z);if(GG.some(per=>per[p]<p||per[p]==p&&per[q]<q))continue;pairs.push([1<<p,1<<q,0,A[p]^(1<<q),A[q]^(1<<p)])}
function good(P,M){
 if(pc[P&S0]+pc[M&S1]!=pc[P&S1]+pc[M&S0]||ed[M]>2||dm[M]>1)return false;
 for(let i=0;i<4;i++){
  let pos=i<2,side=i&1?S1:S0,src=(pos?P:M)&side,opp=pos?M:P,same=pos?P:M;
  let n=pos?6:2,need=pc[src]*n;
  for(let y=src;y;y&=y-1){let j=id(y);
   if(pos&&(M&(~side&F)&~A[j]))return false;
   if(pc[A[j]&opp]>(pos?7:3))return false;
   need+=pc[A[j]&same]-pc[A[j]&opp];
  }
  let ext=(pos?17:6)-pc[opp];if(need>ext+Math.min(ext,df[src]))return false;
 }return true;
}
const Hcand=[];
for(let h=0;h<=F;h++)if(pc[h&S0]<=1&&pc[h&S1]<=1&&!ed[h])Hcand.push(h);
const keys=[],idx=new Map(),co=new Map(),kid=k=>{if(!idx.has(k)){idx.set(k,keys.length);keys.push(k)}return idx.get(k)};
let ct=0,sn=0;
function emit(p,q,c,a,b,P,M,Q,N,hu,hv){
 let H=hu|hv,ws=a|b,far0=F&~(p|q|c|a|b|H), ar=[];
 for(let zz=ws;zz;zz&=zz-1){let i=id(zz),A0=A[i],W0=(a>>i&1)?a:b,W1=ws^W0;let U=(M>>i&1)?hu:hv, T=U^H;
  ar.push(kid('w,'+[+(!!(A0&(p|q))),+(!!(A0&W0)),+(!!(A0&W1)),pc[A0&U],pc[A0&T]].join(',')))
 }
 for(let zz=H;zz;zz&=zz-1){let i=id(zz),A0=A[i],na=pc[A0&a],nb=pc[A0&b],nh=pc[A0&H],nc=pc[A0&c];ar.push(kid('h,'+[Math.min(na,nb),Math.max(na,nb),nc,nh].join(',')))}
 for(let zz=far0;zz;zz&=zz-1){let i=id(zz),A0=A[i],na=pc[A0&a],nb=pc[A0&b],nc=pc[A0&c];ar.push(kid('f,'+[Math.min(na,nb),Math.max(na,nb),nc].join(',')))}
 const col=Array.from({length:16},(_,i)=>(p|q)>>i&1?0:(c>>i&1?1:(ws>>i&1?(M>>i&1?2:3):(hu>>i&1?4:hv>>i&1?5:6))));
 const flip=[0,1,3,2,5,4,6], ckey=(g,arr)=>g+','+arr.slice().sort().join('');
 for(let i=0;i<16;i++){
  let ar4=[];for(let w=A[i];w;w&=w-1)ar4.push(col[id(w)]);
  let v0=ckey(col[i],ar4),v1=ckey(flip[col[i]],ar4.map(v=>flip[v]));
  ar.push(kid('s,'+(v0<v1?v0:v1)));
 }
 if(c)ar.push(kid('cap'));if(p)ar.push(kid('lock'));ar.sort((x,y)=>x-y);let k=String.fromCharCode(...ar);if(!co.has(k))co.set(k,ar);ct++;
}
for(const [p,q,c,a,b] of pairs){
 let ws=a|b,far=F^(p|q|c|ws), avail=Hcand.filter(v=>(v&far)==v);if(p)avail=[0];
 for(let i=0;i<avail.length;i++)for(let j=i;j<avail.length;j++){let hu=avail[i],hv=avail[j];if(hu&hv)continue;
 let P=p|q|hu,Q=p|q|hv;
 if(!p){
 let bad=false;
 for(let z=hu;z;z&=z-1){let i=id(z),op=i<8?S1:S0;if(hv&op&~A[i]){bad=true;break}}
 if(bad)continue;
 }
 for(let u=ws;;u=(u-1)&ws){
 let M=c|hv|u,N=c|hu|(ws^u);
 if(good(P,M)&&good(Q,N)){
  if(!p||pc[u&a]==pc[u&b]&&[1,2].includes(pc[u&a]))emit(p,q,c,a,b,P,M,Q,N,hu,hv)
 }
 if(!u)break;
 }
 }
}
const data={ct,keys,co:Array.from(co.values())};
console.error('full',pairs.length,ct,keys.length,co.size);
console.log(require('zlib').deflateSync(JSON.stringify(data)).toString('base64'));
