# Nonuniform universality at the extinction edge of finite chain-ring products

The end of a very long forward matrix chain has a different scale from the usual bulk corank fluctuation. If the width is \(n\) and the residue field size is \(q\), a finite nonzero image can survive for order \(q^n\) steps. An exponentially small one-step error in unweighted total variation is not enough to control that many steps. We prove a comparison in which transitions are charged to their **rare probability of changing the type**, and in which successive visits to thin embeddings are charged only once over their correct clock windows.

All matrix distributions and all initial submodules are fully specified. This is probability theory for standalone forward products. It involves neither observation-to-parameter inference, an unknown input, search, nor any concrete scheme.

## 1. Statement and exact reference model

Let \(R\) be a fixed finite commutative chain ring with maximal ideal \((\varpi)\), nilpotence length \(e\), and residue field \(F\) of size \(q\). Use the Smith type \(\mathbf s(H)=(s_1,\ldots,s_e)\) of a finite \(R\)-module \(H\), where \(s_j\) counts elementary summands of length at least \(j\), and use \(\ell(H)=\sum_j s_j\). Thus \(|H|=q^{\ell(H)}\). The generator rank is \(s_1\), and the free rank is \(s_e\).

In a chain \(H_i=A_i H_{i-1}\subseteq R^{m_i}\), all scalar entries of all matrices \(A_i\in R^{m_i\times m_{i-1}}\) are independent. Their distributions may differ arbitrarily across entries and steps, subject to a fixed \(\beta\in(0,1)\) with
\[
 \big|\mathbb E\chi((A_i)_{uv})\big|\le \beta
       \quad\text{for every nontrivial additive character }\chi\text{ of }R .     \tag{1}
\]
The initial embedding is deterministic. The duration of step \(i\) is \(d_i=q^{-m_i}\); its accumulated clock is \(t_i=\sum_{j\le i}d_j\).

Let \(T_m\) be the Smith-type transition of an independent uniform map to \(R^m\), and let \(\mu_t\), \(t>0\), be the entrance law in [the uniform companion](https://github.com/mxym/math/blob/ee4de797a0aa2883e5ef4391ffd4c39dabc6b23a/research/euclidean-tensor-geometry/theoretical-cryptography/chain-ring-width-clock.md), §§4–6. Its continuous dynamics have transition rate
\[
    \mathbf s\longrightarrow\mathbf s-\mathbf e_j
       \quad\text{at rate}\quad \frac{q^{s_j}-q^{s_{j+1}}}{q-1},
             \qquad s_{e+1}=0,                                \tag{2}
\]
and the entrance starts with arbitrarily large free rank. Neither \(T_m\) nor this entrance depends on the initial embedding.

**Theorem A (whole-path comparison at logarithmic size).** Fix \(K,U<\infty\). Suppose every output width is at least \(M\), total clock is at most \(U\), and \(s_1(H_0)\le K\log M\). There is no upper bound on the widths, no bound on their ratios, and no condition on the initial ambient dimension. For all sufficiently large \(M\), the total variation distance between the **entire finite Smith-type paths** under (1) and under the independent uniform reference with the same initial type and widths is \(O(e^{-cM})\), with constants depending on \(R,\beta,K,U\) only. This statement is about the type, not the embedded submodule path or the raw matrices.

**Theorem B (exponential-depth nonuniform entrance).** Suppose \(M\to\infty\), \(s_e(H_0)\to\infty\), and \(M\le m_i\le A M\) for one fixed \(A\). No ratio relates the initial ambient size or free rank to \(M\). At any terminal clock converging to \(t\in(0,\infty)\) the type converges in total variation to \(\mu_t\). At every finite list of covered positive clock times the types converge jointly in total variation to (2) started from its entrance. This also holds when the chosen observation endpoints have clocks tending to the indicated limits. In particular the extinction probability has the same nontrivial profile as in the uniform model.

When all widths are \(M\), the regime \(t_i\to t\) means \(i/q^M\to t\). This sharp comparison is for a fixed residue field and a fixed chain thickness \(e\); (1) is a uniform bias bound across the entire array. Exact finite width permutations are not asserted for nonuniform matrices. The upper comparability of widths is needed in our proof of the entrance from large rank, not in Theorem A.

## 2. Fourier estimates for any embedded module

Fix a character \(\psi\) of the additive group of \(R\) which is nontrivial on the socle ideal \(\varpi^{e-1}R\); such a character exists by extending a nontrivial character of that ideal. No nonzero ideal is contained in its kernel. For \(H\subseteq R^m\), a row maps to the group \(H^\vee=\operatorname{Hom}_R(H,R)\) by restriction. The characters of \(H^\vee\) are exactly \(f\mapsto\psi(f(x))\), \(x\in H\). Indeed each \(x\ne0\) generates a cyclic module of some length \(a\ge1\). By extension of functionals from submodules (uniform companion §2), evaluation at \(x\) ranges over its nonzero annihilator ideal \(\varpi^{e-a}R\); hence \(x\mapsto[f\mapsto\psi(f(x))]\) is injective. The two groups have equal size since the dual of a length-\(a\) block has the same size.

For a nonuniform row of independent entries, the Fourier coefficient indexed by \(x\ne0\) has absolute value at most \(\beta^{w(x)}\), where \(w(x)\) is its number of nonzero ambient coordinates: each nonzero coordinate \(x_j\) induces the nontrivial additive character \(z\mapsto\psi(zx_j)\). In particular, if every nonzero \(x\in H\) has weight at least \(b m\), the density of one restricted row relative to the uniform law on \(H^\vee\) lies between \(1-\varepsilon\) and \(1+\varepsilon\), where
\[
                       \varepsilon=(|H|-1)\beta^{bm}.           \tag{3}
\]
The zero module satisfies this automatically. This is a relative pointwise assertion on the *correct* set of rows; the restriction has torsion when \(H\) is not free.

For use on any embedding, let \(I_x\) be the ideal generated by the coordinates of \(x\ne0\). It is nonzero, and one of the coordinates generates it, since the ideals form a chain. A nontrivial character of \(I_x\) pulls back by multiplication by that coordinate to a nontrivial additive character of \(R\). Thus for any one row, \(\Pr[f(x)=0]\le [1+(|I_x|-1)\beta]/|I_x|\le 1-\gamma\), with
\[
                       \gamma=(1-q^{-1})(1-\beta)>0.            \tag{4}
\]
The same analysis for a uniform row gives exactly uniform \(f(x)\) on \(I_x\). Consequently the conditional probability of at most \(b m'\) nonzero coordinates in \(A x\) for a new output width \(m'\) is at most \(e^{-c_\gamma m'}\), whenever \(0<b\le\gamma/2\): row successes are independent with success probability at least \(\gamma\), so the standard binomial lower-tail bound applies also to nonidentical rows. This bound includes the zero vector.

## 3. The logarithmic-rank whole-path comparison

Fix \(K,U\) and consider the assumptions of Theorem A. The generator rank cannot increase under an image, since \(\varpi^{j-1}H/\varpi^j H\) maps onto the corresponding quotient of the image. Consequently \(|H_i|\le M^D\), where \(D=eK\log q\) (enlarging \(D\) by a fixed unit is harmless). Declare the initial embedding **bad**, regardless of its actual weight structure, and at later steps call it bad precisely if some nonzero vector has weight less than \(b m_i\). Write \(p_i\) for the unconditional probability of badness at step \(i\), so \(p_0=1\). All constants below are uniform in the actual prior history.

Choose \(b>0\) small, with \(b<\min(1/2,\gamma/2)\). Let \(h=h_R(b)=-b\log b-(1-b)\log(1-b)+b\log(|R|-1)\). The total number of vectors of weight at most \(b m_i\) over any ideal is bounded above by \(e^{h m_i}\), by the binomial entropy bound. The uniform-row map therefore sends a given nonzero \(x\) to such a vector with probability at most \(q^{-m_i}e^{h m_i}\). For a good previous embedding, (3) bounds the relative density of the full restricted map by \((1+\varepsilon)^{m_i}\le e^{\varepsilon m_i}\), with \(\varepsilon\le M^D\beta^{b m_{i-1}}\le h\) for large \(M\). There is no restriction on \(m_i\) in this step: we keep the full exponential. By a union bound the good-to-bad probability is bounded by
\[
                       a_i=M^D e^{2h m_i}q^{-m_i}.              \tag{5}
\]
The case \(i=1\) does not need a good starting state. By (4) and the same union bound, the bad-to-bad probability is bounded by \(b_i=C M^D e^{-\kappa m_i}\), with \(\kappa>0\) fixed independently of sufficiently small \(b\). We may use the same \(b_i\) to bound, on a bad previous state, the one-step TV distance between the actual type law and \(T_{m_i}\) at that type: each is concentrated at its current type except when some nonzero \(x\) is killed, which for the actual map has chance at most \((1-\gamma)^{m_i}\) per \(x\), and for the uniform map at most \(q^{-m_i}\). In particular pick \(\kappa\le\log q/2\). Thus
\[
                       p_i\le a_i+b_i p_{i-1}.                  \tag{6}
\]

We first bound the total comparison error on bad previous states. Iterating (6),
\[
     \sum_i b_i p_{i-1}
        \le \sum_i\prod_{k=1}^{i}b_k+
             \sum_{j<i}a_j\prod_{k=j+1}^{i}b_k .                \tag{7}
\]
The first sum is \(O(e^{-cM})\). For an interval \([j,i]\) with \(L=i-j\ge1\), let \(u=\min_{j\le k\le i}m_k\). Choose \(b\) so small that \(2h<\kappa/4\) and \(2h<\log q\). Since \(m_j\ge u\) and \(\sum_{k=j+1}^i m_k\ge u\),
\[
 (\log q-2h)m_j+\kappa\sum_{k=j+1}^i m_k
      \ge (\log q)u+(\kappa-2h)\sum_{k=j+1}^i m_k .
\]
The polynomial factors in (5) and \(b_k\) can be absorbed into half of the latter exponential uniformly for all \(L\ge1\), because \(L+1\le2L\) and \(m_k\ge M\). Each term in (7) is therefore bounded by
\[
      e^{-c ML}q^{-u}\le e^{-c ML}\sum_{k=j}^{i}q^{-m_k}.        \tag{8}
\]
For each fixed \(L\), any step appears in at most \(L+1\) such intervals. Summing (8) charges the entire second sum at most
\(U\sum_{L\ge1}(L+1)e^{-cML}=O(U e^{-cM})\).
The dependence on the width sequence is important here: charging every bad step to a uniform upper bound on the number of bad embeddings would require width comparability.

Next consider a good previous state. Choose a fixed \(A_0>2\log q/\kappa+2\). If \(m_i\le A_0m_{i-1}\), (3) bounds the whole restricted-map relative error by \(O(e^{-c m_{i-1}})\), since \(m_i M^D\beta^{b m_{i-1}}\) has that bound. In passing to types the error is paid only on types different from the current one: the error at the current type is the negative sum of the others. The uniform probability of changing type is at most \(M^D q^{-m_i}\). Thus the total type error summed over these good steps is \(O(e^{-c'M})\sum_i q^{-m_i}\), after absorbing the polynomial factors. If \(m_i>A_0m_{i-1}\), we instead use only the unconditional comparison to the unchanged type, bounded by \(b_i\) as above (this bound is valid at any embedding). The inequality \(\kappa m_i/2\ge(\log q)m_{i-1}\) gives
\[
                          b_i\le O(e^{-c M})q^{-m_{i-1}},
\]
and summing over these width jumps again costs at most \(O(U e^{-cM})\). The forced bad first step has already been included in (7).

At each step where the two type paths still agree, couple their next types maximally conditional on the full actual embedding history; the uniform reference has exactly kernel \(T_{m_i}\), and the actual next embedding can be conditioned on its sampled type. Once paths differ, use valid marginal transitions. The probability of any mismatch is at most the sum of these conditional error probabilities in expectation. The good-step estimates and (7)–(8) prove Theorem A for the entire path, with no enumeration of the path and no bound on the number of steps.

## 4. Uniform large-rank descent from dense lines

Assume that all output widths lie in \([M,AM]\) for a fixed \(A\). We claim there are constants \(C,c>0\) such that, for any embedded \(H\) with generator rank \(r\ge C\log M\) and any such output width \(m\),
\[
       \Pr[\ell(AH)<\ell(H)\mid H]\ge c\,\min(1,q^{r-m}).       \tag{9}
\]
Here the symbol \(A\) in \(AH\) denotes the random matrix of width \(m\), not the constant width ratio. The claim is uniform over the current ambient width. If \(r>m\) this is deterministic by the rank bound on the image, so suppose \(r\le m\).

Identify \(H[\varpi]\) with an \(r\)-dimensional \(F\)-linear code in the ambient socle (each coordinate is \(\varpi^{e-1}R\cong F\)). The entries reduced to \(F\) still satisfy (1) for all nontrivial additive characters of \(F\), by pullback. Fix an integer \(w=\lceil C_0\log M\rceil\) with \(AM\,\beta^{w}\to0\). Call a line **dense** if each nonzero vector in it has weight at least \(2w\), and call a line **thin** if its weight is less than \(w\). There are at least \(c_1 q^r\) dense lines when \(C\) is large enough. Indeed choose \(r\) pivot coordinates of the code, giving a projection isomorphism onto \(F^r\). A uniform codeword has binomial weight with parameter \(1-q^{-1}\) on those pivot coordinates, and a constant fraction has pivot weight at least \(2w\). The same projection shows that the total number of thin lines is at most
\(\sum_{j<w}\binom rj(q-1)^j=\exp(O((\log M)^2))\), using \(r\le AM\), independent of the original ambient width.

Let \(Y\) count dense lines killed by the next map. For a vector spanning one dense line the probability of being zero in one row is \(q^{-1}(1+O(\beta^{2w}))\), uniformly, by additive character expansion. Over all rows it is \((1+o(1))q^{-m}\). Thus
\[
                          \mathbb E Y\asymp q^{r-m}.             \tag{10}
\]
For two distinct dense lines, their plane either contains no thin line or exactly one thin line. Two thin lines would span the plane and express a dense vector as a linear combination of two vectors of weights less than \(w\), impossible. In a plane with no thin line, the two row outputs have joint probability of both being zero at most \(q^{-2}(1+(q^2-1)\beta^w)\); over \(m\) rows this is \(O(q^{-2m})\). In a plane with one thin line the per-row bound is
\[
               q^{-2}\big(1+(q-1)\beta+(q^2-q)\beta^w\big)
                      \le q^{-1}(1-\gamma/2)
\tag{11}
\]
for large \(M\). Both estimates follow from additive Fourier inversion on \(F^2\); of the \(q^2-1\) nontrivial directional combinations, only the \(q-1\) scalars on the one thin line can have factors larger than \(\beta^w\), and even they have weight at least one. The number of ordered pairs of dense lines of the latter kind is at most \(O_q(q^r)\exp(O((\log M)^2))\): choose the thin line and the first dense one, and then the second lies in their plane with at most \(q+1\) choices. Their contribution to \(\mathbb E Y^2\), by (11) and row independence, is
\[
             O(q^{r-m})\exp\big(O((\log M)^2)-c_2 M\big)
                    =o(q^{r-m}).
\]
The remaining pairs contribute \(O(q^{2r-2m})\), and the diagonal is \(\mathbb E Y\). The second moment inequality and (10) prove (9), since killing one socle line is already a strict length drop. No assumption about a typical embedding occurred in (9).

## 5. Entrance and joint profiles

Set \(B_M=e\lceil C'\log M\rceil\) with \(C'\) sufficient for (9). While \(\ell(H)>B_M\), the conditional survival chance at that length in a step of length \(q^{-m}\) is at most \(\exp(-c q^{\ell(H)/e}q^{-m})\) when \(m\ge r=s_1(H)\), and zero when \(m<r\). Apply the clock accounting of the uniform companion §5 with this constant \(c\): at a visited length \(\ell\), the steps that end without leaving it consume an expected clock \(O(q^{-\ell/e})\), by summing a decreasing exponential over clock increments. An exit step with \(m\ge r\) costs at most \(q^{-\ell/e}\); exits with \(m<r\) have strictly decreasing widths and total cost at most \(q^{-M}/(1-q^{-1})\). The assumptions condition on the full actual embedded history, which is enough for these survival products; the nonuniform type process need not itself be Markov. Thus the expected consumed clock until \(\ell(H)\le B_M\) or the terminal observation is
\[
                         O(q^{-B_M/e}+q^{-M}).                  \tag{12}
\]
Choose \(a_M=(q^{-B_M/e}+q^{-M})^{1/2}\to0\). At the endpoint just before this clock, which exists for any terminal clock tending to positive \(t\), the probability of length exceeding \(B_M\) tends to zero by (12) and Markov's inequality. This gives low rank before any positive limiting time.

For an upper-orthant event on the terminal Smith type, condition at the last endpoint before \(a_M\), discard the vanishing bad mass in (12), and use Theorem A for the remaining clock. Its initial rank is at most \(B_M=O(\log M)\). The uniform comparison starting from that random type is stochastically bounded above by the uniform type chain started from the free module \(R^{B_M}\), which admits an embedding of every type with generator rank at most \(B_M\). Monotonicity is the uniform coupling from the companion §6. Its remaining clock tends to \(t\) and its initial free rank diverges, so the companion entrance theorem gives the corresponding upper bound \(\mu_t\).

For the lower bound, for any fixed \(b_0\) use an embedded \(R^{b_0}\) inside \(H_0\), available for large \(M\) by the initial free rank hypothesis. Apply the same random matrices on both initial submodules; the image of \(R^{b_0}\) stays inside the full image independently of the entry law. By Theorem A the path for that fixed starter compares to the uniform path, hence at the terminal observation to the finite-start continuous law by the companion §4. Let \(b_0\to\infty\) to obtain the lower bound \(\mu_t\). These squeezes on upper orthants, together with tightness from the upper comparison, give terminal convergence in TV on the countable type space.

For finitely many positive observation times, begin at the first one. By the terminal argument its type converges in TV and is tight. Conditional on a bounded type there, the future type path can be compared to the uniform reference by Theorem A, uniformly in the actual embedding at that time; all future entries are independent of the earlier history. The bounded-state generator convergence of the companion on each interval then identifies the joint law, and the bounded-type cutoff can be removed with arbitrarily small probability. This proves Theorem B including the extinction event.

Finite-width order invariance really can fail. Over \(F=\mathbb F_2\), start from \(F^1\) and take each entry to be \(\operatorname{Bernoulli}(1/4)\). For widths \(1,2\) the two-step survival probability is \(\tfrac14(1-(3/4)^2)=7/64\). For widths \(2,1\) condition on the weight of the first two-bit image: weight 1 contributes \(2(1/4)(3/4)(1/4)\); weight 2 contributes \((1/4)^2\,2(1/4)(3/4)\). The sum is \(15/128\). The common limit at large widths is not a finite symmetry.

## Prior work and scope

- [Maples, Singularity of random matrices over finite fields](https://arxiv.org/abs/1012.2372) and [Jungin Lee, Sharp threshold for universality of cokernels over finite fields](https://arxiv.org/abs/2511.13070v2) concern single-matrix rank/cokernel universality and use substantial finite-field Fourier anti-concentration. The issue here is not a one-step error: one needs a rank-change-relative error across exponentially many stages and all positive Smith levels.
- [Nguyen–Van Peski, Rank fluctuations of matrix products and a moment method for growing groups, Theorem 1.1](https://arxiv.org/html/2409.03099v2) treats iid square matrices in a growing but subpolynomial depth range \(k(n)=O(e^{(\log n)^{1-\varepsilon}})\), giving universal fluctuations after recentering. The extinction edge here has depth of order \(q^M\) at equal widths, allows heterogeneous independent entry laws and prescribed unequal widths, and has a finite uncentered image profile. These are distinct regimes, not a claimed improvement of the bulk theorem.
- [Van Peski, Reflecting Poisson walks and dynamical universality, Theorem 1.5](https://arxiv.org/abs/2312.11702) identifies reflected edge dynamics for left-\(\mathrm{GL}\)-invariant iid square matrix laws with a specified edge initialization. Here the nonuniform coefficient matrix law need not be invariant at all; the mechanism is (8) and (9), not a new identification of reflection generators.
- Fixed strictly positive scalar laws on \(R\) satisfy (1), including forward products of such supplied noise distributions. No statement is made for growing \(q\) or \(e\), arbitrary tending-to-one bias, dependent entries, or general Ring-LWE instances.

The companion finite checker independently enumerates nonuniform restricted rows, their exact ideal-value probabilities and dense-pair Fourier bounds, and verifies the interval accounting on exact rational synthetic clocks. Such finite checks do not replace the asymptotic argument.
