# Compressing the one-place Gaussian stock in the classical PRSD input

[PRSD, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) use a fine mesh of centered one-place widenings of a spherical Gaussian on an already specified ideal lattice. Their §6.1 explicitly asks for fresh samples at the selected mesh value. We show that **fresh draws at every separate scale need not be supplied as separate types**: constant-acceptance thinning from a much coarser bank of types preserves the exact conditional law, even if the width is selected adaptively from the given range before a fresh draw is opened.

The new contribution is the **number-of-types bound and its converse**, also when an arbitrary non-block-diagonal Gaussian is allowed in the bank. Thinning a wider Gaussian by the ratio of its unnormalized weights is the elementary existing rejection method. The result does not give a way to sample the supplied bank on an arbitrary ideal.

## 1. A reusable thinning lemma

Let \(\Lambda\) be a given full lattice in a Euclidean space with declared orthogonal blocks \(W_i\) of dimensions \(d_i\). For positive definite width-square operator \(S\) let
\[
                  D_S(x)=Z(S)^{-1}e^{-\pi\langle x,S^{-1}x\rangle},
                  \qquad x\in\Lambda .
\]
All distributions here are centered, and the matrices describe widths, not covariance in the normal mean/variance convention. Assume \(r\ge\eta_\epsilon(\Lambda)\), where the smoothing convention is
\(\sum_{\nu\in\Lambda^*\setminus\{0\}}e^{-\pi r^2\|\nu\|^2}\le\epsilon\), \(0<\epsilon\le1/8\). For any \(S\succeq r^2 I\), Poisson summation gives the positive interval
\[
          1\le \frac{Z(S)\det\Lambda}{\sqrt{\det S}}\le1+\epsilon .  \tag{1}
\]
The target range consists of curves from the spherical baseline: on curve \(i\), enlarge only the width on \(W_i\) by \(s\in[1,L_i]\). In log-volume coordinates, a target on curve \(i\) at \(x=d_i\log s\) is written \(S_{i,x}\); its determinant root compared with the baseline is \(e^x\), and the endpoint is \(H_i=d_i\log L_i\).

Given a fresh draw from a bank entry \(D_C\) with \(C\succeq S_{i,x}\), accept it unchanged with probability
\[
               e^{-\pi\langle X,(S_{i,x}^{-1}-C^{-1})X\rangle}.     \tag{2}
\]
The accepted law is **exactly** \(D_{S_{i,x}}\). Write \(b=\tfrac12\log\det(C/r^2)\), where the determinant is that of the normalized operator on the whole space. By (1) its probability of acceptance is between
\[
           (1+\epsilon)^{-1}e^{x-b}
                 \quad\text{and}\quad (1+\epsilon)e^{x-b}.
                                                                    \tag{3}
\]
In particular the smoothing factor enters only the efficiency bound, **not** a statistical error of the ideal accepted law.

The following converse is useful. Suppose an unchanged-point acceptance rule using a single centered \(D_C\) returns the exact target conditioned on acceptance, with probability at least \(a>0\). If \(C\nsucceq S_{i,x}\), then \(S_{i,x}^{-1}-C^{-1}\) has a strictly negative quadratic direction. Some rational lattice direction is in that open cone, and along its integer multiples the target-to-proposal mass ratio is unbounded. No such acceptance rule exists. If \(C\succeq S_{i,x}\), then the maximum target-to-proposal ratio is at 0. Hence no rule can have acceptance greater than \(Z(S_{i,x})/Z(C)\), and (2) attains it. This statement concerns accepting an unchanged point drawn from one selected entry; postprocessing the draw into a different point, or sampling from an arbitrary mixture of entries within one trial, is a different model.

## 2. Fewer supplied types, with asymptotically necessary log-volume cost

Fix a log-volume allowance \(D>0\). Within curve \(i\), take at most \(\lceil H_i/D\rceil\) endpoints spaced by at most \(D\), including the last point. A request at any \(x\) uses the least stored endpoint not below it. Its acceptance is at least \(e^{-D}/(1+\epsilon)\). The zero-volume case may use a single spherical type, and the baseline can use any entry whose first endpoint is at most \(D\). This bank uses only one-place shapes.

If arbitrary multi-place bank shapes are allowed, there is a convenient improvement when many \(H_i<D\). Write \(H_i=k_iD+u_i\) with \(0\le u_i<D\). Use \(k_i\) sequential single-place endpoints above \(u_i\). Pack the remaining intervals \([0,u_i]\) into bins of total length at most \(D\), and choose one block-diagonal proposal per bin whose log-volume increment on each included block is \(u_i\). It dominates all targets in each included prefix with loss at most \(D\). Greedy consecutive bin packing gives fewer than \(1+2\sum_i u_i/D\) bins if there is any positive prefix, since each neighboring pair of consecutive completed bins has combined length greater than \(D\). With the degenerate all-zero case convention, this supplies at most \(1+2\sum_i H_i/D\) types rounded up.

**Converse for any Gaussian bank.** Suppose every target in the continuum ranges can be supplied by thinning one chosen Gaussian bank entry, with acceptance at least \(a\) on each trial. Allow arbitrary positive definite bank matrices, not necessarily diagonal in the place blocks. Put \(D_*=\log((1+\epsilon)/a)>0\). Any entry used for any target must satisfy \(C\succeq r^2 I\). Normalize \(M=C/r^2\) and, using compressions in the given orthogonal decomposition, put
\[
 y_i=-\tfrac12\log\det\big((M^{-1})_{ii}\big)\ge0,\qquad
 b=\tfrac12\log\det M\ \ge\ \sum_i y_i .
\]
Here \((M^{-1})_{ii}\) means the \(i\)-th block **after inverting the full matrix**; the determinant inequality is block Hadamard, or follows by sequential Schur complements. If the entry can serve target \(i,x\), then \(C\succeq S_{i,x}\), so its inverse block is at most \(e^{-2x/d_i}I\), hence \(x\le y_i\). Equations (1)–(3) and optimality give \(x\ge b-D_*\). Thus each entry serves only subintervals of \([\max(0,b-D_*),y_i]\) on the respective axes. The sum of their lengths over all axes is at most \(D_*\): if \(b\le D_*\), use \(\sum_i y_i\le b\); otherwise put \(w=b-D_*>0\), sum \(y_i-w\) over nonempty intervals and bound by \(b-w=D_*\) as soon as at least one exists. Consequently a bank serving all requested ranges needs at least
\[
                              \frac{\sum_i H_i}{D_*}               \tag{4}
\]
entries, and at least one even when the range contains only the origin. This makes the arbitrary-shape upper bound order-sharp for fixed acceptance probability, up to a constant and the harmless smoothing slack.

**Actual PRSD finite mesh.** For the original widths \(s_j=(1+\zeta)^j\), \(0\le j\le T\), keep one upper endpoint per \(\max(1,\lfloor1/\zeta\rfloor)\) steps for each place, including the last width. For \(0<\zeta\le1\) and \(d_i\in\{1,2\}\) the log-volume gap is at most 2, by \(\log(1+\zeta)\le\zeta\). Thus the source's \(m(T+1)\) entries, counting any repeated baseline at each of the \(m\) places, reduce to \(O(m(1+T\zeta))\) **distinct supplied types**, with exactly the original output widths and constant acceptance. The integer grouping rule needs no exact logarithm comparison. An optional shared spherical entry handles a degenerate mesh.

There is also a finite-mesh lower bound that does not rely on approximating a continuum. An entry that serves \(x>D_*\) on curve \(i\) cannot serve any other curve's positive-width request \(z\) on curve \(j\ne i\): if it did, \(b-z\ge y_i+y_j-z\ge x>D_*\). Furthermore its serving interval on curve \(i\) has length at most \(D_*\). For mesh step \(\delta_i=d_i\log(1+\zeta)\), each such interval contains at most \(1+\lfloor D_*/\delta_i\rfloor\) mesh points. Hence at least
\[
          \sum_i
          \left\lceil
             \frac{(T-\lfloor D_*/\delta_i\rfloor)_+}
                  {1+\lfloor D_*/\delta_i\rfloor}
          \right\rceil
                                                                    \tag{5}
\]
entries are needed to cover the large-width tail of the finite list, where \((u)_+=\max(u,0)\). In particular for fixed \(a,\epsilon\) and \(T\zeta\) above a sufficiently large constant this is \(\Omega(mT\zeta)\), even with non-diagonal bank matrices. The bounds do not claim an exact combinatorial optimum for a short discrete range.

## 3. Adaptive requests and the actual proof interface

At each request, the caller may use any past outputs and randomness it already has to choose the next prescribed width, but chooses it **before accessing any new proposal sample**. Conditional on that history, the bank stream at the chosen entry must still supply a fresh draw. For independent pre-sampled arrays, this holds when only previously used points are disclosed and no unopened part is inspected. It also holds for independent callable samplers. With the ideal law and independent uniforms, thinning outputs the target law conditional on that history. Thus no independence of the **sequence of requested widths** is assumed or concluded; the statement is the exact conditional transition law. It is not valid to choose the width after inspecting the same proposal or to reuse a rejected point as fresh randomness.

For a permitted bank with worst acceptance \(\underline a>0\) and prescribed total TV budget \(\delta\) for at most \(Q\) requested draws, cap each rejection loop at \(O(\underline a^{-1}\log(Q/\delta+2))\) fresh proposals. Supply each sample and each [0,1] acceptance coin with TV/absolute probability error at most a constant times \(\delta\) divided by the total cap. For the original fine mesh the selected upper endpoint is computed on the exact index (j). A finite-bit continuum interface may instead supply the chosen dominating bank index with its gap promise; it need not decide whether a bit-computable width equals a real mesh boundary. Uniform approximation of (2) to that precision requires only polynomial bit work on the explicit point representation and the given computable width-square operators with binary spectral bounds: form the exponent in the supplied chart with guard bits from the inverse norms and the point size, clip a certified negligible exponential, and in finite arithmetic constrain the acceptance probability to [0,1]. The finite checker here contains no sampler or application code. Fresh draws with polynomial-bit algorithms are an assumption; when actual pre-sampled points are supplied their bit lengths are part of the input. Capping failures and approximation events are coupled until the first disagreement, so the TV guarantee holds also for adaptively chosen requests. There is no need for a union bound over all possible fine widths. For a finite bank one can preallocate sufficient independent points for the maximum possible request count at each entry, or generate on demand; reducing the number of distinct types is **not** by itself a claim about reducing total stock draws or storage.

In PRSD the \(W_i\) are the real one-dimensional or complex paired two-dimensional places. A change to a prescribed single-place width in their mesh requires exactly the centered lattice laws tested above. The input premise \(r\ge\sqrt2 q\,\eta_\epsilon(I)\) is stronger than the smoothing premise used for (1). Thus the classical sampling interface takes a smaller bank of specified Gaussian types and can supply the fine-width draws without changing the existing response oracle interface or any of its prescribed parameters. The final hypothetical width choice in this statement has nothing to do with estimating an unknown width: it is the known requested value. We neither relax the spherical radius nor modify the use of the decision oracle, the outer quantum step, or any assumption about coherent access or stock reuse across that quantum step. We only replace the stated fresh **classical** draws conditional on known requests. No method for general decision or search Ring-LWE follows.

The rejection identity itself is standard; compare [Aggarwal–Stephens-Davidowitz on discrete Gaussian resampling](https://drops.dagstuhl.de/storage/01oasics/oasics-vol061_sosa2018/OASIcs.SOSA.2018.12/OASIcs.SOSA.2018.12.pdf) and the earlier [centered-only radix stock note](ring-lwe-centered-only-radix-gaussian-stock.md), in which thinning corrects an overshoot from a different proposal construction. The new claims here are the same-width **mesh bank compression**, the log-volume covering bounds, and their applicability to arbitrary centered Gaussian widths including non-diagonal proposal matrices in the converse. The [single shifted width lifting theorem](ring-lwe-single-width-widened-stock.md) has a different premise and can be preferable when a sampler for all shifts at the baseline is already supplied.

The finite companion checks the diagonal and non-diagonal volume inequalities, discrete mesh counting, and the exact rejection mass identity on rational weight fixtures. The general theorem uses Poisson and determinant comparisons, not those finite examples.
