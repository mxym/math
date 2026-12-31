# Twenty-five selected native Hoffman sets have real rank at least twenty

Zhang, Yongxian

At station 7-rank 38, choose **any** 25 distinct original-native Hoffman 22-sets in a hypothetical Conway graph. The real span of their centered indicators has dimension at least 20. No absence of other markers and no assumption that these are all the native sets is needed.

We use a compatibility condition between the actual real relations and the binary incidence kernel. A weight enumeration alone leaves 2,688 possible restorations in the finite test below; none satisfies the required column structure.

## The binary kernel must lift

Assume centered real rank at most 19. Let C be the integer matrix of columns 9χ_i−2·1, and D its binary kernel, equivalently the binary incidence kernel. Then dim D≥6. A six-word is impossible by the [24-label conditional rank bound](../2026-12-31-native-six-excludes-eight/). Every nonzero word thus has weight eight or at least twelve.

There are at most two octads. The [low-dimensional triple argument](../2026-12-31-native-span-24-27-31/) gives at most 19+4=23 labels if there are three in real dimension at most 19. Two disjoint words are also impossible: as shown in the [26-label argument](../2026-12-31-native-span-26-twenty/), a matched disjoint pair exhausts the labels at sixteen, and a bipartite disjoint pair in dimension at most nineteen permits at most 16+2+6=24. These are upper bounds on the selection, not assumptions on the full family. Thus all octads share a coordinate if any exist, since two distinct words overlap in at most two labels.

There is no binary [25,6] code of minimum weight at least twelve by the [length obstruction](../2026-12-31-native-span-26-twenty/). Consequently there is at least one octad. Restriction to the subcode vanishing at a common octad position cuts the dimension by one and removes all octads. If dim D≥7 we obtain the same length obstruction. Thus dim D=6 and C has rank exactly 19 over both the reals and the binary field.

In particular **every binary relation lifts to an integral relation**. Indeed the integer kernel of C is a saturated direct summand of the free integer coordinate module: the quotient is isomorphic to the image of C, itself free abelian. Its reduction therefore has dimension equal to the real nullity six and is contained in D, also of dimension six. This step is not valid just from a one-sided bound on binary rank.

## Determine the shortened code

Choose one common octad position, restrict to relations vanishing there, then delete that coordinate. We obtain a binary code of length 24, dimension five and minimum distance at least twelve. The same Griesmer and moment argument as at length 25 gives no zero or repeated generator columns: g(5,12)=24 and g(4,12)=23, where g(k,d)=Σ_{j=0}^{k−1} ceil(d/2^j). For any weight w<24, projection off this word has dimension four and minimum distance at least 12−floor(w/2), so checking the available length leaves only 12 and 16 below 24. Over the 31 nonzero words the first and second weight sums are 16·24 and 8·24·25. Thus for e=w−12 one has Σ e=12 and Σ e²=48. All e are 0 or 4, and exactly three are 4.

Let T be the three nonzero five-bit message vectors giving weight sixteen. For each nonzero a the multiplicity n_a of generator column a is given by character inversion:
~~~
 16 n_a = 12 − 4 Σ_{v∈T} (−1)^(a·v).
~~~
Indeed each coordinate indicator is half of one minus its sign character. Since n_a is zero or one, the three signs have either zero or two negatives. Hence the XOR of the three elements of T is zero. Choose a basis so T consists of the three nonzero vectors on the first two bits. The columns are exactly the 24 five-bit vectors whose first two bits are not both zero.

## Restore one position and apply the real constraint

Restore the deleted coordinate, zero on the five rows. Add one octad through this position as sixth generator row. The six-bit columns are thus 32 at that position and p or p+32 at the 24 distinct old columns p, with the extra bit on exactly seven of them. In particular all 25 columns are distinct. Enumerate all binom(24,7)=346,104 choices. Of the 31 remaining words in this coset, allow at most one other word of weight eight and require all the others to have weight at least twelve. There are 2,688 choices left. In every one a second octad exists and the two intersect in exactly two positions.

By [no mixture](../2026-12-31-native-octads-no-mixture/) both have the same diagram. Put H=18I+4J−9A, with A the singleton graph adjacency on the whole selection. H is a positive multiple of CᵀC and has the same real kernel as C.

**Bipartite pair.** The two octads have a common two-coloring, and every further label sees the same hand on their union because they intersect, by [coherence](../2026-12-31-native-bip-octad-coherence/). Two same-hand labels i,j of this union have identical singleton incidences outside the pair. Hence H(e_i−e_j)=18(e_i−e_j). By symmetry of H every real relation has equal coefficients there. The lifting step forces the corresponding binary generator columns to agree, impossible.

**Matched pair.** The [joint-population and exterior theorem](../2026-12-31-matched-octads-joint-population/) gives seven matched pairs on their fourteen labels, including the shared pair. Every further label has exactly one singleton neighbor in each pair. If b is the sum of the two coordinate vectors in a given pair, then
~~~
 H b = 18 b − 1.
~~~
Indeed the two entries on the pair are 22−5=17, while the others are 4−5=−1 by the actual pair diagram and the exterior signatures. The difference of any two such b's is therefore an eigenvector for 18. The coefficients of any real relation have equal pair sums across the seven pairs. By lifting, the XORs of the two generator columns in each pair must all be the same d.

The two shared positions determine d uniquely. Each private sextet of columns must be closed under addition of d. In every surviving restoration exactly one sextet is closed: in the other, only **two** of its six elements have their translate inside. Each order of the counts (2,6) and (6,2) occurs 1,344 times. This contradiction proves the theorem.

Run `python3 -IB verify.py` using the Python standard library. It checks the moment and distance arithmetic and reconstructs every restoration. No geometric symmetry of the graph, optimizer or stored search result is needed.
