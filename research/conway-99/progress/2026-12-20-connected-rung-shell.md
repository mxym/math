# Exclusion of a connected 18-rung triangle shell (2026-12-20)
Research progress, 2026-12-20. Zhang, Yongxian. Local exclusion; graph-existence unresolved. No global graph automorphism, mod-7 rank, or vertex-transitive assumption. Prior work on C2/C3 not used. A short exact JavaScript certificate is included below.

**Hypothesis.** Fix any triangle in a hypothetical SRG(99,14,1,2). In each of its three wings are six pairs of adjacent sites (mates). Assume that each of the matching transfers between two different wings takes every mate pair bijectively to a mate pair and that, after contracting the 18 mate pairs (“rungs”), the cross transfers form ONE 18-cycle. This is equivalent to an 18-rung circular ladder with either twist parity: the position index t∈Z/18 has wing t mod 3, two sites are joined inside each rung, and two arbitrary matched edges go across each neighboring pair of rungs. This is only one family of possible shells. The proof forbids either twist, not all 3,580 original classes or all unions of smaller cycles.

**Why the two-point totals are twist-independent.** Let W be the cubic adjacency on the 36 wing sites and L the 36×18 incidence sending a site to its rung; let H record the 3 wing colors. If B is the 60×36 far-to-wing contact matrix, the SRG block equation gives BᵗB=12I+2J−W−W²−HHᵗ. Each rung contributes at most one contact to a far vertex because its endpoints share their parent and form an edge; each of the two neighbors of a far site in one wing therefore belongs to a distinct rung. U=BL is a binary matrix, each row choosing two positions of each residue mod 3. The cycle C satisfies WL=L(I+C), whatever edge flips were chosen. Multiplying the Gram formula by Lᵗ and L gives the 18×18 rung coincidence matrix
 UᵗU = 20I+8J−4·[same wing]−6C−2C².
In particular the total number over all 60 far sites of unordered marked pairs at cyclic distance d=1,...,9 is (36,108,72,144,144,72,144,144,36). There are 18 position pairs per distance 1–8 and 9 at distance 9, with two-step paths counted in C².

**Integer certificate.** For six selected rungs Y with two per color define score 4+Σ_{unordered r,s∈Y} w_dist(r,s), with w for distances 1..9 equal (7,4,4,0,−1,0,−3,−4,−2). There are exactly binom(6,2)^3=3,375 Y. Direct integer enumeration in the attached checker finds minimum zero (252 words attain it). Hence the sum of all 60 scores is nonnegative; substituting the forced pair totals gives 4·60+7·36+4·108+4·72−144−3·144−4·144−2·36=−12, an integer contradiction. No floating-point LP is needed to verify the proof. Earlier equivalent large weights (167,107,108,11,−25,0,−73,−85,−36) with constant 0 sum to −720; they are superseded by the small certificate. The small support algorithm requires three double loops over the label pairs, etc., and no downloaded code.

**Status on disconnected rung-preserving shells.** All eleven partitions of six into cycle winding numbers k were checked at the level of an aggregated *fractional* relaxation (cycle components have 3k rungs and each far site sees exactly k in that component, also derived from zero variance in the displayed covariance). At this level ten non-single-cycle partitions have a feasible floating-point LP; that does NOT prove any actual contact design or graph exists. Those ten require additional restrictions. The 18-cycle certificate itself is elementary and exact. No historical priority claim is made.

## Exact checker

```javascript
// Exact small certificate, no dependencies. Run: node ladder18.js
const n=18, w=[0,7,4,4,0,-1,0,-3,-4,-2];
const circ=(i,j)=>Math.min(Math.abs(i-j),n-Math.abs(i-j));
const L=(i,j)=>Number(circ(i,j)===1);
const per=Array(10).fill(0), h={};
for(let i=0;i<n;i++)for(let j=0;j<i;j++){
 let l2=0;for(let b=0;b<n;b++)l2+=L(i,b)*L(b,j);
 const pair=8-4*Number(i%3===j%3)-6*L(i,j)-2*l2;
 per[circ(i,j)]+=pair;
}
const choices=[0,1,2].map(r=>{let p=[];for(let i=r;i<n;i+=3)for(let j=i+3;j<n;j+=3)p.push([i,j]);return p;});
for(const a of choices[0])for(const b of choices[1])for(const c of choices[2]){let m=[...a,...b,...c],s=4;for(let i=0;i<6;i++)for(let j=0;j<i;j++)s+=w[circ(m[i],m[j])];h[s]=(h[s]||0)+1;}
const minimum=Math.min(...Object.keys(h).map(Number)),total=4*60+w.reduce((a,t,i)=>a+t*per[i],0);
if(minimum!==0||total!==-12||Object.values(h).reduce((a,b)=>a+b,0)!==3375)throw Error('bad certificate');
console.log(JSON.stringify({pairDistanceTotals:per.slice(1),minimum,total,scoreHistogram:h}));
```
