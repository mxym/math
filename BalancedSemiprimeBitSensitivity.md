# A uniform four-prime difference bound and single-bit isolation of balanced semiprimes

This note proves an upper bound for pairs of prime products in which all four primes are of the same order of magnitude. Applied to the finitely many shifts arising from a single bit flip, it gives a density-one statement on the positive inputs of a specific exact recognition problem. It does not give any procedure for recovering factors.

## 1. The counting and recognition statements

**Uniform counting bound.** Fix \(0<a<b\) and \(C>0\). For each integer \(h\) with \(0<|h|\le CX^2\), the number of ordered prime quadruples \(u,v,r,w\in[aX,bX]\) satisfying \(uv-rw=h\) has the uniform upper bound
\[
 \ll_{a,b,C}\frac{X^2}{(\log X)^4}
        \prod_{\substack{t\mid h\\t\ {\rm odd\ prime}}}\frac{t}{t-1}.    \tag{1}
\]
In particular there is no shift-dependent factor for \(h=\pm 2^j\).

**Exact bit queries.** Fix \(R>1\). On the length-\(n\) binary inputs in \([2^{n-1},2^n)\), let \(f_{n,R}\) recognize integers \(z=pq\) with distinct primes \(p<q\le Rp\). The leading bit on this domain is fixed, and the other \(n-1\) positions, including the least significant bit, are variable. All but a proportion \(O_R(1/n)\) of the positive inputs have no positive neighbor under one allowed bit flip. On each of these inputs, every exact deterministic adaptive decision tree for \(f_{n,R}\) must inspect all \(n-1\) variable positions.

This is a statement about the final variable bit on almost all positive inputs, not the first linear lower bound. Indeed even the elementary condition of avoiding divisibility by \(3\) implies that any exact accepting path must inspect all but at most one of the variable bits: any two unread binary bits have nonzero weights of sign \(\pm1\bmod3\); their four assignments attain all three residues modulo \(3\), and one is a negative completion.

## 2. Counting with a fixed prime modulus

Write \(I=[aX,bX]\cap\mathbb Z\) and \(J=|I|\). In (1), there are at most two prime values \(r\in I\) dividing \(h\) for sufficiently large \(X\), since three would have product bigger than \(CX^2\). For such an \(r\), the congruence \(uv\equiv0\bmod r\) forces \(u=r\) or \(v=r\) when both \(u,v\) are prime. The other prime variable determines \(w\) uniquely. The total from these \(r\) is \(O_{a,b,C}(X/\log X)\), negligible in (1).

Fix now \(r\in I\) prime with \(r\nmid h\). Consider all integer pairs \(u,v\in I\) with \(uv\equiv h\bmod r\), and put \(w=(uv-h)/r\). We **drop** the range condition on \(w\) for the upper-bound sieve; all original prime solutions remain among the pairs with no small prime divisor of \(uvw\). The enlarged set allows negative or zero \(w\), which causes no issue for divisibility or the upper bound.

For any odd prime \(t\ne r\), the condition \(t\mid uvw\) is the union of \(u=0\), \(v=0\), and \(uv=h\) modulo \(t\). The first two sets have union size \(2t-1\). The third is disjoint from them and of size \(t-1\) if \(t\nmid h\), and equals their union if \(t\mid h\). Thus the number \(\omega_h(t)\) of bad residue pairs is \(3t-2\) for \(t\nmid h\) and \(2t-1\) for \(t\mid h\). We do not sift at \(2\). For odd squarefree \(d\) coprime to \(r\), there are \(\omega_h(d)=\prod_{t\mid d}\omega_h(t)\) bad pairs modulo \(d\), by CRT; set \(g(d)=\omega_h(d)/d^2\).

For each pair of prescribed residues \((\alpha,\beta)\bmod d\), the number of modular hyperbola pairs
\[
 u,v\in I,\qquad u\equiv\alpha,\quad v\equiv\beta\pmod d,\qquad uv\equiv h\pmod r
\]
is
\[
 \frac{r-1}{r^2}\frac{J^2}{d^2}+O_{a,b}(X^{1/2}(\log X)^2).           \tag{2}
\]
Here is the uniform calculation. Fourier-expand the two progression indicators modulo the prime \(r\), as counting functions if a residue is visited more than once. The sum over \(x\in(\mathbb Z/r\mathbb Z)^\times\) is a complete Kloosterman sum with parameters \(s,t'h\), where \(s,t'\bmod r\) are the two Fourier indices. Its zero-index value is \(r-1\); its other values are \(O(\sqrt r)\) by Weil (when just one index is zero the bound holds by an elementary complete character sum). In either progression, the absolute sum of all Fourier coefficients is \(O(r\log r)\): the zero coefficient is \(O_{a,b}(r)\), and for the other indices use the geometric-sum bound and the permutation of nonzero indices by \(d\bmod r\). Each progression has supply \(J/d+O(1)\), so replacing the product of the two supplies in the zero-index term by \(J^2/d^2\) changes the count by \(O_{a,b}(1)\). These estimates give (2) with no dependence on \(h\) as long as \(r\nmid h\).

Writing \(A_d\) for the number in the full modular-hyperbola set with \(d\mid uvw\), sum (2) over the bad residue pairs. We obtain
\[
 A_d=J_r g(d)+E_d,\qquad J_r=(r-1)J^2/r^2\ll_{a,b} X,\qquad
 |E_d|\ll_{a,b}d^2 X^{1/2}(\log X)^2.                                 \tag{3}
\]
All errors are uniform in the shift and in the modulus \(d\) coprime to \(r\), in particular in the range below.

## 3. The upper-bound sieve and its size

Let \(z=X^{1/20}\) and let \(\mathcal P(z)\) be the product of the odd primes at most \(z\). For large \(X\), \(z^2<r\). Each original prime solution has \(uvw\) coprime to \(\mathcal P(z)\). We give details of the Selberg upper bound to make the power and uniform error explicit.

On squarefree divisors \(d\) of \(\mathcal P(z)\), let \(G_0(d)\) be the multiplicative function with \(G_0(t)=g(t)/(1-g(t))\) at odd primes; these values are positive. Put \(G=\sum_{d\mid\mathcal P(z),\,d\le z}G_0(d)\). Choose real weights \(\lambda_d\) supported on \(d\mid\mathcal P(z),d\le z\) with \(\lambda_1=1\). The sum over all pairs of
\[
 \left(\sum_{d\mid uvw}\lambda_d\right)^2
\]
majorizes the sifted count. Its main term from (3) is \(J_r\sum_{d,e}\lambda_d\lambda_e g([d,e])\). Because \(g([d,e])=g(d)g(e)/g((d,e))\) and \(1/g(m)=\sum_{\ell\mid m}1/G_0(\ell)\) for squarefree \(m\), this quadratic form equals \(\sum_{\ell}y_\ell^2/G_0(\ell)\), with \(y_\ell=\sum_{\ell\mid d}\lambda_dg(d)\). Take \(y_\ell=\mu(\ell)G_0(\ell)/G\) for eligible \(\ell\le z\) and zero otherwise, and invert this relation on the divisibility poset. It gives \(\lambda_1=1\), main quadratic form \(1/G\), and
\[
 |\lambda_d|=
 \left(\prod_{t\mid d}(1-g(t))^{-1}\right)
  G^{-1}\sum_{\substack{k\mid \mathcal P(z),\, k\le z/d\\(k,d)=1}} G_0(k)
 \le1.
\]
For the inequality, multiply each eligible \(k\) by every \(e\mid d\); these products are distinct, at most \(z\), and their total weight is the numerator because \(\sum_{e\mid d}G_0(e)=\prod_{t\mid d}(1-g(t))^{-1}\). The error from (3), summing over \(d,e\le z\), is \(O(z^6 X^{1/2}(\log X)^2)=O(X^{4/5}(\log X)^2)\). This uses \([d,e]\le z^2<r\), so every required distribution estimate applies. The sifted count is therefore
\[
 \ll J_r/G+X^{4/5}(\log X)^2.                                         \tag{4}
\]

At an odd prime \(t\), direct substitution gives \(G_0(t)\ge3/t\) for \(t\nmid h\) and \(G_0(t)\ge2/t\) for \(t\mid h\). Put \(c_t=3\) or \(2\) accordingly. Let \(y=z^{\delta}\) with \(\delta>0\) an absolute sufficiently small constant. The weights \(\prod_{t\mid d}c_t/t\) over odd squarefree products using only \(t\le y\) have total product \(W=\prod_{3\le t\le y}(1+c_t/t)\) over primes. Normalize them to a probability distribution on \(d\). The expected \(\log d\) is \(\sum_{3\le t\le y}c_t\log t/(t+c_t)\ll\log y\); choose \(\delta\) so that it is at most \(\tfrac12\log z\). By Markov at least half the weighted mass has \(d\le z\), proving \(G\ge W/2\). Mertens' theorem and \((1+2/t)/(1+3/t)\ge 1-1/t\) give
\[
 G\gg (\log z)^3\prod_{\substack{t\mid h\\t\ {\rm odd\ prime}}}(1-1/t).
\]
Consequently (4) is \(O(X(\log X)^{-3}\prod_{t\mid h,\,t>2}t/(t-1))\); its error is smaller even with the prime product replaced by \(1\). There are \(O(X/\log X)\) choices of the fixed prime \(r\). Add the \(r\mid h\) cases to prove (1), with the same constant throughout \(0<|h|\le CX^2\).

## 4. The fixed-length bit consequence

Put \(Y=2^n\), \(X=\sqrt Y\). All positive inputs \(pq\in[Y/2,Y)\), \(p<q\le Rp\), have both factors in \([a_RX,b_RX]\) for fixed positive \(a_R,b_R\) (one can take \(a_R=(2R)^{-1/2}\), \(b_R=\sqrt R\)). There are \(\gg_R Y/(\log Y)^2\) positives: choose two fixed disjoint prime-factor boxes around a constant \(tX\) with \(t^2\in(1/2,1)\), sufficiently narrow to force the product and ratio conditions. The ordinary PNT in each box supplies the asserted number of distinct products.

The least significant bit flip changes odd parity to even, giving a negative for all sufficiently large \(n\), since no positive can have the factor \(2\) in the allowed factor range. Every other variable flip is at some position \(1\le j\le n-2\) and changes the integer by \(+2^j\) or \(-2^j\). These flips preserve the leading bit, so there is no out-of-domain flip among the variable bits. The pair bound (1) at each such shift is \(O_R(Y/(\log Y)^4)\), uniformly for the entire growing position range; each pair of positives yields ordered prime variables in the required interval. Summing over signs and positions shows that the number of positives having any positive variable-bit neighbor is \(O_R(Y/(\log Y)^3)\), a proportion \(O_R(1/n)\) of the positives.

If an accepting path of a deterministic adaptive tree skips a variable position of an isolated positive, the input obtained by flipping that position follows the exact same path and is accepted too. This is impossible. Thus every variable position is read there. The fixed leading bit is **not** counted in this model. If instead the predicate is defined on the full \(n\)-cube and extended by zero to words with leading zero, the leading flip is also a negative and the same positives have sensitivity \(n\) for that extension. The result says nothing about leading flips for a predicate that accepts balanced semiprimes of different lengths without the fixed length restriction.

## Precedents and limits

- T. Tao, [A remark on primality testing and decimal expansions](https://arxiv.org/abs/0802.3361), already connects digitally delicate primes, Boolean sensitivity, and the necessity of reading all digits; it obtains a positive proportion for the prime predicate and credits earlier binary work of Cohen–Selfridge and Sun. J. Hopper and P. Pollack, [Digitally delicate primes](https://arxiv.org/abs/1510.03401), study further digit insertion requirements for primes. The decision-tree implication here is the same elementary sensitivity implication; the new input is the density-one arithmetic estimate for the balanced semiprime predicate.
- A. Nevo and P. Sarnak, [Prime and almost prime integral points on principal homogeneous spaces](https://arxiv.org/abs/0902.0692), give fixed-determinant affine-sieve upper bounds with determinant-dependent constants. J. Chapman and A. Mudgal, [Counting \(2\times2\) integer matrices with a given determinant](https://arxiv.org/abs/2509.20259), obtain uniform determinant counts for integer entries, not four prime entries. N. Evans, [Correlations of almost primes](https://arxiv.org/abs/2102.12297), obtains restricted-factor asymptotics for almost all shifts with different factor-sizing conditions. These do not give the required uniform pointwise bound in the balanced four-prime box.
- A. Weil, [On some exponential sums](https://doi.org/10.1073/pnas.34.5.204), supplies the complete Kloosterman bound. For the usual rectangular completion, see T. H. Chan and I. E. Shparlinski, [On the concentration of points on modular hyperbolas and exponential curves](https://doi.org/10.4064/aa142-1-5), formula (1). The use of arithmetic progression weights and the sieve is made explicit in Sections 2 and 3.

This is only a fixed-length **exact deterministic decision-tree** theorem and an analytic upper bound. It makes no claim about randomized or approximate recognition, unrestricted computational time, factor recovery, or a positive lower bound for a particular prime-product difference.
