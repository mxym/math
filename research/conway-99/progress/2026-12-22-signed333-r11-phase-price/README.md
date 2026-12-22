# Original directions price intersection-eleven pairs of physical cocliques
**Zhang, Yongxian.** The first bound uses only the actual Seidel seven-rank 38 (a rank-40 variant is below), not the six-mark support assumptions. The second, phase-labeled table uses the rank-38 terminal-six signed equations. This is an inventory upper bound, not a nonexistence argument.

### Physical graph and finite bilinear form
Use [the intersection-eleven Mantel proof](../2026-12-22-rank-free-333-intersection-eleven-mantel.md), commit c6321faa5f49970ca5d75e0fa5c2ddc7f6e23197. A 333 carrier X is a 33-set inducing degree two and seen six times by each outside vertex; its actual charge-three field is −1_X. For every pair of physical 22-cocliques meeting in eleven, I=C∩D, A=C\D, B=D\C, O₃ is the twenty-two exterior vertices with exactly three neighbors in I. Join the two genuine carriers X=A∪O₃,Y=B∪O₃. The edge determines the wings by difference, O₃ by intersection and I by the six-neighbor test on O₃ outside both carriers. This graph is simple and triangle-free by the cited rank-free proof. Its edge count E is exactly the number of unordered intersection-eleven pairs, not all pairs of 333-sets meeting in 22.

Use the original residual bilinear form in centered-dot normalization, that is physical dot minus 11 c_x c_y/9, or modulo 7 physical dot minus 2 c_x c_y. This bilinear form on the dimension 44−r minus space at seven-rank r is the one used in [the native-line calculation](../2026-12-21-native-line-variance.md) and [rank-40 mark normalization](../2026-12-21-337-r25-raw-sum-rank40-price.md); see also [maximal isotropic lift](../../neighbor-shell-parity/README.md) for the Witt types. The residue of −1_X has norm 33−18=1 mod 7. The two endpoints of each physical edge intersect in twenty-two, so their residue dot is 22−18=4 mod 7. On the signed-sector normalization, the whole form is scaled by 5: a 333 residue u has norm 5, and edge dot is **6**, not 4. Both conventions refer to the same oriented actual fields.

### Opposite pairs
Let T be the number of 333 carriers and let r' be the total absolute original signed imbalance, summing over norm-one projective rays. Pair the two orientations arbitrarily on each ray as far as possible. There are m=(T−r')/2 disjoint opposite pairs and r' unpaired vertices. Inside each pair the dot is −1, so there is no edge. For fixed distinct pairs, each endpoint can meet at most one endpoint of the other, since 4 is nonzero and 4≠−4. Thus their edges form a matching, of size at most two. The same argument bounds by one the number of edges from an unpaired vertex to one opposite pair.

Make an auxiliary simple graph on the m opposite pairs, joining pairs only in the two-edge case. A complete subgraph on s≥3 pairs can be oriented so all its edges cross between unlike endpoints: fix the sign at the first pair, flip every other pair so its matching to the first is crossed, and use triangle-freeness of the actual carrier graph to rule out an uncrossed matching between any two of the others. Consequently its chosen vector representatives have Gram diagonal 1, offdiagonal −4=3. For s=6 its determinant is (−2)^5(−2+18)=6 mod 7, a nonsquare; those six vectors would span the whole six-dimensional minus space, of square determinant. The auxiliary graph is K₆-free.

Writing t_k(n) for the balanced complete k-partite Turán number, put P(n)=binom(n,2)+t_5(n). The edges between paired vertices are at most P(m): one allowance for each pair-pair and one extra only for an auxiliary edge. With no other phase information this gives
```
E ≤ P(m) + m r' + floor((r')²/4).
```
In particular at complete signed 333 balance the table for T=6,8,10,12,14,16,18,20 is E≤6,12,20,29,40,53,68,85 (ordinary Mantel: 9,16,25,36,49,64,81,100). For **actual rank 40** the determinant at s=4 is 4, square, against the nonsquare determinant of minus dimension four, so t_5 can be replaced by t_3. For actual rank 42 the residue plane is anisotropic: every 22-coclique has residual norm 22−8=0 and thus zero residue; any two must intersect in 1 modulo 7, precluding eleven without a pairing hypothesis. These consequences for 40/42 do not use the terminal-six signed census.

### Phase-resolved terminal-six bounds
Under 5δ+T+C≤48 with δ=Δ125/2 and C=G335, use the [positive-budget table](../2026-12-22-signed-sector-positive-budget48/README.md) for the possible physical unsigned L1 triples (A′,T′,C′), where r'=T′. For the zero triple use P(T/2). For the five nonzero triples the following gives an exact finite upper bound on the permitted physical edge locations, independent of any feasibility of the listed mark types:
```
(A′,T′,C′)       h    η       E≤P(m)+h m+η
(1,16,14)       14    0
(2,10,28)       10   25       (one class has η=0 instead)
(3,15,14)       10    0
(4,28, 0)       28    0
(9, 3, 0)        2    0
```
In the four nonempty secondary-support types the labeled u directions and signed b values are those explicitly enumerated by the binary-form checker. Retain the sign of **b** (not k=(a+3b)/7, not the arbitrary first coordinate). In the fifth type enumerate triples of distinct normalized norm-five vectors p_i with b_i=±1 and Σb_i p_i=0. These lie on a projective line by that equation. The signed multiset of unpaired vertices on each u has multiplicity |b_u| and actual vector sign(b_u)u. No two on the same ray can be adjacent. For distinct u,w add |b_u b_w| to η only when sign(b_u b_w)〈u,w〉=6 in the labeled line form. For any opposite pair ±v, 〈v,·〉 restricts on the two-space to a linear functional (even if its form is degenerate). The unpaired mark on u can meet one endpoint only if that functional at u is ±1; maximize the sum of these |b_u| over all 49 functionals, giving h. Allowing all such functionals is a relaxation, so h is an upper bound. `verify.py` repeats the real signed options at each small mark and the four finite line types, and computes every (η,h), including the separate three-mark branch. It does not assume all eligible pairs are edges.

**Odd-shell consequence.** When T is odd the population budgets force (δ,T,C) to be either (9,3,0), or δ=3 with T=15,17,19, C≥14 even and 15+T+C≤48. The latter case has m=0,1,2 and E≤0,10,22 respectively. The former has E=0. Hence in the two E=0 cases every actual 22-coclique has no intersection-eleven partner. Where the earlier 569 inverse theorem applies, every favorable occurrence has a unique inverse; this last interpretation requires that separate theorem's absence hypotheses, unlike the edge count. No current B interval is claimed removed.

Run `python3 verify.py` to regenerate the finite phase table and the numerical ceilings with standard-library integer arithmetic.
