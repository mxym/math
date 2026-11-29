# The sharp broad-noise comparison scale for finite wrapped Gaussian location families

For a fully specified relabeling of a finite torus location family, its Fourier support determines the sharp power of noise attenuation needed for **exact** state-independent simulation. The leading constant is a positive coupling problem involving just the critical conditional character functions. The constant need not equal the individual-frequency bound: an explicit four-dimensional grid has a smaller sharp constant \(1/\sqrt2\).

The subject is the statistical comparison of two completely given finite families in the sense of [Blackwell](https://doi.org/10.1214/aoms/1177729032). There is no unknown design, recovery task, implemented sampler, deployed parameter set, or decision/search algorithm. The dimension and grid size are fixed throughout the limiting theorem.

## 1. Model and sharp limit

Fix odd \(q\ge3\), dimension \(d\ge1\), \(G=(\mathbb Z/q)^d\), and a specified permutation \(\pi:G\to G\). The source indexed by \(h\in G\) has Haar density
\[
 p_{b,h}(x)=\sum_{k\in\mathbb Z^d} b^{\|k\|^2}
                            e^{2\pi\mathrm{i} k\cdot(x-h/q)}
                 \quad (0<b<1)
\]
on the coefficient torus \(\mathbb T^d\). The target is \(p_{b',\pi(h)}\). An exact comparison means one Borel Markov kernel \(K\), the same for every \(h\), takes the source law to the target law. The parameters \(b,b'\) are Gaussian Fourier attenuation parameters; smaller values mean broader noise. Let \(B_\pi(b)\) be the supremum of such \(b'\in[0,1)\), where zero means Haar.

For a residue \(v\), let \(k_v\) be its unique centered lift to \([-(q-1)/2,(q-1)/2]^d\), and write \(m(v)=\|k_v\|^2\). For residues \(v,u\in G\), put
\[
 C_\pi(v,u)=|G|^{-1}\sum_{h\in G}
            e^{2\pi\mathrm{i}(v\cdot h-u\cdot\pi(h))/q},\qquad
 \beta_\pi=\max_{\substack{u\ne0,\ v\in G\\C_\pi(v,u)\ne0}}
                           \frac{m(v)}{m(u)}.                       \tag{1}
\]
The maximum is positive: every pullback of a nontrivial character by a permutation is nonconstant. The critical pairs \((v,w)\), with \(w\in\mathbb Z^d\setminus\{0\}\), have \(C_\pi(v,w\bmod q)\ne0\) and \(m(v)=\beta_\pi\|w\|^2\). Such \(w\) must be the centered lift of its residue, so there are finitely many critical pairs.

For a probability \(\lambda\) on \(\mathbb T^d\times\mathbb T^d\), use
\(\widehat\lambda(k,w)=\int e^{2\pi\mathrm{i}(k\cdot x-w\cdot y)}\,d\lambda(x,y)\).
Define \(c_\pi\) as the largest \(c\ge0\) for which there is a coupling \(\lambda\) with both marginals Haar and
\[
 \widehat\lambda(k_v,w)=
   \begin{cases}
       c^{\|w\|^2} C_\pi(v,w\bmod q),&(v,w)\ \text{critical},\\
       0,&w\ne0\ \text{and }(v,w)\ \text{not critical}
   \end{cases}                                                     \tag{2}
\]
for all \(v\in G\) and all nonzero integer \(w\). There is no constraint on the mixed coefficients with a first frequency outside the centered lifts; the two Haar marginal constraints remain. Equivalently, for each of the finitely many centered characters, its conditional expectation given the second torus equals the finite trigonometric polynomial prescribed by the right side of (2). This is not an assertion that only the listed nonzero coefficients need to be checked: the zero conditions matter.

**Theorem.** \(0<c_\pi<\infty\), and
\[
                       B_\pi(b)=(c_\pi+o(1))b^{\beta_\pi}
                         \qquad (b\downarrow0).                     \tag{3}
\]
Every fixed \(c<c_\pi\) gives exact comparison at \(b'=c b^{\beta_\pi}\) for all sufficiently small \(b\). Feasibility at the exact constant \(c_\pi\) for each finite \(b\) is not asserted.

For affine \(\pi(h)=Th+a\), this proves sharpness of the [previous necessary exponent](https://github.com/mxym/math/blob/c6b1acb31a086d3064501672abdb8ddcbea5e252/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-single-response-transport-rigidity.md) \(\max_{u\ne0}m(T^{\mathsf T}u)/m(u)\). That earlier result gives neither sufficiency nor the constant. For general permutations the pullback support in (1) gives the same complete exponent and the conditional moment description gives its constant.

## 2. The necessary limiting coupling

Let \(\lambda_b(dx,dy)=dx\,K(x,dy)\), of which only the first marginal is a priori Haar. For every \(v\in G\) and \(w\in\mathbb Z^d\), averaging the target \(w\)-th character over \(h\) with multiplier \(e^{2\pi\mathrm{i}v\cdot h/q}\) gives the exact identity
\[
 \sum_{k\equiv v\bmod q} b^{\|k\|^2}\widehat\lambda_b(k,w)
                      =(b')^{\|w\|^2}C_\pi(v,w\bmod q).             \tag{4}
\]
The series is absolutely convergent for each \(b<1\). Conversely these identities for all \(v,w\) imply the required equality of the laws, by finite Fourier inversion on the label and then uniqueness of torus Fourier coefficients. If \(C_\pi(v,u)\ne0\) with \(u\ne0\), then \(\beta_\pi m(u)\ge m(v)\) by definition. If \(u=0\), its nonzero pullback coefficient is only at \(v=0\). Thus for every term with a nonzero right side and \(w\ne0\), the quantity \(\beta_\pi\|w\|^2-m(v)\) is nonnegative.

For one critical pair, absolute values in (4) yield
\[
       |C_\pi(v,w\bmod q)| (b'/b^{\beta_\pi})^{\|w\|^2}
           \ \le\ b^{-m(v)}\sum_{k\equiv v\bmod q} b^{\|k\|^2}
           \ =1+o(1).                                              \tag{5}
\]
The centered lift is unique, so the other terms have a positive integer exponent gap. This bounds the ratios along all achievable small-\(b\) sequences. If \(b_j\downarrow0\) and a sequence of feasible ratios converges to \(c\), take a weakly convergent subsequence of \(\lambda_{b_j}\) on the compact product torus. The first marginal remains Haar. Dividing (4) by \(b^{m(v)}\) and using the same alias bound gives exactly (2) by continuity of characters. At \(v=0\) there are no critical terms and hence the second marginal is Haar. This shows \(c\le c_\pi\), in particular the upper limit for the supremum.

A single critical coefficient of modulus at most one bounds all feasible \(c\) in (2), and feasibility is closed by compactness. It is also downward closed: convolve the second coordinate with independent wrapped Gaussian noise, which multiplies each \(w\)-th coefficient by \(r^{\|w\|^2}\), \(0<r<1\). Thus a largest feasible constant exists. Positivity follows already from a real finite trigonometric polynomial density: take \(1\) plus the finite sum of the critical coefficients in (2) times \(e^{-2\pi\mathrm{i}k_v\cdot x+2\pi\mathrm{i}w\cdot y}\). It has Haar marginals, and is positive for all sufficiently small \(c>0\) because the sum tends uniformly to zero. Conjugation pairs every term with its opposite, since \(q\) is odd and the centered lift obeys \(k_{-v}=-k_v\).

## 3. Lifting every strict interior constant to an exact comparison

Fix \(0<c'<c_\pi\), choose any feasible \(c>c'\) and a coupling for it, and convolve its two coordinates with independent spherical wrapped Gaussians with fixed attenuation parameters \(s,r\in(0,1)\) satisfying \(s^{\beta_\pi}r=c'/c\). The resulting joint law \(\lambda_0\) has a smooth density \(g_0(x,y)\) bounded below by a positive constant since both Gaussian densities are everywhere positive on compact tori. Its marginals are still Haar and its mixed Fourier coefficients have the uniform bound
\[
                  |\widehat\lambda_0(k,w)|
                           \le s^{\|k\|^2}r^{\|w\|^2}.              \tag{6}
\]
Equation (2) holds for it at \(c'\), because a critical coefficient is multiplied by \(s^{m(v)}r^{\|w\|^2}=(c'/c)^{\|w\|^2}\).

To match the *finite* Gaussian series, set \(b'=c'b^{\beta_\pi}\), and for \(w\ne0\) put
\[
 D_b(v,w)= b^{-m(v)}(b')^{\|w\|^2}C_\pi(v,w\bmod q)
             -\sum_{k\equiv v\bmod q}
                           b^{\|k\|^2-m(v)}\widehat\lambda_0(k,w).
\]
Then
\[
                \sum_{v\in G}\sum_{w\ne0}|D_b(v,w)|=o(1).           \tag{7}
\]
For the centered terms this follows because the limiting critical contribution matches exactly. Every other nonzero target term tends to zero pointwise. For large \(\|w\|\), \(\beta_\pi\|w\|^2-m(v)\ge\beta_\pi\|w\|^2/2\) uniformly in \(v\). Restrict \(b\le b_0\) with \(c'b_0^{\beta_\pi/2}<1\); this gives a single summable majorant even if \(c'>1\). The aliases in the second sum converge absolutely by (6), and each carries a factor at most \(b\) because of the unique centered lift and integer gap. This proves (7).

Add to \(g_0\) the real continuous correction
\[
       \sum_{v,\ w\ne0}D_b(v,w)\,e^{-2\pi\mathrm{i}k_v\cdot x+2\pi\mathrm{i}w\cdot y}.
\]
It is uniformly \(o(1)\), so the resulting density is nonnegative for small \(b\). Its integral with respect to \(y\) remains one for all \(x\), because there is no \(w=0\) correction and \(g_0\) has a continuous Haar first marginal. It defines a Markov kernel. The corrected Fourier coefficient at the centered lift increases by \(D_b(v,w)\) with no changes at its other aliases, so (4) holds exactly. The case \(c'=0\) is the direct Haar kernel. This proves the lower limit in (3) and the stated interior feasibility. It is an exact existence argument, not an efficient sampling claim.

## 4. When the affine constant equals one

It suffices to take zero translation, since a fixed translation of the output removes \(a\). For an affine permutation all nonzero \(C_\pi(v,u)\) equal one; hence \(c_\pi\le1\). Form the integer subgroup \(\mathcal L\subseteq\mathbb Z^{2d}\) generated by the frequency pairs \((k_v,w)\) for critical \((v,w)\). Define forbidden pairs to be all nonzero pure frequencies \((k,0)\), \((0,w)\), and any mixed pair \((k_v,w)\), \(w\ne0\), for which \((v,w)\) is not critical. Then \(c_\pi=1\) if and only if \(\mathcal L\) contains no forbidden pair.

Indeed, at \(c=1\) a critical character has expectation one and absolute value one. It is identically one almost surely, so every character generated by these pairs also has expectation one, proving necessity. Conversely take Haar measure on the closed subgroup of the product torus annihilated by \(\mathcal L\), with the same sign convention in the second factor. Its Fourier coefficients are exactly the indicator of \(\mathcal L\), by the duality of closed torus subgroups with quotient character groups. No saturation of the integer subgroup is required. The forbidden-pair condition gives both Haar marginals and (2). This condition can be checked by integer linear algebra after enumerating the critical pairs: first test whether either projection on the integer subgroup has a nonzero kernel. If not, for each of the finitely many centered lifts there is at most one corresponding second frequency in the subgroup, to check by the integer coefficient system.

## 5. An explicit sharp constant below one

Take \(q=3,d=4\) and the invertible linear permutation with
\[
 T^{\mathsf T}=
 \begin{pmatrix}
 1&1&1&0\\
 1&0&0&0\\
 0&1&0&0\\
 0&0&0&1
 \end{pmatrix}.
\]
Here \(\beta_\pi=2\), and the only critical output frequencies are \(\pm e_1,\pm e_2\). To check this, in the first three coordinates every centered residue has coordinates in \(\{-1,0,1\}\). A direction of support size at least two there has centered image squared norm at most three, so its norm ratio is less than two. For size one, the first two columns have squared norm two, and the third has squared norm one. The fourth coordinate is unchanged and does not create additional equalities. Write \(k_1=(1,1,0,0)\), \(k_2=(1,0,1,0)\) for the centered images of the two critical axes.

Under a coupling satisfying (2) let
\(U=e^{2\pi\mathrm{i}(k_1\cdot X-Y_1)}\), \(V=e^{2\pi\mathrm{i}(k_2\cdot X-Y_2)}\).
Their expectations both equal \(c\). The pair \((k_1-k_2,e_1-e_2)\) has a centered first vector and is not critical, so \(\mathbb E U\bar V=0\). Thus \(4c^2=|\mathbb E(U+V)|^2\le\mathbb E|U+V|^2=2\).

Equality is attainable in the limiting coupling. Let \(X\) be Haar, \(\epsilon\) an independent uniform sign, and define
\[
            Y_1=k_1\cdot X-\epsilon/8,\qquad
            Y_2=k_2\cdot X+\epsilon/8\quad\bmod1,
\]
with \(Y_3,Y_4\) independent Haar and independent of \((X,\epsilon)\). The two integer forms are linearly independent, so their joint torus image of Haar is Haar, and \(Y\) is Haar. A Fourier coefficient with \(w_3\) or \(w_4\) nonzero vanishes. For \(w=(p,r,0,0)\), averaging over \(X\) makes it vanish unless its first frequency is \(p k_1+r k_2=(p+r,p,r,0)\). Among centered first frequencies and nonzero \(w\), the only such pairs use \(w=\pm e_1,\pm e_2,\pm(e_1-e_2)\). Critical moments have expectation \(\cos(\pi/4)=1/\sqrt2\), and the last two have expectation \(\cos(\pi/2)=0\), as required. Therefore \(c_\pi=1/\sqrt2\), and \(B_\pi(b)\sim b^2/\sqrt2\).

There is also a strict loss for an actual small **negacyclic multiplication** on the abstract grid, not only for a generic linear permutation. Let \(q=3,d=4\) and let \(T^{\mathsf T}\) be multiplication by \(1+X+X^2\) modulo \(X^4+1\). This element is a unit: over \(\mathbb F_3\) its only prime divisor is \(X-1\), which does not divide \(X^4+1\). The centered column lifts are
\[
   k_1=(1,1,1,0),\quad k_2=(0,1,1,1),\quad
   k_3=(-1,0,1,1),\quad k_4=(-1,-1,0,1).
\]
Each has squared norm three, and every residue of support at least two has image squared norm at most four. Hence \(\beta_\pi=3\), with only the four signed axes critical. Let \(U_i=e^{2\pi\mathrm{i}(k_i\cdot X-Y_i)}\). The three adjacent difference vectors \(k_i-k_{i+1}\) and the final sum \(k_1+k_4\) are all centered. Their output directions are noncritical, so (2) requires
\[
 \mathbb E U_i=c,\qquad
 \mathbb E U_i\overline{U_{i+1}}=0\ (1\le i<4),\qquad
 \mathbb E U_1U_4=0.
\]
Again \(c\le1/\sqrt2\). At equality, Cauchy–Schwarz would give \(U_i+U_{i+1}=\sqrt2\) almost surely for each adjacent pair; modulus one forces \(U_{i+1}=\overline{U_i}\), so \(U_4=\overline{U_1}\). This is incompatible with the final moment condition. Compactness therefore gives \(c_\pi<1/\sqrt2\) in this ring example. We do not give its exact value there.

The positive statement concerns a fixed finite torus family and compares **all** its listed states simultaneously. A fixed-unit coefficient in the dyadic canonical spherical model gives this type of location family, but a general \(T\) here need not be a ring multiplication. The theorem neither compares the random-coefficient public experiments as a whole nor implements an oracle reduction. It gives no conclusion on standard Ring-LWE search or decision, classical or quantum, and no dimension-uniform cost or target parameters.
