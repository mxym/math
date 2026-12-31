# Positive-edge profile of every rooted Fano pencil

Zhang, Yongxian

At station rank 38, take an arbitrary selection of k=2,3,4,5 Fano axes containing one physical site p. Choose signs so every axis takes +1 at p. Let b and h be the numbers of absolute-two and absolute-four pairs. The open neighbourhood of p is seven disjoint edges (“mates”); a tip is an endpoint in this graph. Let e₀ count the mate edges for which neither tip is used by a selected Fano. For Y=(3I−A)e_p−Σf, its positive site set has precisely the following number of graph edges (all positive coordinates are +1 in this range):
~~~
   k=2      h+e₀
   k=3      2+h+e₀
   k=4      3+b+3h+e₀
   k=5      3+2b+5h+e₀ .
~~~
This is a profile of the actual field, whether unit or nonunit. No palette restriction is used. In particular any independent unmarked-pencil injection can be charged to the positive-edge moment of the corresponding raw shell.

**The two shores.** For each selected axis i let Aᵢ be its four negative neighbours of p and Bᵢ its other three negative points. Red (absolute one), blue (absolute two) and strong (absolute four) pairs respectively share p alone, the actual edge p to their common negative, and the aligned square through p. See the [red/blue sign and edge theorem](../2026-12-26-all-rank-fano-light-edge/) and [no cheap four](../2026-12-31-fano-four-no-cheap-edge/). Thus the Bᵢ are disjoint; Aᵢ∩Aⱼ has size s=0,1,2 on the three types. The [two-per-edge theorem](../2027-01-01-fano-coedge-at-most-two/) gives tip loads dₓ=0,1,2. Writing D for the set of double tips, we have |D|=b+2h. There is no cancellation between different selected supports at any overlap. Consequently Y⁺ is exactly the union of the Bᵢ and D, with p also included just for k=2.

For a pair i,j, the negative shore of j outside the negative shore of i contains respectively 0,1,1 points blind to i; all its remaining points are bright and see precisely one negative point of i. Indeed the support/blind counts on a red, blue, strong pair are 3,2,2; the signed blind sum is three times the signed support sum, hence all three are positive on red pairs and the other two types split equally. A negative common point has no negative-shore neighbours on either field. Therefore the total number of edges joining the two negative shores (no vertex shared by the shores is incident to such an edge) is L=7,5,4. Every private near tip in Aᵢ or Aⱼ sees p of the other field, and so is bright. If mᵢⱼ is the number of mate edges between the two near four-sets, subtraction gives
~~~
   edges(Bᵢ,Bⱼ) = L−2(4−s)+mᵢⱼ = mᵢⱼ−1+[strong].
~~~
Each Bᵢ itself is independent.

**Sum without double counting.** Each x∈D has no neighbour in Bᵢ when x∈Aᵢ. Otherwise it sees p as its unique positive neighbour of i, and its unique negative neighbour is the mate of x if that mate belongs to Aᵢ, or is in Bᵢ otherwise. Therefore D–B edges number Σₓ∈D(k−2−d_mate(x)). D–D edges are the mate edges of loads (2,2). Finally Σmᵢⱼ equals Σ_mates dₓdᵧ: an axis cannot use both mates since its negative shore is independent. Combining these three counts replaces dₓdᵧ on each mate by
~~~
  (dₓ−[dₓ=2])(dᵧ−[dᵧ=2])=[dₓ>0][dᵧ>0].
~~~
The number of mates with both endpoints active is 4k−|D|−7+e₀, by counting the active tips. Including the p–D edges when k=2 gives the four displayed identities.

**Discount for all-red triples.** Let R₀,R₁ count genuine absolute-one Fano pairs according as the induced positive shore of their unmarked 125 receipt has zero or one edge; these are the only possibilities by [the red-pair theorem](../2027-01-01-red-fano-pair-125-one-edge/). Let T₂,T₃ count all-red triples meeting at a site according as their 129 receipt has two or three positive edges. Each red pair and each such triple has a unique mark. The [unmarked triple theorem](../2027-01-01-fano-triple-129-135/) distinguishes the receipts. Then
~~~
                T₂ ≤ 2 R₀,       T₂+3T₃ ≤ R₁.
~~~
In an all-red triple all Aᵢ are disjoint, hence only two unused tips remain. The above Bᵢ–Bⱼ identity shows the triple's positive edges are exactly the sum of the three pair receipts' positive edges (the pair's extra p has no edge to either far three-set). A T₂ therefore uses one R₀ and two R₁; a T₃ uses three R₁. A fixed red pair has only six free tips. Any two possible third axes red to both have four-sets intersecting in at least two of these tips, so are strong. By the [triangle-free four graph](../2026-12-31-fano-four-contact-triangle-free/) at most two thirds exist. Moreover if the fixed pair has one positive edge, it has exactly mᵢⱼ=2 mates between its two near sets. The six free tips consist of two with mates in Aᵢ, two with mates in Aⱼ and one intact mate edge. To make a T₃, both further pairs must also have one positive edge; the third picks all four of the first two groups. Any other proposed third can take at most one tip of the intact mate, so overlaps the old third in at least three tips, impossible. Thus an R₁ paid to a T₃ cannot also be used by a different triple. This proves the two bounds; no root or third axis is counted as a separate receipt.

**Replay.** `python3 -IB verify.py` verifies the counting identities on every unordered load profile of seven mates, and checks the red-pair six-free-tip alternatives independently.
