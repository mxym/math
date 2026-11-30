# Pfaffian footprints give sharp rank screening after dense quartic shifts

**Results.** In the random-principal-rank bound, an alternating
matrix whose leading edge terms are \(A_{ij}y_i y_j\) may have
arbitrary affine perturbations, including affine terms in
**unrelated** activation bits. Its rank still stochastically
dominates that of an ordinary randomly sampled principal
submatrix of \(A\). This is sharp and extends to disjoint
monomial activations of unequal sizes. It improves the
physical rank screen after a quadratic Gauss gauge, permitting
dense affine shifts in **both** sets of data variables and
arbitrary cubic lower corrections with no pure \(z\)-cubics.
The result is a sufficient structured contraction rule, not
a compiler for general BQP.

## 1. A sharp footprint theorem for rank tails

Let \(y\in\mathbb F_2^m\) be uniform and let \(A\) be a fixed
\(n\times n\) binary alternating matrix. Choose nonempty
pairwise disjoint coordinate sets \(H_i\subseteq[m]\),
\(i\in[n]\). Put \(m_i(y)=\prod_{a\in H_i} y_a\).
Assign each coordinate in \(H_i\) positive rational
weight \(1/|H_i|\), and assign any positive weights
to unused activation coordinates; weighted degree means
the sum of weights on a reduced, square-free monomial.
Let \(P(y)\) be an alternating matrix with off-diagonal entries
\[
            P_{ij}(y)=A_{ij}m_i(y)m_j(y)+b_{ij}(y),                 \tag{1}
\]
where every monomial of \(b_{ij}\) has weight strictly below
two. The \(b_{ij}\)'s may involve any activation coordinates;
are symmetric across \(i,j\), and need not factor.
Set \(S(y)=\{i:m_i(y)=1\}\). Then
\[
              \operatorname{rank}P(y)
                          \ \succeq\ \operatorname{rank} A[S(y),S(y)] .
                                                                    \tag{2}
\]
The RHS has independent sampling probabilities \(2^{-|H_i|}\).
This is a distributional comparison, not a pointwise one.
With all \(b_{ij}=0\), equality in distribution is immediate.

**Proof.** Fix an integer \(j\ge1\) and let
\(E_j=\{y:\operatorname{rank}P(y)\ge2j\}\).
For any \(I\subseteq[n]\) with \(|I|=2j\) and \(A[I,I]\)
nonsingular, the Boolean Pfaffian \(h_I(y)=\operatorname{pf}P[I,I](y)\)
has the one top-weight monomial
\(\prod_{i\in I}m_i(y)\), with coefficient one. To see this,
expand over matchings. The term choosing every leading
factor is the same product on all edge matchings; its
coefficient is \(\operatorname{pf}A[I,I]=1\).
Any term using a lower factor has weight \(<2j\), and
reducing repeated bits by \(y_a^2=y_a\) cannot increase
weight. Pointwise \(h_I(y)=1\) implies \(y\in E_j\).

For each subset \(T\subseteq[m]\), define \(S_T=\{i:H_i\subseteq T\}\).
If \(\operatorname{rank}A[S_T,S_T]\ge2j\), select a
nonsingular principal subset \(I\subseteq S_T\) of size \(2j\).
It exists by alternating pair pivots. Let \(U=\bigcup_{i\in I}H_i\).
Multiply \(h_I\) by \(\prod_{a\in T\setminus U}y_a\).
The resulting Boolean function is zero outside \(E_j\),
and it has exactly one top-weight monomial, namely
\(\prod_{a\in T} y_a\). These functions are linearly
independent: in any nonzero linear combination take a
largest-weight leading monomial among the selected functions.
It cannot be cancelled by another top monomial or a lower
weight term. This uses the square-free monomials as a basis
of Boolean functions, not a formal polynomial identity
over larger fields.

The space of functions zero outside \(E_j\) has dimension
\(|E_j|\), with the point indicators as a basis. Therefore
\(|E_j|\) is at least the number of subsets \(T\subseteq[m]\)
with \(\operatorname{rank} A[S_T,S_T]\ge2j\). Dividing by
\(2^m\) proves every tail inequality of (2); the ranks are
even, so these are all relevant thresholds. ∎

As an extension, if the individual raw \(y_a\)'s are
independently biased with \(\Pr(y_a=1)=p_a\), then (2)
holds with a reference sample whose selection probabilities
are \(\prod_{a\in H_i}\min(p_a,1-p_a)\) (not generally
\(\prod p_a\)). Represent each raw bit as a mixture of
a fair bit of mass \(2\min(p_a,1-p_a)\) and its more likely
fixed value. Condition on the free sites and restrict \(P\)
to activation blocks whose every bit remains free. This only
lowers rank; (1) still holds on those blocks because fixing
a variable cannot raise weight. Apply the uniform result to
the free sites and average. A reference block survives
when each of its raw bits was declared free and then one;
these events are independent across blocks with the stated
probabilities. The unbiased case recovers the sharp
comparison.

## 2. Consequence for physical signed phase contractions

Let \(z\in\mathbb F_2^n\), the raw activation bits \(y\), and
spectator bits \(w\) be independent uniform words. Under the
matching coordinate order write
\[
 \begin{split}
 u(y,z,w)&=D_m(y)z+M z+\ell(y,w),\qquad
                 D_m(y)=\operatorname{diag}(m_i(y)),\\
 F(y,z,w)&=q(u(y,z,w))+R(y,z,w),
 \end{split}
\]
where \(q\) is a Boolean quadratic with polar \(A\) and
\(M\) is any fixed binary matrix. The shift \(\ell\)
does not depend on \(z\). Assume \(R\) has \(z\)-degree at
most two; for each fixed \(w\), each of its \(zz\) polar
entries has weighted \(y\)-degree strictly below two.
These conditions are checkable on the given ANF support.
If the blocks are singletons, **any Boolean cubic**
\(R\) with no monomial on three \(z\)'s meets this condition:
a term \(z_i z_j y_a\) may use any \(a\).

On conditioning \(y,w\), the \(z\)-polar of \(F\) is
\[
  (D_m(y)+M)^{\mathsf T} A (D_m(y)+M)+B_R(y,w).
\]
Its leading terms are \(A_{ij}m_i(y)m_j(y)\).
The cross terms with \(M\) are linear in one of the
\(m_i\)'s and so have weight at most one. The remaining
terms satisfy (1), even when the corrections depend
on unrelated bits. A normalized quadratic Gauss sum
has magnitude zero or \(2^{-\operatorname{rank}/2}\).
Combining (2) with the
[sharp Bernoulli principal-rank domination](FactorQuarticPrincipalRank.md)
therefore gives the physical screen, for
\(k=\frac12\operatorname{rank}A\) and \(p_*=\min_i2^{-|H_i|}\),
\[
  \left|\Gamma'\mathbb E_{y,z,w}(-1)^F\right|
        \le |\Gamma'|\, \bigl(1-p_*^2/2\bigr)^k .                 \tag{3}
\]
The estimate is uniform over every fixed spectator word before
its outer average. At singleton blocks it is
\(|\Gamma'|(7/8)^k\), replacing the earlier \(31/32\) screen
for a constant \(zz\) perturbation, while allowing all the
lower terms above. This constant cannot be improved
uniformly: \(M=0,\ell=0,R=0\), and \(q\) a matching
quadratic with no linear terms give equality (each
independent four-bit product contributes \(7/8\)).
For common larger block size the corresponding matching
example has one factor \(1-p_*^2/2\) per edge and also
attains the bound.

Equation (3) is useful even with an exponentially large
physical prefactor when the actual comparison shows its
product with the rank decay is below the desired error.
It requires no evaluation of an exponentially small raw
bias and returns zero only when that **physical** interval
is certified.

For singleton blocks, affine \(\ell\), and quadratic \(R\),
there is an exact complementary low-rank branch, now for
arbitrary \(M\). The Walsh expansion of \((-1)^q\)
has \(2^{2k}\) terms of magnitude \(2^{-k}\)
on a computable affine support. For each supported
frequency \(s\), the sign \(R+s\cdot u\) is quadratic
on **all** raw bits. Compute its signed dyadic Gauss sum
exactly, then take the weighted sum with the Walsh
signs as in the prior note. Running time
\(2^{2k}\operatorname{poly}(\text{input size})\) does not
depend on the numerical value of \(\Gamma'\), apart from
the bits to describe/multiply it. In particular low rank
\(O(\log(\text{input size}))\) is easy even at large
normalization; sufficiently high rank may instead be
screened by (3).

For fixed bounded degrees of \(\ell,R\) and fixed bounded
block sizes, the summands after Walsh expansion may be
higher-degree signs. At low rank one may use the known
[Viola generator](https://www.cs.columbia.edu/~viola/papers/d.pdf)
to approximate them as well: take sign error
\(\epsilon/(2G2^k)\) for a rational upper bound
\(G\ge|\Gamma'|\), since the total absolute Fourier
coefficient weight is \(2^k\). At \(k=O(\log(G/\epsilon))\)
this has polynomial running time in the written instance
and \(G/\epsilon\). A direct fixed-degree PRG also gives a
polynomial additive estimate when that numerical scale
is polynomial; that part is not an improvement on
ordinary pseudorandomness. The additions are the sharp
physical large-rank screen and exact complementary
branch where the summands are genuinely quadratic.
No efficient generic approximation is claimed in the
missing normalization/rank regimes.

## 3. A dense shift case with a true readout gap

For singleton activation blocks and affine \(\ell\),
\(u=y\odot z+Mz+Ly+Nw+b\) has degree two; if \(R\) is
cubic, the coherent bent correction from the
[prior normalization construction](FactorQuarticPrincipalRank.md)
therefore still applies. Extend \(q\) by pairing its radical,
apply the dual-bent workspace transform on
\(Q(x)+x\cdot u'\), and coherently cancel
\(q^+(t)+B_{q^+}(t,u')\) on every Fourier coordinate.
This resets the workspace exactly and leaves \(q(u)\)
on the data. The physical one-bit readout uses a plus
control and constant-arity controlled phases, as before.
Its cubic signed representation has the true factor
\(2^{h/2}\), which reduces to \(\Gamma'=1\) without
postselection. The presence of a dense \(M\) does not
change that accounting.

For a concrete positive bias let \(n=2s\) where \(s\)
is odd, and divide the product coordinates into
two groups \(A_0,B_0\) of size \(s\). Use
\(q(u)= (\sum_{i\in A_0}u_i)(\sum_{j\in B_0}u_j)\),
of rank two, with \(R=0\), and set each row of both
\(L\) and \(M\) to the parity of the opposite group of
its own input. Thus both \(Ly\) and \(Mz\) are
genuinely present and are dense. The two parity
arguments become
\[
  \sum_{i\in A_0}y_i z_i+\sum_{j\in B_0}(y_j+z_j),\qquad
  \sum_{j\in B_0}y_j z_j+\sum_{i\in A_0}(y_i+z_i).
\]
Each individual sign averages to zero due to the
opposite group. Their joint sign averages to \(2^{-n}\):
each independent pair gives
\(\mathbb E_{y_i,z_i}(-1)^{y_i z_i+y_i+z_i}=-1/2\),
and \(n\) is even. Expanding the sign of the product
of the arguments gives the physical bias
\((1-2^{-n})/2>1/3\). A known global sign change
gives the other promised sign. The raw cubic average
is exponentially small because the bent workspace has
\(h=2n-2\). This is a stress case for the actual
normalization, not a rank guarantee for a general circuit.

## Checks and prior scope

Run `python3 verify_factor_pfaffian_rank_footprints.py` in the full
research checkout, without -O. The exact checker exhausts
32,768 three-site alternating polynomial matrices with
arbitrary global affine perturbations; compares complete
rank tails on 72 uneven weighted-block fixtures; and
reconstructs the polar from Boolean truth derivatives in
small dense signed-phase examples. In total 84 phases
compare the signed Walsh decomposition against direct
summation (including global cubic lower corrections),
and five dense dual-shift constant-gap fixtures match
the exact formula, with two coherent gauge replays.

The Boolean leading-monomial technique is the
[finite-grid footprint method](https://arxiv.org/abs/1706.02114);
see also [the Alon--Füredi family of bounds](https://cage.ugent.be/geometry/Files/421/AlonFuredi.pdf).
For induced rank moments compare the
[bivariate interlace polynomial](https://arxiv.org/abs/math/0209054).
The result here is the rank-tail comparison from
the family of principal Pfaffian footprints, and its
specific physically normalized consequences. Neither
the footprint method itself, Fourier Gauss evaluation,
nor fixed-degree PRGs are asserted as new.
