# Ordinary 018 slots at rank 38 have at most eighteen occupants

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2) of Seidel rank 38 over F7, at most 18 directed actual 018 fields can have one identical physical rooted four-negative-neighbor slot (p,Q). No absent marking, extra field perpendicular to all occupants or chosen 337 midpoint is assumed. This is not a graph exclusion.

**Application to the physical total.** If N018 counts directed actual 018s, there are 9 N018 records. Let m_s be their number in each rooted slot s and L the number of occupied slots. Then
```
L ≥ ceil(N018/2),
sum_s (m_s−1)_+ ≤ 9 N018 − ceil(N018/2).
```
This only bounds the neutral 018 self-excess if considered alone; when other colors also occur the one-per-occupied-slot cross-color contribution must be restored. In particular it is not an upper bound on all four-color R−B.

**Why this finite problem covers all true slots.** The rank-38 six-dimensional nondegenerate neutral residue form has square determinant ([real-lattice reduction and discriminant](./2026-12-21-rank38-016-root-budget/README.md)), so it is isometric to ordinary dot product on F7^6. The reductions of the occupants have norm 18≡4. Distinct fields have true dot products 7,8,10 by [the all-rank short pair classification](./2026-12-24-018-slot-weighted-two-clusters.md); hence their residues are distinct and have pair products 0,1,3. Give the labels weights 0,1,2 respectively. The same source proves that every four physical occupants have sum of their six edge weights at least two. In particular a forbidden four-set consists of six zero products or of five zeros and one one. These statements use identical *oriented* rooted slots and do not equate opposite residues.

In the finite graph of 16,856 norm-four vectors, join pairs whose dot product is 0,1 or 3. Without the four-set condition its clique number is exactly 19. With the four-set condition the largest number of compatible vertices is exactly 18. Existence of an abstract 18-point configuration only shows that these finite necessary constraints alone cannot prove an upper bound of 17; no actual 018 fields or host graph are constructed.

**Orbit coverage.** The verifier uses standard Witt extension for the nonsingular ambient quadratic space in odd characteristic, equally for degenerate subspaces. Fix a=(2,0,0,0,0,0) by transitivity. A compatible ordered second point has first coordinate 0,4 or 5. Its vector in the orthogonal five-space has a fixed nonzero norm in the first two cases. At 5 it is zero or is nonzero isotropic. An isometry of the one-dimensional spans extends in each nonzero case, giving exactly the four initial ordered pair representatives in the program.

Inductively retain a labelled independent basis for the current prefix span. For a vector v in that span, keep its exact basis coordinates (a pointwise stabilizer fixes it). For v outside the span, group it by its list of products with the basis vectors; its own norm is fixed. Two vectors in this group, appended to the basis, yield isometric bases of their enlarged spans fixing the old prefix, and Witt extends that isometry. Thus one extension per key suffices even if the old span is degenerate. After extending, two unordered prefixes are equivalent if some permutation gives the same Gram matrix *and the same linear relations among their vertices*. For an independent list the latter condition is empty. Otherwise the routine compares canonical reduced row-echelon forms of the matrix whose columns are the ambient coordinates: their row space determines the full space of coefficient relations. This makes the correspondence on the two spans a well-defined isometry, again extendible. At lengths 3,4,5 the resulting complete unordered orbit counts are respectively 12,81,906; the common neighborhoods of the last representatives have between 133 and 339 elements. Crucially the dependent tuples are not merged by Gram matrix alone.

**Clique upper proof from each prefix.** Choose successively the final vertex in a greedy coloring order, extending with only its earlier adjacent vertices. Initial color classes, in that order, are independent; their number on any remaining prefix is a rigorous upper bound on its clique size. Discard a branch only if that bound plus the current size already cannot beat the verified incumbent. The colored version removes a prospective vertex w when it forms a forbidden four-set with the last chosen point and two earlier ones. This is exact: a new violation must contain that last point. The program initializes the same exclusion on the five fixed marks. Every set of at least five includes an enumerated prefix, so no completeness relies on finding examples. The witness for the global incumbent is rechecked at the end.

`node verify.js` requires no packages (integer arithmetic, no SDP or floating tolerance). The uncolored fixed-prefix search visits 1,012,989 branching nodes; the colored pass 851,370 with the recorded ordering. The program prints the residue-only witness as a mathematical countercheck to lowering these finite caps, not as a purported construction.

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
function layer(nodes){let m=new Map();for(let z of nodes)for(let v of oneMore(z.pts,z.basis,z.W)){let k=canon(v.pts,v.basis);if(!m.has(k))m.set(k,v)}return [...m.values()]};function bitclique(V,lower=0){
const n=V.length,L=(n+31)>>5,adj=Array.from({length:n},()=>new Uint32Array(L));for(let i=0;i<n;i++){let v=V[i];for(let j=0;j<i;j++){let w=V[j],d=0;for(let k=0;k<v.length;k++)d+=v[k]*w[k];d%=7;if(d===0||d===1||d===3){adj[i][j>>5]|=1<<(j%32);adj[j][i>>5]|=1<<(i%32)}}}
let best=lower,solution=[],nodes=0;function branch(P,C){
nodes++;let left=P.slice(),order=[],bound=[],color=0,rem=0;for(let i=0;i<L;i++)rem|=left[i];while(rem){color++;let avail=left.slice();rem=0;for(let w=0;w<L;w++)while(avail[w]){let bit=(avail[w]&-avail[w])>>>0,v=32*w+31-Math.clz32(bit);order.push(v);bound.push(color);left[w]&=~bit;avail[w]&=~bit;for(let j=w;j<L;j++)avail[j]&=~adj[v][j]}for(let j=0;j<L;j++)rem|=left[j]}
for(let i=order.length-1;i>=0;i--){if(C.length+bound[i]<=best)return;let v=order[i];let v2=new Uint32Array(L),any=0;for(let j=0;j<L;j++){v2[j]=P[j]&adj[v][j];any|=v2[j]}C.push(v);if(C.length>best){best=C.length;solution=C.slice()}if(any)branch(v2,C);C.pop();P[v>>5]&=~(1<<(v%32))}}
let initial=new Uint32Array(L);for(let i=0;i<n;i++)initial[i>>5]|=1<<(i%32);branch(initial,[]);return {best,solution:solution.map(i=>V[i]),nodes}}
function coloredClique(prefix,W,lower,rule){
 const V=prefix.concat(W), n=V.length,k=prefix.length,L=(n+31)>>5,A=Array.from({length:n},()=>new Uint32Array(L)),Z=Array.from({length:n},()=>new Uint32Array(L)),O=Array.from({length:n},()=>new Uint32Array(L)),U=Array.from({length:n},()=>new Uint8Array(n));for(let i=0;i<n;i++)for(let j=0;j<i;j++){let d=dot(V[i],V[j]);U[i][j]=U[j][i]=d;if(d===0||d===1||d===3){A[i][j>>5]|=1<<(j%32);A[j][i>>5]|=1<<(i%32);if(d!==3){let M=d?O:Z;M[i][j>>5]|=1<<(j%32);M[j][i>>5]|=1<<(i%32)}}}
 let nodes=0,sol=[],best=lower;
 function trim(P,C,t){for(let i=0;i<C.length;i++)for(let j=0;j<i;j++){let a=C[i],b=C[j],sum=U[a][b]+U[a][t]+U[b][t];if(sum>=2)continue;for(let k=0;k<L;k++){let ea=Z[a][k],eb=Z[b][k],et=Z[t][k],kill=ea&eb&et;if(sum===0)kill|=(O[a][k]&eb&et)|(ea&O[b][k]&et)|(ea&eb&O[t][k]);P[k]&=~kill}}}
 function branch(P,C){nodes++;let left=P.slice(),order=[],bound=[],color=0,rem=0;for(let i=0;i<L;i++)rem|=left[i];while(rem){color++;let avail=left.slice();rem=0;for(let w=0;w<L;w++)while(avail[w]){let bit=(avail[w]&-avail[w])>>>0,v=32*w+31-Math.clz32(bit);order.push(v);bound.push(color);left[w]&=~bit;avail[w]&=~bit;for(let j=w;j<L;j++)avail[j]&=~A[v][j]}for(let j=0;j<L;j++)rem|=left[j]}
 for(let i=order.length-1;i>=0;i--){if(C.length+bound[i]<=best)return;let v=order[i];let v2=new Uint32Array(L),any=0;for(let j=0;j<L;j++){v2[j]=P[j]&A[v][j];any|=v2[j]}if(any)trim(v2,C,v);C.push(v);if(C.length>best){best=C.length;sol=C.slice()}if(any)branch(v2,C);C.pop();P[v>>5]&=~(1<<(v%32))}}
 let P=new Uint32Array(L),C=[];for(let i=0;i<n;i++)P[i>>5]|=1<<(i%32);for(let i=0;i<k;i++){if(!(P[i>>5]&(1<<(i%32))))return {best:lower,sol:[],nodes};trim(P,C,i);C.push(i);P[i>>5]&=~(1<<(i%32))}branch(P,C);return {best,sol:sol.map(i=>V[i]),nodes}}
let p3=layer(initial()),p4=layer(p3),p5=layer(p4);assert.deepEqual([V.length,p3.length,p4.length,p5.length],[16856,12,81,906]);assert.equal(Math.min(...p5.map(z=>z.W.length)),133);assert.equal(Math.max(...p5.map(z=>z.W.length)),339);
function check(P,col){for(let i=0;i<P.length;i++){assert.equal(dot(P[i],P[i]),4);for(let j=0;j<i;j++){assert(F.includes(dot(P[i],P[j])));if(col)for(let k=0;k<j;k++)for(let l=0;l<k;l++)assert(dot(P[i],P[j])+dot(P[i],P[k])+dot(P[i],P[l])+dot(P[j],P[k])+dot(P[j],P[l])+dot(P[k],P[l])>=2)}}}
let bound=0,ex=[],nodes=0;for(let s of p5){let r=bitclique(s.W,bound);nodes+=r.nodes;if(r.best>bound){bound=r.best;ex=s.pts.concat(r.solution);check(ex,false)}}assert.equal(bound+5,19);assert.equal(nodes,1012989);console.log('pure maximum',bound+5,'nodes',nodes);
bound=4;nodes=0;ex=[];for(let s of p5){let r=coloredClique(s.pts,s.W,bound);nodes+=r.nodes;if(r.best>bound){bound=r.best;ex=r.sol;check(ex,true)}}assert.equal(bound,18);assert.equal(nodes,851370);console.log('four-set maximum',bound,'nodes',nodes,'finite witness',JSON.stringify(ex));

```

Independent cloud Node replay exactly reproduced the maxima 19 and 18, including 1,012,989 and 851,370 search nodes, and validated the abstract witness; exit zero.
