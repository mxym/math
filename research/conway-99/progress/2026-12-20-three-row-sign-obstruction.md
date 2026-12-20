# An early three-exterior-row obstruction for Conway 99
Research progress, 2026-12-20. Zhang, Yongxian.

Status: exact example, separate from the 243-point positive controls. No real 99-point graph is assumed. Does not purport to remove a whole global class or prove exhaustive reduction of a census.

Use the 60 exterior labels as unordered pairs drawn from 0,…,11 excluding mates (0,1),(2,3),…,(10,11). Freeze exactly the following eight neighbors for each of three far points; all other pairs of far points remain unassigned.
 y=(0,2): (0,7),(2,9),(4,8),(5,6),(6,11),(7,10),(8,11),(9,10).
 z=(4,6): (0,6),(0,10),(1,4),(2,8),(2,11),(3,9),(5,10),(7,11).
 w=(8,10): (0,5),(1,6),(2,8),(3,4),(3,5),(6,10),(7,9),(7,11).
These three roots are pairwise nonadjacent. For a frozen point t with P contacts p_t,
 D_it=2−[i∈p_t]−[mate(i)∈p_t]−#{v adjacent to t : i∈p_v}.
Each is binary here, with supports {1,3,4,5}, {1,3,8,9}, {0,1,2,4}. For distinct roots t,u,
 K_tu=2(2−[t~u]−|N_F(t)∩N_F(u)|−|p_t∩p_u|)−D_tᵗD_u.
The three common signed-support sizes for yz,yw,zw are respectively 2,2,1. Their known exterior common-neighbor counts are 0,0,2; first-wing contact intersections all zero. This gives off-diagonals +2,+2,−1, which separately meet |K|≤overlap and the parity condition. Diagonals are 4; the 3×3 Gram is positive definite (leading principal minors 4,12,20). The pair-by-pair counts on the realized induced P-wing plus all exterior labels, when unassigned exterior edges are treated as absent lower bounds, satisfy the λ,μ common-neighbor CAP for all exterior/exterior pairs and all P-wing/exterior pairs. This is an elementary lower-bound/PSD test, NOT a claim that the older full-rank/determinant/row-enumeration or two-star package would accept a completed F. Where |C_t∩C_u|=1 the older one-wing observation already yields an edge; it yields only zw from these three columns. The new saturated-overlap links give yz and yw as well. All share label 1. Their required T_1y T_1z, T_1y T_1w, T_1z T_1w signs are +,+,−, impossible. No unknown rows or incident edges on the other 57 roots can alter this contradiction. A self-contained verifier appears below; save its code block as a JavaScript file and run it with Node.

For any complete valid labeled F, each row-sign graph G_i has diameter at most two and all signed cycles are balanced. While F is partial, all computations above require only the frozen rows of the vertices actually appearing in a tested cycle. Contradictions therefore yield valid prefix pruning; at complete inputs that already pass the minimum-degree gate, cycle inconsistency always has a witness on at most five F rows. Indeed, take a BFS tree of depth 2 and a failed nontree edge, whose fundamental signed cycle has length at most five. No upper bound on the total number of prefixes or fraction pruned is implied.

## Reproduction

```javascript
// Node.js. A three-row noncompletion certificate, checked without search.
const p=[[0,2],[4,6],[8,10]], n=[
 [[0,7],[2,9],[4,8],[5,6],[6,11],[7,10],[8,11],[9,10]],
 [[0,6],[0,10],[1,4],[2,8],[2,11],[3,9],[5,10],[7,11]],
 [[0,5],[1,6],[2,8],[3,4],[3,5],[6,10],[7,9],[7,11]]];
function ok(s,m){if(!s)throw Error(m)}const gen=(n,f)=>Array.from({length:n},(_,i)=>f(i)), dis=(x,y)=>x.filter(v=>y.includes(v)).length, P=[];
for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)if((i^1)!==j)P.push([i,j]);
let key=v=>12*Math.min(...v)+Math.max(...v),names=P.map(key),rid=p.map(v=>names.indexOf(key(v))),ns=n.map(row=>row.map(v=>names.indexOf(key(v))));ok(rid.every(v=>v>=0)&&new Set(rid).size===3,'root ids');
for(let r of ns)ok(new Set(r).size===8&&r.every(v=>v>=0&&!rid.includes(v)),'legal eight-edge root row and independent roots');
let adj=(u,v)=>rid.includes(u)?ns[rid.indexOf(u)].includes(v):(rid.includes(v)?ns[rid.indexOf(v)].includes(u):false);
for(let u=0;u<60;u++)for(let v=0;v<u;v++){let known=dis(P[u],P[v]);for(let h=0;h<60;h++)if(adj(h,u)&&adj(h,v))known++;ok(known<=2-Number(adj(u,v)),'exterior common neighbor over quota');}
for(let i=0;i<12;i++)for(let v=0;v<60;v++){let known=Number(P[v].includes(i^1));for(let u=0;u<60;u++)if(P[u].includes(i)&&adj(u,v))known++;ok(known<=2-Number(P[v].includes(i)),'wing common neighbor over quota');}
let D=p.map((r,k)=>gen(12,i=>2-Number(r.includes(i))-Number(r.includes(i^1))-n[k].filter(e=>e.includes(i)).length));for(let c of D)ok(c.every(v=>v===0||v===1)&&c.reduce((a,b)=>a+b,0)===4,'D condition');
let idx=[[0,1],[0,2],[1,2]],ds=D.map(c=>gen(12,j=>j).filter(i=>c[i]===1)),inter=idx.map(([u,v])=>dis(ds[u],ds[v])),K=idx.map(([u,v],j)=>2*(2-Number(adj(rid[u],rid[v]))-dis(p[u],p[v])-dis(ns[u],ns[v]))-inter[j]);ok(K.every((w,j)=>Math.abs(w)===inter[j]),'saturation');ok(K.reduce((a,b)=>a*b,1)<0&&ds.every(z=>z.includes(1)),'negative sign circuit');let [a,b,d]=K,det=64+2*a*b*d-4*(a*a+b*b+d*d);ok(16-a*a>0&&det===20,'positive principal Gram');
console.log({D:ds, intersection:inter,K,det,sign_cycle:'negative; impossible'});
```
