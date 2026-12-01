# Galois orbit testing for sparse cyclotomic elements

The input is a positive binary integer \(N\) and two rational sparse sums at a primitive \(N\)-th root \(\zeta_N\):
\[
\alpha=\sum_{i}a_i\zeta_N^{e_i},\qquad
\beta=\sum_j b_j\zeta_N^{f_j}.
\]
The coefficients and exponents are given in binary. Reduce exponents modulo \(N\), combine like terms, and let \(s\) be the maximum number of nonzero terms on the two sides. Let \(L\) denote the total input bit length. Define
\[
P=\prod_{\substack{p\mid N,\ p\ {\rm prime}\\p\le 2s}}p
\]
with the empty product equal to 1.

**Theorem.** Whether \(\alpha,\beta\) belong to the same \(\operatorname{Gal}(\mathbb Q(\zeta_N)/\mathbb Q)\)-orbit can be decided deterministically in \(\operatorname{poly}(L,sP)\) bit operations. In particular this is polynomial in the binary input length if \(P=1\), or more generally if the number of distinct prime divisors of \(N\) at most \(2s\) is bounded by a fixed constant. Neither the number nor the exponents of the other prime divisors are bounded in these cases.

The question has a moving automorphism: can *some* unit multiplier \(u\bmod N\) send \(\alpha\) to \(\beta\)? This is not the sparse zero test for a given \(u\). The procedure does not enumerate all automorphisms. The input element representations are required; this is not a problem about determining the prime factors of \(N\). The cases \(N=1\) and \(s=0\) are immediate.

## 1. An equivariant normalization of polynomially many coefficients in the stated range

Let \(V=\mathbb Q[\mathbb Z/N\mathbb Z]\), written with basis \(\delta_e\) for \(e\bmod N\). Evaluation sends \(\delta_e\) to \(\zeta_N^e\). The multiplier \(u\in(\mathbb Z/N\mathbb Z)^\times\) acts by \(\delta_e\mapsto\delta_{ue}\). For each prime \(p\mid P\), use
\[
T_p\delta_e=\delta_e-\frac1p\sum_{j=0}^{p-1}\delta_{e+jN/p},\qquad
T=\prod_{p\mid P}T_p .
\]
The operators commute, commute with all unit multipliers, and preserve the value at \(\zeta_N\). Indeed the subtracted term is a regular \(p\)-gon with zero value at \(\zeta_N\), and multiplication by a unit only permutes its shifts. Applying \(T\) to a list of at most \(s\) terms yields at most \(sP\) nonzero coefficients. It may be computed by enumerating primes up to \(2s\) and testing divisibility, with no factorization input. Clearing the two lists' denominators by a common rational integer and multiplying every normalization by \(P\) gives the same comparison using integer coefficients of polynomial bit length.

Write \(N=MR\) abstractly, with \(M\) the product of the full powers of \(p\mid P\) and \(\gcd(M,R)=1\). By CRT, each term is a tensor of an \(M\)-label and an \(R\)-label; \(\zeta_N\) has the corresponding two primitive components, possibly with unit exponents fixed uniformly. The \(T_p\) only affect the \(M\)-label. We use two facts.

1. **Evaluation is injective on the normalized \(M\)-space.** For order \(p^a\), the averaging projector partitions the \(p^a\) basis labels into \(p^{a-1}\) fibers of size \(p\). Its complement is the space of coefficient vectors summing to zero in each fiber. The latter has dimension \(\varphi(p^a)\). Evaluation kills every averaged fiber, and is onto the cyclotomic field, so its restriction to the complement is an isomorphism. Take tensor products for the coprime prime powers of \(M\), using that the corresponding cyclotomic fields have tensor product equal to their compositum by the multiplicative degree formula.
2. **At most \(2s\) distinct \(R\)-labels are independent over \(\mathbb Q(\zeta_M)\).** In a prime-power factor \(p^a\mid R\), any fewer than \(p\) distinct powers of a primitive root are independent over \(\mathbb Q\). To see this, a nonzero polynomial of degree below \(p^a\) vanishing at that root is a multiple of
   \[
   \Phi_{p^a}(X)=1+X^{p^{a-1}}+\cdots+X^{(p-1)p^{a-1}}.
   \]
   The multiplier has degree below \(p^{a-1}\), so its \(p\) shifted copies do not overlap; their union has at least \(p\) terms. Each prime factor of \(R\) exceeds \(2s\), and at most \(2s\) components appear in each prime-power projection of the chosen labels. Tensor products of those independent sets are independent. The same tensor-product degree argument includes the disjoint base field \(\mathbb Q(\zeta_M)\). For \(R=1\) there is just one possible label.

For any candidate \(u\), the difference of the two original lists after acting by \(u\) has at most \(2s\) distinct \(R\)-labels. Applying \(T\) does not increase this number. If this difference evaluates to zero, fact 2 says each of its normalized \(M\)-coefficients evaluates to zero, and fact 1 says those coefficients are identically zero. Conversely equality of the normalized lists implies equality of their evaluations. Therefore
\[
\sigma_u(\alpha)=\beta
\quad\Longleftrightarrow\quad
u\cdot T(\alpha_{\rm list})=T(\beta_{\rm list})
\quad\text{as weighted exponent lists}.
\]
Only the proof uses the full prime-power decomposition of \(R\). The procedure constructs \(T\) from the explicitly bounded primes. The bound \(sP\) is a size bound for the lists, not an assertion that it remains polynomial for unrestricted inputs.

## 2. Matching one order type gives a small coset

Partition each normalized list by the order \(m=N/\gcd(e,N)\) of its exponent \(e\) in the cyclic residue group. The type \(m=1\) just tests the coefficient of \(\delta_0\). Every other type can be written as a weighted subset of \(U_m=(\mathbb Z/m\mathbb Z)^\times\), by replacing \(e\) with \(e/(N/m)\bmod m\). Unit multiplication preserves types, so absent or incompatible types can be rejected.

For each common nonempty type \(m_i>1\), choose one anchor exponent \(z_i\) of the first list in \(U_{m_i}\). A matching multiplier must send it to an exponent of the same weight in the other list. There are at most as many candidates as entries in this type, and each candidate is uniquely determined by the target of \(z_i\). Check the weighted list under each candidate multiplication. The same procedure with the first list as both source and target enumerates its stabilizer \(S_i\le U_{m_i}\). The set of successful multipliers is empty or one coset \(a_i S_i\). This follows because the quotient of any two successful multipliers fixes the first weighted list. We therefore have explicit small lists \(S_i\) and one coset representative \(a_i\) for each type, without having to enumerate \(U_{m_i}\).

## 3. Enforce all compatibility conditions at once

The remaining question is whether one \(u\bmod N\) has all the prescribed images \(u\bmod m_i \in a_i S_i\). Write \(g_{ij}=\gcd(m_i,m_j)\). Choosing \(h_i\in S_i\) gives a simultaneous lift if and only if
\[
h_i h_j^{-1}\bmod g_{ij}=a_i^{-1}a_j\bmod g_{ij}
\qquad\text{for all }i<j.
\]
Indeed, these are the generalized CRT consistency conditions. A consistent tuple gives one residue modulo \(\operatorname{lcm}_i m_i\), and it is a unit because it is a unit modulo each \(m_i\). Every unit modulo this lcm is the reduction of a unit modulo \(N\), by the usual reduction-surjectivity for unit groups of divisors.

For each pair let \(B_{ij}\) be the subgroup of \(U_{g_{ij}}\) formed by the product of the reductions of \(S_i\) and \(S_j\); treat a gcd of 1 as a trivial group. It has at most \(|S_i||S_j|\) elements, all obtainable from the two explicit lists. If the right side is not in \(B_{ij}\), reject. The simultaneous left sides form the image of the homomorphism of finite abelian groups
\[
\Psi:\prod_i S_i\longrightarrow\prod_{i<j}B_{ij},\qquad
(h_i)_i\longmapsto(h_i h_j^{-1}\bmod g_{ij})_{i<j}.
\]
A polynomial integer-lattice calculation decides membership in this image. For a listed finite abelian group \(B\), present it with one integer basis vector \(E_b\) per element and relations \(E_b+E_c-E_{bc}\) for all \(b,c\). The quotient is canonically \(B\): the displayed relations make \(b\mapsto[E_b]\) a homomorphism inverse to evaluation. Therefore use the direct sum of these relation lattices for the target. Add columns for the images of each listed element in each source factor \(S_i\), viewed as an element of the full product with identities in the other factors. The target tuple is in the image exactly when its vector belongs to the resulting integer lattice. Integer Hermite normal form decides this in polynomial bit time.

This tests simultaneous compatibility, not just the solvability of each pair of constraints independently. For example let \(p,q,r\) be distinct primes greater than 12, \(N=pqr\), and use two equally weighted terms with labels \(1,-1\) at each of the orders \(pq,pr,qr\). Use the same three labeled lists as targets except at \(qr\), where the target list is its multiple by a unit congruent to \(1\pmod q\) and \(-1\pmod r\). The constraints reduce to equal signs at \(p,q\), equal signs at \(p,r\), and opposite signs at \(q,r\). Every two constraints are compatible but all three are not.

The number of types, the sizes of the individual groups, and the total integer presentation size in this computation are polynomial in the normalized list size. The sizes are never measured by the order of the full Galois group. Together with §1 this proves the theorem.

## Prior work and verification

- [Cheng, Tarasov and Vyalyi, *Efficient Algorithms for Sparse Cyclotomic Integer Zero Testing*](https://doi.org/10.1007/S00224-008-9158-2) and [Balaji, Perifel, Shirmohammadi and Worrell, *Cyclotomic Identity Testing and Applications*](https://arxiv.org/abs/2007.13179) treat equality at a prescribed primitive root. The large-prime independence is classical, and also follows from [Mann's theorem on linear relations](https://doi.org/10.1112/S0025579300005210). The size-based separation of prime orders also appears in the repository's [all-order zero-count note](../euclidean-tensor-geometry/theoretical-cryptography/sparse-cyclotomic-all-order-count.md), §1; no new fixed-root test is claimed.
- [Claus Fieker, *Sparse representation for cyclotomic fields*](https://magma.maths.usyd.edu.au/users/claus/pub/cyclo.pdf), §3, describes sparse field computations and notes that enumerating the full Galois orbit can be used to obtain the degree and minimum polynomial. The decision problem here is restricted by \(P\), but it avoids full orbit enumeration through the small-coset constraint system. The integer lattice membership operation is standard [Kannan–Bachem Hermite reduction](https://doi.org/10.1137/0208040).
- In an internal check on 864 input pairs, direct dense remainders modulo \(\Phi_N\) agreed with weighted-list comparison across 53,352 individual automorphisms; 434 pairs involved more than one prime in \(P\). The small-group lattice test also agreed with direct coset-tuple comparison, including the incompatible cycle above. These tests are separate from the proof. This note is not externally refereed.
