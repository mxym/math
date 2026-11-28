# Exponentially small reduced path norm for a certain one-bit computation

The [Gaussian reduction](./FactorCubicGaussianReduction.md) repairs some bad circuit descriptions before applying the [paired-path U³ criterion](./FactorPathGowersAcceptance.md). Its restriction to affine Gaussian equivalence is essential. There is an explicit family of one-bit Clifford+T computations that accept with certainty, but whose Gaussian-reduced paired phase is nonzero, has dimension 17m+1, and has U³ norm at most (3/4)^(m/2). The parameter m is the number of constant-size blocks. Thus even the **reduced**, not just raw, path criterion can be exponentially bad on an identity computation. This is a limit of the method, not a lower bound on simulating the circuit.

## 1. Two clean implementations of the same phase

One block uses logical wires a,b,c and four ancillas t,s,u,v initialized to zero. Write Toffoli as H on its target, CCZ, H on its target. In chronological order first compute t=ab and s=tc by two Toffolis, apply T on s, then uncompute s and t by the inverse Toffolis. It acts on the clean subspace by ζ^(abc), ζ=exp(2πi/8). Next compute u=bc and v=au, apply T† on v, and uncompute v and u. It acts there by ζ^(−abc). The product is identity on the entire logical subspace with the four ancillas clean. This is not an adjacent-inverse cancellation in the displayed gate list: the two temporary computations use different ancillas and different groupings of the input bits.

Use m disjoint copies of the block; in each, add H on a,b,c before and after it. Start the whole circuit on zero. Finally compute the parity of the output a-bits into one clean flag using CNOTs and accept iff the measured flag equals 0. The logical block product is identity and the other work is uncomputed, so the exact acceptance probability is one. CCZ can be compiled into standard CNOT and T parity gadgets without extra H bits, so the stated H-path description also holds in the Clifford+T generating set. The parity check is a single output bit; other outputs are not postselected or conditioned on particular values.

## 2. Matched-output phase and allowed eliminations

Use the path convention from the Gowers note: one outgoing bit per H and phase 4 times the product of its old and new bits, in Z/8. There are 22 H path bits per block. Pair paths with equal full output and with flag zero; the flag equality follows from equality of the 7m individual labels, and its fixed value adds one affine equation. All 7m individual final bits are fresh H output bits, so the starting paired dimension is 37m−1. A bar indicates the second path. The parity flag is affine, so the common final a-output strings range over the parity-zero subspace; common final b and c outputs are free.

For the first implementation, temporary values at the time of the T are t,s. The two Toffolis toggling t use internal H-bits p₁,p₂; those toggling s use q₁,q₂. If the respective final ancilla labels are t_out,s_out and the initial ones are zero, the contribution in one path is exactly
```
s + 4 [(p₁+p₂)(t+ab) + (q₁+q₂)(s+tc)
      + p₂ t_out + q₂ s_out]   (mod 8).
```
All parenthesized bit arithmetic multiplied by 4 is over F₂. For the second implementation the analogous four terms use u,v, controls bc and au, and constant linear phase −v. Set p=p₁+p₂, q=q₁+q₂, and use the coordinates p₂,q₂ independently; the second implementation has new sums r,ℓ and its own independent trailing H bits.

In each matched pair the t_out, s_out, u_out, v_out values are common. The trailing H coordinate p₂ is coupled only to t_out by a quadratic term with coefficient 4, and similarly on the other ancillas and on the barred path. These coordinate directions lie in the full trilinear radical. Summing over them forces all four common work labels to zero by character orthogonality and contributes fixed powers of two. This is a Gaussian reduction on the paired summation space, not an extra restriction on the event. The unbarred contribution left per block is
```
s−v + 4 [ p(t+ab) + q(s+tc) + r(u+bc) + ℓ(v+au) ].
```
The common final b- and c-output coordinates occur only in the quadratic final-H terms. Summing over these radical directions gives `b=bar_b` and `c=bar_c`. The parity-zero common a-output subspace also occurs only in the quadratic final-H terms; its sum gives `bar_a_j=a_j+w` in every block j, for one common free bit w, because the orthogonal complement of the parity-zero subspace is the all-ones line. No other constraints on these input-path a-bits result.

In the paired phase, the terms r(u+bc) and bar_r(bar_u+bc) can be rewritten using R=r+bar_r and bar_r, as
```
R(u+bc) + bar_r(u+bar_u).
```
The bar_r direction is now in the trilinear radical. Summing it imposes u=bar_u. The remaining changes P=p+bar_p and L=ℓ+bar_ℓ, with bar_p and bar_ℓ retained, are invertible affine coordinate changes. Every step is therefore within the precise allowed Gaussian equivalence.

## 3. The normal form cannot reduce further

After these operations the ordinary cubic part (with multiplier 4 in Z/8) is the following seven Boolean monomials in each block:
```
a b P,      w b bar_p,       t c q,      bar_t c bar_q,
b c R,      a u L,           w u bar_ℓ .
```
The only odd linear coefficients are those of the four singleton variables s,bar_s,v,bar_v, coming from s−bar_s−v+bar_v. All remaining quadratic and constant terms are Clifford phases; in particular the quadratic terms carry multiplier 4, so they contribute no cubic tensor entries with repeated directions. The four variables s,bar_s,v,bar_v are not in any displayed Boolean cubic monomial. Their odd coefficients give one nonzero triple-repeat tensor coordinate each, and no other repeated entries on them.

The seven triples share at most one variable pairwise, and in different blocks they share at most w. Every remaining nonsingleton variable occurs in at least one triple. Consequently the alternating tensor on these variables has zero radical: for any coordinate i in a triple {i,j,k}, evaluating a contraction on the last two arguments e_j,e_k returns only its coefficient at i, because that pair is contained in no other triple. Each singleton likewise forces its own coefficient to vanish, by evaluation on two copies of its basis vector. Thus the whole tensor has zero radical. There are thirteen nonsingleton coordinates per block besides w, plus four singletons, yielding dimension 17m+1. The fixed multiplicative factors from all eliminations are nonzero, so this is a nonzero normal form. By confluence no alternative sequence within the defined Gaussian equivalence can lead to a different reduced dimension or a higher reduced U³ norm.

For a bound on its norm, restrict the trilinear tensor to just the 4m singleton axes. Analytic density cannot decrease upon restriction of all three arguments (average one argument at a time), as in the Gaussian note. On the singleton axes the restricted tensor is the direct sum of 4m rank-one forms xyz over F₂, each of density 3/4: its contraction functional vanishes iff at least one of the first two bits is zero. Independence gives density (3/4)^(4m) there. Hence on the full reduced phase
```
||ζ^Φ||_(U³)^8 ≤ (3/4)^(4m).
```
This yields the claimed exponential bound. By the density lower bound for a common null subspace, its codimension is also at least (4m/3) log₂(4/3) in this reduced object. There is no small null slice waiting to be found by a better search within the same representation.

The example exploits ordinary Boolean associativity of AND in a clean phase computation. It does not contradict the positive U³ theorem, whose guarantee is one-sided, and a simple nonlinear gate identity certifies this example in linear time. General [sum-over-path rewriting](https://lmcs.episciences.org/13200) and [nonlinear relational analysis](https://arxiv.org/html/2410.23493v1) allow operations beyond the narrower cubic-radical Gaussian equivalence. The point here is the quantitative failure of that whole affine elimination class, even for a single measured parity bit with probability one, not the discovery of a novel circuit identity.

Run `python3 verify_factor_gaussian_path_identity_boundary.py` in normal mode; it uses the neighboring path-phase verifier for the compiler and primitives.
