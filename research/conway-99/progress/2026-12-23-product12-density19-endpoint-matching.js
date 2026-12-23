// Node.js standard library only. Deliberately does not use the further 28-site filters.
'use strict';const assert=require('node:assert/strict');
function boxbase(){
const pc=Array.from({length:65536},(_,x)=>{let n=0;while(x){x&=x-1;n++}return n}),M=[53,77,83,106,154,166,169,212],T=Array.from({length:8},(_,i)=>M.reduce((s,m,j)=>s+((m>>i&1)<<j),0));
const bits=(x)=>{let r=[];while(x){let b=x&-x;r.push(31-Math.clz32(b));x^=b}return r};
const def=A=>Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>(i<j&&pc[A[i]&A[j]]==1)?(1<<i)|(1<<j):0)).flat().filter(Boolean);let dr=def(M),dc=def(T),ls=[];
function rec(a,left){if(a.length==8){ls.push([...a]);return}let e=dr[a.length];for(let i of bits(left)){let h=dc[i];if(bits(e).some(r=>pc[M[r]&h]>1)||bits(h).some(c=>pc[T[c]&e]>1))continue;
if(a.some((j,k)=>pc[e&dr[k]]+pc[h&dc[j]]>2))continue;
let ok=true;for(let r of bits(e))for(let c of bits(h)){let na=1+a.filter((j,k)=>(dr[k]>>r&1)&&(dc[j]>>c&1)).length;if(na>2-(M[r]>>c&1))ok=false}if(ok)rec([...a,i],left^(1<<i))}}
rec([],255);return {pc,M,T,bits,dr,dc,ls}}

function can16(B){let {M,T,pc,bits,dr,dc}=B;
function isos(V,W,dd,ff){let es=dd,ed=ff,adj=(i,j)=>es.includes(1<<i|1<<j),ad2=(i,j)=>ed.includes(1<<i|1<<j),ans=[];function rr(xs){if(xs.length==8){let p=xs.slice(),q=[];for(let j=0;j<8;j++){let w=0;for(let r=0;r<8;r++)w|=(V[r]>>j&1)<<p[r];q.push([...Array(8).keys()].find(k=>W.every((m,i)=>(m>>k&1)==(w>>i&1))))}if(q.includes(undefined))return;ans.push([p,q]);return}for(let k=0;k<8;k++)if(!xs.includes(k)&&xs.every((x,i)=>adj(i,xs.length)==ad2(x,k)))rr(xs.concat(k))}rr([]);return ans}
let perm=(w,p)=>bits(w).reduce((s,i)=>s|1<<p[i],0),ps=isos(M,M,dr,dr).map(v=>[...v,0]).concat(isos(M,T,dr,dc).map(v=>[...v,1]));let pr=ps.map(([p,q,t])=>[Array.from({length:256},(_,w)=>perm(w,p)),Array.from({length:256},(_,w)=>perm(w,q)),t]);return {ps:pr,key(r,c,rows,pa,na){let mi=null;for(let [p,q,t] of pr){let f=w=>t?(p[w&255]<<8)|q[w>>8]:p[w&255]|q[w>>8]<<8,a=t?q[c]:p[r],b=t?p[r]:q[c];
let h=rows.map(f).sort((a,b)=>a-b).join(),p0=pa.map(f).sort((a,b)=>a-b).join(),n0=na.map(f).sort((a,b)=>a-b).join();for(let flag of [0,1]){let k=flag?[255^a,255^b,h,n0,p0].join(';'):[a,b,h,p0,n0].join(';');if(mi==null||mi>k)mi=k}}return mi}}}

function p19(B,p,q){let {bits,pc,M,T,dr,dc}=B,A=bits(p),L=bits(255^q),pack=(v,l)=>l.reduce((s,i,j)=>s|((v>>i&1)<<j),0),G=A.map(i=>pack(M[i],L)),L1=T.map((_,j)=>0);function sides(inds,edge,DE,xd){let ds=inds.map(i=>pc[xd[i]&edge]),pairs=DE.filter(t=>(t&inds.reduce((s,x)=>s|1<<x,0))==t),res=[];
for(let opt=0;opt<(1<<pairs.length);opt++){let K=bits(opt).map(a=>pack(pairs[a],inds)),r=ds.map((v,i)=>v-K.filter(w=>w>>i&1).length),z=K.length+1;if(r.some(x=>x<0)||z>6)continue;let o=Array(z).fill(0).concat(K,...r.map((x,i)=>Array(x).fill(1<<i)));if(o.length===6)res.push(o.sort((a,b)=>a-b))}return res}
let pos=sides(A,q,dr,M),neg=sides(L,255^p,dc,T);return {A,G,pos,neg}}
function gen19(B,g,pa,na,visit,e=19){let {pc,bits}=B;let G=g.slice(),t=Array.from({length:4},(_,i)=>g.reduce((s,w,j)=>s|((w>>i&1)<<j),0));
let raw=G.map((v,i)=>v|(pa.reduce((s,w,j)=>s+((w>>i&1)<<j),0)<<4)).concat(na);let all=Math.pow(2,6),need=pa.map(w=>4-pc[w]),dx=Array(6).fill(0);
function rec(i){if(i==6){visit(raw);return}
let old=na[i];for(let c=0;c<64;c++)if(pc[c]==4-pc[old]){let mask=old|(c<<4);if(raw.slice(0,4+i).some(w=>pc[w&mask]>2))continue;
if(need.some((n,j)=>dx[j]+(c>>j&1)>n||dx[j]+(c>>j&1)+5-i<n))continue;
if(bits(mask).some(a=>bits(mask).some(b=>a<b&&raw.slice(0,4+i).filter(w=>(w>>a&1)&&(w>>b&1)).length>=2)))continue;
raw[4+i]=mask;bits(c).forEach(k=>dx[k]++);rec(i+1);bits(c).forEach(k=>dx[k]--)}}
rec(0)}
function Dom(B,R){let {pc,bits}=B,T=R.map((_,i)=>R.reduce((t,r,j)=>t+((r>>i&1)<<j),0)),res=[],ch=0,seen=new Set, nsq=0;for(let i=0;i<10;i++)for(let k=0;k<i;k++)if(pc[R[i]&R[k]]==2)nsq++;
for(let i=0;i<10;i++)for(let j of bits(R[i])){let nb=bits(T[j]).filter(k=>k!=i&&pc[R[k]&R[i]]==2);for(let a=0;a<nb.length;a++)for(let b=0;b<a;b++){let k=nb[a],l=nb[b],c1=(R[k]&R[i])^(1<<j),c2=(R[l]&R[i])^(1<<j);if(c1==c2)continue;let h=R[k]&R[l],p=T[bits(c1)[0]]&T[bits(c2)[0]];if(pc[h]!=2||pc[p]!=2)continue;let P=p|1<<k|1<<l,Q=h|c1|c2;if(pc[P]!=4||pc[Q]!=4)continue;let x=P*1024+Q;if(seen.has(x))continue;seen.add(x);if(bits(P).reduce((s,z)=>s+pc[R[z]&Q],0)!=11)continue;let Fp=1023^P,Fq=1023^Q,ds=bits(Fp).map(z=>pc[R[z]&Q]),dt=bits(Fq).map(z=>pc[T[z]&P]);if([...ds,...dt].some(v=>v>2)||ds.filter(v=>v==2).length>1||dt.filter(v=>v==2).length>1)continue;let F=0;for(let r of bits(Fp))for(let s of bits(Fp))if(r<s){let tt=R[r]&R[s]&Fq;if(pc[tt]==2)F+=pc[R[r]&Fq]+pc[R[s]&Fq]+bits(tt).reduce((a,j)=>a+pc[T[j]&Fp],0)-8}res.push([P,Q,F,ds.includes(2)||dt.includes(2)]);}}
return [nsq-15,res]}
function tariffs19(B,R,L){let {pc,bits}=B;let nei=(p,n)=>bits(p).reduce((s,i)=>s+pc[R[i]&n],0),dat=L.map(([p,n,F,hi])=>({p,n,F,hi})),s=dat.length,ev=dat.map(()=>0);
for(let i=0;i<s;i++)for(let j=0;j<i;j++){let a=dat[i],b=dat[j],p=a.p&b.p,n=a.n&b.n,l=pc[p],m=pc[n];
let bad=l==4||m==4;if(l==3&&m==3){let area=nei(p,n),squares=0;let V=bits(p);for(let i=0;i<3;i++)for(let j=0;j<i;j++)squares+=pc[R[V[i]]&R[V[j]]&n]==2;
bad=nei(a.p^p,b.n^n)>0||nei(b.p^p,a.n^n)>0||!((area==6&&squares==0)||(area==7&&squares==2))}
if(bad){ev[i]|=1<<j;ev[j]|=1<<i}}
let cache=new Map(),solve=x=>{if(!x)return [0,0,0,0];if(cache.has(x))return cache.get(x);let k=31-Math.clz32(x&-x),xb=x^(1<<k);let v=solve(xb),w=solve(xb&~ev[k]),a=dat[k],d=[1,a.F,a.hi?1:0,a.hi?a.F:0];let y=v.map((n,i)=>Math.max(n,w[i]+d[i]));cache.set(x,y);return y};return solve((1<<s)-1)}
const b=boxbase(),os=can16(b).ps,valid=[];for(let p=0;p<256;p++)for(let q=0;q<256;q++)if(b.pc[p]==4&&b.pc[q]==4&&b.bits(p).reduce((s,i)=>s+b.pc[b.M[i]&q],0)==5)valid.push(p*256+q);const roots=[...new Set([165,180].flatMap(q=>os.map(([P,Q,t])=>t?(255^Q[q])*256+(255^P[30]):P[30]*256+Q[q])))].sort((a,b)=>a-b);assert.deepEqual(roots,valid);
const out={},hist={};for(let q of [165,180]){let g=p19(b,30,q);for(let P of g.pos)for(let N of g.neg)gen19(b,g.G,P,N,R=>{let [m,L]=Dom(b,R),v=tariffs19(b,R,L);hist[m]=(hist[m]||0)+1;out[m]??=[0,0,0,0];out[m]=out[m].map((z,i)=>Math.max(v[i],z))})}assert.deepEqual(Object.values(hist),[16,812,4896,13224,20788,17368,8664,1680,104,12]);assert.deepEqual(Object.values(out),[[3,90,0,0],[5,196,5,196],[6,230,5,200],[7,271,6,234],[8,310,6,268],[10,460,10,460],[10,414,8,352],[12,474,10,440],[8,368,4,208],[12,520,4,200]]);console.log('16 labeled cuts; rooted 020 endpoint totals',hist,'per b: X, sumF, X_high, sumF_high',out);