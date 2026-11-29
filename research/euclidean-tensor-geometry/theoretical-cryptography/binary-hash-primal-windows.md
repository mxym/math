# Primal-shell Poisson and Gaussian profiles for a random binary forward map

Let \(0<p<1/2\) be fixed and \(X\in\mathbb F_2^n\) have independent \(\operatorname{Bernoulli}(p)\) coordinates. Independently choose a uniform full-row-rank \(k\times n\) matrix \(A\) over \(\mathbb F_2\). We compare the **forward** conditional output law to \(U_k\), the uniform law on \(\mathbb F_2^k\). Write
\[
 T_A=d_{\rm TV}(\mathcal L(AX\mid A),U_k),\qquad
 \mathscr L_A(y)=2^k\Pr[AX=y\mid A].
\]
The same \(T_A\) for \(p>1/2\) follows by complementing every input bit and translating the output. No unknown model or algorithmic inference enters the comparison.

Fix \(k/n\) in a compact subinterval of \((0,1)\), use binary entropy \(h_2\) in bits, and set
\[
 \begin{split}
 M&=2^k,\qquad b=p/(1-p),\qquad q_*=\frac{b^2}{1+b^2},\\
 t_n&=h_2^{-1}(k/n)\in(0,1/2),\\
 u_n&=\min\{w\ge0:\tbinom nw\ge M\},\qquad
 \lambda_n=\tbinom n{u_n}/M,\qquad
 c_n=M p^{u_n}(1-p)^{n-u_n}.
 \end{split}
\]
For large \(n\) this minimum exists, \(u_n=nt_n+O(\log n)\), and \(1\le\lambda_n\le (1-t_n)/t_n+o(1)\). The random empirical law of normalized fluctuations always means the law when the matrix is held fixed and \(y\) is uniform on the output alphabet. For one-dimensional probability laws, \(W_1\) is the Wasserstein distance with cost \(|x-y|\).

**I. Compensated Poisson regime.** Suppose \(t_n\to t\in(q_*,p)\), and write \(B=(1-t)/t\). Along any subsequence with \(\lambda_n\to\lambda\), the empirical law of \((\mathscr L_A(y)-1)/c_n\) converges in \(W_1\), in mean over \(A\), to the law of
\[
 V_{\lambda,B}=\sum_{j\in\mathbb Z} b^j(P_j-\lambda B^j),
 \qquad (P_j)_{j\in\mathbb Z}\ \text{independent},\ 
                   P_j\sim\operatorname{Poisson}(\lambda B^j).             \tag{1}
\]
The nonpositive offsets converge absolutely in \(L^1\), and the positive offsets converge in \(L^2\). In particular \(T_A/c_n\to\frac12\mathbb E|V_{\lambda,B}|\) in mean and in probability. The constant is finite and strictly positive. Equivalently, for all such sequences, \(T_A/c_n-\frac12\mathbb E|V_{\lambda_n,B}|\to0\) in mean. The exponential rate is \(-D_2(t\Vert p)\), where \(D_2\) is the binary relative entropy in bits. The oscillating \(\lambda_n\) retains the integer shell effect.

**II. Collision-tilt boundary.** Suppose \(t_n\to q_*\), with no speed assumption. Define
\[
 \sigma_n^2=M\,(p^2+(1-p)^2)^n
                           \Pr[\operatorname{Bin}(n,q_*)\ge u_n].          \tag{2}
\]
The empirical law of \((\mathscr L_A(y)-1)/\sigma_n\) converges in \(W_1\), in mean over \(A\), to \(N(0,1)\). Thus \(T_A/\sigma_n\to 1/\sqrt{2\pi}\) in mean and in probability. In particular, if \((k-nh_2(q_*))/\sqrt n\to\eta\in\mathbb R\), then
\[
 \frac{T_A}{\sqrt{M(p^2+(1-p)^2)^n}}
 \ \longrightarrow\
 \sqrt{\frac{\Phi(-\eta/[h_2'(q_*)\sqrt{q_*(1-q_*)}])}{2\pi}}              \tag{3}
\]
in mean. The truncation in (2) matters even though the *untruncated* squared fluctuation is given by the usual collision expression.

**III. Approach to the Shannon boundary.** Suppose \(t_n\to p\), again with no speed assumption. Then
\[
 \frac{T_A}{\Pr[\operatorname{Bin}(n,p)<u_n]}\ \longrightarrow\ 1
                        \qquad\text{in mean and in probability}.        \tag{4}
\]
This is a relative asymptotic, including when the denominator tends to zero below the central Shannon window. When the denominator tends to one, (4) makes no relative statement on \(1-T_A\).

These are abstract asymptotic forward probability estimates. They do not imply a security or computational result, and are not an assertion about every fixed map, nonbinary source, or field. The [dual short-word theorem](binary-hash-tv-transitions.md) proves different regimes. For the same \(p\), the dual Gaussian boundary occurs at the strictly smaller rate
\(1-h_2((1-2p)^2/(1+(1-2p)^2))<h_2(q_*)\). This note does not close the fixed-rate interval between the two Gaussian boundaries.

## 1. Coupled affine incidence at one and at two uniform outputs

We initially let all entries of \(A\) be iid fair bits. Given any fixed matrix, the occupancy of weight \(w\) at output \(y\) is
\[
 N_w(A,y)=|\{x:\operatorname{wt}(x)=w,\ Ax=y\}|,
 \qquad \mathbb E_y N_w(A,y)=\lambda_{n,w}:=\tbinom nw/M .
\]
The equality holds for **every** matrix. Thus
\[
 \frac{\mathscr L_A(y)-1}{c_n}
            =\sum_w b^{w-u_n}\big(N_w(A,y)-\lambda_{n,w}\big).            \tag{5}
\]
For \(\ell=1,2\), take independent uniform output words \(Y_1,\ldots,Y_\ell\), also independent of \(A\). The concatenation \([A,Y_1,\ldots,Y_\ell]\) is an iid uniform \(k\times(n+\ell)\) matrix. The incidence \(Ax=Y_i\) is exactly that this matrix kills the nonzero vector \((x,e_i)\). For any distinct list of these lifted vectors of rank \(r\), the probability all incidences occur is \(M^{-r}\). In particular two distinct lifted incidences are independent, even when the underlying word \(x\) is the same in both bins. This is an identity **jointly** in the matrix and the sampled outputs, not an assertion of independence conditional on the matrix.

We give a counting bound used for more than two incidences. Suppose \(v_n/n\to t_0\in(0,1/2)\), and let \(S_n\) be the Hamming ball of radius \(v_n\). For any fixed integer \(m\), the number of ordered distinct tuples of at most \(m\) lifted vectors with words in \(S_n\), of rank \(r\) less than their size, is
\[
                 O_m(|S_n|^r e^{-c_m n})                              \tag{6}
\]
for some \(c_m>0\) (the bound also covers no such tuple). Choose a basis of \(r\) members of the tuple, fix all its labels, and express the other members as combinations of the basis. There are only a bounded number of such patterns. At least one other member is a sum of at least two basis vectors, by nonzeroness and distinctness. To count successes, sample the \(r\) basis words independently and uniformly in \(S_n\), without any rank restriction for this upper bound; require just that the indicated sum of words lies in \(S_n\). With probability \(1-e^{-\Omega_m(n)}\), each of the basis words has relative weight in \([t_0-\epsilon,t_0+\epsilon]\) for any sufficiently small fixed \(\epsilon>0\). This follows by binomial estimates for a fixed left tail below the top ball radius. Conditional on weights, sample each word as iid bits of its specified mean conditioned on its weight. For each word this conditioning costs at most \(n+1\), since the specified weight is a binomial mode. Without that conditioning the XOR in question is an iid word whose relative mean is at least \(2(t_0-\epsilon)(1-t_0+\epsilon)>t_0+\epsilon\) for small enough \(\epsilon\). A Chernoff bound for its weight, then the polynomial conditioning cost, gives \(e^{-\Omega_m(n)}\). This proves (6). It is the same short-word mechanism as in the dual minimum-weight argument, used here for the two-bin affine lift.

A strengthening useful for centered weighted sums follows. For distinct lifted vectors \(z_1,\ldots,z_s\) of rank \(r\), write \(I_j\) for their incidence indicators. For positive integers \(d_j\) with total at most fixed \(m\),
\[
          \left|\mathbb E\prod_{j=1}^s(I_j-M^{-1})^{d_j}\right|
                         \le 2^s M^{-r}.                              \tag{7}
\]
Bound absolute factors by \(I_j+M^{-1}\) and expand the product. For a subset \(J\), the exponent is at least \(r\) because \(\operatorname{rank}\{z_j:j\in J\}+s-|J|\ge r\). When the whole tuple is independent, its centered mixed moments agree exactly with independent \(\operatorname{Bernoulli}(M^{-1})\) indicators. The independent benchmark also obeys (7), even for a tuple dependent in the real ensemble, since its bound there is \(2^sM^{-s}\le2^sM^{-r}\). In particular if \(|S_n|/M=e^{o(n)}\), the total error of replacing joint moments of fixed order by this independent benchmark, for arbitrary summands of amplitude at most one supported on the ball, is exponentially small; (6) and (7) apply to the distinct vectors underlying each repeated tuple.

Here is how these joint laws will be used. For a real statistic \(L_A(y)\), if \((L_A(Y_1),L_A(Y_2))\) converges weakly to **two independent** copies of \(L\), and the one-bin absolute first moments are uniformly integrable, then the empirical laws of \(L_A(y)\) converge to \(\mathcal L(L)\) in \(W_1\), in mean over \(A\). For a bounded continuous test, its empirical mean has expectation tending to \(\mathbb Ef(L)\) and variance tending to zero by the two-bin convergence. Clip both laws to any compact interval. The class of 1-Lipschitz tests vanishing at zero on that interval admits finite uniform nets, so the expected clipped \(W_1\) tends to zero. The clipping costs tend to zero uniformly as the interval expands by the assumed one-bin integrability. We can also prove the criterion for a truncation and remove that truncation under a joint mean absolute bound; couple the two empirical laws using the same \(y\), and average the resulting transport cost.

## 2. Poisson counts at the primal shell

Stirling's formula and the successive binomial ratio give the claims about \(u_n,\lambda_n\) and, for each fixed integer \(j\),
\[
 \lambda_{n,u_n+j}/\lambda_n\to B^j .
\]
Uniformly for all \(j\ge0\), the same ratio bounds the positive-index ratio by \(B_+^j\), and the negative-index ratio by \(B_-^{-j}\), for arbitrary fixed \(1<B_-<B<B_+\) and all sufficiently large \(n\). Counts outside the range are zero.

Fix an integer \(J\). The joint occupancy counts in weights \(u_n-J,\ldots,u_n+J\), in the two uniformly sampled bins, converge to independent Poisson variables of the corresponding means \(\lambda B^j\). To verify joint factorial moments, use the ball of radius \(u_n+J\), whose size is \(O_J(M)\) by the binomial ratios (the upward and downward ratios are bounded away from one at this cutoff). For independent tuples the joint incidence probability is \(M^{-s}\) at order \(s\), and the number of all tuples with the specified weights and labels counts precisely the factorial choices. The contribution of dependent tuples with the actual probabilities is exponentially small by (6); removing them from the independent benchmark also makes an exponentially small error. Thus all joint factorial moments agree in the limit with those for independent Poisson random variables, which determine their laws. Each finite-band centered statistic in (5) has a bounded second moment jointly over \(A,y\), by the pairwise-independence identity and its bounded mean counts. The empirical \(W_1\) conclusion for each finite band follows from §1.

Since \(q_*<t<p\), \(Bb^2<1<Bb\). Choose \(B_-,B_+\) such that \(B_-b>1>B_+b^2\). The negative-offset tail in (5) has joint mean absolute value at most
\[
        2\sum_{j<-J} b^j\lambda_{n,u_n+j} = O((B_-b)^{-J}).
\]
The positive-offset centered tail has joint second moment at most
\[
          \sum_{j>J} b^{2j}\lambda_{n,u_n+j}=O((B_+b^2)^J)
\]
by pairwise independence, so is also negligible in mean absolute value. Exactly the same convergence bounds apply to the limiting independent Poisson series with \(B\) in place of the bounds. This proves (1) by successive limits. Its law is nonconstant, since the independent compensated Poisson contribution at \(j=0\) has characteristic function of modulus less than one when the argument is not a multiple of \(2\pi\); the rest of the series is independent of that term. The limit has finite absolute moment by the tail estimates. Its absolute moment is continuous in \(\lambda\) in any compact subset of \((0,\infty)\): finite-band laws and their first moments are continuous in the Poisson means, and both tail bounds are uniform on the compact set. The subsequence assertion therefore gives the stated full-sequence comparison. Finally \(n^{-1}\log_2 c_n\to h_2(t)+t\log_2p+(1-t)\log_2(1-p)=-D_2(t\Vert p)\). The normalized limit constants are bounded and bounded away from zero on the compact range of subsequential \(\lambda_n\), proving the typical exponential rate (and the same rate for the ensemble mean).

## 3. Gaussian boundary at the collision tilt

Assume \(t_n\to q_*\), and put
\[
             V_n=\sum_{w\ge u_n} b^{2(w-u_n)}\lambda_{n,w}
                        =\sigma_n^2/c_n^2.
\]
The equality follows from the binomial tilt. This quantity tends to infinity: for every fixed \(J\), the first \(J\) summands have size \(\lambda_n(1+o(1))\) because \((1-q_*)b^2/q_*=1\). The contribution of weights \(w<u_n\) to the joint mean absolute value in (5) is \(O(1)\), since \(B_n b\to1/b>1\), where \(B_n=(1-t_n)/t_n\). After dividing by \(\sqrt{V_n}\) it tends to zero.

Choose
\[
 \epsilon_n=\sqrt{|u_n/n-q_*|}+n^{-1/4},
 \qquad v_n=\lfloor n(q_*+\epsilon_n)\rfloor .
\]
Weights above \(v_n\) contribute \(o(V_n)\) to the variance bound for (5). In fact the ratio of their weighted sum to \(V_n\) is the ratio of the two upper tails of \(\operatorname{Bin}(n,q_*)\), at \(v_n+1\) and at \(u_n\). The numerator is \(\exp(-\Omega(n\epsilon_n^2))\) by Chernoff, while the denominator is at least the binomial mass at \(u_n\), at least \((n+1)^{-1}\exp(-nD(u_n/n\Vert q_*))\) with natural-log entropy \(D\). Here \(D(u_n/n\Vert q_*)=O((u_n/n-q_*)^2)=o(\epsilon_n^2)\) and \(\log n=o(n\epsilon_n^2)\). This proves the ratio bound. Hence in joint \(L^1\) we may keep only the band \([u_n,v_n]\), after dividing by \(\sqrt{V_n}\).

The enclosing ball now has \(|S_n|/M=e^{o(n)}\), since its relative radius tends to \(q_*\) and \(h_2(q_*)=\lim k/n\); the lower bound follows already from the ball containing the shell at \(u_n\). Thus (6)–(7) replace every fixed joint moment of the two normalized centered band sums by the corresponding independent-indicator moment, with error tending to zero. All amplitudes before dividing by \(\sqrt{V_n}\) are at most one. The independent sum in each bin is centered, of variance tending to one and largest summand in absolute value at most \(1/\sqrt{V_n}\to0\). It converges to the standard Gaussian by Lindeberg's theorem, with convergence of every fixed moment: for a centered summand \(Z\) of absolute bound \(\delta\), the exponential expectation is at most \(1+(a^2 e^{|a|\delta}/2)\mathbb EZ^2\) at each fixed real argument \(a\), so the exponential moments of the whole sum are uniformly bounded. The independent benchmark sums in the two bins are independent. This gives joint Gaussian convergence for the real two-bin vector by the moment method, using the moment-determinate Gaussian for every real linear combination. The band sums have bounded second moments, either by the pairwise identity or by the moment convergence. Apply §1, including the removed tails, to get empirical \(W_1\) convergence, then use \(T_A=\frac12\mathbb E_y|\mathscr L_A(y)-1|\). The binomial central limit theorem for (2) yields (3): \(u_n-nq_*=\eta\sqrt n/h_2'(q_*)+o(\sqrt n)\).

## 4. Relative approach to Shannon's boundary

Now suppose \(t_n\to p\), and write \(W_n=\Pr[\operatorname{Bin}(n,p)<u_n]\). The ratio \(W_n/c_n\to\infty\): every fixed negative offset in \(W_n/c_n\) has asymptotic contribution \(\lambda_n(1+o(1))\), since \((1-p)b/p=1\), and there are arbitrarily many fixed offsets. For weights \(w\ge u_n\), the joint mean absolute value of the centered contribution to \(\mathscr L_A-1\) is \(O(c_n)\) by the pairwise-variance bound and \((1-p)b^2/p=b<1\). For any fixed \(J>0\), the weights \(u_n-J,\ldots,u_n-1\) have combined source mass \(O_J(c_n)\); their centered contribution has conditional mean absolute value at most twice this mass for **every** matrix.

It remains to handle the part \(w<u_n-J\) of mass \(m_{n,J}=W_n-O_J(c_n)\). Its output likelihood contribution \(R_A(y)\) is nonnegative, of mean \(m_{n,J}\) over uniform \(y\), and supported on at most the number of source words in that ball. Their fraction relative to \(M\) is \(O(B_-^{-J})\), for any fixed \(1<B_-<(1-p)/p\) and sufficiently large \(n\), by the negative-offset binomial bound. Therefore, for every matrix,
\[
 m_{n,J}(1-O(B_-^{-J}))\le
       \tfrac12\mathbb E_y|R_A(y)-m_{n,J}|
       =m_{n,J}-\mathbb E_y\min(R_A(y),m_{n,J})
       \le m_{n,J}.
\]
The difference between \(T_A\) and the central expression, divided by \(W_n\), tends to zero jointly in mean for each fixed \(J\), by the previous bounds. Let \(n\to\infty\) then \(J\to\infty\). This proves (4). In particular the usual central Shannon window is contained in (4), but an additive error bound there alone would not give (4) below that window.

## 5. Conditioning, comparison with the dual boundary, and prior work

All estimates above were made with an iid matrix. Its probability of row-rank failure is at most \((2^k-1)/2^n=o(1)\), by a union bound on nonzero left vectors. The results are bounds on the expectation of a nonnegative normalized error (including the \(W_1\) errors), so conditioning on full rank multiplies them by at most the reciprocal of the rank-success probability. This transfers them without comparing rank-failure probabilities to the vanishing absolute TV scale.

For the asserted strict boundary separation, put \(a=1-2p=(1-b)/(1+b)\), \(x=(1-b^2)/(1+b^2)\), and \(y=2b/(1+b^2)\). Then \(x,y\in(0,1)\), \(x^2+y^2=1\), \(q_*=(1-x)/2\), and \(a^2/(1+a^2)=(1-y)/2\). The natural-log deficit \(\log 2-h_2((1-z)/2)\log 2\) has series \(\sum_{j\ge1} z^{2j}/[(2j)(2j-1)]\). At \(z\in(0,1)\) this is strictly less than \(z^2\log 2\) by comparison to the series at one. Summing at \(x,y\) gives \(h_2(q_*)+h_2(a^2/(1+a^2))>1\), as claimed.

- [Debris-Alazard–Ducas–Resch–Tillich, *Smoothing Codes and Lattices: Systematic Study and New Bounds*, §3.1, Propositions 3.7 and 3.9](https://arxiv.org/pdf/2205.10552) gives random-code bounds for uniform spheres and Bernoulli smoothing, including exponential convergence below the Shannon threshold. It does not assert the compensated Poisson \(L^1\) constant or the transitions proved here.
- [Hao–Huang–Livshyts–Tikhomirov, *Distribution of the minimum distance of random linear codes*, Proposition 3.2](https://arxiv.org/pdf/1912.12833) supplies the short-word dependence mechanism used in (6); the proof above includes the two affine labels and the centered mixed-moment comparison needed here. [Blinovsky–Erez–Litsyn, *Weight distribution moments of random linear/coset codes*](https://doi.org/10.1007/s10623-009-9356-1) addresses moment formulas for coset weight distributions. Neither the elementary pairwise independence nor the general method of moments is a novelty claim.
- [Kumar, *Linear Hashing Is Poissonesque*, arXiv:2610.34750v1](https://arxiv.org/html/2610.34750v1) treats large-bin bounds and concentration for linear hashing of a given set. This note instead identifies a joint marked shell law for two uniform output bins and integrates the weighted deviations at exact leading order over the same matrix's output alphabet. [Yagli–Cuff, *Exact Exponent for Soft Covering*](https://arxiv.org/abs/1801.00714) treats iid and constant-composition random code ensembles. [Cheng–Gao–Li–Qiu, *Exponential Analysis for Trace-Distance Errors in Quantum Information Theory*, arXiv:2611.34468v1, Theorems 19 and 24](https://arxiv.org/html/2611.34468v1) also distinguishes the exact reliability exponent for independent random binning from general two-universal bounds. Those exponent results do not give the prefactors, bin-level limits, or conditional empirical statements for the linear ensemble here; the exponential expression alone is not the novelty claim. The [module Shannon-window theorem](module-information-spectrum.md) includes the fixed-field second-order Shannon scale; only the relative conclusion off that central scale is claimed as new at the upper end here.

Run the adjacent Python verifier for exact finite tests of the incidence-rank count and the two-bin comparison, explicit weighted-shell likelihood identities, and binomial tilt and scale checks. The asymptotic conclusions use the proof above, not finite fits.
