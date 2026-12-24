const bit=(a,i)=>(a>>>i)&1;const pc=x=>{let c=0;for(;x;x&=x-1)c++;return c};function perms(xs){if(!xs.length)return [[]];return xs.flatMap((x,i)=>perms(xs.filter((_,j)=>i!=j)).map(z=>[x,...z]))}const P4=perms([0,1,2,3]),P5=perms([0,1,2,3,4]);const templates=[[3,7,25,28],[3,13,21,26],[3,13,22,28],[7,11,21,26]],FT=[[1,6],[3,3],[3,5]],GOOD=[[[0,0,0,0],[0,0,0,0]],[[0,0,2,2],[1,1,0,0]],[[1,1,2,2],[1,1,1,1]],[[1,2,2,2],[1,1,1,1]],[[2,2,2,2],[1,1,1,1]]];
let cache=new Map();function modes(t,e,flip){
let key=[t,e,flip].join();if(cache.has(key))return cache.get(key);let tab=new Map();
for(let [ti,T] of templates.entries()){if(+(ti===3)!==e)continue;for(let x of P4)for(let y of P5){let z=x.map(i=>y.reduce((s,j,h)=>s|(bit(T[i],j)<<h),0));if(z[0]%8!==FT[t][0]||z[1]%8!==FT[t][1])continue;
let m=[z[2]>>3,z[3]>>3],a=[z[2]%8<<2,z[3]%8<<2,(bit(z[0],3)|bit(z[1],3)<<1),(bit(z[0],4)|bit(z[1],4)<<1)];if(flip){m=[(m[0]&1)|((m[1]&1)<<1),(m[0]>>1)|((m[1]>>1)<<1)];a=[a[2],a[3],a[0],a[1]]}
let canon=Math.min(...[0,1].flatMap(f=>[0,1].map(g=>{let q=m.map(x=>f?((x>>1)|((x&1)<<1)):x);return g? q[1]*4+q[0]:q[0]*4+q[1]})));if(canon!==m[0]*4+m[1])continue;if(!tab.has(canon))tab.set(canon,new Map);tab.get(canon).set(a.join(),a);
}} cache.set(key,tab);return tab}
const ep=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];function field(x,i,j){return bit(x,i)-bit(x,j)}
function go(t,e,U,wantBoards=true){
let tabs=t.map((v,i)=>{let side=bit(U,i)?U:(15^U);let l=Math.log2(side^(1<<i));return modes(v,e[l],side!=U)});
let out=[];let kinds=[...tabs[0].keys()].filter(k=>tabs.every(m=>m.has(k)));
let fc=Array.from({length:20},(_,h)=>h%5<2?1<<(h/5|0):15^(1<<(h/5|0))), bc=[U,U,15^U,15^U], lc=[...fc,...bc];
let supp=ep.map(([i,j])=>[lc.reduce((m,z,h)=>m|(+(field(z,i,j)>0)<<h),0),lc.reduce((m,z,h)=>m|(+(field(z,i,j)<0)<<h),0)]);
for(let m of kinds){let bs=[m>>2,m&3];let ba=[bs[0]<<2,bs[1]<<2,(bs[0]&1)|((bs[1]&1)<<1),(bs[0]>>1)|((bs[1]>>1)<<1)];
let base=ba.map(x=>x<<20),n=0;let can=(a)=>{for(let x=0;x<4;x++){let mask=a[x];for(let j=0;j<x;j++)if(pc(mask&a[j])>2-bit(ba[x],j))return false;
for(let [h,[i,j]] of ep.entries()){let v=field(bc[x],i,j),[p,q]=supp[h],u=pc(mask&p),w=pc(mask&q);if(u-w!==-4*v||(!v&&u>3))return false;}}
return true};
let choices=tabs.map(tab=>[...tab.get(m).values()]);for(const z0 of choices[0])for(const z1 of choices[1])for(const z2 of choices[2]){let a=base.map((qq,h)=>qq|z0[h]|(z1[h]<<5)|(z2[h]<<10));for(const z3 of choices[3]){
let z=a.map((v,h)=>v|(z3[h]<<15));if(!can(z))continue;n++;if(wantBoards)out.push(z)}}
if(!wantBoards)out.push([m,n]);
}return out}
const P2=perms([0,1]),P3=perms([0,1,2]);const low=(1<<20)-1;
function fau(t){let F=FT[t],aa=[];for(let a of P2)for(let b of P3)if(F.every((m,i)=>b.reduce((s,j,k)=>s|(bit(m,j)<<k),0)===F[a[i]])){let p=[...a,...b.map(x=>x+2)];aa.push(Array.from({length:32},(_,m)=>p.reduce((s,v,j)=>s|(bit(m,j)<<v),0)))}return aa}
function bcanon(B){let cand=[];for(let a of P2)for(let b of P2){let p=[...a,...b.map(x=>x+2)];let z=p.map(i=>{let old=B[i],h=old>>>20;let nn=p.reduce((m,j,k)=>m|(bit(h,j)<<k),0);return (old&low)|(nn<<20)});if((z[0]>>>22)!==(B[0]>>>22)||(z[1]>>>22)!==(B[1]>>>22))continue;cand.push(z.join(','))}return cand.sort()[0]}
function bco(B){let s=new Set();for(let b of B)s.add(bcanon(b));return [...s].map(x=>x.split(',').map(Number))}
function freps(B,t){let aset=new Map(B.map(a=>[a.join(','),a])),out=[],au=t.map(fau);for(let [key,z]of aset){if(!aset.has(key))continue;out.push(z);for(let a of au[0])for(let b of au[1])for(let c of au[2])for(let d of au[3]){let zz=z.map(w=>(w&~low)|a[w&31]|b[(w>>>5)&31]<<5|c[(w>>>10)&31]<<10|d[(w>>>15)&31]<<15);aset.delete(bcanon(zz))}}return out}
function bAll(B){let ans='';let m=100;for(let a of P2)for(let b of P2){let p=[...a,...b.map(x=>x+2)];let z=p.map(i=>{let w=B[i],h=w>>>20;return (w&low)|(p.reduce((m,j,k)=>m|(bit(h,j)<<k),0)<<20)});let k=(z[0]>>>22)*4+(z[1]>>>22),sig=z.join(',');if(k<m||k==m&&(sig<ans||!ans)){m=k;ans=sig}}return ans}
function renameB(z,p,oldU){let U=p.reduce((a,v,j)=>a|(bit(oldU,j)<<v),0),w=z.map(x=>(x&~low)|p.reduce((s,v,j)=>s|((x>>>(5*j))&31)<<(5*v),0));if(U!=3){if(U!=12)throw Error();w=[w[2],w[3],w[0],w[1]].map(x=>(x&low)|((((x>>>20)&3)<<22))|((x>>>22)<<20))}return bAll(w)}
function orbitids(C,t){let d=new Map(),out=[],au=t.map(fau),P=P4.filter(p=>{let U=(1<<p[0])|(1<<p[1]);return U==3||U==12});
for(let z of C[0]){let key=z.join(',');if(d.has(key))continue;let idx=out.length;out.push(z);for(let a of au[0])for(let b of au[1])for(let c of au[2])for(let e of au[3]){let zz=z.map(w=>(w&~low)|a[w&31]|b[(w>>>5)&31]<<5|c[(w>>>10)&31]<<10|e[(w>>>15)&31]<<15);for(const p of P)d.set(renameB(zz,p,3),idx)}}
let ids=C.map((S,h)=>{let U=[3,5,9][h],pp=P4.find(p=>p.reduce((m,v,j)=>m|(bit(U,j)<<v),0)==3);return S.map(z=>{let j=d.get(renameB(z,pp,U));if(j===undefined)throw Error('orbit absent');return j})});return [out,ids]}
function view(b){let fs=Array(20).fill(0);for(let i=0;i<20;i++)for(let j=0;j<4;j++)fs[i]|=bit(b[j],i)<<j;return {b,fs}}
function joincase(t,e,only2=false){let C=[3,5,9].map(U=>bco(go(t,e,U)));let [first,ids]=orbitids(C,t);C[0]=first;ids[0]=first.map((_,i)=>i);let Q=C.map((gr,h)=>gr.map((z,i)=>({...view(z),id:ids[h][i],idx:i})));
let base=Array(20).fill(0);for(let i=0;i<4;i++)for(let j=0;j<2;j++)for(let x=0;x<3;x++)if(bit(FT[t[i]][j],x)){let a=i*5+j,b=i*5+2+x;base[a]|=1<<b;base[b]|=1<<a}
let fp=[];for(let j=0;j<20;j++)for(let i=0;i<j;i++){let lim=2-bit(base[i],j)-pc(base[i]&base[j]);fp.push([i,j,lim])}
for(let gr of Q){for(let z of gr){z.p1=new Uint32Array(6);z.p2=new Uint32Array(6);z.bad=new Uint32Array(6);z.ok=true;
fp.forEach(([i,j,d],h)=>{let n=pc(z.fs[i]&z.fs[j]);if(n>d)z.ok=false;if(n){z.p1[h>>>5]|=1<<h;if(n===2)z.p2[h>>>5]|=1<<h;if(d===1||n===2)z.bad[h>>>5]|=1<<h}})}}
function good2(x,y){if(!x.ok||!y.ok)return false;for(let h=0;h<6;h++)if((x.bad[h]&y.p1[h])||(x.p1[h]&y.bad[h]))return false;for(let a of x.b)for(let b of y.b)if(pc((a&b)&low)>2)return false;return true}
function good3(x,y,z){for(let h=0;h<6;h++)if(x.p1[h]&y.p1[h]&z.p1[h])return false;return true}
let cache2=new Uint8Array(Q[1].length*Q[2].length);function comp2(b,c){let key=b.idx*Q[2].length+c.idx;if(cache2[key]==0)cache2[key]=good2(b,c)?2:1;return cache2[key]==2}
const labels=[...Array.from({length:20},(_,x)=>x%5<2?1<<(x/5|0):15^(1<<(x/5|0))),...[3,5,9].flatMap(U=>[U,U,15^U,15^U])];
let fsh=ep.map(([i,j])=>[1,-1].map(sig=>labels.reduce((v,Y,h)=>v|(+(field(Y,i,j)==sig)<<h),0)));
let pat=new Map();function mats(R,C){let key=R.join('')+':'+C.join('');if(pat.has(key)) return pat.get(key);let out=[];
function gen(z,aa){if(z==R.length){if(C.every(x=>x===0))out.push(aa.slice());return}
for(let m=0;m<(1<<C.length);m++){if(pc(m)!=R[z]||C.some((v,j)=>bit(m,j)>v))continue;for(let j=0;j<C.length;j++)C[j]-=bit(m,j);gen(z+1,[...aa,m]);for(let j=0;j<C.length;j++)C[j]+=bit(m,j)}}gen(0,[]);pat.set(key,out);return out}
function fill(X,Y,Z){let K=[...base,...Array(12).fill(0)];let zzz=[X,Y,Z];for(let l=0;l<3;l++){let obj=zzz[l],p=20+4*l;for(let h=0;h<4;h++)K[p+h]=(obj.b[h]&low)|((obj.b[h]>>>20)<<p);for(let u=0;u<20;u++)K[u]|=obj.fs[u]<<p}
let orders=[];for(let ei=0;ei<6;ei++){let [i,j]=ep[ei];for(let big=0;big<2;big++){let a=big?3:2,s0=big?2:0;
let R=Array.from({length:a},(_,h)=>4-pc(K[5*i+s0+h]&fsh[ei][1-big])),C=Array.from({length:a},(_,h)=>4-pc(K[5*j+s0+h]&fsh[ei][big]));
if(R.some(x=>x<0||x>a)||C.some(x=>x<0||x>a)||R.reduce((x,y)=>x+y,0)!=C.reduce((x,y)=>x+y,0))return;
let ms=mats(R,C);if(!ms.length)return;orders.push([5*i+s0,5*j+s0,a,ms])}}
n4++;orders.sort((x,y)=>x[3].length-y[3].length);function rec(k){
if(k===12){n5++;console.log("BOARD",K.map(x=>x>>>0).join(","));return}
let [u,v,a,ss]=orders[k];for(let m of ss){let list=[];
for(let x=0;x<a;x++)for(let y=0;y<a;y++)if(bit(m[x],y)){let i=u+x,j=v+y;K[i]^=1<<j;K[j]^=1<<i;list.push([i,j])}
let ok=true;for(let h=0;h<a&&ok;h++)for(let i of [u+h,v+h]){for(let j=0;j<32;j++)if(i!==j&&pc(K[i]&K[j])>2-bit(K[i],j)){ok=false;break}if(!ok)break}
if(ok){ps[k]++;rec(k+1)}for(let [i,j]of list){K[i]^=1<<j;K[j]^=1<<i}}}
rec(0)}
let n=0,n2=0,n3=0,n4=0,n5=0,ps=Array(12).fill(0);let st=Date.now();let sampleQ=Q[0].filter((_,i)=>i%sampleMod===sampleResid);console.log("START",Q.map(l=>l.length),sampleQ.length);for(let a of sampleQ){let bb=Q[1].filter(b=>b.id>=a.id&&good2(a,b));let cc=Q[2].filter(b=>b.id>=a.id&&good2(a,b));n2+=bb.length;
for(let b of bb)for(let c of cc){if(good3(a,b,c)&&comp2(b,c)){n++;fill(a,b,c)}}}
let ref=t[0]===2?[23,1216,1216,4419,618048,571083,7]:[83,4170,4170,35068,5119781,3285121,0];if(JSON.stringify([...Q.map(l=>l.length),n2,n,n4,n5])!==JSON.stringify(ref))throw Error('census');console.log("PASS-CORE",n2,n,n4,n5);}
const sampleMod=1,sampleResid=0;const arg=process.argv[2]||process.argv[1];if(!["0000","2222"].includes(arg))throw Error("use 0000 or 2222");joincase(...GOOD[arg=="0000"?0:4]);
