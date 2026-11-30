# A bit-polynomial integer factorization promise from superlinear composition

There is a simple arithmetic mechanism that makes an unknown common origin removable from a product of selected orbit values. The mechanism applies to composition by noncommuting maps with rational growth degrees, with no bound on the number of distinct prime values or their multiplicities. It needs neither a supplied origin nor a supplied exponent, factor, orbit graph or word.

## 1. Promise and conclusion

Let \(L=\lceil \log_2(N+1)\rceil\) for the positive binary integer \(N\ge2\). Fix a number \(s\) of maps, rational numbers \(r_1,\ldots,r_s>1\), and a public rule indexed by \(L\). At each length this rule gives positive rational \(a_{i,L}\) of polynomial bit length and integer maps \(F_{i,L}:\mathbb Z_{\ge1}\to\mathbb Z_{\ge1}\) with a uniform deterministic evaluator polynomial in \(L+\log_2(x+1)\). The rule and the numbers \(s,r_i\) are fixed, not inputs. Require for a fixed integer \(C\ge1\), with \(B_L=(L+2)^C\),
\[
  B_L^{-1}\le a_{i,L}\le B_L,\qquad
  \left|\left(F_{i,L}(x)/a_{i,L}\right)^{1/r_i}-x\right|
      \le B_L \quad(x\ge B_L).                                      \tag{1}
\]
Neither monotonicity as a function of \(x\), integrality of \(r_i\), nor commutativity under composition is assumed. For fixed polynomial maps of degree at least two and positive leading coefficients (modified on any fixed bounded set to be positive), condition (1) holds. It also covers integer functions formed by rounding a prescribed rational multiple of a near-power with a uniformly bounded additive perturbation before taking the power. For example, using \(r=3/2,a=1/2\), the function \(1+\lfloor (x+(-1)^x)^{3/2}/2\rfloor\) on \(x\ge2\) has (1), after defining a positive value at \(1\). Evaluation uses integer root comparisons and not access to an approximation oracle.

For a starting positive integer \(u\), let its orbit contain the value at the end of every word in the \(F_{i,L}\), including the empty word. The promise is that **every prime divisor of \(N\) belongs to the orbit of one common \(u\)**. The origin itself need not be prime or divide \(N\). Intermediates need not divide \(N\), be prime, or occur in the support. On this promise there is a deterministic bit-polynomial procedure to obtain the full prime-power decomposition of \(N\), using just \(N\). The procedure also recognizes the promised class: it returns nonmembership if no origin works. Its polynomial can depend on the fixed public rule. This is an abstract promise-class result, not a statement about general integer factorization.

## 2. A uniform normalized-root bound along words

Drop the subscript \(L\) for this proof but retain its dependence in all bounds. Put \(r_*=\min_i r_i>1\). Choose a fixed rational \(1<\rho<r_*\). There is a known polynomial cutoff \(T_L=(L+2)^{C'}\), where \(C'\) is a sufficiently large constant of the rule, such that
\[
             x\ge T_L\quad\Longrightarrow\quad F_{i,L}(x)\ge x^\rho
                    \quad\hbox{for all }i.                          \tag{2}
\]
Indeed, for \(x\ge 2B_L\), (1) implies \(F_i(x)\ge B_L^{-1}(x/2)^{r_i}\), and the gap \(r_*-\rho>0\) is fixed. We will enlarge \(T_L\) below if necessary.

Take a word \(w=(i_1,\ldots,i_j)\) and a large origin \(u\ge T_L\). Write \(y_h\) for the value after \(h\) letters, \(y_0=u\). Define the nominal exponent and leading multiplier by
\[
 D_0=A_0=1,\qquad
 D_h=r_{i_h}D_{h-1},\qquad
 A_h=a_{i_h} A_{h-1}^{r_{i_h}},\qquad Z_h=(y_h/A_h)^{1/D_h}.
\]
The logs are just a proof device:
\[
           \frac{\log A_h}{D_h}=\sum_{\ell=1}^h
                        \frac{\log a_{i_\ell}}{D_\ell}.
\]
In particular \(B_L^{-K}\le A_h^{1/D_h}\le B_L^K\) for any fixed integer \(K\ge1/(r_*-1)\), since \(D_\ell\ge r_*^\ell\). We have \(Z_{h-1}/y_{h-1}\le B_L^K\) because \(y_{h-1}\ge1\) and \(D_{h-1}\ge1\). By (1) there is \(\xi_h\) with \(|\xi_h|\le B_L\) and
\[
 Z_h=Z_{h-1}(1+\xi_h/y_{h-1})^{1/D_{h-1}} .
\]
For \(|z|\le1/2\) and \(0<b\le1\), the mean value theorem gives \(|(1+z)^b-1|\le2b|z|\). Hence
\[
 |Z_h-Z_{h-1}|\le 2B_L^{K+1}/D_{h-1},\qquad
                         |Z_h-u|\le W_L,                            \tag{3}
\]
where \(W_L\) is a known positive integer polynomial bound, e.g. \(2(K+1)B_L^{K+1}\). Both inequalities are uniform in the word length and order. Enlarge \(T_L\) so that \(u-W_L\ge 2B_L^K\) for every \(u\ge T_L\). Then
\[
                  y_h=(A_h^{1/D_h} Z_h)^{D_h}\ge 2^{D_h}.            \tag{4}
\]

The length of any word ending at a value at most \(N\) from \(u\ge T_L\) is at most \(J_L\), where \(J_L\) is the least integer with \(\rho^{J_L}>L\). In fact (2) gives \(y_h\ge2^{\rho^h}\) while \(N<2^L\). Finding \(J_L=O(\log(L+2))\) uses exact comparisons of rational powers with \(L\). There are at most \(1+s+\cdots+s^{J_L}\) such words, a polynomial in \(L\). We only need this elementary upper bound, not height asymptotics for the orbit.

## 3. Elimination of the unknown origin

Suppose the promise holds with a large \(u\). Choose, for each distinct prime \(p\mid N\), any word \(w_p\) with value \(p\), and write \(m_p\) for its multiplicity in \(N\) (these choices are used only to prove exhaustiveness). The nominal multiplier of a word has the form
\[
 A_w=\prod_{i=1}^s a_{i,L}^{E_{w,i}},\qquad
 E_{w,i}=\sum_{\ell:i_\ell=i}\frac{D_w}{D_\ell}.
\]
All \(E_{w,i}\) are nonnegative and at most \(K D_w\). Let \(v\) be the least common multiple of the denominators of the fixed rational \(r_i\). Each term \(D_w/D_\ell\) is a **suffix product**, so both it and \(D_w\) have denominator dividing \(v^{J_L}\). Put \(H_L=v^{J_L}\), a polynomial-size **integer** (not merely an integer of polynomial encoding size).

Thus the aggregate summaries
\[
 D=\sum_p m_p D_{w_p},\qquad E_i=\sum_p m_p E_{w_p,i},
 \qquad D^\#=H_LD,\quad E_i^\#=H_LE_i
\]
are integers in the last two coordinates, with \(1\le D^\#\le H_LL\) and \(0\le E_i^\#\le K H_LL\), by (4). They need no prime factors of the \(a_{i,L}\); those numbers can even be multiplicatively dependent. From (3) the number
\[
                 U=(N/\prod_i a_{i,L}^{E_i})^{1/D}
\]
is a weighted geometric mean of the \(Z_{w_p}\), with strictly positive weights \(m_p D_{w_p}/D\). It is therefore within \(W_L\) of \(u\). Permuting word orders changes certain \(E_{w,i}\), but does not invalidate or enlarge the indicated finite grid of summaries.

Enumerate this grid of \(s+1\) bounded integer coordinates. For each tuple form the positive rational
\[
                 R^\#=N^{H_L}/\prod_i a_{i,L}^{E_i^\#}.
\]
Compute the integer floor of the positive \(D^\#\)-th root of \(R^\#\) by binary search, comparing integer powers after cross multiplication. The numerator and denominator of \(R^\#\) have polynomial bit length because the exponents themselves are bounded by a polynomial, and the \(a_i\) have polynomial bit lengths. The integer root being searched has at most polynomial bit length as well; all tested powers do. Include the integers within \(W_L+1\) of its floor that are in \([T_L,N]\). There are polynomially many total candidates. For the true tuple the equality \(R^\#=U^{D^\#}\) holds, so the actual \(u\) is included: (2) and membership give \(u\le p\le N\) for at least one prime divisor.

For every candidate large origin, enumerate the orbit values at most \(N\) by visiting words of length at most \(J_L\) and pruning only branches whose values have passed \(N\). All later values remain larger, by (2). At each visited positive value at most \(N\), the fixed evaluator has polynomial bit complexity. For example one may use [Agrawal–Kayal–Saxena's deterministic primality theorem](https://annals.math.princeton.edu/2004/160-2/p12) and exact division to test whether the prime values of this orbit account for all factors of \(N\). Repetitions of an orbit value can be ignored. If they do, the tested values and their exact multiplicities are the complete factorization by unique factorization. Otherwise this candidate is rejected. None of the inferred summaries or candidate origins is accepted on an approximate arithmetic check.

Finally, the fewer than \(T_L\) possible small origins can be handled directly, without (3). For each one, explore the finite digraph on \(1,\ldots,T_L-1\) with a visited set, using all \(s\) generators, allowing walks through numbers larger than \(N\) while still below \(T_L\). Every exit has value \(\ge T_L\), cannot return by (2), and can be tested by the large-branch enumeration just described if its value is at most \(N\). The number of distinct exits per origin is at most \(s(T_L-1)\). Thus this small part too costs polynomial time. If no candidate passes, the exhaustive bounds show that \(N\) is not a member; a nonmember's factorization is not asserted.

## 4. Scope, comparison, and limiting mechanism

The structure contains some integers that are products of selected prime values of words mixing different nonlinear maps, with arbitrary holes and prime multiplicities. It does not presume that long words continue producing primes; that separate arithmetic question is irrelevant to the proof. At the other end, dropping the strictly superlinear premise in a generic formulation is substantive. The two affine maps \(x\mapsto2x\) and \(x\mapsto 2x+1\) generate every positive integer from 1 (append binary digits), so without some control on the combination of affine maps the promise could become vacuous. This is not a lower bound for individual affine families.

[Bell–Hindes–Zhong, *Counting points by height in semigroup orbits*](https://arxiv.org/abs/2305.04960) give height-counting results for known origins in algebraic dynamics. We cite this as prior context for orbit-size questions, not as a characterization of the input promise or the elimination of its unknown origin. The elementary word-length bound here can be detached from their stronger height results. In this repository, [the polynomial-observation orbit](../factor-bare-n-polynomial-observation-orbit/PROOF.md) has one fixed linear scale applied repeatedly and a single final polynomial observation from a fixed list; [the switched-matrix orbit](../factor-bare-n-switched-matrix-orbit/PROOF.md) has a common expanding linear algebraic line and polynomially bounded transverse dynamics. Both already use aggregate summaries. The increment here is stabilization under **arbitrarily ordered superlinear compositions**, including rational growth exponents and non-polynomial perturbations, with a polynomial-size common denominator for the aggregate summaries. Neither the geometric-mean idea nor primality testing is new. No general factoring result, auxiliary-data estimate beyond the stated discrete grid, or claim on an actual cryptographic input is made.

The companion file verifies exact rational inequalities and suffix denominators for small generated algebraic examples. It is not a factorization implementation and accepts no external input.
