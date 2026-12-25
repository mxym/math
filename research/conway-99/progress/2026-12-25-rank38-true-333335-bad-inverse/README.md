# Actual 333/335 inventories pay for long pairs of bad 337s

Zhang, Yongxian

In the rank-38 Conway-99 problem, let H be the number of bad genuine 337s and Nbb their number of unordered short pairs (exchange radius at most 18) at the same positive pair. H is the *marked* genuine 026 inventory, not the number of all 026s. All fields in the inventories below are counted in positive charge once, not up to a second sign. Write u,v for the numbers of genuine 335,333 fields (one can restrict to those actually eligible). Our first whole-graph conclusion is
~~~
 u≤1  ⇒  Nbb ≥ T_k(H),  k = 8316 + min(8316,680u+1089v),
~~~
where T_k(n) is the sum of binomial(part size,2) in the balanced k-part partition of n. In particular u≤1 and v≤2 give k≤11174. This counts physical short exchanges, not rectangles or marked pairs with modeled residues. The geometric pair and site bounds are rank-free. Nothing here is a global nonexistence proof.

## One pair and three pairs

Use the [same-hat 026 correspondence](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f). Fix the nonadjacent positive pair P and missing hat h; U is the three-site path P∪{h}. At most three bads at this marked root can be mutually long. The free parts of g_i=b_i−D_U select 3,4,3 positives at the respective 11,10,11 private leaf/center/leaf neighbors and 10 negatives on the other 61 sites. Its three doubled-contact sites (other hat and the two edge-caps) are fixed positive. The exchange radius is 20 minus the sum of intersections in these four variable blocks.

For a long pair define z_ij=b_i+b_j−D_U. Its charge is three and its cost (squared ordinary norm) is 73−2r: (b_i+b_j)^2=148−2r, D_U^2=53 and each b_i·D_U=32. Its values on P, h, other hat and both incident caps are respectively 0, −1, 0, 0. On each private site its value is −1 plus the number of g_i,g_j both counted there as positive; on the 61 remote sites it is minus the number counted negative. At r=20 it is precisely a genuine 333 (all nonzeros −1). At r=19 the sole overlap cannot be a remote negative: a −2 would allow a charge-four station shift of cost 35+23+2(−14+6)=42, below the elementary minimum 44 (integer coordinate sum −44). Thus it is a genuine 335, its unique positive the sole overlapping site in the three private blocks. Different pairs sharing one source give different z.

For any three mutually long sources, their center blocks select 12 occurrences among ten sites. At least two pairs overlap there, giving two *different* 335s. The third receipt is 333 or 335. Distinct opposite-hat triples at the same P use disjoint receipts: the missing hat is −1 and the other is zero in each. Thus if u≤1 there is no long triple at any marked root; if u≤3 there cannot be long triples on both sides of one P.

There is also an absolute inverse for a full triple. No nonempty set S of fewer than eight vertices has D_S even at every station. Indeed all exterior degrees d into S would be even, whence
~~~
 14s−2e = Σ_out d ≤ 2Σ_out binom(d,2) ≤ 2(2 binom(s,2)−e)
~~~
by the 1/2 common-neighbor numbers of edges/nonedges of S. For a triple of receipts z_12+z_13+z_23 equals D_U mod 2. Equality of such parities for two three-sets contradicts the lemma on their symmetric difference unless U is identical. Its center identifies h, hence P. Adding D_U to each receipt recovers the three pair sums, which in turn recover the unordered source triple by half their signed sums. Globally there are at most binom(u,3)+binom(u,2)v such triples, with no multiplier for the 8316 roots.

## How many physical marked roots can use one receipt?

The adjacency relation on any charge-a field is Af=−4f−2a·1; D_i=(3I−A)e_i.

* **True 333.** Its 33 negative sites T induce disjoint cycles, and every zero has six negative neighbors. Write τ,ρ for the number of triangle and quadrilateral components in T. The marked root must be a nonadjacent zero pair with exactly one negative common neighbor, namely h. There are exactly **1089−9τ−4ρ** such pairs. Count 2178=33 binom(12,2) zero pairs at negative tips, including multiplicity. Of the 495 nonadjacent negative pairs, exactly 33−3τ−2ρ have a negative common (a C4 has two, not four, such pairs). Each other negative pair has two zero common tips. They are nonadjacent because they have two common neighbors, and reversing the tips is a bijection with zero pairs having two negative common neighbors. Finally each adjacent zero pair with a negative common has exactly one. In the seven mate-edges of the neighborhood of a negative site, five are wholly zero, or six if the two negative neighbors are mates, the latter occurring at exactly 3τ vertices. Deduct twice (462+3τ+2ρ) and once (165+3τ). This is an exact count of positions meeting the stated condition, not an existence assertion about decompositions.
* **True 335.** Write s for its unique positive. If s is center-private for the pair, h is among the ten negative neighbors of s. At h there are three negative and one positive neighbors, leaving ten zeros. P must choose one vertex in each of two distinct all-zero mate-edges of N(h), because its corresponding incident cap is also zero. This gives ≤10·4·binom(5,2)=400 rooted positions. If s is leaf-private, its adjacent leaf p belongs to the four zero neighbors of s; p sees seven negatives, including h. Here h does not see s and has twelve zero neighbors. One of its at most six all-zero mate-edges is already p and its cap. At most ten choices for the second leaf remain, giving ≤4·7·10=280. Consequently one actual 335 can service at most **680** marked roots. No assumption on negative triangles or native representatives is used.

There are 4158 positive nonedges and two marked roots over each. Let Q be the number of marked roots admitting a long pair. The two site tariffs give Q≤min(8316,680u+Σ_(true333)(1089−9τ−4ρ)). If u≤1, the short graph on the sources in each marked root has independence at most one unless it is among these Q, in which case at most two. Discard short edges between different hats, take the disjoint union over the actual marked roots, and apply Turán to the complementary graph: the total independence number is at most 8316+Q. Restoring discarded edges can only raise Nbb. This proves the bound stated above. For instance H=23635 would imply Nbb≥13748 under u≤1,v≤2; 23635 is an input to illustrate the price, not a proved universal lower bound on H.

## Rare six-packs: a second inverse in rank 38

By the [whole-rank six-bad theorem](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f), in a mutually long bad six all pair radii are 19, with three sources at each hat. The two triples give six distinct genuine 335 receipts. Their sum mod 2 gives D_Hats for the two hats (the two occurrences of D_P cancel). The parity lemma determines this unordered hat pair; its two common neighbors are exactly P. The actual −1/0 hat values partition the six fields into their unique two triples, whose source triples were recovered above. Thus *all* physical bad-long sixes everywhere inject into the six-subsets of the actual 335 inventory. In the seven-bad one-short exception the two sixes are different, and the changing sources b,b' have the same missing hat (each six has three each). With two fixed partners c,d on that side, the four pair sums b+c,b+d,b'+c,b'+d are different: any nontrivial equality would imply the short distance r(b,b') equals r(c,d)=19. Together with c+d and the three opposite-hat fields this requires eight distinct true 335s.

With K6,K7 denoting whole bad-only fibers of six long or seven with just one short, respectively,
~~~
 K6+2K7 ≤ binom(u,6),   2K6+3K7 ≤ binom(u,3),   u≤7 ⇒ K7=0.
~~~
In particular at u=6 at most one bad-long six can exist in the whole graph. These are physical inverse bounds in addition to the published 125 tariff. They do not exclude all sixes on an unrestricted inventory.

Run python3 -I -B verify.py; only the Python standard library is needed.
