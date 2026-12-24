# Explicit 016 tariffs for every nine-, ten-, eleven- and twelve-occupant 018 slot

Zhang, Yongxian

At rank 38 let m_s be the number of genuine oriented 018s at a physical good key (positive root p, independent four-neighbor negative set Q). Write t_s for the number of actual product-ten pairs of occupants. Each such pair pays a true physical 016 direction, with the shared global limit Σ_s t_s≤43 L016 for L016 unoriented. This update minimizes this *same* price, not a second independent supply.

The universal local upper bound is m_s≤12 (5a273012). The new local necessary prices are:
```
    m_s       9       10       11       12
    t_s ≥     6        8       14       22
```
These lower bounds were obtained by minimizing on a finite necessary relaxation, not by inferring a lower bound from finding a point set. Witnesses for equality in this relaxation do not certify any realized graph.

Use 5a273012's field residue model in square six-space over F7, the complete Witt/RREF prefix cover of sizes 3,4,5 (12/81/906), proper-color clique branching, diamond exclusion, six-class integer energy on every subset (and t≥2 on every seven), and the necessary QQ-signature test. They are unchanged. For fixed target g, hold an incumbent t*. When current prefix has e ten-edges, each possible next point x contributes a known nonnegative d_x ten-edges into the prefix. Any completion needing k points has final cost at least e plus the k smallest d_x among all current candidates, since omitted candidate-candidate ten-edges are nonnegative. If the coloring supplies fewer than k colors, or this lower bound is at least t*, prune; otherwise branch exhaustively, updating exact edge costs and accepting only completed g-sets passing the necessary QQ test. Thus exhaustion over all 906 prefixes proves no lower cost was missed. The code emits an explicit point set for each finite relaxation minimum. Replay independently with standard node, no packages.

**A sum over all slots.** Let N018 count oriented unit 018 fields (both orientations if both are in the inventory). Each gives at most nine such positive root incidences: equivalently use the actual Σm_s instead of 9N018 if only selected slots/fields are used. Let R18=Σ_s (m_s−1)_+. At seven occupants at least two ten-pairs by the earlier seven-subset rule; at eight the 8 seven-subsets count each ten-edge six times and force at least three. Let E8 count precisely the slots with m_s=8 and t_s=3; write S_i for the number of slots of size i. For each occupied slot the new results imply t_s≥2m_s−12+4[m_s=11]+10[m_s=12]−[m_s=8,t_s=3]. Thus
```
12R18 + 4S_11 + 10S_12 ≤ 10Σ_s m_s + Σ_s t_s + E8
                         ≤ 90 N018 + 43 L016 + E8.
```
At positive sizes ≤5 there is additional literal slack of at least 12−2m_s if needed. E8≤min(S_8,43L016/3,9N018/8); there are no fractional slots. Holding the full m-wise tariffs rather than the summed row is stronger. No four-family global contradiction is asserted.

```js
'use strict';const assert=require('node:assert/strict');
const F=[0,1,3];const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0)%7;const ix=x=>x.reduce((s,c,i)=>s+c*7**i,0);const iv=[0,1,4,5,2,3,6];const add=(a,b)=>((a+b)%7+7)%7;const V=[];for(let n=0;n<7**6;n++){let x=[],z=n;for(let i=0;i<6;i++){x.push(z%7);z=Math.floor(z/7)}if(dot(x,x)===4)V.push(x)}
const a=[2,0,0,0,0,0],bs=[[0,2,0,0,0,0],[4,1,1,0,0,0],[5,1,1,1,2,0],[5,0,0,0,0,0]];
// Explicit coordinates on the span: map of ambient vector ID to its basis coefficients.
function tab(basis){let l=[[[0,0,0,0,0,0],[]]];for(let y of basis){let r=[];for(let [x,c] of l)for(let j=0;j<7;j++)r.push([x.map((t,i)=>(t+j*y[i])%7),c.concat(j)]);l=r}return new Map(l.map(([x,c])=>[ix(x),c.join("")]))}
function oneMore(pts,basis,W){
let span=tab(basis), seen=new Set(), out=[];
for(let w of W){let id=ix(w),dep=span.get(id),key=dep===undefined?"i"+basis.map(x=>dot(w,x)).join(""):"d"+dep;
if(seen.has(key))continue;seen.add(key);out.push({pts:pts.concat([w]),basis:dep===undefined?basis.concat([w]):basis,W:W.filter(x=>F.includes(dot(w,x)))})}
return out;
}
function initial(){return bs.map((b,i)=>({pts:[a,b],basis:i===3?[a]:[a,b],W:V.filter(x=>F.includes(dot(x,a))&&F.includes(dot(x,b)))}))}

const perms=n=>{if(n===0)return [[]];return perms(n-1).flatMap(a=>Array.from({length:n},(_,i)=>a.slice(0,i).concat([n-1],a.slice(i))))};let pp={};function rowkey(P){let M=Array.from({length:6},(_,i)=>P.map(x=>x[i])),r=0,n=P.length;for(let i=0;i<n;i++){let k=r;while(k<6&&!M[k][i])k++;if(k===6)continue;[M[r],M[k]]=[M[k],M[r]];let m=iv[M[r][i]];M[r]=M[r].map(x=>(x*m)%7);for(let j=0;j<6;j++)if(j!==r&&M[j][i]){let z=M[j][i];M[j]=M[j].map((x,k)=>add(x,-z*M[r][k]))}r++}return M.slice(0,r).map(x=>x.join("")).join("/")}
function canon(pts,basis){let n=pts.length,p=pp[n]||=perms(n),D=pts.map(x=>pts.map(y=>dot(x,y))),best="~";for(let pi of p){let str="";for(let i=0;i<n;i++)for(let j=0;j<i;j++)str+=D[pi[i]][pi[j]];if(pts.length!==basis.length)str+="/"+rowkey(pi.map(i=>pts[i]));if(str<best)best=str}return basis.length+":"+best}
function layer(nodes){let m=new Map();for(let z of nodes)for(let v of oneMore(z.pts,z.basis,z.W)){let k=canon(v.pts,v.basis);if(!m.has(k))m.set(k,v)}return [...m.values()]};
function sigOK(ids,U){
let groups=[],used=new Set();for(let i=0;i<ids.length;i++)for(let j=0;j<i;j++)if(U[ids[i]][ids[j]]===3)for(let k=0;k<j;k++)if(U[ids[i]][ids[k]]===3&&U[ids[j]][ids[k]]===3){let tri=[ids[i],ids[j],ids[k]];if(tri.some(x=>used.has(x))||groups.length===3)return false;tri.forEach(x=>used.add(x));groups.push(tri)}
let t=groups.length;for(let i of ids)if(!used.has(i))groups.push([i]);let n=groups.length,D=Array.from({length:n},()=>new Int8Array(n).fill(3));for(let i=0;i<n;i++)for(let j=0;j<i;j++)for(let v of groups[i])for(let w of groups[j])D[i][j]=D[j][i]=Math.min(D[i][j],U[v][w]);
let mask=[];for(let i=0;i<6;i++)for(let j=0;j<i;j++)mask.push((1<<j)|(1<<i));let dis=mask.map(v=>mask.reduce((s,x,i)=>s+(!(v&x)?1<<i:0),0)), all=32767,avail=new Int32Array(n).fill(all);
if(t){for(let i=0;i<t;i++)avail[i]=1<<mask.indexOf(3<<(2*i))}else avail[0]=1;
const pc=v=>{v-=(v>>1)&0x55555555;v=(v&0x33333333)+((v>>2)&0x33333333);return (((v+(v>>4))&0x0f0f0f0f)*0x01010101)>>>24};
function go(A,left){if(!left)return true;let x=-1,b=99;for(let i=0;i<n;i++)if(A[i]>=0){let z=pc(A[i]);if(!z)return false;if(z<b){x=i;b=z}}let choices=A[x];while(choices){let bit=choices&-choices;choices-=bit;let k=31-Math.clz32(bit),B=A.slice();B[x]=-1;let ok=true;for(let i=0;i<n;i++)if(B[i]>=0){let d=D[x][i];if(d===0)B[i]&=dis[k];else if(d===1)B[i]&=~bit;if(B[i]===0){ok=false;break}}if(ok&&go(B,left-1))return true}return false}return go(avail,n)}
function forten(prefix,W,goal,limit){
 const V=prefix.concat(W), n=V.length,k=prefix.length,L=(n+31)>>5,A=Array.from({length:n},()=>new Uint32Array(L)),Z=Array.from({length:n},()=>new Uint32Array(L)),O=Array.from({length:n},()=>new Uint32Array(L)),U=Array.from({length:n},()=>new Uint8Array(n));for(let i=0;i<n;i++)for(let j=0;j<i;j++){let d=dot(V[i],V[j]);U[i][j]=U[j][i]=d;if(d===0||d===1||d===3){A[i][j>>5]|=1<<(j%32);A[j][i>>5]|=1<<(i%32);if(d!==3){let M=d?O:Z;M[i][j>>5]|=1<<(j%32);M[j][i>>5]|=1<<(i%32)}}}
 const lim=1<<17, ee=new Uint8Array(lim),ff=new Uint8Array(lim),pop=new Uint8Array(lim),bf=Array.from({length:18},(_,m)=>Math.max(...Array.from({length:20},(_,i)=>{let k=i+2;return (8*k+13)*m-3*m*m-6*k*(k+1)-48})));for(let [i,z] of [0,-4,-2,-6,-8,-10,-6,0,4,6,14,26,36,58,78,96].entries())bf[i]=Math.max(bf[i],z);for(let i=1;i<lim;i++)pop[i]=1+pop[i&(i-1)];
function addok(C,v){assert(C.length<17);let F=0,E=0,k=C.length,t=1<<k; for(let i=0;i<k;i++){let d=U[v][C[i]];if(d===0)F|=1<<i;else if(d===3)E|=1<<i}for(let a=0;a<t;a++){let m=pop[a]+1,e=ee[t+a]=ee[a]+pop[a&E],f=ff[t+a]=ff[a]+pop[a&F];if(4*e-2*f<bf[m]||(m===7&&e<2))return false}return true}
let nodes=0,sol=[],best=limit,leaves=0;
 function trim(P,C,t){for(let i=0;i<C.length;i++)for(let j=0;j<i;j++){let a=C[i],b=C[j],sum=U[a][b]+U[a][t]+U[b][t];let th=(U[a][b]===3)+(U[a][t]===3)+(U[b][t]===3);if(sum<2)for(let k=0;k<L;k++){let ea=Z[a][k],eb=Z[b][k],et=Z[t][k],kill=ea&eb&et;if(sum===0)kill|=(O[a][k]&eb&et)|(ea&O[b][k]&et)|(ea&eb&O[t][k]);P[k]&=~kill}if(th>=2)for(let k=0;k<L;k++){let ea=A[a][k]&~(Z[a][k]|O[a][k]),eb=A[b][k]&~(Z[b][k]|O[b][k]),et=A[t][k]&~(Z[t][k]|O[t][k]),kill=th===2?(ea&eb&et):((ea&eb)|(ea&et)|(eb&et));P[k]&=~kill}}}
 function branch(P,C,E){nodes++;let left=P.slice(),order=[],bound=[],color=0,rem=0;for(let i=0;i<L;i++)rem|=left[i];while(rem){color++;let avail=left.slice();rem=0;for(let w=0;w<L;w++)while(avail[w]){let bit=(avail[w]&-avail[w])>>>0,v=32*w+31-Math.clz32(bit);order.push(v);bound.push(color);left[w]&=~bit;avail[w]&=~bit;for(let j=w;j<L;j++)avail[j]&=~A[v][j]}for(let j=0;j<L;j++)rem|=left[j]}
 let need=goal-C.length;if(color<need)return;let prices=order.map(i=>C.reduce((s,j)=>s+(U[i][j]===3),0)),mins=prices.slice().sort((a,b)=>a-b);let floor=E;for(let ii=0;ii<need;ii++)floor+=mins[ii];if(floor>=best)return;
 for(let i=order.length-1;i>=0;i--){if(bound[i]<need)return;let v=order[i],nextcost=E+prices[i];if(nextcost<best && addok(C,v)){C.push(v);
 if(need===1){if(sigOK(C,U)){leaves++;best=nextcost;sol=C.slice()}}else{let v2=new Uint32Array(L),any=0;for(let j=0;j<L;j++){v2[j]=P[j]&A[v][j];any|=v2[j]}if(any){C.pop();trim(v2,C,v);C.push(v);branch(v2,C,nextcost)}}C.pop()}P[v>>5]&=~(1<<(v%32))}}
 let P=new Uint32Array(L),C=[],E=0;for(let i=0;i<n;i++)P[i>>5]|=1<<(i%32);for(let i=0;i<k;i++){if(!(P[i>>5]&(1<<(i%32))))return {best,sol:[],nodes,leaves};E+=C.reduce((s,j)=>s+(U[j][i]===3),0);if(!addok(C,i))return {best,sol:[],nodes,leaves};trim(P,C,i);C.push(i);P[i>>5]&=~(1<<(i%32))}branch(P,C,E);return {best,sol:sol.map(i=>V[i]),nodes,leaves}}

let p3=layer(initial()),p4=layer(p3),p5=layer(p4);assert.deepEqual([p3.length,p4.length,p5.length],[12,81,906]);
for(let [goal,want] of [[12,22],[11,14],[10,8],[9,6]]){
 let best=100,win,nodes=0;
 for(let z of p5){let r=forten(z.pts,z.W,goal,best);nodes+=r.nodes;if(r.best<best){best=r.best;win=r.sol}}
 assert.equal(best,want);assert.equal(win.length,goal);let G=win.map(x=>win.map(y=>dot(x,y))),ids=win.map((_,i)=>i),sum=0; assert(sigOK(ids,G));
 for(let i of ids)for(let j of ids)if(i<j){assert(F.includes(G[i][j]));sum+=G[i][j]===3}
 assert.equal(sum,best);console.log('PASS necessary relaxation',goal,best,'nodes',nodes,'example',JSON.stringify(win))
}
```
