# A CRT-stratified minimum bound for random cyclotomic q-ary image lattices

**Status, 2026-11-30.** This is an average-case minimum-distance lemma, not a Ring-LWE solver. It addresses the minimum-distance quantity explicitly left open for a direct Ring-EDCP adaptation in Appendix A of [Wen–Zheng, *Module Learning With Errors and Structured Extrapolated Dihedral Cosets* (2026)](https://eprint.iacr.org/2026/155). Coherent cell preparation, error control, and an EDCP solver remain separate requirements.

## 1. Theorem

Let $N$ be a power of two, $q$ an odd prime, $R_q=\mathbb F_q[X]/(X^N+1)$, and $A\leftarrow R_q^{m\times d}$ have independent uniform entries. Define the coefficient-image lattice

$$
\Lambda_q(A)=
\{y\in\mathbb Z^{mN}:y\bmod q=\operatorname{coeff}(Ax)
\text{ for some }x\in R_q^d\}. \tag{1}
$$

For an integer $0\le B<q/2$, put $\theta=(2B+1)/q$. Factor the squarefree polynomial $X^N+1=\prod_{j=1}^v f_j$ over $\mathbb F_q$, where $\deg f_j=n_j$ and $\sum_j n_j=N$. Then

$$
\Pr_A[\lambda_1^\infty(\Lambda_q(A))\le B]
\le\min\left\{1,\;
\prod_{j=1}^v[1+(q^{dn_j}-1)\theta^{mn_j}]-1\right\}. \tag{2}
$$

When $q\equiv1\pmod{2N}$, all $n_j=1$ and this becomes

$$
\Pr_A[\lambda_1^\infty(\Lambda_q(A))\le B]
\le\min\{1,\;[1+(q^d-1)\theta^m]^N-1\}. \tag{3}
$$

In particular, failure at most $\delta$ is certified if $(q^d-1)\theta^m\le(1+\delta)^{1/N}-1$. For $2B+1<q$, the explicit sufficient sample count is

$$
m\ge
\frac{\log(q^d-1)-\log((1+\delta)^{1/N}-1)}
{\log(q/(2B+1))}. \tag{4}
$$

This is a distance certificate only; a specific EDCP cell width must separately dominate the multiplied error.

## 2. Proof

Because $N$ is a power of two and $q$ is odd, $X^N+1$ is squarefree modulo $q$, so $R_q\simeq\prod_{j=1}^v\mathbb F_{q^{n_j}}$. For nonzero $x\in R_q^d$, let $J(x)$ be its set of nonzero CRT factors and $h_J=\sum_{j\in J}n_j$. Exactly $\prod_{j\in J}(q^{dn_j}-1)$ inputs have support $J$.

For a fixed $x$ with support $J$, each row $A_i x$ is uniform on the ideal $I_J$ supported on those factors. Its coefficient image is an $h_J$-dimensional $\mathbb F_q$-linear subspace of $\mathbb F_q^N$. Any $h_J$-dimensional subspace has an injective projection onto some $h_J$ coefficient positions: choose independent rows of a generator matrix. Its intersection with the centered cube $[-B,B]^N$ therefore contains at most $(2B+1)^{h_J}$ elements. Consequently one row lands in the cube with probability at most $\theta^{h_J}$ and $m$ independent rows with probability at most $\theta^{mh_J}$.

Union-bound over all nonempty $J$ and their inputs:

$$
\sum_{\varnothing\ne J\subseteq[v]}
\prod_{j\in J}(q^{dn_j}-1)\theta^{mn_j}
=\prod_{j=1}^v[1+(q^{dn_j}-1)\theta^{mn_j}]-1.
$$

The count includes nonzero inputs in $\ker A$ whose output is zero; that overcount is harmless. A nonzero element of $q\mathbb Z^{mN}$ has infinity norm $q>B$, so every short nonzero vector of (1) is included among the counted outputs. This proves (2) and (3).

The transpose negacyclic multiplication block denoted $\operatorname{rot}(a)$ in Wen–Zheng equals multiplication by $a(X^{-1})$ in the power-of-two cyclotomic coefficient basis. This involution preserves uniform $a$, so the same distributional bound applies to their $\Lambda_q(\operatorname{rot}(A))$.

## 3. Exact interface and limitation

Appendix A of Wen–Zheng needs a coarse cell width $D$ between the infinity norm of $c\cdot e$ and $\lambda_1^\infty(\Lambda_q(\operatorname{rot}(A)))$. Equations (2)–(4) certify the latter for odd prime $q$. To make a direct Ring-EDCP reduction, one must still prove a simultaneous parameter choice $E<D<B$, control cell-boundary failures and coherent normalization, and then solve the resulting states. Their published integer-evaluated IP-M-EDCP route already constructs exponential-branch structured states under its own conditions; this lemma does not replace it.

The finite verifier verify_quantum_ring_interfaces.py samples $N=2,q=17,d=1,m=3,B=1$ and finds event frequency about $0.00167$ versus the rigorous union bound $0.18359$. This is a sanity check, not the proof.

