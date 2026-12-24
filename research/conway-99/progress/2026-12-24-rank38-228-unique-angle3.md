# A true 228 pays at most one Fano–016 angle-three pair

Zhang, Yongxian

In the notation of [the two-source reduction](https://github.com/mxym/math/commit/8a4ccd4db8aa93fca54869b1408c8c782a0958cd), the map from a physical absolute-angle-three Fano/016 pair to g=−f−1_C is **injective**. Here C is the nonpaying matched Hoffman end, and g a unit charge-two norm-28 field with three independent positives. No rank, absence, or symmetry assumption. The reduction below uses both fixed eight-site 016 supports and both actual Fano shores. A negative eigenfield and a charge-two field are not identified merely by a shell count.

## The complete two-source domain

Let P,N be the three positives and 25 negatives of g. For two putative sources write S_i for the eight f_i-positives, Y_i^0 for its five g-zero negatives, and R=P for its three remaining negatives. The set C_i=(N minus S_i) union Y_i^0 is the corresponding Hoffman. The preceding note gives |S_0∩S_1|+|Y_0^0∩Y_1^0|≤2, and each actual S_i as well as its complement in N is independent. The g-negative degree of any vertex in N equals its height h (its number of neighbors in P); each y in P sees eight points of N.

All two-source possibilities for the three P pairs are the following, by the four labelled height profiles in the previous proof, each reproduced independently in the checker:

* No point sees all of P. Its three pairs have six distinct common-neighbor stations T. The two S must each take exactly four of T, whose union is T and whose intersection is two. The profile of each S is (0,4,4,0). The rest of N consists of 12 height-one sites and seven isolated points; four height-one sites lie outside both S.
* One point sees all of P. The other three pair neighbors are distinct. Each S contains the triple point and a different pair of the other three, so their intersection again has size two, and both profiles are (0,5,2,1). N now has one triple point, three double points, 15 height-one sites and six isolates, with five height-one sites outside both S.
* Two points seeing all of P leave no source at all.

Thus the two zero five-sets are disjoint. Label the common P three sites first; keep both eight-by-eight 016 incidence matrices, identifying only the P columns and the two common rows as specified. The distinguished positive root of source i is row zero. Its two common negative Fano vertices B_i are columns 0,1, the P columns are 2,3,4 in some order, and the other three columns 5,6,7 are blind-to-Fano negatives. Derive these matrices from the standard C8 core, choosing the eight adjacent-in-deficiency column pairs and four possible subsets of three blind negatives among the four nonneighbors of the unique common root, as in the earlier proof. Fix both possible orders of the two marked negative columns, permute the nonroot rows and sort separately the three P and three blind columns; this leaves eight necessary labelled representatives. Fix the overall permutation of P using the first source, and test all six assignments for the second. Match exactly two rows of the two matrices, preserving their full P-neighbor label sets, and enforce the required number of pair/triple stations in their union. This covers all overlaps without assuming that an abstract relabelling extends to any graph automorphism.

## Completing only the necessary negative and zero edges

Let H=S_0∩S_1. Each remaining height-one point in N outside the two S has a unique P neighbor. For y∈P the number of these points of color y equals the number of H sites adjacent to y: its eight N neighbors minus the union of its two four-element S-neighborhoods. This fixes their list up to harmless permutations of equal colors. Since both cuts S_i | N minus S_i are independent, the only nontrivial negative-negative adjacency blocks are H versus those remaining leaves, and S_0 minus H versus S_1 minus H. Enumerate all simple row/column matrices with degrees equal to the site heights. Every inserted edge and every existing pair must satisfy the necessary global bound that its number of already displayed common neighbors plus its current adjacency indicator is at most two.

Each z∈Y_i^0 is f_i-negative and has exactly four neighbors in S_i by the 016 support; it has no other neighbor in N since it is in C_i, nor in P since the f_i negative shore is independent. Also z lies outside C_(1−i) and therefore has four neighbors in that Hoffman set. Precisely 4−|N(z)∩H| already lie in N minus S_(1−i); the remaining |N(z)∩H| lie in Y_(1−i)^0. Thus the cross adjacency between the two zero five-sets has known row and column degrees. Their internal sets are independent. Enumerate that small binary matrix as well. Any omitted g-negative isolate is in both Hoffmans and has no contact with either zero five-set.

## Two independent true Fano checks on each board

The Fano negative shore of source i consists of B_i plus five points of N minus S_i (C_i contains seven Fano-negative sites, precisely two f-negative and five f-zero on this shore). Let D_i be its positive-height members among these five; the others are isolated g-negatives. Each y∈P is strictly outside that Fano and outside its blind set, and has exactly one Fano-negative neighbor, which must lie in D_i. Consequently the P-neighborhoods of the chosen D_i partition P, and 1≤|D_i|≤3. Each t∈S_i other than its root is outside Fano and outside the blind set and must see **one** of its negative vertices; the root must see **four**. The omitted isolates cannot see any S_i. This tests all possible D_i without assigning the unused isolates.

Every z∈Y_(1−i)^0 is outside C_i, so it cannot belong to the negative Fano shore of i. Its number of neighbors in B_i∪D_i is therefore either 0 or 1 if outside the Fano, or exactly 4 if in its positive shore. All omitted negative-shore isolates are nonneighbors of z. In the latter case z cannot be adjacent to its fellow Fano positive, the root. Last, the two Fanos are different physical lines since they come from different Hoffman matching edges. Their negative shores share at most two vertices by the three-common-shore closure. In particular |D_0∩D_1|≤2.

The exhaustive counts below use necessary tests only; none of the intermediate boards is claimed to extend to a graph. Consecutive columns are the two-source templates; passing the initial graph common-neighbor quotas; completions of the shared block; completed negative graph; zero-block completions for boards where both first Fano tests have candidates; those having at least one valid choice on each side after the opposite-zero test; and surviving paired Fano choices with at most two common negative vertices.

| Common neighbors of all three P | Templates | Initial | Shared block | Negative graph | Zero block | Both local Fanos | Compatible Fano pairs |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 80 | 44 | 176 | 1,776 | 160 | 0 | **0** |
| 1 | 16 | 16 | 64 | 7,680 | 15,744 | 10,848 | **0** |

This proves A_3≤G228^ind. In the [actual expensive 016 key bound](https://github.com/mxym/math/commit/47920210acd858ddca00c73ddaf598b49ff4737d) one may use
```
P16 = L(H−F) + U_22[0,1] + min(U_24[1]/2,32L,G228^ind).
```
The [radius-26 cutoff](https://github.com/mxym/math/commit/ed1cde4) now gives, on the unrestricted actual 016+337 face, E_(≤26)+Σ_(30≤t≤46, even)j_t ≥ 33,300−min(j_50,P16); the radius-27 version has 47,606 instead. These are demands on a shared short-pair/key inventory. No full rank-38 exclusion is asserted.

## Standalone verifier

Run `node verify.js` (standard Node only).

```javascript
"use strict";
const assert = require("node:assert/strict");
const I = n => Array.from({length:n},(_,i)=>i);
const pc = x => { let a=0; while(x){x &= x-1; a++;} return a; };
function* cmb(A,k,s=0,p=[]) {
  if(!k){yield p;return;}
  for(let i=s;i<=A.length-k;i++)yield* cmb(A,k-1,i+1,p.concat(A[i]));
}
function* permutations(A) {
  if(!A.length){yield [];return;}
  for(let i=0;i<A.length;i++)
    for(const tail of permutations(A.slice(0,i).concat(A.slice(i+1))))yield [A[i],...tail];
}
const M0=[53,77,83,106,154,166,169,212], all=I(8), Y=[0,1,2];
const ms=new Map();let raw=0;
for(const B of cmb(all,2)){
  const both=M0[B[0]]&M0[B[1]];
  if(pc(both)!==1)continue;
  const root=all.find(i=>(both>>i)&1);
  for(const W of cmb(all.filter(j=>!(M0[j]&both)),3)){
    ++raw;
    const P=all.filter(j=>!W.includes(j)&&!B.includes(j));
    for(const bv of [B,B.slice().reverse()]){
      let best=null;
      for(const tail of permutations(all.filter(i=>i!==root))){
        const rho=[root,...tail];
        const m=M0.map(v=>rho.reduce((s,i,k)=>s+(((v>>i)&1)<<k),0));
        const cols=bv.map(j=>m[j]).concat(P.map(j=>m[j]).sort((a,b)=>a-b),
                                          W.map(j=>m[j]).sort((a,b)=>a-b));
        const key=String.fromCharCode(...cols);
        if(best===null||key<best)best=key;
      }
      ms.set(best,Array.from(best,c=>c.charCodeAt(0)));
    }
  }
}
assert.equal(raw,32);assert.equal(ms.size,8);
const forms=[];
for(const M of ms.values())for(const pi of permutations([2,3,4])){
  const h=all.map(i=>pi.reduce((s,j,k)=>s+(((M[j]>>i)&1)<<k),0));
  const hist=I(4).map(j=>h.filter(x=>pc(x)===j).length).join();
  if(!["0,5,2,1","0,4,4,0"].includes(hist))continue;
  forms.push({M,pi,h,one:hist==="0,5,2,1"});
}

// Exactly two common rows, both at marked pair/triple neighbors of P.
// Quotient out common permutation of the three positive points only.
function* templates(){
  for(const f of forms.filter(f=>f.pi.join()==="2,3,4"))for(const g of forms){
    if(f.one!==g.one)continue;
    const U=all.filter(i=>pc(f.h[i])>=2),V=all.filter(i=>pc(g.h[i])>=2);
    for(const [a,b] of cmb(U,2))for(const c of V)for(const d of V){
      if(c===d||f.h[a]!==g.h[c]||f.h[b]!==g.h[d])continue;
      const num=h=>f.h.filter(x=>x===h).length+g.h.filter(x=>x===h).length
                    -(f.h[a]===h)-(f.h[b]===h);
      if(f.one ? num(7)!==1 || [3,5,6].some(h=>num(h)!==1)
               : [3,5,6].some(h=>num(h)!==2)) continue;
      let next=11;
      const R1=all.map(i=>i+3),R2=all.map(i=>i===c?3+a:i===d?3+b:next++);
      const shared=[3+a,3+b],extra=[];
      for(const h of [f.h[a],f.h[b]])for(const y of Y)if((h>>y)&1)extra.push(y);
      function named(o,R,start){
        const Z=I(5).map(i=>start+i), idx=all.filter(j=>!o.pi.includes(j));
        const neg=all.map(j=>o.pi.includes(j)?o.pi.indexOf(j):Z[idx.indexOf(j)]);
        return {...o,R,Z,neg};
      }
      yield {src:[named(f,R1,17),named(g,R2,22)],shared,extra,one:+f.one};
    }
  }
}

function test(T,counts){
  const {src,shared,extra}=T,n=27+extra.length,V=I(n),rows=V.map(()=>0n);
  const bit=V.map(i=>1n<<BigInt(i));
  const adj=(i,j)=>(rows[i]&bit[j])!==0n;
  function toggle(i,j){rows[i]^=bit[j];rows[j]^=bit[i];}
  function common(i,j){let m=rows[i]&rows[j],k=0;while(m){m&=m-1n;k++;}return k;}
  function valid(){for(let i=0;i<n;i++)for(let j=0;j<i;j++)
    if(common(i,j)+Number(adj(i,j))>2)return false;return true;}
  function can(i,j){
    if(adj(i,j)||common(i,j)>1)return false;
    for(let t=0;t<n;t++)if(t!==i&&t!==j){
      if(adj(i,t)&&common(j,t)+Number(adj(j,t))>=2)return false;
      if(adj(j,t)&&common(i,t)+Number(adj(i,t))>=2)return false;
    }
    return true;
  }
  for(const a of src)for(let j=0;j<8;j++)for(let i=0;i<8;i++)
    if(((a.M[j]>>i)&1)&&!adj(a.R[i],a.neg[j]))toggle(a.R[i],a.neg[j]);
  const tail=extra.map((y,k)=>{toggle(y,27+k);return 27+k;});
  counts[0]++;if(!valid())return;counts[1]++;
  const h=i=>Y.filter(y=>adj(i,y)).length;
  // Enumerate simple cross matrices of the required row/column degrees.
  function join(A,B,D,E,done,k=0){
    if(k===A.length){if(E.every(v=>v===0))done();return;}
    const a=A[k],opts=I(B.length).filter(j=>E[j]>0&&can(a,B[j]));
    for(const C of cmb(opts,D[k])){
      let used=[],legal=true;
      for(const j of C){
        if(!can(a,B[j])){legal=false;break;}
        toggle(a,B[j]);E[j]--;used.push(j);
      }
      if(legal)join(A,B,D,E,done,k+1);
      for(const j of used){toggle(a,B[j]);E[j]++;}
    }
  }
  const ex=src.map(a=>a.R.filter(t=>!shared.includes(t)));
  const Nneg=[...new Set(src.flatMap(a=>a.R)),...tail];
  const hits=(t,A)=>A.filter(x=>adj(t,x)).length;
  function fanChoices(a){
    const B=a.neg.slice(0,2),L=Nneg.filter(z=>!a.R.includes(z)),out=[];
    // Extra negative Fano sites of positive height partition the three P labels.
    for(let k=1;k<=3;k++)for(const C of cmb(L,k)){
      if(!Y.every(y=>hits(y,C)===1))continue;
      if(!a.R.every(t=>hits(t,B)+hits(t,C)===(t===a.R[0]?4:1)))continue;
      out.push(C); // other 5-k sites are isolated negative points
    }
    return out;
  }
  join(shared,tail,shared.map(h),tail.map(()=>1),()=>{
    counts[2]++;
    join(ex[0],ex[1],ex[0].map(h),ex[1].map(h),()=>{
      counts[3]++;
      const opts=src.map(fanChoices);
      if(opts.some(o=>!o.length))return;
      const need=src.map(a=>a.Z.map(z=>hits(z,shared)));
      join(src[0].Z,src[1].Z,need[0],need[1],()=>{
        counts[4]++;
        const good=opts.map((op,i)=>op.filter(C=>src[1-i].Z.every(z=>{
          const k=hits(z,C)+hits(z,src[i].neg.slice(0,2));
          return k<2 || (k===4&&!adj(z,src[i].R[0]));
        })));
        if(good.some(o=>!o.length))return;
        counts[5]++;
        for(const A of good[0])for(const B of good[1])
          if(A.filter(i=>B.includes(i)).length<3)counts[6]++;
      });
    });
  });
}
const result=[I(7).map(()=>0),I(7).map(()=>0)];
for(const T of templates())test(T,result[T.one]);
console.log(JSON.stringify(result));
assert.deepEqual(result,[[80,44,176,1776,160,0,0],
                         [16,16,64,7680,15744,10848,0]]);
console.log("PASS: no two distinct normalized Fano/016 angle-three sources of the same actual 228");

```
