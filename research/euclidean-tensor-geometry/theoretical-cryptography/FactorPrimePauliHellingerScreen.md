# The Pauli Hellinger screen over any fixed prime field

This extends [the binary Hellinger screen](./FactorPauliHellingerScreen.md) to **every fixed prime p**. Fix a finite alphabet of algebraic density matrices on blocks of at most b p-level carriers, with p and b fixed. For arbitrary Clifford isometries with such product input blocks and known stabilizer ancillas, any specified product of positive trace-at-most-one effects on disjoint bounded-width output blocks can be estimated to additive ε in deterministic polynomial bit time. The measured subset can be arbitrary; the remaining effects are identities. The alphabet, circuit, and output effects have the same meaning as in the binary proof. No Weyl line or Lagrangian positive-envelope promise is required, including at primes p≥5.

The entropy proof survives because one can replace exact invariance of the copy difference by an arithmetic–geometric-mean estimate. The remaining issue is the strictly lossy conditional term at a zero local difference. On a cyclic field orbit its equality condition would force a unique maximum to be repeated.

## 1. Difference laws for a virtual swap

Use the same local algebraic purification and Clifford splitting preprocessing as in the binary proof, now over F_p. For a remaining pure block with b_i carriers, write w_i(x)=|Tr(ρ_i W_x)|² and P_i(x)=p^(−b_i)w_i(x). Its maximum is unique at zero: w_i(x)=1 for x≠0 would make the block an eigenstate of a nonidentity Weyl. A local Clifford then turns that Weyl into a single-site Z, splitting off a stabilizer state. Pure-state Weyl Fourier self-duality gives E_(x~P_i) ω^⟨u,x⟩ = w_i(u), so the support spans via the same nonzero annihilator argument. Thus a local basis can be chosen inside the support even if it is sparse. The nondegenerate complementary splitting property of a primitive block is otherwise unchanged.

For a nondegenerate virtual subspace M and the symplectically self-adjoint projection π onto it, the pure marginal obeys (Tr σ_M²)²≤H(π), with H the same absolute-value two-copy overlap. In odd characteristic write d=x−y. Swapping the M-coordinates gives
```
(x,y) ↦ (x−a,y+a),       a=πd,      d′=d−2a.
```
Write
```
D_i(d)=Σ_z P_i(z)P_i(z−d),      R_(i,d)(z)=P_i(z)P_i(z−d)/D_i(d)
g_i(d,a)=Σ_z √(R_(i,d)(z) R_(i,d−2a)(z−a)).
```
A zero-mass conditional is taken as giving g_i=0 when either indicated mass vanishes. With D(d)=∏_i D_i(d_i), exact grouping of the two-copy sum gives
```
H(π)=Σ_d √(D(d)D(d′)) ∏_i g_i(d_i,a_i).
```
The substitution d↦d′ is an involutive bijection because π²=π, and takes a to −a. The product of g_i is unchanged under this substitution, by symmetry of the overlap and the translation z↦z−a_i. Thus √(D(d)D(d′))≤(D(d)+D(d′))/2 proves
```
H(π) ≤ E_(d~D) ∏_i g_i(d_i,(πd)_i).
```
This upper bound will be used only for the high cross-block rank part. The low-rank part below will keep the exact geometric means.

**Strict loss at a zero local difference.** For a≠0, g_i(0,a)<1. If D_i(−2a)=0 it is zero. Otherwise equality in Cauchy–Schwarz would imply, for all z,
```
P_i(z)^2 = [D_i(0)/D_i(−2a)] P_i(z−a) P_i(z+a).
```
Starting at zero, all probabilities on the cyclic orbit {ja: j∈F_p} must then be positive. Multiplying the equations over this orbit and canceling gives D_i(0)=D_i(−2a). But at z=0 this requires P_i(0)^2=P_i(−a)P_i(a), impossible for its unique maximum. The finitely many local types and shifts give a uniform ζ>0 with g_i(0,a)≤1−ζ. We also have D_i(0)≥u>0 uniformly; for a direction v selected from the support, D_i(v)≥P_i(0)P_i(v)>0, so each selected column difference has a component of fixed weight τ>0 uniform on the pair {0,v}. This does not presume uniform mass along the entire line.

## 2. High and low cross-block ranks

Let h be the maximum rank of a cross-block submatrix of π over F_p, and E(M) its quota defect as in the binary proof. Thin an invertible cross minor to s≥h/(2b)² rows and columns, each with a separate block. Activate the uniform pairs in the selected column blocks. Fix their active set J and choose |J| independent rows on J **before** revealing the differences of those row blocks. After retaining rows with d_i=0, their restrictions to J are still independent. The remaining projected row values are affine functions of independent **binary** choices; for odd primes they need not be uniform F_p variables.

If K is the set of retained rows, then any subset of ℓ of the equations that its row values vanish has probability at most 2^(−ℓ): select ℓ pivot bits for those independent equations; given the other bits, at most one pivot assignment solves them over F_p. Consequently, expanding the product of (1−ζ)+ζ·1_(row=0) over the retained rows bounds its average by (1−ζ/2)^|K|. Averaging which chosen rows have d_i=0 and then which columns activate, and using the arithmetic–geometric-mean bound from Section 1, gives
```
H(π) ≤ (1−τuζ/2)^s ≤ exp(−c₁h).
```
The two sets of blocks are disjoint throughout.

For small h, use the same Schur completion over F_p. The rank bound, repair of self-adjointness and idempotence, and bound on the number of proper nonzero local components are purely field-linear. There is a block-diagonal symplectic projection π₀ of rank distance at most s₁=C_b h, with C_b=(1+10b)(8b+1). If N is its number of proper local components, E(M)≤bN+2s₁. A correction c=(π−π₀)d has at most p^s₁ possibilities. Importantly, in the exact expression before arithmetic–geometric-mean replacement each summand is a product of local terms
```
√(D_i(d_i)D_i(d_i−2a_i)) g_i(d_i,a_i),    a_i=π₀,ᵢ d_i+c_i.
```
For each fixed c, dropping the restriction selecting it and summing over all d factors into local Hellinger affinities. A local one is precisely the affinity of P_i×P_i with its image under
```
(x_i,y_i) ↦ (x_i−π₀,ᵢ(x_i−y_i)−c_i, y_i+π₀,ᵢ(x_i−y_i)+c_i).
```
This is a bijection (a linear swap followed by a translation), so every factor is at most one. If c_i≠0, its map moves the unique maximum at (0,0) to a different point, making the bound strict. If c_i=0 and π₀,ᵢ is proper nonzero, equality would force the local rectangle identities exactly as in the binary proof. Then w_i factors on both symplectic components and the two pure-state marginal purities must be one, contrary to preprocessing. A uniform gap γ>0 therefore applies at each of the N proper components for every correction. This proves
```
H(π) ≤ p^s₁ (1−γ)^N.
```
In particular use this when s₁≤γ E(M)/(2b(p+2)), obtaining H≤exp(−γ E(M)/(2b)); otherwise the high-rank estimate gives exponential loss in E(M). This yields Tr σ_M²≤exp(−c₂E(M)) for a fixed positive constant.

## 3. Radical, entropy and deterministic estimation

The radical argument uses the same Clifford normal form. Now ν(L)=p^(−F(L)) times the sum of the Weyl weights on L, and is the purity of a classical–quantum state on the radical record and a nondegenerate complement. It is at most both the maximum probability of a radical record and the purity of the complement. If d₀ is the radical dimension, one independent pivot per occupied block (at least d₀/(2b)) gives
```
max_z p_z ≤ ((1+(p−1)√β)/p)^(d₀/(2b)),     β=max_(i,x≠0) w_i(x)<1.
```
Each selected pivot is uniform F_p on the radical labels and any nonzero pivot forces a nonidentity local Weyl. If d₀ is at least half the quota defect this bounds ν; if not, restricting to the nondegenerate complement loses at most d₀ in quota rank. Thus ν(L) decays exponentially in the defect. The Choi entropy formula is in base p; its grouped partition-quota rank identity is unchanged, giving high-entropy rejection for specified product outcomes.

For the small-entropy cuts use the root tableau and low-width tree of the binary proof with the p-ary tensor arithmetic and [logical Weyl eigenbasis tomography](./FactorPrimeBalancedMagicChoi.md). The tomography replaces binary two-word polarization, which is not generally valid for p>2. The estimated root-side quantities remain bounded-normalization stabilizer projector expectations on product input blocks. In those averages each block Weyl expectation is in the convex hull of the p-th roots of unity, since an odd-prime centered Weyl has order dividing p. A fixed-width local table on at most 2b field labels therefore lies in the convex hull of root phases from polynomial tables of degree at most 2b(p−1). The commuting-generator phase has bounded degree as in the cited p-ary proof. Enumerating the [fixed-prime low-degree generator of Viola](https://eccc.weizmann.ac.il/report/2007/132/) gives deterministic inverse-polynomial error by evaluating the actual local weights, with no multiplication of convex-envelope normalization losses. All root support dimensions and precision budgets are polynomial at the retained cuts, because p, b and alphabet constants are fixed.

This result supersedes the earlier sufficient balance or line-envelope restrictions on fixed finite prime-field alphabets, not any uniform regime as a spectrum approaches a splitting boundary. It does not provide adaptive magic-state simulation or a polynomial estimator of relative error. The required field assumption is an underlying prime-field Pauli label space with fixed p; no claim is made for arbitrary modular composite-dimensional Weyl models. See the binary note for the general prior-art distinctions.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_odd_prime_pauli_hellinger.py
```
It checks the exact finite-field swap regrouping using rational root intervals, ternary Weyl spectra and virtual marginals, and independent tests of the binary activations over odd fields.
