# A precision-sensitive refinement for conditional quadratic Clifford overlaps

The fixed-error result in [FactorRankDefectGaussReadout.md](FactorRankDefectGaussReadout.md) reduces the estimation task to parameter averages of
\[
       h(x)=2^{-3b/2}\sum_{s,t\in\mathbb F_2^b}
                     (-1)^{F_x(s)+G_x(t)+s^{\mathsf T}t}.
       \tag{1}
\]
Here \(x\) is uniform, \(F,G\) are quadratic in their own integration variables and are given by bounded joint-degree Boolean polynomials. Its fixed-error proof allowed the needed Boolean generator degree to grow with the accuracy. This note gives a new quantitative bound by enforcing all matrix chart conditions with one Fourier projector, not by representing their conjunction as a Boolean polynomial.

**Theorem.** Let \(C(x),A(x)\) denote the two alternating polar matrices, set \(D(x)=I+C(x)A(x)\), and let \(\delta(x)={\rm rank}\,D(x)\). Given an integer \(0\le k\le b\), the truncated amplitude
\[
             \mathbb E_x\, 1[\delta(x)\le k]h(x)
       \tag{2}
\]
is deterministically approximable to any additive \(\epsilon\in(0,1/4)\) in
\[
     2^{O_d((k+1)\log(N/\epsilon)+k^2)}
       \tag{3}
\]
bit operations, where \(N\) is the explicit input length and \(d\) is a fixed joint degree bound. Thus at unrestricted defect, taking \(k\) of order \(\log(1/\epsilon)\) yields quasi-polynomial time for inverse-polynomial precision. If the conditional rank defect is bounded by a fixed \(k\) on the contributing slices, precision inverse polynomial in \(N\) is attainable in deterministic polynomial time, without any assumption of conditionally exact outputs.

The same bounds carry to the real and complex Clifford overlaps, affine supports and fixed directions of that note. A coherent label ambiguity factor \(2^\ell\) multiplies the needed internal precision by its reciprocal; the unrestricted inverse-polynomial quasi-polynomial bound therefore still allows \(\ell=O(\log N)\). This is a restricted bounded-degree quadratic-overlap result, not a precision claim about arbitrary two-layer cubic quantum circuits or general BQP.

## 1. What is truncated

The polar of the \(2b\)-bit sum in (1) is
\(\begin{psmallmatrix}C&I\\I&A\end{psmallmatrix}\). Eliminating one set of variables gives rank \(b+\delta\), so the quadratic Gauss bound is \(|h(x)|\le 2^{-\delta/2}\). Consequently the absolute tail removed by (2) is at most \(2^{-(k+1)/2}\), or zero when \(k=b\). When using a cutoff for the full average, reserve part of the requested error for this tail.

## 2. An exactly balanced probe estimator with uniform vectors

For clarity first use truly uniform independent binary rows/columns in \(S,T,W_0\), with sizes \(k\times b,b\times k,b\times k\), respectively. Let \(H=SDT\) and \(j={\rm rank}\,H\). Choose a fixed \(j\)-row, \(j\)-column nonsingular minor \(H_{I,J}\) from the small matrix, including the empty minor. Put
\[
       E=(DT)_{:,J},\qquad L=H_{I,J}^{-1}(SD)_{I,:},\qquad T_* = T_{:,J}.
\]
Keep the slice of a selected chart only if \(D=EL\). This equality is equivalent to \(j=\delta\): one direction follows from \(\delta\le j\) and \(j\le\delta\); for the other, \(DT_{:,J}\) spans the image of \(D\) and the selected \(S\) rows determine the coordinates uniquely. On those slices \(T_*^{\mathsf T}\) is injective on \({\rm im}D^{\mathsf T}\) because \(T_*^{\mathsf T}D^{\mathsf T}=E^{\mathsf T}\).

The exact nullity \(r\) of \(A\) can now be read from one more small matrix:
\[
        Z_* = T_*^{\mathsf T} A E,\qquad r=j-{\rm rank}\,Z_* .
       \tag{4}
\]
In fact \(A D=D^{\mathsf T}A\) shows that \(A({\rm im}D)\subseteq{\rm im}D^{\mathsf T}\), and every vector in \(\ker A\) lies in \({\rm im}D\) since \(D\) acts as identity there. Thus the monitored rank is exactly the rank of \(A\) on \({\rm im}D\). In particular \(0\le r\le j\) and \(b+r\) is even.

Take the first \(r\) columns of \(W_0\) for \(W\) and try the bordered alternating polar \(A'=\begin{psmallmatrix}A&W\\W^{\mathsf T}&0\end{psmallmatrix}\). On the slice \(D=EL\), the compressed-system argument from the preceding note applies. Explicitly, to solve \(A v+W q=a_0,\ W^{\mathsf T}v=a_1\), put \(l=Lv\), \(v=Ca_0+El+CWq\), and solve
\[
\begin{aligned}
 (T_*^{\mathsf T} A E)l + (T_*^{\mathsf T}D^{\mathsf T}W)q &= T_*^{\mathsf T}D^{\mathsf T} a_0,\\
 (I+LE)l+ LCWq &= LC a_0,\\
 W^{\mathsf T}El+W^{\mathsf T}CWq &= a_1+W^{\mathsf T} C a_0 .
\end{aligned}
       \tag{5}
\]
The matrix of (5), of height \(2j+r\) and width \(j+r\), has full column rank exactly when \(A'\) is invertible. This follows from the substitution in both directions: the first equation, after projecting injectively on \({\rm im}D^{\mathsf T}\), is the original top equation; the second ensures \(l=Lv\); the last is the original bottom equation. The border with exactly \(r=\dim\ker A\) is invertible if and only if \(W^{\mathsf T}\) is injective on \(\ker A\). Necessity holds by testing a vector in \(\ker A\) killed by the pairing; sufficiency follows by first pairing the top equation in the homogeneous system against \(\ker A\).

If the rank and border tests pass on a slice, its contribution is \(h(x)\), evaluated by Fourier fixing the border variables to zero. Specifically a factor \(2^{-r/2}\) times an average over \((s,\mu)\in\mathbb F_2^b\times\mathbb F_2^r\) gives \(h(x)\), and its sign is the sum of the separate phase \(F_x(s)+G_x(0)\) and the Arf sign of the nonsingular form on \((t,q)\) with polynomial
\[
 G_x(t)+G_x(0)+t^{\mathsf T}Wq+s^{\mathsf T}t+\mu^{\mathsf T}q.
       \tag{6}
\]
The identity comes from \(\mathbb E_\mu(-1)^{\mu^{\mathsf T}q}=1[q=0]\), with the magnitude \(2^{(b+r)/2}\) of each extended Gauss sum. In particular the accepted slice gives this exact value independently of which successful probes occurred.

For uniform probes and a fixed \(x\) with \(\delta=j\le k\) and nullity \(r\), the probability of acceptance is
\[
       \pi_{j,r}=p_j(k)^2p_r(r),
 \qquad p_i(t)=\prod_{u=0}^{i-1}(1-2^{u-t}).
       \tag{7}
\]
Indeed \(DT\) first has full image with probability \(p_j(k)\); conditional on any such \(T\), \(S\) injects that image with the same probability. The independent first \(r\) columns of \(W_0\) give an invertible \(r\)-square pairing with probability \(p_r(r)\). These probabilities use the standard count of full-dimensional independent column sequences in a uniformly sampled \(t\)-row binary matrix. They do not depend on the orientations of the subspaces or on the choice of minor as long as the compression has succeeded. All \(\pi_{j,r}\ge 1/64\): every nonempty product is at least \(\prod_{v=1}^{\infty}(1-2^{-v})\ge \tfrac12(1-\sum_{v\ge2}2^{-v})=\tfrac14\), and empty products are one. Thus using a weight \(1/\pi_{j,r}\) on an accepted slice is unbiased with bounded overhead. A slice of defect \(>k\) has no accepted chart regardless of probes.

## 3. Two explicit derandomizations, with degree independent of cutoff

**Probe seeds.** Use an explicit \(\eta\)-biased family of \(b\)-vectors, as in the preceding note, whose size is \((O(b/\eta))^{O(1)}\). A push-forward onto any \(i\)-dimensional space is within total variation \(2^{i-1}\eta\) of uniform, by Fourier inversion. For fixed \(x\) with defect \(\le k\), every probe in the first full-image test is used only through a fixed \(j\)-dimensional linear map, every probe in the second test through another \(j\)-dimensional map, and the border test uses an \(r\)-dimensional map. In the second test one may condition on \(T\); when \(T\) succeeds its image is the same fixed \({\rm im}D\). By independent product coupling, the first, second, and third success probabilities differ from their uniform versions by a total at most \(3k\,2^k\eta\). High-defect slices are still rejected identically. Choose \(\eta\) a sufficiently small constant times \(\epsilon/((k+1)2^k)\). The fixed weight bound 64 then limits bias from these distributions to a prescribed fraction of \(\epsilon\), and we enumerate all \(3k\) probe vectors from their finite family. For \(k=0\) this is an empty tuple and \(\delta=0\) is tested only by the residual.

**Slice and sign seeds.** Fix a probe tuple. Enumerate formal charts by assigning values to \(H\), then \(Z_*\), then the coefficient matrix of (5); each matrix has \(O(k^2)\) entries. Skip assigned values when a rank, dimension or parity check requires rejection, and choose a square independent row minor of (5) from its assigned matrix on the remaining charts. With these assignments frozen, (5) and \(v=Ca_0+El+CWq\) give an entrywise bounded-degree function for \((A')^{-1}\) on chart-valid slices. Importantly, the degree bound does not depend on the size of any matrix: each expression uses only a fixed number of matrix products of bounded-degree input matrices, with the inverses of the small assigned matrices treated as constants. Even for growing \(k\), the sign extension from the preceding note has bounded degree independent of \(k\): lift integer coefficient functions, extract the second bit of \(NJ-I\) to get \(N^{-1}\bmod4\) on the chart, then extract the third bit of the mod-eight determinant expression. The coefficients and the two size-independent bit-index bounds control the degree. Polynomial-size bounded-degree ANF lifts are available, or use the lifted bounded-degree arithmetic formulas without canonicalizing the whole 0/1-valued functions pointwise.

To select the correct chart, let \(R_{\rm chart}(x)\) concatenate the residuals of the three assigned small matrices and **all** entries of \(D+EL\). Each bit has bounded degree independent of \(k\), on the full parameter cube with the chart constants fixed. Instead of constructing a possibly high-degree conjunction, multiply the sign for the chart by another sign \((-1)^{w^{\mathsf T}R_{\rm chart}(x)}\) with an independent uniform binary vector \(w\). Its uniform \(w\)-average is precisely \(1[R_{\rm chart}(x)=0]\). It works also on charts with singular \(A'\) outside the residual-zero subset, since the sign extension is defined on the full cube and does not use \(w\). In particular this makes wrong low-rank guesses contribute exactly zero to the ideal average. The augmented exponent to be fooled in the *joint* variables \((x,s,\mu,w)\) is still of bounded degree independent of \(k\). Any original affine-support consistency projector can be included with another block of independent \(w\) bits without changing the degree bound except by the fixed input degree.

The number of charts is \(2^{O(k^2)}\); the number of bits being fed to a generator is \(N^{O(1)}\). By the [Viola low-degree polynomial generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf), average each needed Boolean sign using seed length \(O_d(\log N+k^2+\log(1/\epsilon))\): request per-term accuracy \(\epsilon\,2^{-O(k^2)}\) to cover summation over the charts and the bounded weights. There is no error multiplier equal to the number of probe tuples, since their contributions are averaged. All rational weights in (7) have \(O(k^2)\) bit length. Approximate \(2^{-r/2}\) per chart to adequate rational accuracy, with \(O(k^2+\log(1/\epsilon))\) bits. Multiplying the running time by the count \((O(b/\eta))^{O(k)}\) of probe tuples gives (3). The argument uses explicit finite-field arithmetic to construct the biased vector family, as in the preceding note, and no assumed oracle.

## 4. Range and verification

The deterministic running time is polynomial in \(N\) and \(1/\epsilon\) for a fixed \(k\), even on inputs where no rank promise is made if one asks for the *truncated* value. If \(C,A\) have bounded-degree polynomial entries, the condition \({\rm rank}(I+CA)\le k\) on **all** \(x\) is itself checkable in polynomial time for fixed \(k\): test the polynomial identities of its \(k+1\) minors, each with bounded ordinary Boolean degree. Checking the values on words of Hamming weight at most that degree suffices by Boolean Möbius inversion. For the clipped affine extension this tests all formal parameters, a sufficient condition; we do not assert that a bound only on consistent parameters can always be certified this way.

This supplement uses the earlier algebraic chart and Arf lemma, but the precision change is essential: the new exact projections hide arbitrarily many consistency bits inside **one low-degree exponent**, and the rank-dependent unbiased weight removes accuracy dependence from the *number* of probes for fixed \(k\). This is not a general derandomization for BQP. The normal companion replay checks the exact weighted probabilities, the compressed nullity identity and the cancellation of false low-rank charts on small instances separately from any pseudorandom claim.
