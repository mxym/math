# Quasipolynomial explicit pseudorandomness for heterogeneous product phases

Let \(X_1,\ldots,X_n\) be independent finite-alphabet random variables with **explicit rational** probability tables. Their alphabets may be different, their biases need not be bounded away from zero, and each symbol has a specified binary encoding. Fix degrees \(D,E\). For a binary quadratic phase modulo four
\[
 Q(x)=c+\sum_j a_j x_j+2\sum_{j<k} b_{jk}x_jx_k\pmod4
\]
on the concatenated encodings \(x\), and any map \(H\) whose output bits are given by binary polynomials of degree at most \(E\), define
\[
       F(z)=\mathbb E\!\left[i^{Q(X)}\mathbf1_{\{H(X)=z\}}\right].
\]
There is an explicit deterministic approximation to all \(F(z)\), **at once**, to complex absolute error \(\varepsilon\), in
\[
       2^{O_E(\log^2((N+2)/\varepsilon))}
\]
bit time, where \(N\) is the total explicit input bit length. The output is a sparse table; omitted entries count as zero. The construction also applies to \((-1)^{P(X)}\) for any degree-\(D\) binary polynomial \(P\), and to any fixed-modulus degree-\(D\) integer polynomial phase using the stated modular PRG below. There is no rank, order, ordinary degree, or single-bit-alphabet restriction on the original law, phase graph, or map \(H\) beyond the degree bounds just specified. The seed-to-input sampler is the same for all tests of the stated degrees; it depends on the explicit product law and accuracy.

For constant or inverse-polynomial error this is a quasipolynomial deterministic bound, not a polynomial one. It supersedes [the earlier \(2^{\widetilde O(n^{2/3})}\) bound](FactorSubexponentialQuadraticPhase.md) as an asymptotic upper bound for fixed or inverse-polynomial error on the same normalized bounded-dimension product model. For bounded alphabets Section 4 improves this to \(2^{O(\log(N+2)\log\log(N+3))}\) at fixed error. The older method and [the low-width phased-fiber method](FactorPrefixFiberTransport.md) can be faster for specific inputs or accuracy regimes.

## 1. Dyadic approximate laws, but one layer at a time

Order the symbols \((a_{i,1},\ldots,a_{i,d_i})\) in each block, and write its cumulative probabilities as \(c_{i,j}\), with \(c_{i,0}=0,c_{i,d_i}=1\). Set \(S=\sum_i d_i\), and take
\[
         k=\max\{1,\lceil\log_2(8\max(1,S)/\varepsilon)\rceil\}.
\]
Substitute for \(c_{i,j}\) the exact dyadics \(2^{-k}\lfloor 2^k c_{i,j}\rfloor\). Using the same uniform variable in \([0,1)\) for both inverse CDFs, the two symbols in block \(i\) can differ only if the uniform variable lies between a threshold and its rounded value. This mismatch has probability at most \((d_i-1)2^{-k}\), also for coincident thresholds. Thus the original and rounded joint laws admit a coupling with mismatch probability at most \(S2^{-k}\). For any complex function of modulus at most one this part of the expectation error is at most \(2S2^{-k}\le\varepsilon/4\).

The rounded sampler in block \(i\) takes the \(k\) independent fair bits of an integer in \(\{0,\ldots,2^k-1\}\) and locates its threshold interval. Arrange its inputs as \(k\) **layers**, each containing one bit per block. When all layers but one are fixed, every encoding coordinate of block \(i\)'s output is one of
\[
                   0,\quad 1,\quad y_i,\quad 1-y_i ,
\]
where \(y_i\) is the single remaining input bit **for that block**. These are exactly affine functions on \(\{0,1\}\), both over the integers and over \(\mathbb F_2\). Consequently a binary or integer polynomial test of degree \(d\) in the output encodings remains degree at most \(d\) in the input bits of any one layer, no matter how the *other layers* were fixed. The composed test may have growing total degree across all layers. We never treat it as a fixed-degree polynomial in the full \(nk\) bits.

## 2. Independent low-degree layer generators

For a uniform \(n\)-bit layer, use the standard [Viola low-degree PRG](https://doi.org/10.1007/S00037-009-0273-5), which for fixed \(d\) provides error \(\eta\) in the mean of \((-1)^P\) on all degree-\(d\) binary polynomials, with seed length \(O_d(\log((n+2)/\eta))\). A self-contained specialization follows from the usual sum of small-bias proof. Let \(L\) be \(\delta\)-biased on nonzero parities, and let \(S_j\) sum \(j\) independent copies. For \(f=(-1)^P\) of degree at most \(j\), put
\[
         g(s)=\mathbb E_{y\sim L}f(s+y)-\mathbb E_U f .
\]
Cauchy–Schwarz bounds the squared error of \(S_j\) by \(\mathbb E_{S_{j-1}}g^2\). Write \(g(s)=\int f(s+y)\,d(L-U)(y)\). Expanding \(g^2\) gives products \(f(s+y)f(s+y')\) of binary degree \(\le j-1\), because the leading homogeneous parts cancel under translation. The total absolute signed weights of the two integrations are at most \(4\). Thus replacing \(S_{j-1}\) by \(U\) in this square costs at most \(4e_{j-1}\), where \(e_j\) is the worst degree-\(j\) error. Under \(U\), \(\mathbb E g^2\le\delta^2\) by Walsh Parseval: the nonconstant coefficients of \(f\) are all multiplied by biases of magnitude at most \(\delta\). Starting with \(e_1\le\delta\), the recursion \(e_j^2\le4e_{j-1}+\delta^2\) gives \(e_j\le 5\delta^{1/2^{j-1}}\) for \(0<\delta<1\). Take \(\delta\le(\eta/5)^{2^{d-1}}\). For instance, in \(\mathbb F_{2^h}\), take independent uniform \(a,b\) and output bit \(i\) as the binary coordinate pairing \(\langle b,a^{i-1}\rangle\). A nonconstant parity has expectation at most \((n-1)2^{-h}\) by the root bound for its nonzero polynomial in \(a\). With \(h=O_d(\log((n+2)/\eta))\) this is the claimed seed length. If desired, exhaustive search for an irreducible field polynomial of degree \(h\), testing all potential factors of degree at most \(h/2\), already fits the overall deterministic enumeration time.

Use an **independent** generator seed at every layer and \(\eta=\varepsilon/(16k)\). Form \(k+1\) hybrid experiments by replacing the layers one at a time. The layer under replacement is independent of all the others in both hybrids. Conditional on every other layer's value, its test has the same fixed degree by Section 1. Average the uniform guarantee over those other values, and telescope. For every fixed-degree binary polynomial \(P\), the resulting difference in its sign mean, from rounding and all layers together, is at most \(\varepsilon/4+k\eta\). There is no collection-size penalty for the collection of tests: the same distribution has the bound pointwise for every \(P\).

For \(i^{Q}\), let \(u=Q\bmod2\) and \(v=\lfloor(Q\bmod4)/2\rfloor\). Here \(u\) is affine and \(v\) is quadratic over \(\mathbb F_2\): include the pairwise carries of the odd linear summands, and regard an odd constant summand as a fixed \(1\). The exact decomposition is
\[
       i^Q=\tfrac{1+i}{2}(-1)^v+
               \tfrac{1-i}{2}(-1)^{u+v}.
\]
Thus for \((-1)^{\lambda^T H(X)}i^{Q(X)}\) apply the binary PRG at degree \(\max(2,E)\). The layer error is at most \(2\eta\), since the sum of the absolute coefficients is at most two. The same holds with degree \(\max(D,E)\) for the sign phase \((-1)^P\).

More generally, for a fixed modulus \(m\) and fixed degree \(D\), use [Lee–Lovett–Nareddy–Viola, TR26-251](https://eccc.weizmann.ac.il/report/2026/251/) on uniform bit inputs, with modulus \(\operatorname{lcm}(m,2)\) and degree \(\max(D,E)\). A lifted integer polynomial for \(\lambda^TH\) is well defined modulo two; multiplying it by half the combined modulus then adds the desired parity sign to the character. The same affine substitution preserves integer degree. Their bound on statistical distance of the modular output to the uniform-input test output gives complex expectation error at most \(2\eta\) for a unit-modulus character. Use this prior result only for the general-modulus extension; the binary and mod-four quadratic cases already follow from the proof above.

The concatenated seed length is
\[
           k\, O_{D,E,m}(\log((n+2)k/\varepsilon))
                      =O_{D,E,m}\big(\log^2((N+2)/\varepsilon)\big).
\]

## 3. Simultaneous output fibers without exponential character enumeration

For each seed compute the sampled \(X\), its output label \(H(X)\), and its phase. Add the phase divided by the uniform seed count to the sparse table at that label. For any specified \(z\), use the character expression
\[
 \mathbf1_{\{H(X)=z\}}
       =2^{-r}\sum_{\lambda\in\mathbb F_2^r}
                   (-1)^{\lambda^T(H(X)+z)},\qquad r=|z|.
\]
It is only an error analysis: do not enumerate its \(2^r\) characters. The sum of the absolute coefficients is one. The preceding error bound holds on every phased character individually, so the same bound holds at each and every \(z\), including those not in the table. This also treats an empty \(H\) (the phase expectation itself). The full error is at most \(\varepsilon/4+2k\eta<\varepsilon\). A complex conditional expectation given \(H(X)=z\) still requires quantitative control of that fiber's probability.

All dyadic rounding, comparisons, finite-field operations, the phase evaluation and the dictionary are deterministic in the bit model. For the sign and quarter-turn phases, the resulting sparse coefficients are exactly Gaussian dyadics, of numerator bit size at most the seed length plus a constant. With fixed modulus they can instead be kept as sums of fixed-order roots of unity with integer counts, or rounded on request with a part of the error budget. Enumeration, polynomial work per seed (after field construction in Section 2), and the number of reported nonzero labels all obey the stated bound. There is no computational basis postselection.

## 4. Smaller seeds for bounded alphabets

For \(q=\max_i d_i\), put \(L=\max(1,\lceil\log_2 q\rceil)\). A second construction has seed length
\[
 O_{D,E,m}\!\left(
   L\log\frac{(n+2)L}{\varepsilon}
     \left[1+\log\log(n+2)+\log\frac{L}{\varepsilon}\right]\right).
\tag{*}
\]
Use the shorter of this and the general dyadic construction. For bounded alphabets and fixed error, (*) is \(O(\log(n+2)\log\log(n+3))\); enumeration is then \(N^{O(\log\log(N+3))}\). The improvement uses two separate ingredients already known on a **binary alphabet**, and a finite-alphabet conditional composition.

Here is the binary step, with its prior-work scope made explicit. [Chattopadhyay–Hatami–Hosseini–Lovett](https://theoryofcomputing.org/articles/v015a010/), Section 1.7 and Theorem 4.5 in the journal version, give a polarizing-walk transfer to arbitrary Bernoulli means for restriction-closed classes with bounded Fourier growth. [Lee–Lovett–Nareddy–Viola, Theorem 1.2](https://eccc.weizmann.ac.il/report/2026/251/) give the required bound \(W_j=\sum_{|S|=j}|\widehat f(S)|\le B^j\) for every fixed-degree fixed-modulus phase on fair bits, with \(B\) depending only on the degree and modulus. For a binary quadratic sign this bound can also be seen directly: the Fourier support is affine of dimension \(r\), all nonzero coefficients have modulus \(2^{-r/2}\), and a choice of \(r\) coordinates projects the support injectively. At \(t=\sqrt2-1\), \(2^{-r/2}\sum_{x\text{ in support}}t^{|x|}\le 2^{-r/2}(1+t)^r=1\), so \(W_j\le(\sqrt2+1)^j\). For general modulus use the cited Fourier growth, with the parity factor folded into the combined modulus exactly as in Section 2.

For clarity the complex version of the binary transfer can be derived as follows. Write bit means in \([-1,1]\) and write \(f\) for the multilinear extension of a phase. Take a fixed positive dyadic \(\beta\le\min(1/2,1/(2B))\). Take an almost \(r_0\)-wise independent sign vector \(Z\) with nonempty parity errors at most \(\delta\) up to level \(r_0\); make it symmetric by an additional shared fair sign. The [Naor–Naor construction](https://doi.org/10.1137/0222053), as used in the polarizing-walk paper, needs seed \(O(1+\log\log(n+2)+\log r_0+\log(1/\delta))\). At the origin the Fourier estimate makes \(\mathbb E f(\beta Z)\) differ from \(f(0)\) by at most \(\delta+2^{-r_0}\): sum the \(\beta^j W_j\) terms over low and high levels. For a current means vector \(y\), one update is
\[
              y_i\longmapsto y_i+(1-|y_i|)\beta Z_i .
\]
The same one-step bound holds at this arbitrary \(y\): independently set bit \(i\) to the sign of \(y_i\) with probability \(|y_i|\), and leave it free otherwise. The mixture of restricted multilinear tests at a vector \(u\) evaluates precisely to \(f(y+(1-|y|)\circ u)\); every restricted phase is still of the same degree and modulus.

For any current coordinate, its new boundary distance \(d'\) satisfies \(d'\le d(1-\beta Z_i\operatorname{sign}y_i)\), where \(d=1-|y_i|\) and either sign works at zero. By symmetry \(\mathbb E(\sqrt{d'}\mid y)\le (1-\beta^2/8)\sqrt d\), using the average of \(\sqrt{1-\beta}\) and \(\sqrt{1+\beta}\). After \(T=O_\beta(\log((n+2)/\eta))\) independent updates the expected sum of distances is at most \(\eta/2\). Rounding all coordinates to their signs changes the complex test mean by at most that expected sum, by coupling the independent bits with the rounded signs conditional on the last means vector. Set \(\delta\) and \(2^{-r_0}\) at most \(\eta/(4T)\); the accumulated error is at most \(\eta\). This proves the binary sampler bound \(O_{D,E,m}(\log((n+2)/\eta)[1+\log\log(n+2)+\log(1/\eta)])\) at arbitrary supplied rational means. Updating and rounding each coordinate is exact rational arithmetic and takes polynomial bit time. This is the cited polarizing principle, not a new binary generator.

To extend it to explicit finite alphabets, put the symbols of each block on leaves of a binary tree of depth at most \(L\), with extra deterministic levels if needed. Each real split takes its left/right branch with the conditional probabilities equal to its two subtree masses divided by their sum. On a zero-mass prefix use an arbitrary convention; with exact initial means the polarizing sampler keeps means \(\pm1\) fixed, so a deterministic split never takes its forbidden branch. Use one binary biased generator of error \(\eta=\varepsilon/(4L)\) at each tree level, with independent seeds across levels, and use the already selected prefixes when supplying its means.

The hybrids replace the tree levels **from first to last**. At the current level the past prefixes may be pseudorandom, but are fixed for the comparison; the remaining levels all still use true independent inverse quantile choices. Conditional also on those future local uniforms, a final symbol in block \(i\) is a function of only its present left/right bit \(y_i\). Each encoded output coordinate is again a constant, \(y_i\), or \(1-y_i\). Thus the entire phased character is still a fixed-degree fixed-modulus phase of the vector of current branch bits, with the desired arbitrary conditional Bernoulli means. Apply the binary guarantee and average out the fixed choices. Telescope to get error at most \(L\eta\) on every phased character, then use Section 3. This argument does not assume unconditional independence of the past prefixes, and does not replace a layer while future pseudorandom choices are held fixed. The exact subtree probability ratios have polynomial bit length. The sum of the independent seed lengths is (*).

## 5. A warning on erasing the layer independence

Separate low-degree guarantees on each layer are not sufficient even if *every \(k-1\) whole layers* are jointly independent fair, and all single-symbol laws are correct. For \(k\ge3\), take \(n=2^k\) and \(X_i=1\) exactly when the \(k\) layer bits at coordinate \(i\) are all zero. In the independent scheme, the \(X_i\)'s are independent of bias \(1/n\), and
\[
              \mathbb E(-1)^{\sum_i X_i}=(1-2/n)^n .
\]
Instead sample the first \(k-1\) layer vectors independently fair and make the XOR of all \(k\) layer vectors equal to a single fair bit \(B\) repeated \(n\) times, independent of those first layers. Conditional on \(B\), *any* \(k-1\) whole layers are jointly uniform, since they uniquely determine the missing layer and each allowed complete string has the same mass. At a single coordinate its entire \(k\)-tuple is fair after averaging \(B\), so the symbol bias is still \(1/n\). Conditional on \(B=1\), however, all \(X_i\)'s are zero, and conditional on \(B=0\) they are independent of bias \(2/n\). The test mean is now \(\frac12[1+(1-4/n)^n]\). The gap tends to \(\frac12(1-e^{-2})^2\), despite the extensive layer-wise independence and correct single-symbol marginals. This is a counterexample to a marginal-only justification for seed recycling, not a lower bound on all correlated-layer PRGs.

## 6. Quantum circuit scope and prior work

For the normalized product phase produced by the no-triple subcubic Pauli flip multigraph reduction in [the arbitrary-bias subexponential note](FactorSubexponentialQuadraticPhase.md), this gives deterministic quasipolynomial additive estimation of any specified computational transition amplitude at arbitrary rational tangents. That reduction uses at most polynomially many retained core branches for fixed or inverse-polynomial error, independent explicit small block laws in each branch, positive retained prefactors of total mass at most one, and an additive packing cutoff. Replace its inner estimator by this one; the weighted errors do not increase, and the outside algebraic factor is handled as there. The finite block alphabets in this application have constant size, so the fixed-error bound improves further to \(N^{O(\log\log(N+3))}\) by Section 4. At general error the retained branch count is polynomial in \(1/\varepsilon\), which is absorbed by the bound. Previously covered FPTAS promises remain faster. Exact and relative errors on rare amplitudes are not addressed.

The uniform low-degree generators themselves are prior work. [Lee–Viola, CCC 2025](https://doi.org/10.4230/LIPIcs.CCC.2025.9) also treat particular fixed biased laws and group products; [Horacsek–Lee–Shinkar–Viola–Zhou, ICALP 2026](https://doi.org/10.4230/LIPIcs.ICALP.2026.109) study local product-distribution samplers under statistical-distance and locality requirements. The binary-only product-law lift is already covered by the polarizing-walk framework as explained in Section 4 (even a symmetric uniform PRG is a noticeable fractional one). The dyadic wrapper gives a direct proof with arbitrary explicitly supplied heterogeneous finite alphabets, the binary-tree wrapper gives the smaller bounded-alphabet bound, and the same sampled table controls all signed polynomial output fibers. It is not a claim of priority for a general hybrid argument, low-degree uniform PRGs, inverse CDF sampling, or modular PRGs.

A general quantum path sum need not have a bounded prefactor when written as a normalized product-law phase, and need not have fixed algebraic phase degree after such normalization. This does not furnish a deterministic polynomial or quasipolynomial simulation of all \(\mathsf{BQP}\). It does not resolve standard \(\mathsf P\) versus \(\mathsf{BQP}\).

Run [verify_factor_layered_product_prg.py](verify_factor_layered_product_prg.py) in normal Python mode for exact finite checks of the inverse-CDF layers, phase bits, small-bias field generator and hybrid estimates, simultaneous table, and the dependent-layer counterexample.
