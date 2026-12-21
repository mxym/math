# A negative six-cycle must send two exits toward a missed 337 root

Zhang, Yongxian

Let b be a true 337 field on a hypothetical SRG(99,14,1,2), with positive roots p,q. Let T be an induced chordless cycle of six negative sites. If q misses T, there are **at least two edges from T to old negative neighbors of q outside T**, and their endpoints in T are distinct. In particular at least two sites of T see p. This conclusion needs no further type absence, no assumption on the rest of the negative cycles, and no rank condition. All site changes also work in a fixed maximal extension.

## A neutral norm-40 double bound

Write d_x=(3I−A)e_x and D_T=Σ_{x∈T}d_x. For a field f of charge a, <f,d_x>=7 f_x+2a, ||d_x||²=23, and ||D_S||²=21|S|+2|S|²−14e(S). Every neutral norm-40 field f has the following properties.

* A site x with f_x≤−4 would give f+d_x charge one and squared norm at most 40+23−56=7, below its absolute signed-sum floor 11.
* If f_x=−3, then f+d_x has charge one and norm 21, and is a true unit121. Every other coordinate is unchanged or smaller under the shift, so f can contain no other site of value ≤−2.
* If there are three sites of value −2, choose their triple S. Then f+D_S has charge three and norm 37−14e(S). Its absolute signed-sum floor 33 forces e(S)=0. At norm 37 it must be a true 337 by the [short-shell classification](../unpublished-neighbor-sieve/short-shell-moments.md), but all three sites of S become positive. This is impossible.

The same statements hold for positive magnitudes by reversal of sign. In particular for any four sites outside an induced negative six-cycle, whenever their coordinates are 1−h_i with h_i their cycle contact counts (as happens at old zero sites in the shift below), one has Σ h_i≤10: there is either at most one h_i=4 and all others at most two, or at most two h_i=3 and the others at most two.

## The exit count

Set f=b+1+D_T. Its charge is zero and its squared norm is 70−3·6+2·6²−14·6=40. Its value is +1 on T and is 1−h_T on old zero vertices outside T. The four old zero neighbors of q are outside T and collectively provide at most ten contacts to T by the preceding bound.

Since q misses every x∈T, each pair q,x has exactly two common neighbors. Every such common neighbor lies outside T. It is either one of the four old zero neighbors of q or an old negative neighbor of q, because p and q are nonadjacent. Thus the total number of edges in question is precisely twelve minus the contacts from q's four zero neighbors, and is at least two. A site x∈T has negative degree 2+d_{\{p,q\}}(x)≤3 since it misses q, and already uses two negative edges on T. Hence two counted edges cannot leave the same site x, regardless of the negative girth. Both such sites must see p.

Under the additional hypothesis that the negative shore has girth at least six, the exterior endpoints are distinct as well: a negative exterior endpoint adjacent to two cycle vertices would make a shorter cycle using a shortest arc of T, which has length at most three. If T has exactly two p-neighbors, its total negative exit stock is two, both exits are accounted for, and they both end in the negative neighborhood of q. If unit121 is absent (globally or within the chosen extension), the four q-near zero contact counts in this equality case are exactly (3,3,2,2), since a count four would produce the unit121 in the first part. Without that absence one may also have (4,2,2,2). Neither equality profile is asserted to occur.


## A unique positive hexagon on every neutral norm-40 field

Let W040 be the entire oriented neutral norm-40 population, including all nonunit fields and counting both signs. Then **each such field f has at most one induced cycle of length six on its positive single sites**, and the same holds for its negative single sites. If H6(b) counts the induced negative six-cycles of an oriented true337 b, then
```
   Σ_(true337 b) H6(b)
      = # oriented raw040 fields containing a positive-single induced C6
      ≤ W040.
```
All assertions in this section are unconditional and remain valid in one maximal extension. By sign reversal the count of negative-single six-cycle flags in raw040 is the same; the combined two-sign count is twice the left side, bounded by 2 W040. No bound on the number of raw040s carrying *both* signs of six-cycle is asserted here.

**The exact involution on flags.** For an induced cycle T of six sites, put D_T=(3I−A)1_T. On T it has value one, and ||D_T||²=114. If f is neutral norm40 and is +1 on T, then b=f−1−D_T has charge three and squared norm 139+114−2(42+66)=37, so is a true337. It is negative on T. The inverse is f=b+1+D_T, already checked. In particular an exterior positive single of f takes value d_T in b, must hit T at most once, and there are at most two distinct exterior positive singles that hit T.

**Ruling out two cycles.** Suppose T and Q are distinct induced six-cycles on positive singles of f, and let b_T,b_Q denote their 337 images. Since b_T·b_Q≥−4 (only the two positive sites of either field can contribute negative products), their squared difference is at most 82. On the other hand, putting X=T∖Q and Y=Q∖T, the difference is D_Y−D_X, so
```
   ||b_T−b_Q||²=7[3(|X|+|Y|)−2e(X)−2e(Y)+2e(X,Y)].
```
Here the two moving sets have equal size, and we used D²=7D+2J.

If T,Q are disjoint, the right side is at least 84. Otherwise, each consecutive block of Q outside T has length at least two: an exterior singleton would touch two T sites. Each such block's two ends are distinct positives of b_T, so there can be only one block. Moreover the block cannot have length two, since then these two positives would be adjacent. Thus at most three vertices of Q lie in T; when the intersection has two vertices they are consecutive in Q and hence adjacent in T, and when it has three vertices they form a shared consecutive path. (In particular a nonadjacent two-vertex overlap would have at least two exterior blocks.) For intersection size one the moving shores are both five-site paths, giving squared difference at least 98. For intersection size two they are both four-site paths, giving squared difference at least 84. These cases are all impossible.

The only remaining pattern is a shared path a−b−c and one other three-site path on each cycle. Denote the outside block of Q by x−y−z, attached at a,c. The b_T values on x,y,z are +1,0,+1 respectively. By the [unit 026−337 transport](2026-12-20-unit-26-37-transport.md) this gives a genuine unit026 g=b_T−D_{\{x,y,z\}}, whose negative subgraph contains the three-site path x−y−z. But each of the three vertices of T outside the common path misses x,y,z: each of x,z has only its specified contact to T, and y has none. Hence these three vertices, already negative in b_T, stay negative in g, where they make a second, disjoint three-site path. This contradicts the unit026 negative-shore classification (all components are isolated sites, edges, or at most one three-site path; see the same transport and the source facts in the [double-profile census](2026-12-20-conway-135-double-profile/README.md)). Thus Q does not exist.


## Extension to every cycle length

For every $t\ge3$, use the full oriented integer-field shell of charge $t-6$ and squared norm $70-17t+2t^2$. There is an exact flag correspondence between negative induced $t$-cycles $T$ of true337s and positive-single induced $t$-cycles of the entire stated shell:
```
                       f=b+1+D_T,     b=f−1−D_T .
```
Indeed ||D_T||²=7t+2t². The forward squared norm is $70-3t+2t^2-14t$; in the reverse direction the charge and squared norm are exactly 3 and 37 for *each* positive-cycle flag, so the inverse is always a true337, not merely an inverse on a preselected part of the shell. On the cycle the entries switch between −1 and +1.

Any two positive-single induced $t$-cycles of one such field are vertex-disjoint. The preceding exterior-block proof works without a change of length: if they meet, there is exactly one outside block, comprising $m\ge3$ sites. Their common vertices form a path (or a single vertex) in either cycle and both moving sets are $m$-site induced paths. If $m\ge4$, the 337-image difference has squared norm at least $7(6m-4(m-1))=14m+28\ge84$, impossible. If $m=3$, the outside block again gives `+,0,+`, and the old cycle's three other vertices give a second negative three-path in the resulting true026. This rules out this case also. In particular, for $t=4$ the two attachment sites can coincide at the only shared corner; both outside ends still have that corner as their unique contact to the old cycle, and the same two-three-path contradiction applies. For $t=3$ meeting cycles would instead need $m\le2$, already impossible.

For $t\ge6$, two disjoint cycles give squared difference at least $14t\ge84$, so **the full field shell has at most one such positive cycle per field**, irrespective of signs and doubled coordinates elsewhere. For $t=4,5$, reverse the sign to obtain: negative induced four-cycles of every raw234, and negative induced pentagons of every raw135, are pairwise vertex-disjoint. These results require no missing type or rank condition.

## A necessary condition for both signs of hexagon

A raw040 f with a positive induced hexagon T and a negative induced hexagon R can have neither sign of a third hexagon, by uniqueness, but coexistence of these two is not excluded here. Let k=e(T,R). The two corresponding 337s $b_+=f-1-D_T$ and $b_-=-f-1-D_R$ satisfy
```
  ||b_+ + b_-||²=240−14k,      ||b_+−b_-||²=14k−92.
```
For the first identity use $b_++b_-=-2-D_{T\cup R}$, with the vertex set of size twelve and $12+k$ internal edges; the second follows by the parallelogram law. The sum has charge six and norm at least 66 by its signed sum. The neutral difference cannot have squared norm six, so $8\le k\le12$. For $k=8$ the difference is a neutral squared-norm20 field, necessarily signed-unit by the short charge-one bounds applied at a doubled entry. If unit020 is absent, $k\ge9$.
