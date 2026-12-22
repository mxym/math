# Pricing the direct and cubical high-020 tariffs by ordinary unordered high pairs
This is an UPPER on actual rooted flag multiplicity for each named pair type, not an upper on the number of such pairs, and not exclusion of the palette. Combine independent pure-high demand 634ea566b994788bf697e9a64678fe1b31dc59e0, marked tickets 78088236c19576416b7b5151012cfb925413bb22. On the final rank38 seven-palette let M7j (j=1,2), M9,M10,M12,M13 count unordered physical line pairs related by a common alternating square and the indicated ALIGNED real product. Let j count sites with opposite nonzero signs. For a≥9, the integral neutral difference of norm≤22 necessarily has no doubles (subtract a station gives absolute-charge-one norm≤17<21). At product 7 there must be a double (no true026) and at most two (the usual neutral norm26 double geometry, or the no-two-same-doubles rule: if two +2 at distinct points, subtract both stations, yielding charge2 of norm≤20 for nonneighbors or ≤6 for neighbors). The same excludes three. Then
H_hi+40 K_hi ≤112 M71+148 M72+202 M9+320 M10+848 M12+672 M13.
Each pair can bear many squares and cubes, and they are all included. If the weighted 9P1+28P2 four-field alternative vanishes, the pure demand would in particular force ≥422 ordinary high pairs (not necessarily disjoint); retain that condition.

For one pair orient f,g together, let S be all common sites of equal nonzero sign, |S|=a+j; a bipartite signed core, both shores independent, maximum degree 4, both same-shore pair codegrees at most two. Common alternating squares are exactly the 4-cycles in S. At a 4-cycle Q, a corner-private shared occupied tip is exactly a neighbor in S outside Q. An outside vertex in S cannot meet both same-shore sites of Q, whose two common-neighbor slots are already filled. Thus the number of (Q,corner,tip) is Σ_Q(Σ_{v∈Q}deg_S(v)−8). A common alternating cube contained in S has the same relative sign (any *oppositely* aligned alternating cube at the same physical pair would require j≥8). It is exactly a K4,4 minus a perfect matching; count every distinct choice of eight sites. The direct tariff weight at the pair is j+2(a−6). At product12 the two fields have no opposite sites and their private sets have size eight. If the common smaller shore has n sites (2≤n≤6), the two private shores of f have sizes 10−n and n−2. Counting incidences with the common sites versus the private sites at the 4-regular support of f gives e(S)=8+e(private). For private smaller shore 0,1,2,3,4 an upper on e(private) is respectively 0,4,8,10,12. At 3+5 an eleven-edge chart would put ≥7 pair incidences in the larger shore, while only 6 are available. At 4+4 a vertex of degree 4 bounds the other three on its shore at degree 2, else all degrees ≤3. At angle13 the published full-product (NOT minimal-endpoint-only) structural step in research/conway-99/progress/2026-12-22-min020-angle13-and-Y24-prism-stock.md gives common shores 6+7; larger shore has all degrees three, smaller shore three of degree three and three of degree four. The degree assertion follows because each common positive or negative site is either blind to the Fano private difference (all four neighbors remain shared) or height one (one private neighbor in each source's 020); the larger side has zero blinds, smaller exactly three. The seven distinct 3-subsets of the six sites exhaust the possibilities.

Exhaustive JS replay (no external libraries; Node, or any JS engine with console.log): for n≤m enumerate all nonincreasing weight lists of m incidence masks on n points, retaining all equal-weight ties. Normalize a maximum-weight first mask to an initial segment by permuting n labels; order among remaining masks does not restrict exhaustive coverage. Masks of weight<2 throughout have no cycles. Codegree≤2 is tested in both directions, 4-regular support supplies mask/point degrees≤4. For each 4-mask T on the n shore, a cube has one opposite vertex for each of the four distinct triples T−{i}, and all these vertices must miss its omitted site; taking the product of the four counts counts exactly the cubes. Early exit if F·weight+40n≤current best is safe: each n-shore vertex belongs to at most four cubes, since three of its at most four neighbors determine all three other same-shore sites by their pairwise unique remaining common neighbors. Every cube has four vertices on that shore. For the seven-3-subset Fano chart there are exactly 3,000 labeled-on-six survivors; no common cube appears and at most 48 direct rooted flags. Relies only on physical necessary conditions, not realizability of a maximizing abstract matrix.

```javascript
function ex(n,m,Smax,sign,only){const np=1<<n,pc=Array.from({length:np},(_,q)=>q.toString(2).replace(/0/g,'').length),r=[],d=Array(n).fill(0),co=Array(n*n).fill(0),pairs=Array.from({length:np},(_,q)=>{let x=[];for(let i=0;i<n;i++)if(q>>i&1)for(let j=0;j<i;j++)if(q>>j&1)x.push(i*n+j);return x}),v=Array.from({length:np},(_,q)=>Array.from({length:n},(_,i)=>i).filter(i=>q>>i&1));let mx=-1,best,leaves=0;function leaf(){leaves++;let F=0,ns=0;for(let i=0;i<m;i++)for(let j=0;j<i;j++){let t=r[i]&r[j];if(pc[t]==2){ns++;F+=pc[r[i]]+pc[r[j]]+d[v[t][0]]+d[v[t][1]]-8}}if(F*sign+40*n<=mx)return;let c=0;for(let s=0;s<np;s++)if(pc[s]==4){let H=Array(n).fill(0);for(const rr of r){let t=rr&s;if(pc[t]==3)H[v[t^s][0]]++}let cc=1;for(let i of v[s])cc*=H[i];c+=cc}let u=F*sign+40*c;if(u>mx){mx=u;best=[F,c,ns,[...r],d.slice()]}}function add(z){r.push(z);for(let i of v[z])d[i]++;for(let k of pairs[z])co[k]++}function rm(z){r.pop();for(let i of v[z])d[i]--;for(let k of pairs[z])co[k]--}for(let k=2;k<=Math.min(4,n);k++){let M=Array.from({length:np},(_,i)=>i).filter(i=>pc[i]<=k);M.sort((a,b)=>pc[b]-pc[a]||a-b);let first=(1<<k)-1;add(first);function rec(i,t,e){if(e>Smax)return;if(i==m){leaf();return}for(let j=t;j<M.length;j++){const x=M[j];if(pc[x]+e>Smax||v[x].some(b=>d[b]>=4)||pairs[x].some(b=>co[b]==2)||r.some(z=>pc[z&x]>2))continue;add(x);rec(i+1,j,e+pc[x]);rm(x)}}rec(1,0,k);rm(first)}return [n,m,Smax,sign,mx,best,leaves]}
for(const [a,s,w,WANT] of [[7,8,3,112],[7,9,4,148],[9,9,6,202],[10,10,8,320],[12,12,12,848]]) {
 let best=-1, run=[];
 for(let n=2; 2*n<=s;n++){
  let m=s-n, lim=4*n;
  if(a===12) lim=Math.min(lim,8+[0,4,8,10,12][Math.min(10-n,10-m)]);
  let x=ex(n,m,lim,w); best=Math.max(best,x[4]);run.push([n,m,lim,x[4],x[6]]);
 }
 if(best!==WANT)throw Error('wrong cap');
 console.log(a,s,JSON.stringify(run),'max',best);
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

Independent replay of the complete JavaScript enumeration passed all six claimed caps and the 3,000-pattern angle-13 zero-cube assertion.
