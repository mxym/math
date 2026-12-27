'use strict';const assert=require('node:assert/strict');
const I=Array.from({length:8},(_,i)=>i),C=[53,77,83,106,154,166,169,212],T=I.map(j=>I.reduce((z,i)=>z+((C[i]>>j&1)<<i),0)),ls=(m)=>I.filter(i=>m>>i&1),perm=(a,f,p=[])=>{if(!a.length){f(p);return;}for(let i of a)perm(a.filter(x=>x!==i),f,p.concat(i));},n=x=>{let t=0;while(x){x&=x-1;t++;}return t;};
function autos(B,B2){let t=[];perm(I,p=>{let z=p.map(i=>B[i]),D=I.map(j=>I.reduce((z,i)=>z+((B2[i]>>j&1)<<i),0)),G=I.map(j=>I.reduce((z,i)=>z+((B[p[i]]>>j&1)<<i),0)),q=D.map(v=>G.indexOf(v));if(q.some(u=>u<0))return;t.push(p.concat(q.map(x=>8+x)));});return t;}const self=autos(C,C),tr=autos(C,T);if(!tr.length)throw Error('not iso');console.log('AUT',self.length,tr.length);
const A=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>i<8&&j>=8?C[i]>>(j-8)&1:i>=8&&j<8?C[j]>>(i-8)&1:0));let dict=new Map;
for(let x of I)for(let y of I)if(x!==y)for(let z of I)if(z!==x&&z!==y)for(let e of I.map(v=>v+8))for(let w of I.map(v=>v+8))if(w!==e&&A[e][x]+A[e][y]>=1&&!A[w][x]&&!A[w][y]&&!A[e][z]&&A[w][z]){
let k=[x,y,e,z,w],key=self.map(g=>k.map(i=>String.fromCharCode(65+g[i])).join('')).sort()[0];if(!dict.has(key))dict.set(key,k);}
let kinds=[...dict.values()];console.log('KINDS',kinds.length);function roots(K){let o=[];for(let p of I)for(let q of I.map(i=>i+8))if(!K.includes(p)&&!K.includes(q)&&!A[p][q]){
let t=[];for(let swap=0;swap<16;swap++)if(swap!==p&&swap!==q&&!A[swap][p]&&!A[swap][q]){
let v=K.map(x=>swap===x?'S':A[x][p]||A[x][q]?'T':'W').join('');if(!t.includes(v))t.push(v);}
o.push({p,q,t});}return o;}
function matching(E,m){let q=Array(m).fill(-1),z=0;for(let i=0;i<E.length;i++){let vis=new Set;function f(h){for(let j of E[h])if(!vis.has(j)){vis.add(j);if(q[j]<0||f(q[j])){q[j]=h;return 1;}}return 0;}z+=f(i);}return z;}

const native=Array.from({length:16},(_,i)=>i),scan=x=>native.filter(i=>x>>i&1),pop=n,nb=native.map(i=>A[i].reduce((z,v,j)=>z+(v<<j),0)),amps=native.map(i=>i<8?1:-1),em=[];
for(let m=0;m<65536;m++){let h=n(m&255);if(h>2||h!==n(m>>8))continue;let v=scan(m);if(v.some(i=>v.some(j=>j<i&&n(nb[i]&nb[j])+A[i][j]>=2))||native.some(i=>n(m&nb[i])+(m>>i&1)>2))continue;em.push(m);}console.log('E',em.length);
function rset(K){let r=[];for(let p of I)for(let q of I.map(h=>h+8))if(!A[p][q]&&!K.includes(p)&&!K.includes(q)){let rb=[];for(let v of native)if(v!==p&&v!==q&&!A[v][p]&&!A[v][q]){let W=native.map(i=>i===p||i===q?amps[i]:i===v||A[i][p]||A[i][q]?0:-amps[i]),wm=W.reduce((a,s,i)=>a+(+(s!==0)<<i),0);rb.push({sw:v,W,wm});}r.push({p,q,rb});}return r;}
const MM=new Map;function cand(K,delta,root,other,eh){let key=[...K,delta,root,other,eh].join(',');if(!MM.has(key)){let mask=K.concat(root,other).reduce((m,i)=>m|1<<i,0),hit=K.reduce((z,i,k)=>z|((delta>>k&1)<<i),0)|(1<<eh);MM.set(key,em.filter(m=>(m&mask)===hit));}return MM.get(key);}
function ff(K,G,root,R,ss,tt,eps){let opts=[];let {p,q}=root,{p:r,q:t}=R,sg=native.map(i=>amps[i]*eps),w=tt.W,sw=ss.sw;let mk=i=>K.reduce((z,a,k)=>z+(A[i][a]<<k),0);
let pm=cand(G,mk(p),r,t,eps===1?t:r),qm=cand(G,mk(q),r,t,eps===1?r:t);let F=native.map(u=>{let k=G.indexOf(u);return k<0?0:amps[K[k]];});
let co=eps===1?1:2,sq=eps!==1;
for(let a of pm){if((a&nb[eps===1?r:t])||n(a&tt.wm)>2||scan(a).some(v=>eps*w[v]>0))continue;for(let b of qm){if((b&nb[eps===1?t:r])||n(b&tt.wm)>2||scan(b).some(v=>eps*w[v]<0)||n(a&b)>2)continue;
let pos=[],neg=[],ok=true;for(let u of native){let h=((b>>u)&1)-((a>>u)&1)-F[u]-eps*w[u];if(h&&h!==sg[u]){ok=false;break;}let ix=G.indexOf(u);if(ix>=0&&h!==(K[ix]===sw?-amps[sw]:0)){ok=false;break;}if(h===1)pos.push(u);if(h===-1)neg.push(u);}
if(ok&&pos.length===co&&neg.length===co&&(!sq||pos.every(x=>neg.every(y=>A[x][y]))))opts.push([a,b]);
}}return opts;}
function psd(M){const n=M.length;let Q=M.map(x=>x.map(BigInt)),prev=1n;for(let i=0;i<n;i++){let d=Q[i][i];if(d<0n)return false;if(d===0n){if(Q[i].slice(i+1).some(x=>x!==0n))return false;continue}for(let j=i+1;j<n;j++)for(let k=j;k<n;k++){let z=d*Q[j][k]-Q[i][j]*Q[i][k];if(z%prev!==0n)throw Error('division');Q[j][k]=z/prev;}prev=d;}return true;}

let stage0=0,leaves=0,survivors=0,fin=[];const RR=kinds.map(rset);let DIST={},BY={},rej=0;
function physical(K,G,u,v,s,t,eps,pf,pg){let ids=srcmap(K,G),n=27,off=ids[1],map=Array.from({length:n},()=>new Int8Array(n).fill(-1)),wr=Array(n),fields=Array.from({length:n},()=>Array(4).fill(0)),R=[u.p,u.q,off[v.p],off[v.q]];
for(let i of native){wr[i]=s.W[i];wr[off[i]]=eps*t.W[i];fields[i][0]=amps[i];fields[i][1]=i===u.p||i===u.q?amps[i]:i===s.sw?-amps[i]:0;fields[off[i]][2]=amps[i]*eps;fields[off[i]][3]=i===v.p||i===v.q?amps[i]*eps:i===t.sw?-amps[i]*eps:0;}
for(let i of native){let X=((pf[1]>>i)&1)-((pf[0]>>i)&1),Y=((pg[1]>>i)&1)-((pg[0]>>i)&1);fields[off[i]][1]=X-wr[off[i]]-fields[off[i]][0];fields[i][3]=eps*Y-wr[i]-fields[i][2];}
function put(x,y,k){if(map[x][y]!==-1&&map[x][y]!==k)return false;map[x][y]=map[y][x]=k;return true;}
for(let i of native)for(let j of native){if(!put(i,j,A[i][j])||!put(off[i],off[j],A[i][j]))throw Error('intersection');}
for(let i of native){if(!put(u.p,off[i],pf[0]>>i&1)||!put(u.q,off[i],pf[1]>>i&1)||!put(off[v.p],i,pg[0]>>i&1)||!put(off[v.q],i,pg[1]>>i&1))return null;}
for(let i=0;i<n;i++)for(let j=0;j<i;j++)if((wr[i]&&wr[i]===wr[j]||fields[i].some((v,k)=>v&&v===fields[j][k]))&&!put(i,j,0))return null;
let neigh=map.map(row=>row.reduce((m,v,j)=>m|((v===1)<<j),0));function bitlen(x){let h=0;while(x){x&=x-1;h++;}return h;}
for(let i=0;i<n;i++)for(let j=0;j<i;j++){let cn=bitlen(neigh[i]&neigh[j]);if(cn>2||cn===2&&!put(i,j,0))return null;}
for(let i=0;i<n;i++)for(let k=0;k<4;k++){let cnt=[0,0];for(let j=0;j<n;j++)if(map[i][j]===1&&fields[j][k])cnt[fields[j][k]>0?1:0]++;if(!fields[i][k]&&Math.max(...cnt)>2||fields[i][k]&&Math.max(...cnt)>4)return null;}
let E=[...fields.keys()];let F=fields.map((v,i)=>[wr[i],...v]),tprod=eps,Gr=[[20,-3,-3,-3,-3],[-3,16,1,tprod,3-tprod],[-3,1,16,3-tprod,tprod],[-3,tprod,3-tprod,16,1],[-3,3-tprod,tprod,1,16]],five=[0,1,2,3,4];function exact(S){let M=five.map(u=>Gr[u].map(x=>9*x).concat(S.map(v=>63*F[v][u]))).concat(S.map(i=>five.map(u=>63*F[i][u]).concat(S.map(j=>7*(27*(i===j)-9*map[i][j]+1)))));return psd(M)&&psd(S.map(i=>S.map(j=>11*(4*(i===j)+map[i][j])-2)));}let S=native.concat([off[v.p],off[v.q]]),T=off.concat([u.p,u.q]);if(!exact(S)||!exact(T))return null;
for(let L of [S,T])for(let i of E)if(!L.includes(i)&&L.every(k=>map[i][k]>=0)&&!exact(L.concat(i)))return null;
const privateF=native.filter(i=>!K.includes(i)),privateG=native.filter(i=>!G.includes(i));
const ED=E.map(i=>E.reduce((m,j)=>m+((map[i][j]===1)*2**j),0)),ZERO=E.map(i=>E.reduce((m,j)=>m+((map[i][j]===0)*2**j),0));const Wpos=E.filter(i=>wr[i]===1),Wneg=E.filter(i=>wr[i]===-1);
function ds(z,i){return 3*(i===z)-map[z][i];}let wK=K[4],zK=K[3];let H=E.map(i=>ds(K[0],i)+ds(K[1],i)-fields[i][0]-eps*fields[i][2]),Yz=E.map(i=>ds(zK,i)-fields[i][0]+eps*fields[i][2]),Yw=E.map(i=>ds(wK,i)+fields[i][0]-eps*fields[i][2]);
if(H.filter(v=>v===1).length!==3||[H,Yz,Yw].some(a=>a.some(v=>Math.abs(v)>1)))throw Error('invalid charge boards');
let Fd=E.map(i=>[wr[i],...fields[i],H[i],Yz[i],Yw[i]]),angles=Array.from({length:8},(_,h)=>{let P=Fd.filter(v=>v[h]===1).length,M=Fd.filter(v=>v[h]===-1).length,tot=h===0?[10,10]:h<=4?[8,8]:h===5?[3,25]:[7,18];return [tot[0]-P,tot[1]-M]});if(angles.some(d=>Math.min(...d)<0))return null;
function validfield(i,h,nn,zz){let s=Fd[i][h],lo=[0,0],hi=[0,0];for(let j of E){let z=Fd[j][h];if(z){let a=+(z<0);if(nn>>j&1)lo[a]++;if(!(zz>>j&1))hi[a]++;}}for(let a=0;a<2;a++)hi[a]+=angles[h][a];
if(h<=4){if(s>0)return lo[0]===0&&lo[1]<=4&&hi[1]>=4;if(s<0)return lo[1]===0&&lo[0]<=4&&hi[0]>=4;let c=h===0?5:2;return Math.max(...lo)<=Math.min(c,...hi);}
let q=h===5?2:1,d=4*s+2*q;
if(Math.max(lo[0],lo[1]-d)>Math.min(hi[0],hi[1]-d))return false;
if(h>=6&&s===1&&lo[0]>1)return false;if(h===5&&s===1&&lo[0]>1)return false;return true;}
let dom=[...privateF.map(i=>[i,off]),...privateG.map(i=>[off[i],native])].map(([i,id])=>em.map(m=>{let q=ED[i],z=ZERO[i];for(let a of native){if(m>>a&1)q|=1<<id[a];else z|=1<<id[a];}return [q,z,m];}).filter(([q,z])=>!(q&z)&&Fd[i].every((v,h)=>validfield(i,h,q,z))).map(([q,z,m])=>q));
let V=privateF.concat(privateG.map(i=>off[i]));let poss=Array.from({length:V.length},(_,i)=>Array.from({length:V.length},(_,j)=>i===j?null:dom[i].map(x=>dom[j].map(y=>{
let u=V[i],v=V[j],ad=x>>v&1;if((y>>u&1)!==ad||bitlen(x&y)>2-ad)return 0;
if(ad){if(i<11&&j<11&&bitlen(x&off.reduce((z,v,k)=>z+((k<8)*2**v),0))===2&&bitlen(y&off.reduce((z,v,k)=>z+((k<8)*2**v),0))===2)return 0;if(i>=11&&j>=11&&bitlen(x&255)===2&&bitlen(y&255)===2)return 0;}
return 1;}))));
function completeOutside(){let rows=[],nn=map.map(row=>row.reduce((m,x,j)=>m+((x===1)*2**j),0)),s5=K.reduce((m,i)=>m+2**i,0),GG=em.map(m=>native.reduce((z,i)=>z+((m>>i&1)*2**off[i]),0));
for(let a of em)for(let b of GG){if((a&s5)!==(b&s5))continue;let m=a|b;if(E.some(i=>bitlen(m&nn[i])>2-(m>>i&1)))continue;let tags=E.filter(i=>m>>i&1);if(tags.some(i=>tags.some(j=>j<i&&bitlen(nn[i]&nn[j])+map[i][j]>=2)))continue;rows.push(m);}
let fail=[];for(let i of E)for(let j=0;j<i;j++)if(2-map[i][j]-bitlen(nn[i]&nn[j])>0&&!rows.some(m=>((m>>i)&(m>>j))&1))fail.push([j,i]);fin.push([rows.length,fail]);console.log("EXT27",K.join('.'),G.join('.'),rows.length,JSON.stringify(fail));return !fail.length;}
let nodes=0,trial=0;
function ac(a){for(let go=true;go;){go=false;for(let i=0;i<a.length;i++){let d=a[i].filter(x=>a.every((j,t)=>t===i||j.some(y=>poss[i][t][x][y])));if(!d.length)return false;if(d.length<a[i].length)go=true;a[i]=d;}}return true;}
function dfs(ds){nodes++;if(!ac(ds))return false;let i=ds.reduce((k,v,i)=>v.length>1&&(k<0||v.length<ds[k].length)?i:k,-1);if(i<0){trial++;for(let k=0;k<V.length;k++){let v=V[k],nn=dom[k][ds[k][0]];for(let j of E)map[v][j]=map[j][v]=nn>>j&1;}return exact(E)&&completeOutside();}for(let x of ds[i]){let a=ds.map(v=>v.slice());a[i]=[x];if(dfs(a))return true;}return false;}
let cv=dfs(dom.map(z=>z.map((q,i)=>i)));stage0++;leaves+=trial;if(cv)survivors++;if(!cv)return null;
let sig=map.map(row=>row.reduce((m,v,j)=>m|((v===1)<<j),0)),non=map.map(row=>row.reduce((m,v,j)=>m|((v===0)<<j),0));return [sig,non];}
const MC=new Map;function srcmap(K,G){let key=K+';'+G;if(!MC.has(key)){let s=16,m=native.map(i=>{let p=G.indexOf(i);return p<0?s++:K[p];});MC.set(key,[native,m]);}return MC.get(key);}
function compatible(X,Y){return !X[0].some((v,k)=>v&Y[1][k]||X[1][k]&Y[0][k]);}
for(let i=0;i<kinds.length;i++)for(let j=0;j<kinds.length;j++){let K=kinds[i],G=kinds[j].slice();[G[3],G[4]]=[G[4],G[3]];if(K.some((x,a)=>K.some((y,b)=>A[x][y]!==A[G[a]][G[b]])))continue;let LL=[],added=new Set;for(let m=0;m<RR[i].length;m++)for(let k=0;k<RR[j].length;k++){let u=RR[i][m],v=RR[j][k];for(let s of u.rb)for(let t of v.rb){for(let eps of [1,-1]){
if(K.some((a,h)=>s.W[a]!==eps*t.W[G[h]]))continue;let cap=[0,0];if(K.some((a,h)=>!s.W[a]&&a!==s.sw&&G[h]!==t.sw&&(amps[a]===eps*amps[G[h]]||++cap[+(amps[a]>0)]>1)))continue;
let py=ff(K,G,u,v,s,t,eps);if(!py.length)continue;let px=ff(G,K,v,u,t,s,eps);for(let f of py)for(let g of px){let M=physical(K,G,u,v,s,t,eps,f,g);if(!M)continue;let key=m+';'+k+';'+M[0]+';'+M[1];if(!added.has(key))LL.push([m,k,M]),added.add(key);}
}}}
let z=0;function rec(list,u){z=Math.max(z,u);for(let q=0;q<list.length;q++){let [a,b,m]=list[q];rec(list.slice(q+1).filter(([c,d,n])=>a!==c&&b!==d&&compatible(m,n)),u+1);}}rec(LL,0);DIST[z]=(DIST[z]||0)+1;let d=A[K[0]][K[2]]+A[K[1]][K[2]];BY[d]=Math.max(BY[d]||0,z);if(z>=2&&rej++<6)console.log('MAX',K,G,z);if(i%10===0&&j===171)console.log('K',i,DIST);}
console.log('FINALINVERSE',DIST,BY);
assert.deepEqual(DIST,{0:9864});assert.equal(stage0,36);assert.equal(fin.length,2);assert.equal(survivors,0);console.log("FULL",stage0,leaves,fin);console.log('PASS every K2 on an independent 020 four-ticket cube is excluded on its full ordinary-016 union');