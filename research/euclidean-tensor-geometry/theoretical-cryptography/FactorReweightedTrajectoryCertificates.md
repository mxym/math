# Reweighted Pauli trajectory certificates: existence versus cheap local validation

**Positive target.** Can whole-trajectory polynomial Pauli \(\ell_1\) be turned into a short **reweighted** observable calculation whose local errors imply an accurate physical output, without finding the original Pauli spectrum? There is always such a short trajectory certificate if local errors are measured in **operator norm**. No method is established here to construct it from the gate list in deterministic polynomial time. The proposed shortcut of checking the local **coefficient** \(\ell_1\) errors instead is false as a polynomial-in-accuracy representation lemma: with that check, a fixed-native trajectory whose every interval has constant induced \(\ell_1\) can require superpolynomial support even after arbitrary reweighting.

This concerns certificate representations and their validation, not an obstruction to deterministic simulation by a different method. The witness is a simple product rotation, not a BQP-hard circuit or a single-Clifford-frame lower bound.

## 1. Short reweighted spectral certificates always exist

Start from the explicit gate list and the true backwards trajectory
\[
                O_0=Z_{\rm out},\qquad O_j=G_j^\dagger O_{j-1}G_j ,
                \quad 1\le j\le T .
\]
Assume a known numerical bound \(L\ge1\) on \(\|O_j\|_{\mathcal P,1}\) at every primitive. The gates have bounded locality and fixed-field arithmetic, as in ordinary Clifford+\(T\). A proposed record gives \(Q_0=O_0\), and a reweighted short Pauli sum \(Q_j\) per step. Its written residuals are
\[
                     R_j=Q_j-G_j^\dagger Q_{j-1}G_j .
\]
Given the \(Q_j\)'s, these are explicit sparse sums found in polynomial time by the constant-size local transfers. For any input state,
\[
    \big|\operatorname{Tr}(\rho O_T)-\operatorname{Tr}(\rho Q_T)\big|
                    \le\sum_j\|R_j\|_\infty .                    \tag{1}
\]
This is operator telescoping and unitary invariance, not a conversion from normalized Hilbert–Schmidt error. At a computational-basis input the final \(Q_T\) readout is explicit, by evaluating just its listed terms.

**Claim.** For rational \(0<\epsilon<1\) there always exist such records with at most \(O(L^2(n+2)^2T^2/\epsilon^2)\) terms per cut, \(\|Q_j\|_{\mathcal P,1}\le L\), and \(\|R_j\|_\infty\le\epsilon/(2T)\). Each nonzero atom can have coefficient \(+L/s\) or \(-L/s\) for a common polynomial \(s\); repeated atoms are allowed. This is an existence statement based on the true finite coefficient arrays, not an oracle for them.

Here is an elementary operator concentration proof, to specify its actual width cost. At one cut, write \(O=\sum_P c_P P\). Draw a Hermitian variable \(X\) taking \(L\,\mathrm{sign}(c_P)P\) with probability \(|c_P|/L\) and zero with the remaining probability. Then \(\mathbb E X=O\) and \(\|X-O\|_\infty\le2L\). Let \(Y_i=X_i-O\) for \(s\) independent draws and \(A=\sum_i Y_i\). For an integer \(p\ge1\) use \(\tau=2^{-n}\operatorname{Tr}\). Expanding \(\mathbb E\tau A^{2p}\), any word with an index occurring exactly once has expectation zero, by integrating that index first even in a noncommuting product. There are at most \(p s^p p^{2p}\) remaining words: they use at most \(p\) labels, and for each of \(\ell\le p\) distinct labels the count is bounded by \(\binom{s}{\ell}\ell^{2p}\). Each term has absolute value at most \((2L)^{2p}\). Since \(A\) is Hermitian,
\[
   \mathbb E\|A/s\|_\infty^{2p}
      \ \le\ 2^n p\,\left(\frac{2Lp}{\sqrt s}\right)^{2p}.
\]
Take \(p=n+2\) and \(s\ge64L^2 p^2/\delta^2\); the last quantity is strictly less than \(\delta^{2p}\). A draw therefore gives operator error at most \(\delta\) and total absolute coefficient weight at most \(L\). Choose \(\delta=\epsilon/(4T)\) at each cut. The local residual bound follows by triangle inequality and does not require the draws to be coordinated across cuts. This proves the claim, with polynomial bit descriptions and no natural high-precision coefficients that have to be stored on the record.

One can package the checks \(\max_j\|R_j\|_\infty\le\epsilon/(2T)\) into the operator norm of the explicit Pauli sum \(\sum_j |j\rangle\langle j|\otimes R_j\) on a logarithmic clock register; every clock projector expands into at most \(2T\) Pauli terms. This does *not* make the norm test polynomial. For example a sparse commuting sum \(\sum_{(u,v)\in E}(I-Z_uZ_v)/(2|E|)\), which already has coefficient norm at most one, has spectral norm equal to the maximum cut fraction of the graph. Such a sum can already be a candidate residual for an idle Clifford gate with true observable \(Z_t\): set \(Q_1=Z_t\) plus that sum on the other wires and declare \(L=2\). A generic residual norm routine to inverse-polynomial accuracy would therefore solve the corresponding exact MAX-CUT thresholds. The positive lemma is polynomial **size** even when the static original spectra are exponential, not cheap uniform verification or search.

## 2. A constant-stability native word defeats the coefficient-residual shortcut

A natural proposed replacement in (1) is to require
\[
                        \sum_j\|R_j\|_{\mathcal P,1}\le\epsilon .
                                                               \tag{2}
\]
For any given sparse record this check really is deterministic polynomial time, because the coefficients of every written residual are explicit. Moreover it certainly implies (1). The following example shows that it need not admit polynomial-size records in \(N,1/\epsilon\), even if the \(Q_j\)'s are allowed **arbitrary** Pauli labels and arbitrary new weights; there is no requirement that they be truncations or use sampled atoms.

Use \(n\) work qubits, measured \(Z_1\), and the backwards Clifford parity map from \(Z_1\) to \(Z^{\otimes n}\). Then rotate each site about \(Y\), one site at a time, with angle chosen so that \(Z\) becomes \(cZ+bX\), where
\[
      u=\frac1{2n},\qquad c=\frac{1-u^2}{1+u^2},\qquad b=\frac{2u}{1+u^2}.
\]
Here \(1-1/(2n^2)\le c\le1\) and \(1/(2n)\le b\le1/n\). The intended terminal operator is
\[
                                F=\bigotimes_{i=1}^n(cZ_i+bX_i).
\]
For a single ideal rotation the induced Pauli coefficient \(1\)-to-\(1\) norm is \(c+b\le1+1/n\), by its exact two-axis transfer and the unchanged other axis.

To use an ordinary fixed Clifford+\(T\) alphabet, synthesize each one-qubit rotation ancilla-free to operator error \(\nu=2^{-n-20}/n^2\), using [constructive Solovay–Kitaev](https://arxiv.org/abs/quant-ph/0505030); this is polynomial bit time and word length. At a complete one-site word, the induced coefficient norm changes by at most \(4\nu\): the operator change on any Pauli column is at most \(2\nu\), and its one-site Pauli norm is at most twice its operator norm. An arbitrary unfinished one-site word has induced coefficient norm at most \(\sqrt3\), because each nonidentity Pauli column is a normalized three-dimensional real Bloch vector. An interval of the whole written word has at most **two** such unfinished site words, and any parity-Clifford prefix or partial prefix acts isometrically on Pauli coefficients. Thus all backwards intervals of actual native primitives, including those starting and ending inside synthesis, have the known common bound
\[
       \|\operatorname{Ad}_{G_v}\cdots\operatorname{Ad}_{G_{u+1}}\|
                          _{\mathcal P,1\to\mathcal P,1}
             \le 3(1+1/n+4\nu)^n<12=:K,\quad 0\le u\le v\le T . \tag{3}
\]
Here \(\operatorname{Ad}_G(A)=G^\dagger A G\) in indexed backward order. In particular true \(\|O_j\|_{\mathcal P,1}\le K\) at every native primitive. Overall synthesis error is at most \(2n\nu\) in operator norm of the observable. On \(n\) qubits \(\|A\|_{\mathcal P,1}\le2^n\|A\|_\infty\), so
\[
                            \|O_T-F\|_{\mathcal P,1}\le 2^{-19}/n. \tag{4}
\]

Now take the explicitly inverse-polynomial tolerance \(\epsilon=1/(100n)\) in (2). Since \(Q_0=O_0\), linear unwinding and (3) imply \(\|Q_T-O_T\|_{\mathcal P,1}\le K\epsilon\), and (4) gives
\[
                                \|Q_T-F\|_{\mathcal P,1}<1/n . \tag{5}
\]
The coefficient layer with exactly \(h\) letters \(X\) in \(F\) has \(\binom nh\) equal positive entries \(c^{n-h}b^h\). For \(h\le n/2\), Bernoulli's inequality gives \(c^{n-h}\ge1/2\), and hence its total mass is at least
\[
                 \binom nh c^{n-h}b^h \ \ge\ \frac1{2\,4^h h!}.
\]
Choose \(h=\lfloor\log n/(4\log\log n)\rfloor\). For sufficiently large \(n\), \(h\le n/2\) and \(4^h h!\le n^{1/2}\). Omitting half that layer costs at least \(1/(4\sqrt n)>1/n\), regardless of changes made to all other weights and labels. Thus (5) requires support greater than \(\binom nh/2=n^{\Omega(\log n/\log\log n)}\) at the terminal cut. The gate-file length \(N\) and \(1/\epsilon\) are polynomial in \(n\), so such records are not bounded by any polynomial in those quantities. This is a certificate constraint, not a sparsity assertion about necessarily keeping original coefficients in a correctly reweighted **operator** approximation.

There is no complexity contradiction: the weak-rotation word itself has a trivial physical scalar, and the positive theorem still gives it short certificates with **spectral** residuals. The obstruction is at inverse-polynomial target accuracy; it does not by itself disallow a polynomial-size coefficient-residual record at one particular fixed constant error. Likewise, the strong interval budget (3) here is not supplied by the full original promise in general.

## 3. Remaining constructive claim

A deterministic polynomial procedure that, from the explicit gates and the declared complete-trajectory bound alone, produced the short spectral-residual record with an independently valid constant physical-error guarantee would solve the corresponding promised decision problem. If a full PromiseBQP compiler into the trajectory promise were also found, this would imply ordinary \(BQP\subseteq P\). The existence proof does not output that record from a gate table. The coefficient-\(\ell_1\) surrogate fails the uniform polynomial-in-accuracy guarantee even though its local check is cheap, and simply replacing it by an uncosted spectral oracle does not establish an algorithm. This leaves direct single-input certificates and other constructive validations open.

The companion script checks the finite moment count, exact coefficient layers, and the strong interval/synthesis and error-budget arithmetic. It does not claim to implement a general spectral verifier or the unknown certificate-search step.
