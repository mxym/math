# Middle N122 intact ordinary K20: exact three-bank loss 29

Scope. A putative cap has N=122, no 9-solid and maximal hyperplane size at most 48. Assume it contains a genuine ordinary K20, of type Delta or Gamma. Its pencil has total 182. Write a≤b≤c≤d for the four actual sizes. In the fixed common chart theorem, all H≥44 through either type, and H≥43 through Delta, are literal normalized signed translated subsets of the corresponding Hill 36-shore. This prerequisite is cited from the preceding packages, not proved by the edge-cover verifier.

- When a≥44, the four shores lose 42, contradicting the existing exact lower bounds 45 (Delta), 46 (Gamma).
- When a≤41, b≥45 since d,c≤48 and the sum is 182: the three large shores lose at most 27 and per bank no more than 11, contradicting the existing balanced lower bound 28.
- When a=42, b≥44, and the three large shores lose exactly 28 in the four previously certified genuine quota profiles.
- When a=43, the largest three sizes total 139, and their 36-bank deletion quotas are the 56-complements of the actual sizes. For Delta they range over all five sorted triples with each size at least 43; for Gamma those of all sizes at least 44 range over four. The separate Gamma (43,43,48,48) does not have a common-chart H43 prerequisite and is not part of this three-bank proof.

Represent the first two full 36 banks as A from their independent additive shears and scales. For their third direction, the same A is shifted and multiplied by sign, so a physical collinear triple (x,y,z) satisfies x+y=sg z+q. Here q ranges over all 243 F3^5 vectors, sg over 1,2. A basis permutation changes bank roles and re-normalizes the signs/shifts, so sorted quotas suffice. Each of 160 (Delta) or 8 (Gamma) explicit simultaneous linear maps preserves the actual K and A, hence acts on q while leaving sg unchanged and holds the same per-shore quotas. The verifier checks disjoint shift orbits and coverage of all 243. There are 9·2·5=90 Delta and 48·2·4=384 Gamma true scopes; using the smaller Gamma monomial subgroup is sufficient, without requiring it to be the full affine group.

Let L be all actual triples. For any nonnegative sparse integer edge weights m_e, put w_v=Σ_{e∋v} m_e and let λ_i≥0 be a shore multiplier. Let U=Σ_i c_i λ_i+Σ_v (w_v−λ_{shore(v)})_+. A required deletion cover X must meet every true edge, and because |X_i|≤c_i, its vertex weight is at most U. Thus U<Σ_e m_e is a contradiction. Otherwise the exact identity for a full cover gives
```
U − Σ_e m_e =
 Σ_i (c_i−|X_i|)λ_i
 + Σ_{v∈X}(λ_{shore(v)}−w_v)_+
 + Σ_{v∉X}(w_v−λ_{shore(v)})_+
 + Σ_e m_e(|e∩X|−1).
```
Every term is nonnegative. For a partial chosen set T and forbidden set F, the debt of T, profit of F, and nonnegative extra hits of edges already hit by T lower-bound the eventual sum. If adding one proposed selected/forbidden vertex contributes more than the remaining slack, that role is impossible. If a currently hit edge's weight exceeds the remaining slack, no further member of it can be selected. Bank quotas forbid unchosen members of a full bank; edges with only a single still-available member force that member. Otherwise exhaustive first-member branching on an actual unresolved edge covers every set: after trying one member as the first selected in the order, forbid it in all later alternatives. No algebraic capacity reduction about unsupported triangle labels is used.

Fresh pinned standard-library receipts in the matching Delta/Gamma exact-verification notes:
- Delta: 90 scopes, 75 strict integer witnesses (minimum margin 868), 15 exact recursive searches with total 99,217 nodes, zero covers. Verifier SHA 4aa9f2feff0ea42217bce10e4940182145ddf903772a12021dd9c5d0b577f06a.
- Gamma: 384 scopes, 356 strict integer witnesses (minimum margin 1,079), 28 exact recursive searches with total 88 nodes, zero covers. Verifier SHA 1fc73704b396a77ef0ec50c19fc80d2b71fdf6ea4f213d4de7ed4fa65861f25a.

Run the two matching \*-verify.py files beside their listed .b64 data with Python 3 and assertions active. They read those fixed names, regenerate every physical graph, check exact key coverage and verify all arithmetic/DFS. The generator used SciPy, which neither verification imports. The preliminary Gamma read-only here-document error is superseded by the recorded exit-zero replay of all same bytes; its failure was only a shell tempfile limit. This is an author-verified scoped exclusion, not the ambient N122 closure.
