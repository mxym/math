# A single type-16 marked source per physical hole; a joint cube price

Zhang, Yongxian

In either rank-38 no-018, no-026, no-230 support with genuine 125, let X16 be the number of actual tight A0 type #16 sources (the enumeration label, not a norm), K the number of actual induced cubes. Then
\[
8K+X16\le24948,\qquad 40K+X16\le116424 .
\]
In particular K=2908 implies X16≤104. These are coupled inventory inequalities, not an exclusion of the two supports.

## Fixed physical hole

Use the numbering of the type-16 board in 9274fcbc72291fc91128f77bbf598a265ce2bdcb. For reproducibility its 25 adjacent-bit row masks are embedded at the beginning of the checker; positives are 0 through 6. The uniquely distinguished root p=1 caps two negative mate pairs in its local matching; a choice of two native mate pairs and one of the four cross cells missing from the three positive cells is a physical hole. For one ordering of its axes the previous six-positive/common-clean-key theorem gives at most one source. We rule out both axial orders simultaneously.

Let Y and G be the putative two source fields. Reversing the axes fixes 1,2 and swaps (0,4),(3,5),(7,10),(8,11),(9,12). This is forced from the two physical mate edges and the unique common root: the verifier starts at those five labels and completes the required matches using the 1/2-common-neighbor rule. The twelve labels are six positive and the six endpoints of the three isolated internal negative edges. No other vertex has an internal negative neighbor. The two clean positive diagonals of Y are {1,3} and {2,5}, those of G become {1,5} and {2,3}; these are genuinely different diagonal sets. If the last positive sites coincide, seven-positive uniqueness (cc258a4f876ac10a7714dcfbf5b8183433e0068c) forces Y=G, impossible by the diagonal sets. Thus call the distinct private positives u,v. Neither can be negative in the other source: the six common positive sites K see neither one, and a negative needs at least two positive neighbors by AY=-4Y-2. The difference F=Y-G is therefore a genuine signed-unit neutral field. Its squared norm s is twice 25 minus twice the number of matched sites. The common-positive bound s+10e(K)≤122−28k+2k² at k=6 gives s≤26. Nonzero neutral norms below 14 are absent. A 014 difference requires at least two private positives per source (5f7b2739de2be6fb02cd50c6b195b894c07077da, the unrestricted t=2,3 lemma). The initial neutral-transfer identity for a 016 difference likewise excludes one private positive: at t=1 the neutral transfer has square 14t−2=12, impossible (dba9606c6a34f873e1c688bd9696bcccd30550c4; this part does not require a shared key). Here we have only one per source. Finally genuine 018 and 026 are absent by hypothesis. This leaves s=20,22,24.

Try all one-to-one further identifications among the remaining negative sites, allowing unmatched sites and preserving the induced graph on both copies. This yields 120,45,10 possibilities respectively. In the named union, all adjacencies except between the two sets of private sites are determined. Reject capacity overflow; two already common neighbors forbid an extra adjacency. For each private site enumerate its possible neighbors in the opposite private set: it is zero in the opposite field, hence the signed neighbor sum is exactly -2. Apply the codegree upper bounds and agreement of the same bit seen at both ends; incompatible pairs of masks can be deleted. This necessary filter leaves 66,21,7.

Let I,J be the two n=s/2 shores of F, and let C be the common named sites. If a common negative is adjacent to u, it is not a dirty negative endpoint; it has exactly two positive neighbors in Y and therefore only one in K. It must then see v to have its two positive neighbors in G. The converse is symmetric. Thus these negatives contribute exactly j common neighbors of u and v, j≤2−ε for ε=[u~v]. Since neither u nor v sees K, the zero-site equation of G at u and of Y at v shows that the edges within each F shore form a single star with e=2+ε−j edges: all other possible internal negative edges were common and were removed in F.

For an exterior site x write z(x) for its equal number of neighbors on I and J. Its total binomial cost satisfies exactly
\[
\sum_{x\notin I\cup J}(z(x)-1)(z(x)-2)/2
=n^2-19n+99-5e-e(e-1).
\]
Indeed the first height sum is 10n−4e. The second binomial sum over the exterior is n(n−1)−6n−9e−e(e−1): subtract from all I-pair common neighbors n(n−1)−e those internal to I (one star) and J (opposite degrees four plus the internal star degrees). The exterior has 99−2n sites. The known exterior heights on C give a lower bound on the displayed cost. Trying both ε and checking j≤2−ε leaves 11,5,0 cases, every one having ε=e=0,j=2.

Now I,J are independent, having opposite degree four. With v0 the support indicator and w=2z outside, zero on the support, the SRG identities give Av0=4v0+w and Aw=4n·1−8v0−5w. At an exterior named site the number and total height of all as yet unnamed neighbors are therefore
\[
14-2z-d_C,\qquad 2n-5z-\sum_{c\sim x,c\in C}z(c);
\]
at a support site these are 10−d_C and 2n−4−the same sum. The remaining total binomial budget b controls the total deficit below 1 or excess above 2 of all unnamed heights. Hence each computed height sum must lie between the remaining neighbor count minus b and twice this count plus b. Repeating the private row/column compatibility after imposing independent shores, and applying these bounds, leaves the seven cases printed by the checker.

Every unnamed vertex is zero in each original field. Enumerate all possible named-neighbor masks by joining the separate 25-site zero-site rows on their common names. Impose maximum degree 14, named common-neighbor capacities and individual height bin cost ≤b. Assigning nonnegative multiplicities to these masks must realize: (1) the population 99 minus the union size; (2) both site-by-site remaining neighbor and height-neighbor sums above; (3) the remaining total binomial cost b; (4) exact common-neighbor remainders for pairs of named sites in C, whose adjacencies to all named sites are known. For every other distinct named pair use just the upper bound 2−A0[i,j]−(A0²)[i,j] with unknown named edges set to zero in A0. This is deliberately favorable to feasibility. The script verifies seven direct integer weighted sums. All multipliers on upper-bound rows are nonnegative, each admissible mask gets nonnegative weight, yet the required upper bound on their sum is negative:

| s | b | admissible masks | required |
|---:|---:|---:|---:|
|22|1|29364|−86|
|20|0|18303|−183|
|20|0|18551|−355|
|20|0|18192|−12|
|20|0|18192|−12|
|20|0|17905|−20|
|20|0|18303|−39|

Therefore the two orders cannot both occur.

## Whole-graph payment

Keep all physical counts at their original roots. In the rooted link notation of 3a1d96cb0beddf4b1028fb7b8f17da48f62b10b5, t counts triangle components (cubes rooted at ordered antipodes), m counts ordinary vertices whose two endpoints are native mates, s0 counts the two side edges, g the opposite diagonal, c the number of square components formed by two full mate classes and z0=[s0=0]. For a fixed physical p the number of eligible holes equals Σq(z0−g), by the four-cell block argument of 9274fcbc. The reversal proof now gives X16(p)≤Σq(z0−g), with no factor two. The pure feasible-surplus/isolated-cell relation of the same paper then gives 8K+X16≤24948.

A stronger weighted relation is obtained directly from the full local path-cycle classification:
\[
5t+2m+s0-4c+z0+(z0-g)\le16 .
\]
The appended loop checks all 196 path-cycle descriptions and 945 matchings of ten ordinary sites, giving 95 profiles and maximum 16; it does not assume each profile occurs in an actual graph. At fixed p the prior exact identities are Σm=84−P_p, Σs0=2P_p, and 4Σc≤Σz0. Summing over 84 q gives 5Σt + X16(p)≤16·84−168=1176. Each cube contributes eight ordered antipodal pairs over all 99 roots, and each marked source has a unique root. Thus 40K+X16≤116424 as claimed.

With B restricted to the three cheapest tight a=2 types, B≤3K+4U228 (fe4a46c9668f1ea9c23b95e4d5c16cd4a4d669f8). Consequently 40(B−4U228)+3X16≤349272. Combined with the exact A−4U228 floor 15029 this gives 40(A−B)≥251888+3X16, retaining 40 times the nonnegative joint-price surplus in a878da3ff25bede940ef29f2cbb6b3ee9160a534. X16 belongs to the existing J† bank, not a second additional payment per source.

Reproduce with Node.js: `node verify.cjs`. All price checks and local graph enumeration are integer-only and use no external packages. No full branch contradiction is asserted.