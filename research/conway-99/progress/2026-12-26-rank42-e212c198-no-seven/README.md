# True E212 × radial C198 excludes the entire native dimension-seven branch

Zhang, Yongxian

This is a physical intersection result on the selected rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) frame. If its actual E equals 212 and its radial lower cost C equals 198, **dim im K cannot equal seven**. Neither price separately, the six-dimensional case, nor the full graph is excluded by this argument. Use the published [five-board cover](https://github.com/mxym/math/commit/2eb0e4db2316fe5c2ff3bcbc18910ce460e2e4d3) and [35/7 physical containment](https://github.com/mxym/math/commit/6f0a29b7feabeef250583bca15b8663e4cc6a8af): there are exactly 35 exceptional sites S, 33 nonzero residues of squared norm six (energy six each), one zero-residue extra s site (energy zero), and a distinct zero-residue site of energy fourteen. The remaining points are actual mutual stations, not just abstract zero residues. Distinguish the two zero sites in both graph counts and energy accounting.

## A new local cost on true incident edges

Use the [actual triangular frame](https://github.com/mxym/math/commit/918f5d04a0987d36818a3d8c7e99f89bb41cd59c): K=Δ²−D², e_i=K_ii, AK=−4K, K is zero outside S, K_ij≡φ_i·φ_j mod seven. For any adjacent i,j let σ_ij be the least integer congruent to φ_i·φ_j and at least −(e_i+e_j)/2. If i,j belong to S but their unique triangle has its third vertex outside S then **K_ij≥σ_ij**. Its physical triangle cost is e_i+e_j+2K_ij; a negative cost requires all three vertices to be exceptional by the cited theorem.

Regardless of where that third vertex lies, Δ_i+Δ_j is an actual integral charge-two field of norm squared at least 28 on this face. Since (D²)_ij=−5 for a genuine edge,
```
||Δ_i+Δ_j||² = 36+e_i+e_j+2K_ij.
```
Thus K_ij is at least τ_ij, the first integer in the same mod-seven class above or equal to −4−(e_i+e_j)/2. In particular σ_ij−τ_ij is zero or seven. A discount of seven is possible only on an eligible edge with σ_ij−τ_ij=7, and only inside a completely exceptional triangle. This lower bound is physical even when a different pair of actual fields happens to coincide.

At i in S put L_i=Σ_{j∈N(i)∩S}σ_ij and
```
demand_i=max(0,(L_i+4e_i)/7).
```
The quotient is integral before taking positive part by AK=−4K. Each demand unit requires one distinct eligible incident edge inside an all-S triangle; a positive cost correction anywhere cannot remove this requirement. If the degree in S is d_i and the number of incident all-S triangles is t_i then
```
demand_i ≤ number of eligible incident edges,
ceil(demand_i/2) ≤ t_i ≤ floor(d_i/2),     t_i ≥ d_i−7.
```
The last inequality uses the matching on the fourteen neighbors. Let p_i=max(0,d_i−7,ceil(demand_i/2)). Summing yields Σ p_i≤3T≤3(e−114) by the graph-theoretic 35-site seven-mode bound. The simpler e≥115 improvement is not needed here.

There is also one global cost bound in the check. For an internal triangle i,j,k, write R=||φ_i+φ_j+φ_k||² mod seven. Its actual cost e_i+e_j+e_k+2(K_ij+K_jk+K_ki) is at least c(R), with c(0..6)=(0,−6,2,10,4,12,6), because the absent 335 and 337 shells permit a negative only at the genuine 333 energy −6. For the eight positive-energy cells and the two singleton zero cells, exhaustive substitution over the finite triangle color triples gives
```
σ_ij+σ_jk+σ_ki + (e_i+e_j+e_k−c(R))/2 ≤ 7.
```
Respect singleton multiplicities. Thus every fully internal triangle costs at most seven in aggregate below its three mixed floors. Since mixed edges cannot discount and Σ_{ij∈E(S)}K_ij=−2E by AK=−4K, for physical energy 212 one has
```
2Σ_edges σ_ij ≤ −848 + 14T ≤ −848 + 14(e−114).
```

## Row cover and strict prices

Use each exact scalar- and plane-compatible neighbor row from the earlier radial proof. Split the old zero centers into ordinary sites and the two different singleton colors. Enumerate whether each actual singleton is adjacent (0/1, no self-loop), the color counts at nonzero sites and all distinct or equal class edge and common-neighbor counts. In a given expanded center row its actual d_i, L_i, eligible-edge count and p_i are known, without guessing the identities of individual neighbors. Exclude a row whenever the displayed upper bounds on the demand or p_i are already violated. All remaining constraints are linear in its population including the per-color SRG moments, degree and degree-square moments, sum of p_i and global edge price. Thus every candidate graph supplies a nonnegative solution.

The five actual signed boards enumerated under O₂ in the published cover, numbered 129 to 133, have respectively **53,330 / 49,487 / 60,453 / 44,099 / 65,388** expanded row columns. For all five the bundled integer dual has nonpositive price on every column, the required multiplier signs, and strictly positive required costs **3,246 / 11,781 / 13,121 / 3,715 / 8,859**. All five are impossible in this physical seven-dimensional case. The spanning rank-42 graph argument does not assume a hypothetical graph is given by a particular labelled realization of the plane histogram.

Run `python3 -I -B verify.py PATH_TO_PRICE156 PATH_TO_RADIAL170ENDS`, giving the published [156 verifier and its data](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456) and [170 end-board verifier](https://github.com/mxym/math/commit/2da9b9047b2864545748a0919a253a5f143d1225) directories as in the previous cover. Pure integer replay with NumPy; no solver.

Independent cold replay passed all five strict integer prices. The [entire physical rank-five result](https://github.com/mxym/math/commit/1ef8ccced5891ba38203db542243e4541f40f8e9) is now published too; consequently this E=212,C=198 intersection can only have real dimension six, which is not yet excluded here.
