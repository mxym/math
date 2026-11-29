# Bit precision of the declared same-width ring forward density

A near-uniform forward law can have a cheap certified density at one requested precision and a counting-hard density at a finer one. We separate these two claims in the *same* spherical dyadic coefficient model. At broad heat, truncating by dual integer energy gives a deterministic high-bit algorithm whenever the ratio of requested bits to heat stays bounded. But taking only polynomially more bits is already #P-hard for six dimension-fixed sparse unit rows, even though their density is uniformly exponentially close to Haar. The hard task is evaluating a given probability density, not optimizing, estimating, or returning a label.

## 1. Model and statements

For \(q\ge2\) let \(R=(\mathbb Z/q)[X]/(X^d+1)\), with \(d\) a power of two. The number \(\ell\) of response rows is explicit and \(D=\ell d\). Let \(A\in R^\ell\) be supplied by its coefficients, and \(M\in(\mathbb Z/q)^{D\times d}\) be its known coefficient map. Fix a stipulated uniform input \(S\in(\mathbb Z/q)^d\). At a given rational argument \(y\in\mathbb T^D\), consider
\[
 \begin{split}
 f_t(x)&=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j x},\\
 F_{A,t}(y)&=q^{-d}\sum_{s\in(\mathbb Z/q)^d}
                         \prod_{i=1}^{D}f_t(y_i-(Ms)_i/q).
 \end{split}                                                       \tag{1}
\]
Here \(t>0\) is the common scalar Fourier heat, rational in binary, and the density is relative to Haar probability. As usual, the dyadic canonical spherical noise becomes a product coefficient heat after a fixed rescaling, so this is the supplied uniform-input forward mixture in the standard same-width dual Ring-LWE format. All arguments are stipulated in the computational problem; they are not required to be generated under any experiment with an unknown input.

We seek an absolute \(2^{-P}\) approximation to \(\log F_{A,t}(y)\) for an explicit accuracy request \(P\ge1\). A bit-polynomial precision result is polynomial in the number \(P\) of requested bits, not in \(2^P\).

**Uniform positive algorithm.** Suppose \(t\ge4\lceil\log_2(16D)\rceil\), and put
\[
                     K=\lfloor 2(P+8)/t\rfloor .
\]
There is a deterministic bit algorithm of cost
\[
        (1+2D\sqrt{\max(1,K)})^{O(K)}
               \operatorname{poly}(\text{input length}+P)         \tag{2}
\]
for this forward density, uniformly over all the specified arguments, including arbitrary rational phases. In particular it is polynomial if \(P/t\) is bounded. It uses no modulus factorization, no assumption about actual uniformity of the public rows, and no enumeration of labels.

**High-bit obstruction.** At \(q=3\), take \(d=W^2\) with \(W\ge8\) a power of two. Six distinct weight-two unit rows are fixed by \(d\), and the heat and accuracy can be fixed by \(d\) as well:
\[
                         t=64d,\qquad P=512d^2 .                   \tag{3}
\]
For this family, evaluating \(\log F_{A,t}(y)\) to error \(2^{-P}\), as \(y\) varies over explicit phases in \((\tfrac13\mathbb Z/\mathbb Z)^{6d}\), is #P-hard, with a single-call deterministic polynomial-time reduction from the #P-complete grid counting problem below. The oracle can return *any* ordinary polynomial-length dyadic representation within the prescribed absolute error. On the other hand the same family, for every \(y\) on the entire torus, has
\[
                       |\log F_{A,t}(y)|\le 36d e^{-64d}.           \tag{4}
\]
Thus its coarse uniform evaluation is trivial, despite the high-bit obstruction. The statements do not determine all intermediate regimes of \(P/t\), do not give an average-case hardness result, and do not say that approximating an actually drawn response law at ordinary accuracy is hard.

## 2. Certified dual-energy truncation

Expanding the positive product heat and averaging over the stipulated finite uniform source gives the exact complex Fourier series
\[
 F_{A,t}(y)=\sum_{\substack{k\in\mathbb Z^D\\M^{\mathsf T}k=0\bmod q}}
             e^{-t\|k\|_2^2}\,e^{2\pi i k^{\mathsf T}y}.
                                                                    \tag{5}
\]
The indicator uses a finite-character sum on the additive input module. It holds also for singular public maps or composite \(q\). Absolute summability justifies exchanging the series with the finite average.

With \(\Theta(u)=\sum_{j\in\mathbb Z}u^{j^2}\), the tail beyond squared norm \(K\) is bounded in absolute value by
\[
           e^{-t(K+1)/2}\Theta(e^{-t/2})^D
                 \ <\ 2e^{-t(K+1)/2} .                            \tag{6}
\]
Indeed \(e^{-t/2}\le(16D)^{-2}\), \(\Theta(u)\le1+4u\) on \(u\le1/2\), and the energy of an omitted integer vector is at least \(K+1\). With the displayed \(K\), the bound is below \(2^{-P-7}\). The same bound at \(K=0\) gives a uniform lower bound \(F_{A,t}\ge1/2\) in the stated regime. The retained terms are real after pairing \(k,-k\), or can be computed individually with their cosines.

An integer vector of squared norm at most \(K\) uses at most \(K\) nonzero coordinates, each of absolute value at most \(\lfloor\sqrt K\rfloor\). Enumerate the support and its values, checking the energy and the modular condition in (5) exactly. This gives the count in (2). Evaluation of each cosine at its exactly reduced rational phase and each real exponential is ordinary bit-polynomial real arithmetic; use \(P+O(1+\log(\#\mathrm{terms}))\) guard bits for their sum and for the final logarithm. A large binary-encoded \(t\) can only decrease \(K\); exponents below the error budget are bounded directly instead of representing exponentially many integer digits. The lower bound \(1/2\) controls the logarithm. This proves (2). This method does not imply bit-polynomial time when \(P/t\) grows. Earlier [typical point evaluation](ring-lwe-typical-forward-and-monotone-width.md) and [local mixed real–Fourier evaluation](ring-lwe-mixed-real-fourier-forward.md) give different promises and accuracy regimes.

## 3. Six fixed rows give a Potts polynomial without selecting any label

Index the \(d\) coefficients by the vertices of a \(W\times W\) square grid, \(i=x+Wy\), \(0\le x,y<W\). Choose the six rows
\[
                    a_{h,j}=X^j(1-X^h),\qquad
                    h\in\{1,W\},\quad j=0,1,2.                    \tag{7}
\]
These depend only on \(d\). They are distinct sparse units: the signed monomial is a unit and the geometric sum for \(1-X^h\) gives \(1-X^d=2\), invertible modulo 3. This is the same phase placement architecture as in [fixed dyadic likelihood hardness](ring-lwe-constant-row-likelihood-hardness.md), but here the forward sum, not its largest summand, is the object of interest.

Use [Farr's #P-completeness of counting 3-colorings of subgraphs of the square grid](https://doi.org/10.1017/S0963548305007364). Given such an explicitly placed graph, enclose it in a polynomial-size square of side a power of two at least eight. If the input coordinates are sparse and large, replace distinct \(x\)-coordinates by their ranks and likewise for \(y\); this preserves every existing nearest-neighbor edge, and newly adjacent pairs are not marked as edges. Pad the remaining coefficient vertices as isolated vertices. Call the resulting graph \(G\) on \(d\) vertices, with \(m\le2d\) active edges. The padded coloring count can be divided by the known power of 3 for the extra isolated vertices.

At a directed active grid bond from \(i-h\) to \(i\), the \(i\)-th coefficient of \((1-X^h)s\) is the difference \(s_i-s_{i-h}\). For each pair \((h,i)\) use the same unshifted response prescription on the three copies: phases \((0,0,0)\) for an active edge, and \((0,1/3,2/3)\) otherwise. The inactive prescription includes every wraparound, twisted, or nongrid position. To obtain the actual observation argument for row \(a_{h,j}\), apply the signed monomial shift \(X^j\) to the prescribed vector for that copy. The product noise is even and invariant under signed permutations, so this is precisely the unshifted product evaluation in the three copies.

Write \(b=e^{-t}\), \(f_0=f_t(0)\), \(f_1=f_t(1/3)=f_t(2/3)\), and \(w=(f_0/f_1)^3>1\). At an inactive location the three phases give the same factor \(f_0 f_1^2\) for **every** coefficient residue; only additivity of the grid and evenness of the noise are used. At an active location the factor is \(f_1^3 w^{\boldsymbol1_{\{s_i=s_{i-h}\}}}\). Hence
\[
 \begin{split}
 P_G(w)&=\sum_{s\in\{0,1,2\}^d} w^{m_{\rm mono}(s)},\\
 C&=(f_0 f_1^2)^{2d-m} f_1^{3m},\\
 F_{A,t}(y)&=3^{-d} C P_G(w).                                     \tag{8}
 \end{split}
\]
Here \(m_{\rm mono}(s)\) counts the active edges with equal colors. All coefficients of this polynomial are nonnegative integers. The usual Potts partition polynomial is classical; the identity in (8) is its occurrence in this supplied Gaussian forward density at a fixed dimension-dependent design, without generating or recovering any input. In particular \(P_G(0)\) is the number of proper colorings.

## 4. One real evaluation and an integer coefficient recovery, with certified bits

At \(b\le1/100\),
\[
 f_0=1+2b+\tau_0,\qquad f_1=1-b+\tau_1,\qquad
                 |\tau_i|\le3b^4 .
\]
For instance the \(j\ge2\) squares have successive increments at least five. Consequently \(x=w-1\) satisfies \(b\le x\le32b\) (first bound the ratio minus one using \(f_0-f_1\in[2b,4b]\), then cube the ratio). More generally \(|f_t(u)-1|\le3b\) on the entire circle, so \(|\log f_t(u)|\le6b\). Every product summand in the normalized density (1) is between \(e^{-6Db}\) and \(e^{6Db}\). The same holds for its average, proving (4); it also bounds \(|\log C|\le36d b\) in (8).

Expand at \(w=1\):
\[
                 P_G(1+x)=\sum_{j=0}^{m} A_j x^j,\qquad
                 0\le A_j\le 3^d 2^m\le B:=2^{4d}.               \tag{9}
\]
This is the binomial expansion of each monomial; those \(A_j\) are integers, not approximated combinatorial counts. Take \(t,P\) from (3). Request only one approximate logarithm \(\widehat L\) of \(F_{A,t}(y)\), at error \(2^{-P}\), on the explicit word above. Compute dyadic \(\widehat x\) and \(\widehat L_C\) within \(2^{-P}\) of \(x,\log C\) by scalar theta sums and elementary real arithmetic. This is polynomial in \(d,P\): for \(f_0,f_1\) the cosine coefficients are exactly \(2,-1\) according to the phase residue, and the real series tails are geometric or better; the functions are bounded away from zero. Choose \(\widehat Z\) within absolute \(2^{-P}\) of \(3^d e^{\widehat L-\widehat L_C}\).

Since \(|\log F|+|\log C|\ll1\), it follows from (8) and the derivative of the exponential on a fixed compact interval that
\[
              |\widehat Z-P_G(1+x)|\le 2^{2d+4-P}.
\]
For large \(d\) (and in particular \(d\ge64\) here), \(b>2^{-2t}\) since \(e<4\). Thus \(2^{-2t-1}\le\widehat x\le33e^{-t}<1/4\), and the error in replacing \(x\) by \(\widehat x\) in (9) is at most \(2B\,2^{-P}\), using \(\sum_{j\ge1}j(1/4)^{j-1}<2\). In particular
\[
 |\widehat Z-P_G(1+\widehat x)|\le 2^{4d+8-P},\qquad
 2^{4d+8-P}\widehat x^{-m}
        \le 2^{4d+8-P+(2t+1)2d}<1/16 .
                                                                    \tag{10}
\]
Also \(B\widehat x/(1-\widehat x)<1/16\), since \(t=64d\).

Recover \(A_0,A_1,\ldots,A_m\) exactly by rounding successively to the nearest integer. After recovering \(A_0,\ldots,A_{j-1}\), divide \(\widehat Z-\sum_{k<j}A_k\widehat x^k\) by \(\widehat x^j\). Its distance to \(A_j\) is less than \(1/8\): the first part of the error is bounded by (10), and the unknown higher-degree part by \(B\widehat x/(1-\widehat x)\). Dyadic arithmetic, or exact rational arithmetic for each division, has polynomial intermediate bit sizes since the exponent \(j\) and all dyadic lengths are polynomial. Finally evaluate \(P_G(0)=\sum_j(-1)^j A_j\) as an integer and remove the isolated-vertex padding. This uses neither multiple oracle scales nor an equality test of transcendental real numbers. In particular it remains valid if the oracle's errors are adversarial within the requested allowance. Exact #P-hardness of Potts/Tutte evaluations does not directly give this single finite-accuracy logarithm claim; (9)–(10) supply that precision argument. Radix recovery from a highly accurate theta value already appeared in [constant-width centered theta hardness](constant-width-theta-precision-hardness.md), for more general positive quadratic forms. The additional restriction here is the actual common spherical heat, ternary rank-one public ring image, and six fixed unit rows, with the graph encoded only in the declared phases. No membership of a real-valued comparison problem in #P is asserted.

## 5. A simple positive contrast for one row

The obstruction in the six-row theorem does not arise in the same model with one public row and fixed \(q=3\), at *any* rational \(t>0\). To see this directly for \(d\ge4\), factor
\[
 X^4+1=(X^2+X-1)(X^2-X-1)\pmod3 .
\]
At \(d=4u\) these two polynomial factors with \(X\) replaced by \(X^u\) are still irreducible: all odd roots have order \(2d\), their residue degree is \(\operatorname{ord}_{2d}(3)=d/2\) by the elementary powers-of-two valuation formula, and each proposed factor has that degree. The image of one row, the ideal it generates, is consequently one of four ideals extended from the base ring of degree 4. In power coordinates \(R=\bigoplus_{j=0}^{u-1}X^j R_4\), such an ideal is the product of \(u\) specified copies of its base ideal. The uniform finite image is uniform over that product. One can find the base ideal by an exact polynomial gcd and evaluate (1) as a product of sums of at most \(3^4\) scalar products. This is the existing fixed-block ideal mechanism, not a claim that arbitrary multirow graph images inherit the same product.

Uniform bit precision for the scalar logarithms also when \(t\) is very small follows from the positive real-space Poisson series
\[
                  f_t(z)=\sqrt{\pi/t}\sum_{j\in\mathbb Z}
                             e^{-\pi^2(j-z)^2/t}.
\]
Reduce \(z\) to \([-1/2,1/2]\) and extract a nearest term before summing the positive remainders; for \(t\le1\) their tails are bounded by the corresponding \(e^{-\pi^2(j^2-|j|)}\) terms. For \(t\ge1\) use the Fourier series, bounded away from zero by its elementary absolute nonconstant tail. Addition of the logs and positive log-sum-exp uses polynomial guard bits even if a log term has large numerical magnitude. Degrees below four are fixed. This gives a useful exact scope distinction between one given ring row and the hard fixed family of six.

All theorems here refer only to declared forward densities. If a proposed continuation of [PRSD's standard forward interface, Definition 2.14](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) supposes that strong smoothing alone makes an arbitrary exact-to-many-bits forward normalizer efficient, (3)–(4) give a reason that premise cannot be used in unrestricted form. None of the results supplies a decision oracle or an argument for search, and none removes the quantum part of a lattice hardness reduction.
