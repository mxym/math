# The full high-angle demand needs no positive cubical product-seven payments

On the final exactly-seven rank38 palette use the pure high-angle tariff, definitions, single/double inventories and integer certificate of 634ea566b994788bf697e9a64678fe1b31dc59e0. No new assumption on the support of any neutral field, or on the existence of a common square beyond the flags actually counted, is made. Write K_a for the number of pairs of actual 020 lines with a marked *physical common alternating cube* and aligned product a; the two representatives are co-oriented on that cube. Each pair carrying several common cubes pays on every one of them. Thus K_7=K71+K72 and K_13=0 by the signed Fano 6+7 chart in 4b20bc3f78c90b011ae49754683bb7012f88e5b0.

At each cube C choose one sign on its two shores, orient all m actual carrying lines accordingly, and write their fields as z_C+h_i. The norm of the private vector h_i is twelve. The fourth neighbor of every one of the eight cube corners in its 4-regular field must be a singleton-contact vertex: it cannot meet the other sign of the cube by same-sign independence, nor another member of the same cube shore by its host common-neighbor saturation. It is charged with the sign opposite to its corner. All eight such private vertices in one field are distinct. Conversely any private nonzero at a singleton-contact vertex uses such a slot; the four other occupied private sites are blind to the cube. Consequently at every singleton-contact site, all marking values there have one fixed sign. The squared sum over all singleton sites in ||Σ_i h_i||² is at least 8m, and the sum over blind sites is nonnegative. Co-oriented fields with product a satisfy h_i·h_j=a−8. Expansion gives Σ_{i<j}(a_{ij}−8)≥−2m. Let L(C) count all pairs in this cube with aligned product ≤6 (not just the exact-six, two-opposition pairs that were charged extra). There is no product eight (no genuine 024; a raw norm24 double shifts to absolute charge-one norm≤19) or eleven (no genuine 018); the possible high products are 7,9,10,12,13, with no cubical 13. Therefore, writing all counts on the right locally,
                   2 L(C) + K_7(C) ≤ 2m + K_9(C) + 2K_10(C) + 4K_12(C).
This is stronger than bounding the cubical low graph by the complement of a Turán graph. More exactly the RHS on the right can be decreased by Σ_s binom(m_s,2) + ||Σ_i h_i restricted to blind sites||²/2 + Σ_low(6−a), where m_s counts carriers at singleton vertex s. In particular the first slack is at least 8β(m,6) since each cube corner has exactly six singleton-contact sites, and each carrier uses one. These optional improvements are not needed here.

In the old pure high-angle proof, the cubical excess is bounded by 20Σ_C L(C) because 20 is the extra cost on a cubic product-six pair relative to the ordinary double bound. As before Σ_C m ≤ (5/2)B, where B=Σ_f b(f) over all unoriented physical 020 lines. Replacing only that estimate leaves the same certified RHS and gives the stronger necessary inequality
          H_hi − 10K_7 + 10K_9 + 20K_10 + 40K_12 + 9P1 + 28P2 ≥ 357523 + 22B.
Here H_hi is the full DIRECT five-site flag stock, not the previous direct-plus-cubical tariff; P1,P2 count actual parallelograms at doubled norm28 diagonals. No positive K7 payment remains (a real K7 instead costs 10); it is not valid to discard the direct flags at product seven. This alone gives no contradiction.

For an immediately usable numerical inventory, the original signed shore enumeration in 4b20bc3f78c90b011ae49754683bb7012f88e5b0 rerun with precisely these cubical coefficients yields
     62 M71 + 98 M72 + 172 M9 + 320 M10 + 848 M12 + 672 M13 + 9P1 + 28P2 ≥ 357523 + 22B.
Here M_x are unordered physical cosquare pairs, without any factor for their multiple flags. The corresponding previous coefficients were 112,148,202,320,848,672. The change at 7 remains valid with negative coefficient: the optimization caps the direct-plus-signed-cube value together, and the search's early-out uses max(0,price) to maintain a genuine upper. With separate Fano cross-bin accounting, the certified intermediate lower bounds 357523/31320/23652 for d=0/1/2 Fano lines still apply to the NEW intermediate tariff: all Fano direct, cubical (zero), and 4-line prices are unchanged, and the 108 within-bin certificates are direct, not cubical. More precisely those within-bin direct certificates are at products 9,10 or 12; the possible negative product-seven cubic term in the *whole* intermediate tariff must either be kept separate or bounded. Pairwise the combined direct score 3 or 4 per flag and minus 10 per cube is nonnegative at seven: the cube alone supplies 24 five-site flags of that very pair, more than enough, and there is at most one cube for j=1 or j=2 (ninth site has degree one as in 52c0f7538ef8ae2d17c36049ff7c49d1224a283a). Thus the same lower-bound aggregation is safe. The figures are weighted flag/rectangle prices, not numbers of graphs or of distinct 020s.

The following is the original exact enumeration with the four revised coefficients and the safe pruning comparison; limitations on the allowed shore sizes/edge counts and the Fano chart are unchanged from the publicly pinned source.

```javascript
function ex(n,m,Smax,sign,price){const np=1<<n,pc=Array.from({length:np},(_,q)=>q.toString(2).replace(/0/g,'').length),r=[],d=Array(n).fill(0),co=Array(n*n).fill(0),pairs=Array.from({length:np},(_,q)=>{let x=[];for(let i=0;i<n;i++)if(q>>i&1)for(let j=0;j<i;j++)if(q>>j&1)x.push(i*n+j);return x}),v=Array.from({length:np},(_,q)=>Array.from({length:n},(_,i)=>i).filter(i=>q>>i&1));let mx=-1,best,leaves=0;function leaf(){leaves++;let F=0,ns=0;for(let i=0;i<m;i++)for(let j=0;j<i;j++){let t=r[i]&r[j];if(pc[t]==2){ns++;F+=pc[r[i]]+pc[r[j]]+d[v[t][0]]+d[v[t][1]]-8}}if(F*sign+Math.max(price,0)*n<=mx)return;let c=0;for(let s=0;s<np;s++)if(pc[s]==4){let H=Array(n).fill(0);for(const rr of r){let t=rr&s;if(pc[t]==3)H[v[t^s][0]]++}let cc=1;for(let i of v[s])cc*=H[i];c+=cc}let u=F*sign+price*c;if(u>mx){mx=u;best=[F,c,ns,[...r],d.slice()]}}function add(z){r.push(z);for(let i of v[z])d[i]++;for(let k of pairs[z])co[k]++}function rm(z){r.pop();for(let i of v[z])d[i]--;for(let k of pairs[z])co[k]--}for(let k=2;k<=Math.min(4,n);k++){let M=Array.from({length:np},(_,i)=>i).filter(i=>pc[i]<=k);M.sort((a,b)=>pc[b]-pc[a]||a-b);let first=(1<<k)-1;add(first);function rec(i,t,e){if(e>Smax)return;if(i==m){leaf();return}for(let j=t;j<M.length;j++){const x=M[j];if(pc[x]+e>Smax||v[x].some(b=>d[b]>=4)||pairs[x].some(b=>co[b]==2)||r.some(z=>pc[z&x]>2))continue;add(x);rec(i+1,j,e+pc[x]);rm(x)}}rec(1,0,k);rm(first)}return [n,m,Smax,sign,mx,best,leaves]}
for(const [a,s,w,WANT] of [[7,8,3,62],[7,9,4,98],[9,9,6,172],[10,10,8,320],[12,12,12,848]]) {
 let best=-1, run=[];
 for(let n=2; 2*n<=s;n++){
  let m=s-n, lim=4*n;
  if(a===12) lim=Math.min(lim,8+[0,4,8,10,12][Math.min(10-n,10-m)]);
  let x=ex(n,m,lim,w,({7:-10,9:10,10:20,12:40})[a]); best=Math.max(best,x[4]);run.push([n,m,lim,x[4],x[6]]);
 }
 
 if(best!==WANT)throw Error('cap'); console.log(a,s,JSON.stringify(run),'max',best);
}
{
 const N=6,pc=x=>x.toString(2).replace(/0/g,'').length;
 const masks=Array.from({length:64},(_,i)=>i).filter(i=>pc(i)===3), 
  pairs=Array.from({length:64},(_,i)=>i).filter(i=>pc(i)===2),
  fours=Array.from({length:64},(_,i)=>i).filter(i=>pc(i)===4);
 let H={},best=-1,count=0,A=[];
 function run(start){
  if(A.length===7){
   const d=Array.from({length:6},(_,i)=>A.filter(x=>x&(1<<i)).length);
   if(d.slice().sort().join('')!=='333444')return;
   let F=0,C=0;
   for(let p of pairs){
    let cs=A.filter(a=>(p&a)===p).length;
    if(cs>2)return;
    if(cs===2){let a=0;for(let i=0;i<6;i++)if(p&(1<<i))a+=d[i];F+=a-2}
   }
   for(let s of fours)if(masks.filter(q=>(q&s)===q).every(q=>A.includes(q)))C++;
   count++;H[F+','+C]=(H[F+','+C]||0)+1;best=Math.max(best,14*F+40*C);return;
  }
  for(let i=start;i<=20-(7-A.length);i++){A.push(masks[i]);run(i+1);A.pop()}
 }
 run(0);if(count!==3000||best!==672||Object.keys(H).some(k=>!k.endsWith(',0')))throw Error('Fano degree chart');
 console.log('13 13',count,H,'max',best);
}


```