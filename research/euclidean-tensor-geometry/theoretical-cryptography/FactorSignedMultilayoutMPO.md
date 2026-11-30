# A signed readout certificate from independently laid-out Walsh branches

This tests a different use of the measured readout than the [single exact readout MPO](FactorModularReadoutMPO.md). The four required terms travel as separate tensor trains in their own layouts, and never become one MPO. Exact signed bounds use positivity of eight joint measurement outcomes to constrain missing terms. The candidate does not use a forward state vector, directly simulate an answer, or read the known hard-instance biases to plan, check or stop.

## Observable and rational certificate

For either frozen even-depth circuit, in the alternating Fourier frame just before the final observable, write $z,x,y$ for the eigenvalues of $Z_t,X_u,X_v$, where $(t,u,v)$ is the actual last matching triple of the readout wire. These operators commute and all eight common eigenspaces occur. The corrected bias is the mean of $b(z,x,y)=z(1+x+y-xy)/2$. Use bit masks $1,2,4$ for $z,x,y$. With $\chi_m(s)=(-1)^{|m\mathbin{\&} s|}$ and $p_s$ the joint weights, the moments $\mu_m=\sum_s p_s\chi_m(s)$ give

$$\beta=\tfrac12(\mu_1+\mu_3+\mu_5-\mu_7).$$

Masks $2,4,6$ give auxiliary information even though their signed coefficients in the objective are zero. We use $\mu_0=1$. If the candidate has certificates $L_m\le\mu_m\le U_m$ for some masks, use rational multipliers $\ell,u$ with pointwise inequalities at all eight labels:

$$\sum_m\ell_m\chi_m(s)\le b(s)\le \sum_m u_m\chi_m(s).$$

Multiplying by $p_s\ge0$ gives a lower endpoint $\sum_m\min(\ell_mL_m,\ell_mU_m)$ and upper endpoint $\sum_m\max(u_mL_m,u_mU_m)$. All arithmetic and checks are rational. A returned midpoint has certified bias error at most half the endpoint width; the target is width $1/10$, or absolute bias error $1/20$. Knowing four exact required terms allows the direct displayed formula. Otherwise the implementation generates dual candidates by enumerating square subsets of the eight labels, retaining only pointwise feasible multipliers. With exact moment inputs this finds the sharp positivity interval: the dual system has full column rank (distinct Walsh columns), its feasible sets are pointed, and a finite optimum on either set is attained at a vertex with enough active labels to occur in the enumeration. With interval-valued inputs the same pointwise checks give valid, not necessarily sharp, enclosures. No sampled error or unsigned guess about the omitted term enters the certificate.

## Independent exact tensor lanes

Each nonconstant moment starts with its one product Pauli word and pulls it backwards through the actual alternating-frame gate table. Local Pauli codes are $I,X,Z,XZ$. Conjugation by a diagonal CCZ preserves the local flip label; if all three sites have only $I,Z$ rows, it does nothing. In the conjugate Fourier frame the analogous skip is valid for rows $I,X$. The implementation checks these sufficient conditions on the exact modular cores; if a skip occurs for only one prime it is still a valid skip for that residue. Thus lanes need not have the same active gates, wires, or wire orders. A subset DP joins eligible triples with the least adjacent swaps among schedules that preserve the relative order of untouched sites. The default and opposite deterministic tie directions were tried; a timed candidate shares the two local prime-dependent gate tables but executes one lane at a time. The initial all-plus expectation contracts each site against the $I,X$ entries. There is no contraction across lanes.

From the Boolean derivative of a single CCZ, its Pauli-adjoint entries are dyadic with denominator dividing two. For zero flip label the multiplier is one. Otherwise the derivative sign is negative at precisely two local strings, so its nonzero Fourier magnitudes are $1/2$ (or $1$ for unchanged words). For a run of $G=(d-1)n/3$ gates, $2^G\mu_m$ is an integer of magnitude at most $2^G$. CRT over the chosen distinct primes with product greater than $2^{G+1}$ reconstructs it uniquely as a signed integer. Each lane may refuse before the initial contraction under the stated memory accounting. A residue from an incomplete lane is not a moment certificate, and a lane without complete CRT supplies no value to the signed interval.

## Frozen-circuit comparison

Single-thread NumPy; nine alternating-order, cold-layout rounds. Core coefficient and planned scratch *cells* are budgeted by the inherited exact train routines (including the shared local operator tables); this is not a claim about process RSS. Timings include matching generation, planning, contractions, CRT attempted, and rational certificate checks, but not the separate audit below. The baseline is the best previous [complete alternating Fourier frame](FactorAlternatingFourierFrame.md), with its binary64 bias bound constructed and its answer independently checked after the clock. Representative run:

| Wires / banks | Complete forward baseline | Separate lanes at cap $2^n$ | First $Z_t$ lane alone through refusal | Complete moments |
|---|---:|---:|---:|---:|
| 15 / 16 | 24.83 ms | 101.37 ms | 12.09 ms | 0 of 7 |
| 18 / 10 | 78.99 ms | 604.49 ms | 69.71 ms | 0 of 7 |

At cap $2^n$, required lanes $(1,3,5,7)$ last completed backward banks $(11,12,12,13)$ and $(4,6,6,6)$, respectively, with zero CRT residues in any lane. Reversing the deterministic tie choice at $2^n$ also completed no moment. The default choice at $4\cdot2^n$ likewise never completed even the first residue of any lane (about 0.31 s and 2.78 s). These are bounded implementation results, not lower bounds on every layout, contraction method, or approximate MPO. In the stated candidate the only certified interval for the actual circuits was the trivial $[-1,1]$, so it refused to issue an approximation.

## What if other layouts could cheaply obtain all but one moment?

A distinct, exact scope test grants six moments for free: all three auxiliaries and every required moment but $m$. If the true joint masses are $p_s$, distributions agreeing with those known moments are exactly $p_s+\theta\chi_m(s)$ by Walsh invertibility. Positivity gives

$$-\min_{\chi_m=1}p_s\le\theta\le\min_{\chi_m=-1}p_s,$$

and both endpoints are physical distributions, even realizable by real pure states as superpositions of the eight eigenvalue labels with coefficients $\sqrt{p_s+\theta\chi_m(s)}$. In bias units the width is exactly $4(\min_{\chi_m=1}p_s+\min_{\chi_m=-1}p_s)$ because the omitted coefficient is $\pm1/2$.

The width is evaluated **only as an independent diagnostic**. An exact integer forward calculation obtains all eight masses with a common binary denominator; signs and quarter-scaled local reflections are applied with explicit int64 overflow guards, then two unnormalized local Walsh transforms and exact integer squares give the masses in the measured basis. This code is not called by the candidate. It independently recovers the previously documented exact biases, and verifier assertions check nonnegative endpoint distributions, equality of all six supplied moments, and the signed dual brackets:

| Wires / banks | Omit $\mu_1$ | Omit $\mu_3$ | Omit $\mu_5$ | Omit $\mu_7$ |
|---|---:|---:|---:|---:|
| 15 / 16 | 0.673222 | 0.673222 | 0.673222 | 0.673222 |
| 18 / 10 | 0.684781 | 0.663968 | 0.635530 | 0.635530 |

Thus even *granting* all other moments, positivity and signed scalar constraints alone cannot justify skipping any required moment to meet width $0.10$ on these two cases. This stronger negative diagnostic also applies to any subset of the other six moments. The witnesses are not asserted to be gate-reachable from the given input; more circuit-specific coupled information could exclude them. In particular this says nothing against a different certificate that approximates each important branch, or a joint spatial/temporal tensor decomposition of the actual dynamics.

## Reproduce

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_signed_multilayout_mpo.py --test` in this folder. The optional controls verify 12 independent small circuits against a direct simulator, all seven exact moments against integer masses, interval-valued inputs, and 48 exact one-term-omission brackets. The two actual comparisons and audits run with or without that option. No general complexity or P vs BQP consequence is claimed.
