# Sharp biased quadratic decay by principal-rank survival

This supplements [constructive quadratic slicing](FactorJointCubicSlices.md). Its dyadic noise assumption can be replaced by **independent exact rational fault probabilities**, each either deterministic or in a fixed interval \([\delta,1-\delta]\), \(0<\delta\le1/2\). The same parameterized deterministic additive running-time bounds then follow without a generator for biased bits. In particular any fixed rational bias \(0<\eta<1\) in [the cubic mask target](FactorCubicFaultMasks.md) is covered under the described slicing promise. No assertion is made for circuits without that promise.

The method uses a sharp rank comparison for randomly selected coordinate submatrices, which also gives a direct algorithm for the noisy slice averages.

## 1. Rank survival in a fixed alternating form

Let \(A\) be an alternating matrix over a field, of rank \(R\). Choose each coordinate independently with its own inclusion probability at least \(q\); let \(J\) be the retained set. Then
\[
     \tfrac12\operatorname{rank}A[J,J]
           \quad\text{stochastically dominates}\quad
     \mathrm{Bin}(R/2,q^2).
\]
Here the randomness is in the indices of a **fixed** matrix, not in independent matrix entries.

Expose membership adaptively. On the current active alternating matrix choose any nonzero off-diagonal entry at \(i,j\). If \(i\) is absent, delete only \(i\), and do not expose \(j\). Otherwise expose \(j\); if it is absent, delete only \(j\) and remember that \(i\) is included. If both are included, eliminate the invertible alternating two-by-two block by its Schur complement. This last event is a success.

Each trial reduces current rank by at most two, so there are at least \(R/2\) trials. The currently active statuses are either known included or as-yet independent unexposed statuses. Every trial therefore has conditional success probability at least \(q^2\). By coupling each success indicator with an independent uniform seed at its conditional probability, the success tally in the first \(R/2\) trials dominates the displayed binomial. On the actual selected principal form, deleting absent coordinates has no effect and every successful Schur complement contributes rank exactly two. Taking the Schur complement and then restricting to the other retained coordinates agrees with first restricting to the retained coordinates, because the pivot coordinates are included. The alternating matrix is zero when trials stop. Thus the full success tally is exactly half the actual selected rank. The comparison is sharp for disjoint alternating two-by-two blocks and common inclusion probability \(q\).

## 2. Sharp biased phase bound and a deterministic estimator

Let \(Q(z)\) be quadratic over \(\mathbb F_2\), with alternating polarization matrix \(A\) of rank \(R\). Let \(Z_i\) be independent bits satisfying \(\delta\le \Pr(Z_i=1)\le1-\delta\). Then
\[
                    \big|\mathbb E(-1)^{Q(Z)}\big|
                      \le (1-2\delta^2)^{R/2}.                  \tag{1}
\]
Write each biased bit as an independent mixture of a fair bit and the more probable constant, with fair probability \(2\min(p_i,1-p_i)\). Conditional on which coordinates are fair and the other values, the alternating part on the fair coordinates is exactly \(A[J,J]\); linear and constant terms do not change its rank. The ordinary binary Gauss estimate bounds the conditional magnitude by \(2^{-\operatorname{rank}A[J,J]/2}\). Apply the stochastic comparison at \(q=2\delta\) and test it with the decreasing function \(y\mapsto2^{-y}\). Boundary choices \(Q=\sum_{j=1}^{R/2}z_{2j-1}z_{2j}\) and all \(p_i=\delta\) give exact equality in (1).

For a rational additive target \(\varepsilon\), if the bound in (1) is below \(\varepsilon\), output zero. Otherwise \(R=O_\delta(\log(1/\varepsilon))\). Pick a full-rank linear quotient \(B:\mathbb F_2^n\to\mathbb F_2^R\) with kernel \(\operatorname{rad} A\), and a right inverse \(S\). Setting \(Q_0(u)=Q(Su)\), the function \(Q(z)+Q_0(Bz)\) has zero alternating part and is affine linear, say \(\ell(z)\). This follows because polarization of \(Q\) factors through \(B\) in each argument; coefficients of \(\ell\) are recovered by basis evaluations.

Expand \((-1)^{Q_0(u)}\) on all \(2^R\) characters. For each summand substituted at \(u=Bz\), combine with \((-1)^{\ell(z)}\). Its expectation under the biased product distribution is the signed product of factors \(1-2p_i\) on its character support. All operations are exact rational arithmetic of polynomial bit length when \(R\) is in the enumerated range. Hence this yields a bit-polynomial algorithm in \(n,1/\varepsilon\) and the explicit probability bit lengths for fixed \(\delta\). There is no uniform inverse-polynomial dependence on \(\delta\) claimed.

An optional affine indicator \({\bf1}_{Ez=e}\) can be included. Eliminate deterministic bits first; return zero if the resulting equations are inconsistent. For rank \(t\), every assignment to nonpivot bits permits at most one choice of the \(t\) pivot bits. The event probability is at most \((1-\delta)^t\), so discard it if this is below \(\varepsilon\). Otherwise expand the indicator as an average of its \(2^t\) characters, where \(t=O_\delta(\log(1/\varepsilon))\). Each only changes \(\ell\), not the quadratic rank. Use the preceding algorithm for each summand and average. This proves the deterministic estimate of \({\bf1}_{Ez=e}(-1)^{Q(z)}\) under the stated arbitrary rational product law.

## 3. Consequence for the fixed P versus BQP route

The joint path slices of the previous note have exactly the form \(\kappa\, {\bf1}_{Ez=e}(-1)^{Q(z)}\), with \(\kappa\le1\) by a full-unitary matrix element argument. Apply §2 on each with precision \(\varepsilon/2^s\) and add the \(2^s\) values. This gives \(2^{O_\delta(s)}\operatorname{poly}(N,1/\varepsilon)\) deterministic time with a supplied slice, and \(2^{O_\delta(r^2)}\operatorname{poly}(N,1/\varepsilon)\) with the previous hidden-codimension recovery. It handles every fixed rational noise bias, as well as heterogeneous rates with the fixed separation, but it does not remove the need for an efficient global slice representation or aggregation on unrestricted circuits. Doing that even at one fixed positive \(\eta\) would still be a direct route to ordinary P=BQP.

The uniform-input rank evaluation is classical; see, e.g., [quadratic-form stabilizer algorithms](https://arxiv.org/abs/1904.00101). The extra comparison above directly controls coordinate-biased rather than uniform averages and keeps equality for disjoint blocks. Related bias-versus-rank results in [relative rank and regularization](https://arxiv.org/abs/2106.03933) concern a broader algebraic setting with different hypotheses. The [exact replay](verify_factor_biased_quadratic_rank.py) computes selected ranks directly as well as by adaptive Schur elimination, tests binomial-tail domination under unequal rational inclusion probabilities, and verifies the biased Fourier estimator and sharp examples. The proof of stochastic domination is not based on finite tests.
