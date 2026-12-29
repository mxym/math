# Counting 018 pairs through physical alternating squares, with the Fano exception charged

Zhang, Yongxian

Use the two rank-38 five-family faces of the first entrance: W has 018,337,125,127,230; L replaces 230 by 020. The restriction is on the twelve named families, **not** on all fields. In particular a genuine Fano can occur. Let N,F be the numbers of unoriented genuine 018 and Fano axes; a_j counts unordered 018 line pairs with absolute dot j. Write S for the total number of (018 axis, alternating physical square) incidences. Every 018 has between 18 and 22 such squares; there are 2,079 physical squares. On W:
```
12 a7 + 2FN >= (48924/176715) N² - 324 N .
```
On L a more conservative necessary inequality is
```
18 a7 + 48 a8 + 2FN >= (48924/176715) N² - 252 N .
```
Here F≤2 on both faces, so 2FN may safely be replaced by 4N, and N²=N+2Σa_j (sum over distinct pairs) makes these literally linear in the physical distance ledger. For instance **conditional on W and N=2459**, this gives a7≥72,291; it is not an unconditional bound throughout W.

We use the existing [five-marker faces](../2026-12-29-five-marker-022-split-demand/README.md), the [physical angular ledger](../2026-12-24-rank38-thirteen-physical-boxes/README.md) and its [020 specialization](../2026-12-29-020-local-polytope/README.md): distinct line absolute dots are in 0,1,2,3,4,7 on W, additionally 8 on L. The two-Fano bound is given with the five-marker prices. The support catalogue below is regenerated from [the all-rank 018 support proof](https://github.com/mxym/math/commit/b77b4933695d8aa4f31249fb3a016c11aa07a9cb).

## A fixed square

Every unordered nonedge has two common neighbours; they are nonadjacent because two adjacent sites cannot have two common neighbours. This gives an induced square, counted once per diagonal, hence 4158/2. At each square fix which diagonal is positive, orienting each incident 018 uniquely. Its two independent nine-shores form a 4-regular bipartite graph. Each corner sees two opposite square sites, and the triangle caps of the two incident edges have both signs among their neighbours so must be zero. All four caps are distinct and see exactly the endpoints of their own edge: no off-square point can see both ends of a diagonal. Hence 40 sites see exactly one corner and the remaining 51 see none. On the 40, every mother uses eight signed tips (two at each corner, with sign determined by the corner). On the 51 it has three positive and three negative points.

For two oriented mothers let t be their ordinary signed dot, x their number of common occupied tips, and a,b the numbers of aligned/opposed occupied sites on the 51. Thus t=4+x+a−b, with a+b≤6. Give each mother a real vector consisting of its 40 tip indicators, one half its blind support indicator, and sqrt(3)/2 times its blind signed field. Its squared norm is 14; its inner product with a second mother is k=x+a−b/2. For a square of multiplicity m, Cauchy on the 40 and the 51 blocks bounds the squared norm of the sum below by (8²/40+6²/(4·51))m²=(151/85)m². The signed block contributes a nonnegative square and is not needed on the lower side.

For t≤1, k=t−4+b/2≤0. At t=2 or 3 one has at most one opposed site of each sign. Indeed if δ=f−g took +2 twice, at x,y, they would be nonadjacent by the independent positive shore of f. With D=3I−A, d_v=De_v, the field d_x+d_y−δ of charge two would have norm (36−2t)−6, and would take +1 at both x,y. At t=3 this is cost 24, impossible since sum w(w+1)=24−22=2 cannot pay two positives. At t=2 it is 26 and the two positives use up the whole defect 4, making it a genuine 226, absent. Reverse the signs for two −2 sites. Therefore b≤2; k≤0 also at 2 and 3. For t=7,8, the neutral difference norm is 22,20, hence the difference is unit: translating any double would give a charge-one norm below its minimum 21. Then b=0 and k=t−4.

**The exceptional dot four.** Without opposition k=0. Otherwise orient δ so δ(x)=2. Set H=d_x−δ, charge one and norm 23 with H(x)=1. Within these faces it is not a genuine 123. It cannot be a station (no station vector takes value +1); a coordinate +3 would make it a station, a larger positive or a negative below −2 violates translated mass/minimum, and a −2 would shift to charge-two mass equality, 22, with the shifted site positive, impossible. A +2 therefore occurs at y, where H(y)=−[y adjacent x]−δ(y) forces y nonadjacent to x and δ(y)=−2. The vector h=H−d_y has neutral norm 14 and is a genuine Fano with h(x)=+1,h(y)=−1. No sign of δ can have two doubles (the two-site translation above would already have charge-two mass equality and two positives). Thus k=1 at this exceptional alignment.

The inverse g=f+h−d_x+d_y now makes x the **only** common positive of f and h: if another u were common positive then u is nonadjacent to x; keeping g(u)≤1 forces u adjacent to y, but g(u)=g(y)=+1. Negating gives the identical uniqueness of the common negative y. Fix an oriented f and a Fano *line*. At most one orientation of that line can yield an exceptional partner. Otherwise the four separate sites with sign patterns ++,+−,−+,−− for f,h would all be pairwise nonadjacent: four pairs by equal signs, and the other two by the two required nonedges. But any two positive points of the Fano have only one common non-neighbour on its opposite seven-shore (4 neighbours each, 2 in common). Thus an unordered exceptional 018 pair has total graph count at most FN/2, not FN in each orientation. It has just six aligned sites, so by the elementary bipartite codegree count below it has at most two same-phase squares. Across all squares even the **ordered** extra kernel cost is therefore at most 2FN. This is why deleting Fano pairs without a refund would be incorrect.

## The seven-site key with three squares

A compatible +7 pair has seven aligned sites; a +8 pair has eight. The maxima for the number of squares on six, seven, eight signed sites are respectively 2,3,6 by bipartite same-pair codegree ≤2. The only seven-site pattern attaining three, up to interchanging shores, has positives p1,p2,p3 and negatives O,q12,q23,q31. The centre O sees all three, and qij is the second common neighbour of pi,pj, incident to exactly this pair. Verify.py runs through all bipartite patterns of these sizes (unordered row masks) to check both bounds and the equality structure.

An R is this signed key up to simultaneous sign. The centre and all the other names except the symmetric leaf labels are recovered from the induced graph. Every actual 018 through it has six private positives, five private negatives. The three pi each need one private negative, necessarily distinct as their pairs are saturated. Exactly two private negatives see none of R. The fourth positive neighbour of O cannot see any qij (that qij and O already share pi,pj). Each q needs two further private positives, giving six incidences among only the other five private positives. Thus some one of these positives sees two q's, using their physical, uniquely specified second common neighbour besides the shared p. There are only three such pair labels. A point seeing all three uses three labels even if they correspond to the same site.

Any opposed intersection of two mothers through R must be blind to R. At most five private sites of a given mother are blind: only two private negatives are, and of the six positives, one sees O and at least two other positives must supply the six incidences at the q's. Thus t≥7−5=2. The two-double bounds above exclude t=2,3,4, since those would require at least 5,4,3 oppositions, respectively. On W the only possible value is 7; consequently the private shores are actually disjoint and the sets of q-pair labels used by different mothers are disjoint. **At most three mothers share R in W**, and equality requires each mother to use exactly one pair label. On L the conclusion is a tariff rather than a cap: any label shared by two mothers forces dot +8, a genuine 020 difference. We do not assume its absence on L.

For each 018 core denote by c its number of squares, s its number of keys R, u the number of these using only one pair label. Generate each key by its centre and three of its four neighbours, then recover the three distinct second common neighbours. This is done for both signs of the centre but no key is counted twice. The exact catalogue of 26 gives (values printed by the verifier)
```
18 <= c <= 22,     3(s+u) <= 14c−180,     2s <= 7c−90 .
```
If H3 is the **number of dot-seven line pairs** on W with three squares, each such pair has just one R. A mother has at most one partner on a nonsingle-payment key and two on a single-payment key. Hence 2H3≤Σ(s+u), in particular 3H3≤7S−90N.

A useful further charge, not needed for the main bounds: a triply occupied W key gives a genuine 444, namely Y=f+g+h+D_{O,q12,q23,q31}, where the four-site summand is the sum of the four d's, orienting the centre side negative. Indeed the three fields have square of sum 96, the four nonadjacent columns have norm 116, and the mixed contribution is −168. The sum is charge four, mass equality 44, hence 0/−1. The seven anchored sites are zero. The unordered triple on a given R is unique by the above cap. Given Y, its centre O is one of 55 zeros. Each zero has just six zero neighbours by the field equation. Choosing three of these six fixes the pi and then the qij, so the number T of triply occupied keys is at most 1100 times the count of actual charge-four norm-44 fields, **not** their native count. Equivalently 2H3≤Σs+3T. No assumption that a surviving triple is realized is made.

## Summing the physical prices

At each square write n7,n8 for its unordered acute same-phase pairs, and n4* for exceptional dot-four pairs. The Gram estimate gives
```
(151/85)m² <= 14m + 6n7 + 8n8 + 2n4* .
```
All positive high-dot contributions admit only one acute orientation, so common squares of an unordered pair do not double count its opposite alignment. Also Σm=S, Σm²≥S²/2079, and Σ2n4*≤2FN. On W, n8=0 and Σn7≤2a7+H3. After substituting the catalogue bound,
```
12a7+2FN >= 151 S²/(85·2079)−28S+180N.
```
This right side increases for S≥18N on the W window (N≥2024). On L, simply use Σn7≤3a7, Σn8≤6a8; its right side before replacing S is 151 S²/(85·2079)−14S and also increases there. These are the displayed claims. If separately using T, W also satisfies 12a7+2FN+9T≥(48924/176715)N²−306N, by 2s≤7c−90.

Run `python3 -IB verify.py [absolute path to catalog.cjs from b77b4933]`. Requires Node and Python standard library only. Verifies the physical 6–8 point patterns, regenerates all 26 supports, checks every seven-site payment multiplicity and both kernel inequalities. The global real sum-of-squares argument is explicit above. Bounds on the extreme N or the whole graph do not follow from a count at a single fixed N.
