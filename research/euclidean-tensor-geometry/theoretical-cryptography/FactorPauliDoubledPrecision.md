# Additive versus relative precision on doubled matching flip graphs

Consider Pauli rotations \(R_P(t)=(I+itP)/\sqrt{1+t^2}\) with two flip positions and at most three nonidentity Pauli letters. Every gate uses the single tangent magnitude \(1/2\) (equivalently all tangents can be \(+1/2\) with signed Paulis). The following restrictions hold throughout: the flip multigraph is a matching with exactly two edges on each nonisolated pair, and the ordered circuit consists of three consecutive groups, each internally commuting. A commuting group can have many overlapping *diagonal* supports and is not asserted to be one depth layer of disjoint gates.

**Result.** On this class, exact all-zero return amplitudes are \(\#\mathsf P\)-hard under a polynomial-time one-query reduction (the amplitude is rational on the subclass used below). Approximating this amplitude with relative error \(1/4\) is \(\mathsf{NP}\)-hard on a subclass of positive real amplitudes. In contrast, the [deterministic additive scheme](FactorPauliDoubleEdges.md) applies uniformly to this class with time polynomial in input length and inverse absolute precision. The separation between the two guarantees does not rely on differing fixed angle sets or adding a third flip occurrence. This is not a claim of a uniform lower bound on the positive amplitudes.

## 1. A three-group implementation of positive interaction weights

Allocate \(n\) source pairs indexed by bits \(x_i\), and one pair per latent bit \(y_j\). Each vertex is private to its pair. Write \(X_{x_i}\) or \(X_{y_j}\) for the product of \(X\)'s on that pair, and \(Z_i\) for \(Z\) on just the first vertex of source pair \(i\). The \(j\)-th latent has a control set \(S_j\subseteq\{1,\ldots,n\}\) of size at most two and a parity offset \(b_j\in\{0,1\}\). Use the following groups:
 
1. \(R_{X_{x_i}}(1/2)\) for all source pairs.
2. On each latent pair, two rotations about \(X_{y_j}\) times at most one \(Z_i\) each, using the two possible distinct control labels once each, and identities in the missing positions. Use tangents \(1/2\) and \(-(-1)^{b_j}/2\).
3. \(R_{X_{x_i}}(-1/2)\) for all source pairs.
 
The middle group commutes, because all its \(X\) positions are latent and all its \(Z\) positions are source. The other groups separately consist of disjoint gates. The all-zero requirement forces the two selectors on any pair to be equal. In the middle group each selected source bit occupies its \(|11\rangle\) state, so the two selected latent rotations produce sign \((-1)^{y_j(b_j+\sum_{i\in S_j}x_i)}\), and otherwise no phase. The positive weights including all rotation normalizations are independent source and latent bits, each with \(\Pr(1)=(1/2)^2/(1+(1/2)^2)=1/5\). For instance the selected pair coefficient is \(i^2 t_1t_2\) divided by its common positive normalization, and the negative tangent in one pulse absorbs the intrinsic \(i^2\) when \(b_j=0\).

Summing each latent bit gives the exact positive rational amplitude
\[
 A=5^{-n}\sum_{x\in\{0,1\}^n}4^{n-|x|}\lambda^{\sum_j (b_j+\sum_{i\in S_j}x_i\bmod2)},
 \qquad \lambda=\frac35 .
\tag{1}
\]
The modular expression in each summand's exponent is a bit, and the outer sum in the exponent is an ordinary integer sum. Repeated control sets use separate latent pairs and never increase any vertex's flip degree. Each gate has at most one external \(Z\). If there are \(K\) latent bits, \(D=5^{n+K}\) is a known positive denominator, and the rational amplitude has polynomial bit length. It is computable with one \(\#\mathsf P\) query on this parameterized family: \((D-DA)/2\) counts choices of one of five labels per source and latent bit for which the signed phase is negative (one label means bit 1, four mean bit 0). Nondeterministic binary branches may reject labels outside the first five.

## 2. Exact complexity with a single query

Let \(G\) be a simple graph with \(n\) vertices and \(m\) edges. For a subset \(S\) let \(D_G(S)\) be its sum of original vertex degrees, and \(C_G(S)\) its cut size. If \(S\) has no internal edge, \(D_G(S)=C_G(S)\); in general \(D_G(S)-C_G(S)=2|E(S)|\). We encode the full nonnegative integer distribution of these two statistics in one value of (1).

Choose \(L=2n+1\), \(j=(n+1)(m+1)L\), \(k=(n+1)L\). For each vertex \(i\), attach \(j\deg_G(i)+L\) independent latents with singleton control \(i\) and offset zero. For each edge \(ii'\), attach \(k\) independent latents with control set \(\{i,i'\}\) and offset zero. Then for \(S=\{i:x_i=1\}\), the exponent in (1) is
\[
 L\big((n+1)((m+1)D_G(S)+C_G(S))+|S|\big).
\]
Put \(M=(n+1)((m+1)2m+m)+n\). Let \(a_s\) be the sum of the integer weights \(4^{n-|S|}\) over subsets with scaled exponent \(s=(n+1)((m+1)D_G(S)+C_G(S))+|S|\). There are \(K=LM\) latents, of polynomial size. From a single exact query form the integer
\[
 N=5^{n+LM}A=\sum_{s=0}^M a_s\,3^{Ls}5^{L(M-s)} .
\]
Recover \(a_0,a_1,\ldots,a_M\) successively: after removing the earlier terms and their common power of \(3^L\), reduce the result modulo \(3^L\), and multiply by the inverse of \(5^{L(M-s)}\) modulo \(3^L\). The residue in \([0,3^L)\) gives \(a_s\) exactly, since \(0\le a_s\le 5^n<3^L\). Subtract its contribution and divide by \(3^L\) to proceed. All integers involved have polynomial bit length. First divide \(s\) by \(n+1\) to recover \(|S|\) as the remainder. Divide the quotient by \(m+1\) to recover \(D_G(S)\) and \(C_G(S)\) as quotient and remainder. Divide each \(a_s\) by \(4^{n-|S|}\) to obtain the corresponding unweighted count. Summing those with \(D_G(S)=C_G(S)\) gives the number of independent sets. The latter is \(\#\mathsf P\)-hard already for bipartite graphs by complementing the vertex covers counted in [Provan and Ball](https://doi.org/10.1137/0212053). This proves the claimed single-query hardness, as distinct from a requirement to interpolate at a polynomial list of different angle settings.

## 3. Fixed relative error on positive amplitudes

Take the same graph \(G\), now using \(T=8(n+1)\) independent latent pairs per graph edge with that edge's two controls and offset one. There are no singleton latents. Equation (1) is
\[
 A=5^{-n}\sum_{S\subseteq V(G)}4^{n-|S|}\lambda^{T(m-C_G(S))} > 0 .
\]
Write \(q=m-\max_S C_G(S)\). There is a summand with exponent \(Tq\), and none with smaller exponent. Hence \(5^{-n}\lambda^{Tq}\le A\le\lambda^{Tq}\). A relative-error-\(1/4\) approximation, taking its real part if necessary, lies in the interval
\[
 I_q=\big[(3/4)\,5^{-n}\lambda^{Tq},\ (5/4)\lambda^{Tq}\big].
\]
These intervals are strictly disjoint: the right end of \(I_{q+1}\) is less than the left end of \(I_q\) since \((5/3)5^n\lambda^T<1\), using \((3/5)^8<1/5\). Their endpoints are exactly representable rationals with polynomial bit length. Thus an oracle for that fixed relative guarantee determines the maximum cut by comparing against the polynomial list of intervals. Simple MaxCut is NP-complete by [Garey, Johnson and Stockmeyer](https://doi.org/10.1016/0304-3975%2876%2990059-1). The reduction also implies \(\mathsf{NP}\subseteq\mathsf{BPP}\) if a polynomial-time randomized algorithm achieves the stipulated success probability exceeding \(1/2\) by a fixed margin. No claim that \(\mathsf{NP}\not\subseteq\mathsf{BPP}\) is needed.

## 4. Relation to classical partition functions

The underlying classical mechanism is an Ising cut sum. The use of an antiferromagnetic cut sum to show relative hardness is standard, as in [Jerrum and Sinclair](https://www.math.cmu.edu/users/af1p/Teaching/MCC17/Papers/JSIsing.pdf); general relations between spin partition functions and circuit overlaps also precede this note ([Van den Nest et al.](https://arxiv.org/abs/0805.1214)). The point here is the explicit realization under the same fixed Pauli weights, fixed tangents, and **two** flip occurrences per vertex where polynomial-in-inverse-additive-precision estimation is known. The exact reduction uses a single rational amplitude and the relative reduction positive amplitudes that may be exponentially small. Neither gives hardness for constant or inverse-polynomial absolute error, nor does either settle \(\mathsf P=\mathsf{BQP}\).

Run [verify_factor_pauli_doubled_precision.py](verify_factor_pauli_doubled_precision.py) in normal Python 3 to check the signed circuit encoding, single-value coefficient extraction, and relative interval decoding on finite inputs.
