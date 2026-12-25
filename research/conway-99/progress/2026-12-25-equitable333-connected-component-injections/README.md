# Connected subpaths and cycles of equitable 33-sets as actual short fields

Zhang, Yongxian

Let t=−1_T be a genuine 333 on a Conway graph, so T has 33 points, induces disjoint cycles, and every outside vertex sees six members. Use d_p=(3I−A)e_p, D_B=Σ_{p∈B}d_p. The lattice closure is the same as in the [physical incidence injections](https://github.com/mxym/math/commit/602794e294e4b4ac3d17aa928e9afff4b91fc074). No rank hypothesis on T is needed for Parts 1–3. The signed P/Q conclusions in Part 4 concern only the [unique-extra-123 rank-42 endpoint](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0).

## 1. A component of the negative support identifies any open path

For a connected induced set of m vertices B⊆T with e internal edges, put h=−1−D_B−t. Its **unrefolded** charge is 6−m and square is
```
66−3m+2m²−14e.
```
Indeed D_B²=21m+2m²−14e and t·D_B=−m, and we apply the integral 1-shift. On B, h has value deg_B(v)−3. At every outside vertex it is |N(v)∩B|+1_T(v)−1. In particular **every outside neighbor of B has nonnegative value**, and every outside value is at least −1. As B is connected and induced inside a union of cycles, it is either a singleton, an open path or a cycle, and it is a whole component of the negative support.

For an open path B with m≥2, the two ends are the only −2 coordinates and all internal coordinates are −1. Given h, one recovers B as the negative connected component containing an endpoint, then t=−1−D_B−h. The path events are unordered (reversal not counted). This proves injection for every m, without dividing by a bound on the number of paths between two prescribed endpoints. For m>6 the displayed charge is negative; to use a native positive folded shell one must separately perform the proper sign/charge translation. No unproved identification of folded long-path shells is used here.

## 2. The small cycle rows: inverse theorem, not just a cost computation

For an m-cycle component B the square is 66−17m+2m², and h=−1 on B. Conversely suppose a genuine h of this charge/square has a simple m-cycle in its −1 coordinates, with vertex set B. Its reconstruction t'=−1−D_B−h has charge three. Since h·D_B=m(−7+2(6−m)), the square of t' is 33−14(e−m). If the cycle had a chord this would be less than the floor 33 for a field of sum −33. Hence there is no chord, t' has square 33 and is a negative indicator. Its values on B are −1, so B is a full cycle component of the reconstructed T'. This works whether or not h was initially presented with a preimage.

Consequently two different inverses B₁,B₂ for the **same** h are disjoint, anticomplete components of its negative support. Their station sums have product 2m² and square 7m+2m². The reconstructed marks therefore differ by squared distance 14m, and intersect in exactly 33−7m points. Thus when m≥5 there is **at most one** inverse.

* m=4: each cycle event gives a positive-charge unit **230**. The four positive entries are precisely the distinct third points of the four C₄ edges: an outside vertex cannot meet opposite corners (those already have both common neighbors inside the square), and each adjacent corner pair has a unique outside common neighbor. These tips are not in T. Therefore h has four positives, 26 negatives and 69 zeros. On the negative shore T meets exactly its own square: every remaining negative site was outside T and not adjacent to the square. T avoids all positives. If three square events produced h, their three 29-element subsets of the zero shore would have pairwise intersection 5, hence union of size at least 3·29−3·5=72>69. Thus the number of such events is **at most two per oriented actual unit 230**. For comparison, the local angle bound alone would give three: consecutive tips and a common corner determine the square via the two edge triangles and the other common neighbor of the resulting opposite pair; each pair of tips has at most two common corners, while each square uses four such tickets.
* m=5: each cycle event consumes a different positive-charge **131**.
* m=6: each cycle event consumes a different **oriented neutral 036**. We do not identify h and −h in this assertion.

If C_m is the total number of m-cycle components over all marks, this gives C₄≤2G230, C₅≤G131 and C₆≤G036 in oriented field normalization. These inequalities can be applied separately in their actual sign bins.

## 3. Path images do not reuse the earlier station/triangle tickets

Writing U=C₃ and N=G333, a T has one 3-vertex open path centered at each vertex not in a triangle component. Thus there are 33N−3U such paths. They land in **347 with two −2** entries, disjoint from the 33N−3U triangle events with **one −2** in the earlier proof. Similarly the total number of 4-vertex open paths is 33N−3U−4C₄ (each cycle of length at least five contributes its length). They produce **244 with two −2**, disjoint from all 66N unselected-station events with one −3. Hence
```
G347 ≥ 2(33N−3U),              G244 ≥ 99N−3U−4C₄.
```
These are lower bounds; the raw total stocks alone do not imply global nonexistence.

## 4. Restrictions on actual low and middle marks, including the high-free case

Let s=1_P−1_Q be the unique extra 123, with P positive, Q negative, O zero, and let i(g)=(s·g−2a)/7 for charge a. Put j=i(t), x=|T∩P|, k_B=Σ_P D_B and s_B=Σ_B s. The image h of any path or cycle has i(h)=−1−s_B−j and Σ_P h=x−6−k_B.

* For a 4-cycle with s_B+j=1 the 230 field h has i=−2, so h+s is a genuine 333 of **high index +1**. If no high exists, a low mark cannot contain a 4-cycle of s-sum 2, and a middle mark cannot contain one of s-sum 1. If s_B+j≥2 the shifted cost is already below 33.
* In any middle T, every selected O vertex sees **at most one selected P**. Otherwise P–O–P is an induced open 3-path in T (P is independent), and adding s to its 347 of i=−3 would produce charge four of cost 40, below 44.
* If a middle T contains an induced 4-path with exactly two P and two O, the resulting 244 has i=−3, and h+s is a 333 of middle index 0. Its entries are all nonpositive. Both ends (h=−2) must in fact be P, since otherwise h+s would have an entry −2. At every other positive vertex h≤−1, forcing it unselected and nonadjacent to the path. Hence x=2, both O interior vertices have exactly one positive neighbor in the **entire graph**, and the new middle mark has the same two selected positives. Distinct such path events consume distinct new middle fields because h↦h+s is injective.
* Write y,z for the unique QQ edge and σ=1 if its triangle tip c is in P. If a low T contains y,z, set u=s+d_y+d_z; it has charge three, square 39 and index 1. Since t·u=−3 (s·t=−1, each selected station has product −1), the field t'=−1−u−t has charge three, square 33 and low index −1. If σ=0, u(c)=−2, impossible for this negative-indicator t'. If σ=1, u has as positive sites y,z and the unique p*∈P adjacent to neither endpoint. Its negatives are c, the other 15 points of Q, and the 20 zero-sites adjacent to exactly one endpoint. Purity of t' forces T to include all three positives and avoid all these negatives. In particular T takes precisely two Q and three P (y_Q=x−1 on the low row). Besides p*, the other two selected positives must be one from each of the two disjoint pairs of positive neighbors of y,z other than c: selecting both from one pair gives that endpoint three T-neighbors. This supplies a true conditional involution, not an assumption that such a mark exists.

Run `python3 -I -B verify.py` (Python standard library) for the charge/norm formulas, the inverse and incidence counts and all stated small-shell shifts. There is no complete contradiction on H=0 or the 412 endpoint in this note.

