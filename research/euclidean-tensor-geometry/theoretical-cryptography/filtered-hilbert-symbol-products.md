# Filtered products of local Hilbert symbols without a prime decomposition

Let $N,M_1,\ldots,M_t$ be positive binary integers, let $a,b\in\mathbb Q^\times$ be explicitly supplied, and let $B:\{0,1\}^t\to\{0,1\}$ be an explicit Boolean circuit. For each finite prime $p$, let $(a,b)_p\in\{1,-1\}$ denote the quadratic Hilbert symbol over $\mathbb Q_p$. The selected primes need not be known. Consider the one-bit aggregate
$$
H_{N,B}(a,b)=
\prod_{\substack{p\mid N\\
 B(v_p(M_1)\bmod2,\ldots,v_p(M_t)\bmod2)=1}} (a,b)_p.
$$

**Theorem.** This product is deterministically computable in polynomial bit complexity from the displayed data, with no prime decomposition required. The odd-prime part reduces to a single Jacobi symbol with an explicitly constructed denominator dividing the odd part of $N$; the dyadic term, if selected, is computed separately. The result holds with repeated prime factors of any of the input integers. In particular it computes the unfiltered product by taking $B$ constant one. It also computes the same filtered product of local Hasse invariants of any explicitly supplied nonsingular rational quadratic form. In a setting with only $N$ as input, the other displayed data must themselves be constructed from $N$; the theorem concerns evaluating the aggregate, not finding such parameters.

## 1. A single block

Multiplying a Hilbert argument by a rational square does not change the symbol. Thus a rational $a=A/D$ with $D>0$ may be replaced by the signed integer $AD$, and likewise for $b$. Denote the resulting integers again by $a,b$. Remove factors of two from all the positive magnitudes and take one pairwise-coprime basis $d_1,\ldots,d_s>1$ for the odd parts of $N,M_1,\ldots,M_t,|a|,|b|$. This means that each of those particular integers is a product of powers of the $d_j$. The $d_j$ may themselves be composite powers. In the argument below, $p$ is used only to prove the formula; the computation does not enumerate it.

Fix an odd block $d=d_j$. Write $a=d^\alpha A_0$ and $b=d^\beta B_0$ with $\gcd(d,A_0B_0)=1$. For a prime $p\mid d$ let $e=v_p(d)$ and $u=d/p^e$. The odd local Hilbert formula gives
$$
(a,b)_p
=\left(\frac{-1}{p}\right)^{e^2\alpha\beta}
 \left(\frac{u^\alpha A_0}{p}\right)^{e\beta}
 \left(\frac{u^\beta B_0}{p}\right)^{e\alpha}
=\left(\frac{(-1)^{\alpha\beta}A_0^\beta B_0^\alpha}{p}\right)^e.
$$
The occurrences of $u$ cancel because the combined exponent is even, and $e^2\equiv e\bmod 2$. In particular every even-$e$ prime contributes $+1$, independently of the mask.

The primes in the block either all divide $N$ or all do not, as determined by the exponent of $d$ in the basis expression of $N$. If the block occurs in $N$, let $c_i$ be the exponent of $d$ in the basis expression of the odd part of $M_i$. For all odd $e$ the Boolean predicate has the same value $B(c_1\bmod2,\ldots,c_t\bmod2)$. Consequently, when this value is one, the whole block contributes the Jacobi symbol
$$
\left(\frac{(-1)^{\alpha\beta}A_0^\beta B_0^\alpha}{d}\right),
$$
whose built-in prime multiplicities are exactly the exponents $e$ needed. When it is zero the entire block contributes one. This does not require a squarefree radical or a partition of the odd and even exponents inside $d$.

Take the product $D_0$ of the selected $d_j$ and combine the corresponding unit numerators modulo them by the Chinese remainder theorem. One Jacobi symbol modulo $D_0$ then gives the whole odd part by multiplicativity ($D_0=1$ is an empty product). For $2\mid N$ the mask is read by exact powers of two. If selected, the dyadic value uses the usual formula for $a=2^\alpha U$, $b=2^\beta V$ with $U,V$ odd:
$$
(a,b)_2=(-1)^{(U-1)(V-1)/4+\alpha(V^2-1)/8+\beta(U^2-1)/8}.
$$
It only needs the unit residues modulo eight and exponent parities.

## 2. Bit bounds and rational forms

A simple polynomial-time basis refinement suffices. Start with the distinct odd magnitudes exceeding one; maintain their exponent vectors in the decompositions of the explicit inputs. If two distinct current bases are $x,y$ with $g=\gcd(x,y)>1$, replace them by $g,x/g,y/g$, add the appropriate exponents, and merge equal bases, dropping ones. The product of all distinct current bases decreases by at least a factor of two at every such step. This bounds the number of steps by the total input bit length, and every exponent is bounded by the bit length of its corresponding input. All gcds, modular powers, the CRT, Jacobi evaluation by quadratic reciprocity, and evaluations of $B$ therefore have polynomial bit cost. This is an elementary version of standard [coprime basis refinement](https://cr.yp.to/lineartime/dcba-20040404.pdf), not a new algorithm for that subtask.

For a nonsingular rational quadratic form, diagonalize by rational congruence, getting entries $q_1,\ldots,q_n$. If an active diagonal pivot vanishes, a nonzero active off-diagonal entry yields a nonzero diagonal on the sum of its two basis vectors. This gives rational Schur-complement elimination with only coordinate swaps and elementary integer shears before pivoting. For a bit bound, clear input denominators first. The product of at most $n$ shears and any coordinate swaps has entries bounded by $2^n$; at each stage Schur-complement entries are ratios of minors of the resulting integral congruence. Hadamard's bound gives polynomial sizes of these minors and hence of the diagonal entries; rescaling by the original common denominator preserves that bound. Now the Hasse invariant at $p$ is $\prod_{i<j}(q_i,q_j)_p$. Interchanging the two finite products and applying the theorem to each pair gives the claimed aggregate.

## 3. The one-symbol compression boundary

The underlying mask property is constancy along odd multiples of a block exponent profile. A mask may also inspect which of its valuations are nonzero: zero/nonzero status is constant on all positive multiples of the profile. Conversely, suppose some valuation mask distinguishes $e_1(c_1,\ldots,c_t)$ and $e_2(c_1,\ldots,c_t)$ for positive odd $e_1,e_2$. In the **one-block, one-symbol model** take $d=p^{e_1}q^{e_2}$ for two distinct odd primes, $N=b=d$, and $M_i=d^{c_i}$. For a unit $a$ the two local values are exactly its two Legendre signs. Sign pairs $(+,+)$ and $(-,-)$ both occur for units by the Chinese remainder theorem, and both give the same full-block Jacobi symbol. But the mask selects exactly one of the two primes, so the two selected products differ. Thus the single block sign and the known exponent profile cannot, in general, determine a mask that varies along odd multiples. This does not claim impossibility for further arithmetic on the original integer inputs, a separately refined basis, or more than one symbol.

Even without filtering, an aggregate value $+1$ does not imply all its constituent local signs are $+1$. This theorem does not yield those signs individually, local square testing at every prime, or the set of ramified primes.

The local formulas are classical; see [Serre, Chapter III, §1, Theorem 1](https://doi.org/10.1007/978-1-4684-9884-4) and [Voight, Proposition 5.5, Corollary 5.6, and §6](https://arxiv.org/abs/1004.0994). Voight's Proposition 6.8 uses the relation with Jacobi symbols for coprime arguments and Proposition 8.1 concerns the distinct all-places splitting decision. The claim here is the block identity across common valuations, the explicit parity-filtered aggregate, and its limited one-symbol boundary.

A finite arithmetic check compared the block product with individual local formulas for 6,000 prescribed small prime profiles and mask tables. There were 2,191 cases including a selected dyadic factor and 4,487 cases with a negative rational argument.
