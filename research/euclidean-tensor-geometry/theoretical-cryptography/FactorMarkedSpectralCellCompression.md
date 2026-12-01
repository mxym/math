# White-box cell compression for marked spectral weights, and a syntax obstruction

We continue the [cospectral expander walk reduction](FactorCospectralExpanderWalk.md), not a new black-box indistinguishability example. Its full explicit input exposes the forced-Hadamard clock format and its programmed diagonal signs in a classical neighbor generator. In the odd sheet sector at a fixed layer, the marked statistic is \(b=\langle j,T_M(H)j\rangle\) for \(H=(W+W^\top)/2\), with \(W\) a real orthogonal clock shift. The constant source decision gap is \(|b|\ge1/(3\sqrt2)\). An unscaled ordinary transition probability is not used to estimate \(b\).

Here is a concrete positive white-box mechanism: given suitable cell vectors, the generator itself supplies two compressed matrices sufficient to **deterministically certify** the physical error in the marked response. A polynomial-dimensional cell subspace meeting that certificate always exists if cells may depend arbitrarily on true amplitudes. But a natural syntax allowing arbitrary affine cells **and quadratic signs** requires exponentially many in an explicit constant-gap native family. The distinction is between size in coordinates and an effectively constructible, aggregatable representation.

## 1. A readout-specific Chebyshev leakage criterion

Let \(P\) be any orthogonal projector whose range contains the marked start \(j\). Use its specified orthonormal basis and matrices
\[
       B=PHP|_{\mathrm{ran}P},\qquad C=PH^2P|_{\mathrm{ran}P},
       \qquad L=C-B^2\succeq0.
\]
The compressed \(B\) is a real symmetric contraction. Form \(\hat v_k=T_k(B)j\) in the compressed coordinates and \(r_k=(I-P)H\hat v_k\) in the original space. Although the large vectors \(r_k\) are never evaluated, their norm squares are exactly \(\hat v_k^\top L\hat v_k\). Both \(C\) and \(B\) are necessary; checking only the compressed recurrence treats escaped mass as zero without testing it.

With \(v_\ell=T_\ell(H)j\), the error \(e_\ell=v_\ell-\hat v_\ell\) starts at \(e_0=0,e_1=r_0\), and follows \(e_{\ell+1}=2He_\ell-e_{\ell-1}+2r_\ell\). Write \(U_\ell\) for Chebyshev polynomials of the second kind. Since \(\|U_\ell(H)\|\le\ell+1\), the recurrence gives
\[
    \|v_\ell-\hat v_\ell\|
    \le E_\ell
    :=\ell\|r_0\|+2\sum_{k=1}^{\ell-1}(\ell-k)\|r_k\| ,
    \qquad E_\ell\le E_M\quad(\ell\le M).
\]
Indeed the exact error solution is \(U_{\ell-1}(H)r_0+2\sum_{k=1}^{\ell-1}U_{\ell-1-k}(H)r_k\). No a priori small uniform commutator or operator norm error on all input states is required. Whenever the two compressed matrices give a certified \(E_M<1/10\), \(\langle j,\hat v_M\rangle\) certifies the actual sign, with room below \(1/(3\sqrt2)\).

## 2. Computing both matrices from the full signed neighbor program

Use normalized cell vectors, with disjoint nonempty supports within each time slice and a singleton for \(j\). Each geometric cell is a binary affine set \(A_s\) of addresses, and its vector there is \(|A_s|^{-1/2}(-1)^{q_s(x)}\) for an explicitly given degree-at-most-two Boolean polynomial in affine coordinates. Different cells need not cover the whole graph. Check the syntactic descriptions and disjointness by binary elimination. Restrict cells to the active clock region; the parity lift and its external expansion do not enter the fixed-layer odd computation.

The source format of the graph reduction gives, at each clock site, one known mixing bit and a known phase of degree at most three. A clock step forward or backward thus overwrites one selected bit by a free Boolean bit, with a sign polynomial of degree at most three in old and new coordinates. This is a promise on the given programmable-clock encoding, not an assertion that an arbitrary succinct neighbor circuit can be decoded into such a format. For paths of length one or two, fix the clock directions. The endpoint affine constraints and overwrites give a binary affine system in the initial and branch bits. Eliminate it; the remaining phase is a boolean polynomial of degree at most three, including the two endpoint signs and both edge signs if applicable. Sum its signed bias as an expectation over the uniform free bits.

The coefficients of these biases are not exponentially big, despite exponential cell cardinalities. For a length-\(a\) term (\(a\le2\)), the number of participating directed paths is at most \(4^a\min(|A_s|,|A_t|)\), using both the in- and out-degree bounds. Each path has magnitude \((2\sqrt2)^{-a}\) before cell normalization. Thus one bias's prefactor has magnitude at most \((\sqrt2)^a\), and there are constantly many clock direction sequences. At inverse-polynomial additive accuracy the signed bias of any fixed-degree Boolean polynomial is computable in deterministic polynomial time by enumerating the seeds of [Viola's generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf). The seed length is \(O(\log(n/\eta))\) at degree three. The size of the affine systems and degree-three coefficient arrays is polynomial in the actual gate/neighbor-program input. Numeric coefficients involving the cell sizes have logarithmic-size exponents, and their bounded products can be rounded to dyadics with certified polynomial bit cost. This constructs \(B\) from length one and \(C\) from length two, not by evaluating unknown individual state amplitudes or unknown marked moments.

Here is one stable implementation of the remaining arithmetic. If the dimension is \(K\) and matrix entries are known within \(s\), symmetrize the estimate and divide the approximation to \(B\) by \(1+Ks\); this gives a contraction within \(2Ks\) of \(B\). The difference of the two Chebyshev recurrences gives an \(O(Ks\,k^2)\) error in each unit-start vector through degree \(k\), using the same second-kind bound. The approximate leakage matrix obtained by subtracting the squared approximate \(B\) from the approximate \(C\) has error \(O(Ks)\); thus leakage norm squares are known within \(O(Ks M^2)\). Clip only when making the upper/lower interval, and take interval square roots. Polynomially small \(s\), for example a sufficiently small constant times \(1/(K M^6)\), suffices for a fixed small additive uncertainty in \(E_M\). Compute by polynomial bit arithmetic, or use rational recurrences with polynomially many accumulated denominator bits. Accept a chart only when the computed strict upper bound has the desired margin. The certificate can therefore be both sound and complete for charts with, for example, \(E_M\le1/20\), at polynomial cost in their explicit size and in the graph description.

Consequently a deterministic procedure finding polynomial-size passing charts in this syntax for every promised reduction would solve the complete sign problem. Supplying a chart is not the same as finding one, and this sufficient leakage test is not asserted necessary for an arbitrary exact scalar identity.

## 3. Polynomial cell count always suffices without a syntax requirement

There is a nonuniform size fact specific to the marked response, independent of the gate tape. Gauge the clock as before, and decompose the data-start vector into the positive and negative holonomy eigenspaces. At each time slice there are at most two corresponding orthonormal vectors obtained by forward propagation of these normalized components. Omit a zero component if any (the explicit source dummy in the reduction actually keeps both weights away from zero). These vectors in all time slices span a \(W,W^\top\)-invariant subspace \(\mathcal K\) containing \(j\). Thus the relevant subspace has at most two dimensions *per slice*, even when the vectors themselves are dense.

At one slice, group address labels by the pair of approximate amplitude values in those two true vectors. This needs only polynomially many bins. For a unit vector of dimension \(D\), set coordinates of magnitude less than \(\nu/(4\sqrt D)\) to zero, and quantize each sign of the remaining coordinates in multiplicative bins of ratio \(1+\nu/4\). There are \(O((1+\log D+\log(1/\nu))/\nu)\) bins including signs, and the Euclidean vector error is at most \(\nu\) (small coordinates have total Euclidean error at most \(\nu/4\); other errors are relative). Use common refinement across the two vector binnings, split \(j\) out, and let \(P\) be the span of ordinary constant cell indicators, normalized on each nonempty cell. The orthogonal projection is at least as accurate as the chosen rounded values. Hence \(\|(I-P)|_{\mathcal K}\|\le a=\sqrt2\,\nu\), with the same estimate across the orthogonal time slices. The number of cells is polynomial in \(M,\log D,1/\nu\).

To see that this meets the actual leakage test, write \(B=PHP\) extended by zero on the complement. On \(\mathcal K\), \(\|(H-B)x\|\le2a\|x\|\) because \(H\mathcal K\subseteq\mathcal K\). Subtract the two Chebyshev recurrences, now expanding errors under \(B\) with forcing from the true sequence \(v_k\in\mathcal K\), to obtain \(\|v_k-\hat v_k\|\le2ak^2\). It follows that \(\|r_k\|\le a(1+2k^2)\) and \(E_M\le6aM^4\). Choose \(\nu=O(1/M^4)\) with a sufficiently small explicit constant. This proves a passing chart of polynomial *cardinality* for every word. The construction by binning uses the unknown true amplitudes. Its cells may have no short Boolean descriptions, let alone the tractable intersection and sign-summation syntax of section 2. This is not polynomial advice depending just on length and is not an algorithm.

## 4. Exponential obstruction for the checkable affine/quadratic chart syntax

We give an actual signed clock prefix for which any affine/quadratic chart passing even the **marked** leakage test requires exponential size. This is a restriction on the representation, not on classical computation of the example.

On \(3h\) designated data bits, prepare plus states and apply disjoint \(\mathrm{CCZ}\)'s on triples (compile each by \(H\), Toffoli, \(H\) in the source alphabet). At this prefix the data amplitudes on an affine subspace \(S_0\) are flat with signs
\[
             (-1)^{f(x)},\qquad
             f=\sum_{i=1}^{h}x_i y_i z_i .
\]
Any unused ancillas are zero, and the accompanying independent dummy in the programmable schedule is zero or plus; this only adds fixed or free affine coordinates. After that prefix apply \(H\) on the first bit of each triple and use reversible OR of those bits into a fresh flag. For each triple the probability of one is \(1/4\) (the controlled sign is flipped precisely when the other two bits are one), independently, so the source acceptance is \(1-(3/4)^h\ge2/3\) for \(h\ge4\). Complementing the flag gives the opposite promise. The phase bank participates in the physical outcome: without it the corresponding OR is zero. No measured/conditioned ancilla is involved. Use either source in the forced schedule, reflected clock and expander reduction. The checkpoint is some physical clock index \(t\) with \(0<t<M/2\), between complete source gadgets. Write \(\psi\) for that actual forward slice vector.

For any normalized affine cell vector \(\chi\) with quadratic signs, restrict its support to its intersection with \(S_0\); the restriction's norm is at most one. It suffices to bound the overlap with each such vector normalized on an affine subset of \(S_0\). If its codimension there is \(c\), the trivial overlap bound is \(2^{-c/2}\). A second bound is \(2^{c/2}\|(-1)^f\|_{U^3}\): extend its quadratic sign to the whole affine domain, expand the subset indicator as the normalized character sum of its dual equations, and use the three Cauchy--Schwarz bound for correlation with every quadratic phase. The latter inequality follows by repeated additive differencing; the third difference of a quadratic vanishes. Here \(U^3\) is the uniform additive-cube norm, with eighth power the expectation of the third multiplicative derivative. Its norm multiplies on independent coordinate blocks. For one triple the third derivative is the determinant of three independent uniform \(\mathbb F_2^3\) directions. The probability of determinant one is \((7\cdot6\cdot4)/8^3=21/64\), so
\[
        \|(-1)^f\|_{U^3}=(11/32)^{h/8}.
\]
Taking the smaller of the two overlap bounds gives
\[
            |\langle\chi,\psi\rangle|^2\le(11/32)^{h/8}.
\]
Extra fixed or free coordinates do not alter the cube calculation. The bound holds for every cell independently of the white-box algorithm used to choose its affine equations and quadratic signs.

The actual marked Chebyshev vector at degree \(t\) is \((W^t+W^{-t})j/2\). Its forward and backward clock slices are distinct, and its component at slice \(t\) is exactly \(\psi/2\). A chart certifying \(E_M\le1/10\) must approximate this intermediate vector within \(1/10\) since \(E_t\le E_M\) and \(\hat v_t\) lies in its range. Thus its cells there must capture at least \(1-(1/5)^2=24/25\) of \(\psi\)'s squared norm. They are orthogonal by disjoint support, so the number of cells required is at least
\[
            (24/25)(32/11)^{h/8}.
\]
This obstruction applies even when the target is only the single promised marked number and the certificate is along its actual compressed Krylov vector. It does not say the marked number cannot be easy for this word by other identities, nor does it rule out non-orthogonal charts, other cell syntaxes, or a compiler computing just the scalar without certifying each recurrence iterate.

## 5. Remaining gap

The complete neighbor generator gives enough bounded-degree information to verify the compressed matrices and sound marked error for one precise syntax. The full family admits polynomial coordinate cell count but not polynomial count in that syntax. A general deterministic method would need a different efficiently aggregatable representation or a marked-only calculation avoiding this particular signed Krylov-vector approximation. No assumption of the necessary representation is built into the PromiseBQP source, and no class separation or equality is concluded.
