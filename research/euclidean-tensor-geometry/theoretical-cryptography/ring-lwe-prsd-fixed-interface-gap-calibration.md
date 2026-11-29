# Calibrating the declared average-decision gap in the classical PRSD step

The proof of [Peikert–Regev–Stephens-Davidowitz (PRSD), Lemma 6.6, §6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) selects an integer \(\kappa\ge100n^2\ell\) such that its supplied average-decision oracle has advantage at least \(2/\kappa\), where \(\ell\) is the oracle's declared input batch size. A proof for an already fixed inverse-polynomial oracle family can hardwire a bound for that family. Here is a separate **classical preflight calibration** when the batch size and the two forward experiments are given but no numerical lower bound or sign for the acceptance gap is supplied.

This note concerns a supplied abstract bit-valued response on artificially generated, fully specified input laws, not extracting an unknown key, processing an observed initialization, implementing the search step, or constructing a decision oracle. It is not an improvement to the oracle's own advantage. The distinction between an exactly specified finite input interface and an arbitrary measurable rule on real inputs is essential.

## 1. The declared experiments

In [PRSD Definitions 2.14–2.15 and 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), a real forward batch has a single uniform generated label in \(R^\vee/qR^\vee\) and a single independent width drawn from the declared prior \(\Upsilon_\alpha\). It has \(\ell\) independent public rows, and \(\ell\) independent noises **conditional on the one width**. The null batch consists of independent uniform public rows and Haar torus responses. A new replicate of the real experiment draws both the synthetic label and the width afresh; these are internal to the generator and not output fields. There is no unknown instance in either generator.

For definiteness fix an exact basis for \(R\) and \(R^\vee\), the ring action, a bit-computable embedding chart, and an input grid on the codifferent torus. They are supplied public representation data for this note; the PRSD input ideal for its Gaussian stock is not needed at calibration. In codifferent basis coordinates take grid side \(m=q2^h\); the cells are the translates of \([0,1/m)^n\). The given response rule is a fixed stochastic kernel from these finite transcripts to \(\{0,1\}\), with fresh independent randomness on each invocation. Its finite grid \(h\) stays **fixed** throughout calibration. Let \(P_1,P_0\) be the two exactly defined finite-grid experiments. Haar gives independent uniform cell indices, and the declared \(1/q\)-grid shifts commute exactly with recording the cell. Only the precision of *generating* samples from \(P_i\) is refined below.

Write \(p_i=\Pr_{P_i}[\text{response}=1]\), \(a=|p_1-p_0|\), and
\[
                    v=p_1(1-p_0)+p_0(1-p_1)\ \ge\ a.
\]
If simulations are independent, \(v\) is the probability that the two returned bits in one paired replicate differ. Sampled bits from \(P_1\) and \(P_0\) are independent; this quantity is not an assumed shared-randomness coupling. Neither \(p_i\) nor \(v\) has to be given.

## 2. Stopping guarantee, including approximate input generation

**Proposition.** Assume \(a>0\). Suppose each declared \(P_i\) has a fresh classical sampler at any requested error \(\tau\) in total variation, with time polynomial in \(\log(1/\tau)\) and the explicit input size. For any rational \(0<\delta\le1/4\), a classical procedure with no lower bound on \(a\) stops almost surely. With probability at least \(1-\delta\), it returns the sign of \(p_1-p_0\) and a positive rational \(L\) with
\[
                           a/2\le L\le a .
\]
Its expected number of pairs is
\[
 O\!\left(\frac{v}{a^2}
       [\,\log(1/\delta)+\log\log(e^2/a)\,]\right).                  \tag{1}
\]
The expected bit running time is polynomial in the explicit input size, \(1/a\) and \(\log(1/\delta)\) if the given rule itself takes polynomial bit time on the fixed interface. There is no claim of a uniform deterministic time cap independent of \(a\), or of termination when the exact finite-interface gap is zero. A declared time cap instead permits an explicit inconclusive outcome.

At stage \(k\ge0\) use \(N_k=2^k\) fresh pairs with each input sampler at TV error at most \(e_k=(100N_k^2)^{-1}\). Write \(Z\in\{-1,0,1\}\) for the difference of the two returned bits, \(\widehat d\) for its empirical mean, and \(\widehat v\) for the empirical mean of \(|Z|\). On the approximate stage law write \(d_k=\mathbb E Z\) and \(v_k=\mathbb E|Z|\). By TV contraction through the response rule, the indicators satisfy
\[
       |d_k-(p_1-p_0)|\le 2e_k,\qquad |v_k-v|\le 2e_k.
\]
Choose \(t_k=\lceil\log(32(k+1)^2/\delta)\rceil\), \(x=t_k/N_k\), and set
\[
 U=\min(1,2\widehat v+6x),\qquad
 w=\sqrt{2Ux}+2x+2e_k .
\]
Use a dyadic upper approximation \(\overline w\in[w,w+N_k^{-2}]\). One may similarly round \(t_k\) upwards by at most one extra unit, using rational intervals rather than an exact logarithm comparison. Stop when \(|\widehat d|>3\overline w\) and return its sign and \(L=|\widehat d|-\overline w\).

**Confidence.** Bernstein's inequality for both \(Z\) and \(|Z|\) gives a joint error probability at most \(4e^{-t_k}\) for the two inequalities with radius \(\sqrt{2v_k x}+2x\): their variances are bounded by \(v_k\) and their centered ranges are bounded by two. In particular \(\widehat v\ge v_k/2-3x\) by \(\sqrt{2v_kx}\le v_k/2+x\), so \(v_k\le U\). On that event the exact signed gap lies in \([\widehat d-\overline w,\widehat d+\overline w]\). The sum of the stage exception probabilities is less than \(\delta\). The stopping inequality gives \(|\widehat d|+\overline w<2L\) and the claimed conclusions. There is no multiplication of the model approximation error by the number of stages or by the number of samples: it is an explicit deterministic bias allowance in each mean interval.

**Expected cost.** Let \(S=v/a^2\), so \(S\ge1/a\ge1\). For any stage with \(N_k\ge C S t_k\) for a sufficiently large absolute \(C\), both \(2e_k\) and \(N_k^{-2}\) are negligible compared with \(a\). Under \(\widehat v\le2v\) the displayed radius \(\overline w\) is at most \(a/8\). Under \(|\widehat d-(p_1-p_0)|\le a/4\) the stopping condition then holds. For these stages the chance of failing either condition is \(O(\exp(-cN_k/S))\) for an absolute \(c>0\), directly from Bernstein with \(v_k\le v+2e_k\), \(a\le v\), and the explicit bias bounds. Take the first stage beyond \(N_*=C' S[\log(1/\delta)+\log\log(e^2 S)]\) with \(C'\) sufficiently large: it and all later stages have \(N_k\ge C S t_k\). This uses \(t_k=O(1+\log(1/\delta)+\log(k+1))\) and the doubling of \(N_k\). The initial work is \(O(N_*)\). To reach a later stage requires failure to stop at the immediately preceding one, hence the additional expected pair count is bounded by a sum of \(O(N_{k+1}e^{-cN_k/S})\) over doubling \(N_k\). This gives \(O(N_*)\), almost sure termination, and (1) since \(S\le a^{-2}\). The same tail sum with a polynomial in \(k\) factor absorbs polynomial internal precision costs. A stage-exception union bound alone would not suffice for this expected-time argument.

Consequently on correct calibration one may orient the bit so its gap is positive and choose
\[
           \kappa=\max(\lceil100n^2\ell\rceil,\lceil2/L\rceil).
\]
It meets the stated numerical premise with
\(\kappa\le\max(\lceil100n^2\ell\rceil,4/a+1)\). Even on an erroneous completed calibration, the stopping rule and \(|\widehat d|\ge1/N_k\) give \(L>2/(3N_k)\), so the returned integer cannot be gratuitously large compared with the sampled stage. This is a verified bound for the **given finite oracle**, not a lower bound on every oracle or on a function on unencoded reals. The conclusion is expected polynomial time relative to a given nonzero inverse-polynomial gap; it does not assert a new bounded uniform worst-case polynomial reduction independent of the promised oracle family.

## 3. Supplying the approximate inputs at fixed cell resolution

Here is why the standard finite PRSD forward laws meet the sampler premise when the known scale data and the embedding chart have polynomial-bit approximations and binary magnitude bounds. Work in a rational codifferent basis chart. Gaussian law widths at all places in \(\Upsilon_\alpha\) have a known positive floor from the given \(\alpha f(n)/\sqrt2\). In Euclidean standardized archimedean coordinates, every conditional one-coordinate variance has an explicit positive lower bound. After the known chart transform, the marginal standard deviations in coefficient coordinates are bounded below by a known \(\sigma_*>0\) of polynomial binary scale; for example use the smallest archimedean standard deviation divided by the largest singular value of the basis matrix. The chart and known positive parameters must supply these bounds. No inverse from observations is taken.

A periodized scalar Gaussian of standard deviation at least \(\sigma_*\) has density bounded by \(1+C/\sigma_*\) uniformly over translations. For example periodization is maximized at its centered mean by the nonnegative Fourier coefficients; summing there with a zeroth term and an integral gives the bound. Conditional on all synthetic labels and common widths, this applies to each response coordinate, whatever their correlations. If a dyadic approximation is coupled to the unrounded point within \(\rho\) coordinatewise, disagreement on recording cells requires an exact coordinate to lie within \(\rho\) of some boundary. A union bound then costs at most
\[
                     2n\ell m\rho\,(1+C/\sigma_*).
\]
No independence of coordinates or widths is needed for this bound. Choose \(\rho\) of polynomial bit precision to make it at most \(e_k/3\). The scalar Gaussians in the width prior and in all rows can be coupled within the required working precision by inverse distribution sampling from finite uniform bits, restricting to a polynomial-radius central region with probability \(1-O(e_k)\). On this region the inverse distribution derivatives have polynomial log size at the desired tail probability; evaluating the given chart and the smooth positive width formula then costs polynomially many guard bits. This yields the pre-rounding coordinate coupling except on probability at most \(e_k/3\). Uniform finite labels use standard exact rejection with constant expected trials, or capped trials with total error at most \(e_k/3\) in the bounded-time version. Haar's ideal binned law is exactly uniform; its finite sampling error can be zero with the same expected-time uniform-integer draws, or budgeted under bounded caps.

This proves an error guarantee on samples **in the same finite experiment for every stage**, uniform over the supplied response rule. It is not justified to calibrate by changing the oracle's input grid with \(k\). Nor is pointwise closeness of a rational number to a real one a uniform guarantee for arbitrary measurable oracle rules on unencoded real inputs. A rule can, for example, be modified arbitrarily on the rational point set without changing its acceptance probability under any continuous law. The supplied finite interface avoids this problem by measuring the finite-oracle gap as stated. PRSD §2 uses a sufficiently-high-precision convention; this note does not assert equality between an arbitrary real oracle and its binned realization.

Independence at the batch level matters. Drawing one common width for **all calibration pairs**, rather than one per real batch, leaves the within-calibration response mean converging to its conditional value at that random width, not the required average. In generic mixtures this conditional value can even be on the other side of the null mean. Conversely resampling a fresh width in every row of a *single* batch generates a different law. Neither alternative has the bias guarantee above.

## 4. Scope of the sample bound

Already for two independent artificial Bernoulli response streams the cost (1) cannot in general lose its factor \(v/a^2\). Take means \(p\pm a/2\), and the opposite assignment as the comparison, with \(a\le p\le1/4\). Here \(v\asymp p\). The relative entropy of one pair against the comparison is at most \(C a^2/p\) by the elementary Bernoulli bound \(D(\operatorname{Ber}(u)\Vert\operatorname{Ber}(w))\le (u-w)^2/[w(1-w)]\). The stopped-transcript relative entropy is at most that per-pair bound times the expected pair count: chain the likelihood increments at each visited pair, or first truncate the stopping time and take limits. Any sign decision correct with failure at most \(\delta\) in both assignments has relative entropy at least \(D(\operatorname{Ber}(1-\delta)\Vert\operatorname{Ber}(\delta))=\Omega(\log(1/\delta))\) by data processing. Thus expected pair count is \(\Omega((v/a^2)\log(1/\delta))\) for this family. This is only a lower bound for generic calibration from response bits, not a lower bound for Ring-LWE or for access to the internals of a given response rule. It makes no iterated-log optimality claim.

Sequential confidence and stopped two-arm information bounds are known, e.g. [Howard–Ramdas–McAuliffe–Sekhon](https://arxiv.org/abs/1810.08240) and [Kaufmann–Cappé–Garivier, Lemma 1](https://jmlr.org/papers/v17/kaufman16a.html); in this note the point is the fixed finite PRSD interface, fresh *whole-batch* calibration, deterministic allowances for forward-simulation bias, and the numerical orientation and \(\kappa\) premise. No new general concentration inequality is claimed.

This preflight does not reduce the number of latent coordinates, certify Gaussian stock on the source ideal, change the Ring-LWE law, or remove the assumed decision oracle or the outer quantum step. It gives no algorithm for decision or search Ring-LWE.

The companion script checks finite interval and dyadic arithmetic, paired Bernoulli algebra, and grid-shift identities. It contains no response oracle or forward data generator.
