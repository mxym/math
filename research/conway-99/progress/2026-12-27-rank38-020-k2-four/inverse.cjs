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
const RR=kinds.map(rset);let DIST={},BY={},rej=0;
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
let sig=map.map(row=>row.reduce((m,v,j)=>m|((v===1)<<j),0)),non=map.map(row=>row.reduce((m,v,j)=>m|((v===0)<<j),0));return [sig,non];}
const MC=new Map;function srcmap(K,G){let key=K+';'+G;if(!MC.has(key)){let s=16,m=native.map(i=>{let p=G.indexOf(i);return p<0?s++:K[p];});MC.set(key,[native,m]);}return MC.get(key);}
function compatible(X,Y){return !X[0].some((v,k)=>v&Y[1][k]||X[1][k]&Y[0][k]);}
for(let i=0;i<kinds.length;i++)for(let j=0;j<kinds.length;j++){let K=kinds[i],G=kinds[j].slice();[G[3],G[4]]=[G[4],G[3]];if(K.some((x,a)=>K.some((y,b)=>A[x][y]!==A[G[a]][G[b]])))continue;let LL=[],added=new Set;for(let m=0;m<RR[i].length;m++)for(let k=0;k<RR[j].length;k++){let u=RR[i][m],v=RR[j][k];for(let s of u.rb)for(let t of v.rb){for(let eps of [1,-1]){
if(K.some((a,h)=>s.W[a]!==eps*t.W[G[h]]))continue;let cap=[0,0];if(K.some((a,h)=>!s.W[a]&&a!==s.sw&&G[h]!==t.sw&&(amps[a]===eps*amps[G[h]]||++cap[+(amps[a]>0)]>1)))continue;
let py=ff(K,G,u,v,s,t,eps);if(!py.length)continue;let px=ff(G,K,v,u,t,s,eps);for(let f of py)for(let g of px){let M=physical(K,G,u,v,s,t,eps,f,g);if(!M)continue;let key=m+';'+k+';'+M[0]+';'+M[1];if(!added.has(key))LL.push([m,k,M]),added.add(key);}
}}}
let z=0;function rec(list,u){z=Math.max(z,u);for(let q=0;q<list.length;q++){let [a,b,m]=list[q];rec(list.slice(q+1).filter(([c,d,n])=>a!==c&&b!==d&&compatible(m,n)),u+1);}}rec(LL,0);DIST[z]=(DIST[z]||0)+1;let d=A[K[0]][K[2]]+A[K[1]][K[2]];BY[d]=Math.max(BY[d]||0,z);if(z>=2&&rej++<6)console.log('MAX',K,G,z);if(i%10===0&&j===171)console.log('K',i,DIST);}
console.log('FINALINVERSE',DIST,BY);
assert.equal(self.length,8);assert.equal(tr.length,8);assert.equal(kinds.length,172);assert.equal(em.length,113);assert.deepEqual(DIST,{0:9828,1:36});assert.deepEqual(BY,{1:1,2:0});console.log('PASS: actual K2 inverses at most one on edge-228 and zero on independent-228');
