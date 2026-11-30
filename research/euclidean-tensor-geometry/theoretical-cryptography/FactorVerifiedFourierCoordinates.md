# Verified changes of variables for normalized partial-Fourier overlaps

**Result.** For two Boolean phase states with bilinear pivots on opposite halves, a low-degree coordinate encoder and decoder give a deterministic interval for their **physical normalized** partial-Fourier overlap. It is enough to cover a large fraction of the output basis, with both local pivots invertible only on the chosen images. The interval loss is the uncovered fraction, even if omitted fibres are singular with exponential multiplicity or have nonflat amplitudes. The method handles some cubic families with unbounded algebraic degree of the individual inverses. It does not give the required certificate for arbitrary BQP circuits.

## 1. Two local pivots and the exact physical amplitudes

Use two groups \(X=(u,v)\) with both halves of size \(a\), \(Y=(s,w)\) with both halves of size \(b\), and spectator bits \(t\) of size \(c\). Write \(n=2a+2b+c\). All phases are Boolean. Let
\[
\begin{split}
 f(u,v,s,w,t)&=u^{\mathsf T}\bigl(A(s,w,t)v+\ell(s,w,t)\bigr)+Q_f(v,s,w,t),\\
 g(u,v,s,w,t)&=s^{\mathsf T}\bigl(B(u,v,t)w+m(u,v,t)\bigr)+Q_g(w,u,v,t).
\end{split}
\]
The two matrices are square of sizes \(a,b\), respectively, and no global invertibility is assumed. The coefficients \(\ell,m,A,B,Q_f,Q_g\) are given as explicit Boolean polynomials of bounded degree; cubic \(f,g\) are included. Define normalized phase states \(|f\rangle=2^{-n/2}\sum_\xi(-1)^{f(\xi)}|\xi\rangle\) and \(|g\rangle\) similarly, and set
\[
 |\alpha\rangle=H_X|f\rangle,\qquad
 |\gamma\rangle=H_Y|g\rangle,\qquad
 \Phi=\langle\alpha|\gamma\rangle=\langle f|H_{X\cup Y}|g\rangle .
\]
Thus \(\Phi\) is a conventional quantum transition amplitude. A real Hadamard test on the corresponding phase/Hadamard circuit makes it a normalized one-bit bias. Constant-degree monomials can be implemented by fixed-size controlled phases with standard reversible gates and clean ancillas; the claim concerns their ordinary uniform circuit descriptions, not phase truth-table oracles.

Let \(\xi=(x,z,y,h,t)\) be the physical output coordinates in the same order. If \(A(y,h,t)\) is invertible, the pivot equation
\[
 A(y,h,t)p+\ell(y,h,t)=x
\]
has one solution. Summation in the \(u\) Fourier variables forces precisely this \(p\), and gives a factor \(2^a\), cancelling the \(2^{-a}\) normalization from the \(2a\) Hadamards. Hence
\[
 \alpha_\xi=2^{-n/2}(-1)^{z^{\mathsf T}p+Q_f(p,y,h,t)} .
\]
Likewise, under invertibility of \(B(x,z,t)\),
\[
 B(x,z,t)q+m(x,z,t)=y,\qquad
 \gamma_\xi=2^{-n/2}(-1)^{h^{\mathsf T}q+Q_g(q,x,z,t)}.
\]
These are exact flat amplitudes at the individual coordinates in question. If a pivot is singular, its local amplitude may be zero or larger in magnitude, and we do not use a flatness formula there. The two whole states are nevertheless normalized by their unitary construction.

## 2. Verified coordinate images

A parameter word \(\eta\) ranges uniformly over the same \(n\)-bit cube as the output basis. Specify low-degree polynomial maps \(\xi=T(\eta)\), \(p(\eta)\), \(q(\eta)\), and a common low-degree decoder \(D(\xi,p,q)\). Accept a parameter only when:

1. both local pivot matrices at its proposed \(\xi\) are invertible;
2. both displayed pivot equations hold for its proposed \(p,q\);
3. \(D(T(\eta),p(\eta),q(\eta))=\eta\).

Invertibility can be known from a structural proof (for example diagonal ones and a strictly upper triangular part). Otherwise one can supply low-degree matrices \(L_A(\eta),L_B(\eta)\) and verify \(A(T(\eta))L_A(\eta)=I_a\), \(B(T(\eta))L_B(\eta)=I_b\). We only require a valid inverse witness on accepted words. Every such test is an intersection of Boolean polynomial equations of bounded degree. In particular the algorithm does not assume that a nested determinant predicate has low degree.

The accepted image is injective. If two accepted words yield the same \(\xi\), the invertible pivots at \(\xi\) force their proposed \(p,q\) to agree, and decoding forces their \(\eta\)'s to agree. Let \(S\) be that image, \(\mu=|S|/2^n\), and let \(c_0\) be the average over all parameter words of the product of the two local signs, multiplied by the acceptance indicator. By injectivity,
\[
 c_0=\langle\alpha|P_S|\gamma\rangle,\qquad
 \|P_S\alpha\|^2=\|P_S\gamma\|^2=\mu ,
\]
where \(P_S\) is the computational projector onto this set (a proof device, not an operation performed on the circuit). Since the complementary squared norms are both \(1-\mu\),
\[
                         |\Phi-c_0|\le 1-\mu .
\]
This bound accounts for **all** omitted coordinates, including unknown nonflat amplitudes at singular pivots. It uses their actual physical squared norm, not the count of nominally occupied pivots times an estimated amplitude scale. There is no postselection.

A useful initial decoder is \(D(\xi,p,q)=(p,z,q,h,t)\). Alternating a fixed number of steps of the two pivot equations gives mechanical low-degree candidate maps for this decoder, regardless of whether the equations actually converge. They are safe precisely to the extent their verified image is large. For a joint singularity, the decoder may instead include a fibre address, for example use \(x\) in place of a pivot that is constrained to equal \(p\). Decoding verifies this change with no assumed global bijection.

The same certificate allows a list of \(k\) candidates with the same decoder. If more than one valid candidate for the same \(\eta\) gives the same \(\xi\), keep the first. Distinct accepted pairs (parameter, candidate) then have distinct images, using the same injectivity argument. In the definitions of \(\mu,c_0\) sum the deduplicated indicators/values over the list and average over \(\eta\); pointwise this sum can exceed one, but its average \(\mu\) cannot. The same unitary norm bound holds.

## 3. Deterministic evaluation of the certificate

For one candidate, let \(F(\eta)=0\) collect all its validation equations. The indicator is
\[
 1_{\{F=0\}}=2^{-r}\sum_{\theta\in\mathbb F_2^r}(-1)^{\theta\cdot F(\eta)}
\]
for \(r\) equations. This is a sum of characters of fixed degree with total absolute coefficients one, *regardless* of how many equations are imposed. To compute the signed partial overlap multiply by the Boolean phase sign from §1 at the proposed \((\xi,p,q)\); it has bounded degree under the specified low-degree substitutions. It is not necessary to generate the \(2^r\) characters.

For multiple candidates, the retained indicator for candidate \(i\) is its original validation indicator times factors \(1-\mathbf1_{\{F_j=0,\ T_j=T_i\}}\) for \(j<i\). Each excluded collision is again an intersection of bounded-degree equations. Expanding just for the error analysis shows that the combined coverage or signed average is a sum of bounded-degree characters with total absolute coefficient weight at most \(\sum_{i=1}^k2^{i-1}=2^k-1\). Products of characters add their Boolean exponents, so no degree is lost.

Use [Viola's explicit low-degree pseudorandom generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) with sign error \(\delta/(2^k-1)\) at the resulting constant degree, and enumerate all seeds. For each seed evaluate the validation and phase expressions directly, with deduplication, rather than enumerating their Fourier expansions. For \(k=O(\log B)\) and bounded degrees this takes bit time polynomial in the written size \(B\) and \(1/\delta\). Obtain \(\widehat\mu,\widehat c_0\), each within \(\delta\) of its true average, so a deterministic certified interval is
\[
 \bigl|\Phi-\widehat c_0\bigr|\le 1-\widehat\mu+2\delta.
\]
The final interval may be intersected with \([-1,1]\). For a conventional \(Z\)-bias decision, an additive error strictly below \(1/3\) distinguishes the two promised signs. This is a self-contained test of the coverage of specified low-degree maps, not a general-purpose finder for them. The normalization of the physical echo is not required to equal the unscaled bias of an arbitrary cubic path polynomial.

## 4. Examples

### 4.1 Exponentially large singular joint fibres of bounded physical mass

Let \(a=b=m\), use both \(A=B=I\), and two spectator bits \(e,f\). The pivot equations are \(x=p+e y\) and \(y=q+f x\). Let \(Q_f(p,y,h,t)=h^{\mathsf T}(y+f p)\) and \(Q_g(q,x,z,t)=z^{\mathsf T}(x+e q)\). The proposed simultaneous inverse \(x=p+e q\), \(y=q+f p\) passes on all words with \(ef=0\). When \(ef=1\) the joint map has rank defect \(m\), with \(2^m\) physical preimages for each feasible pair; the proposed inverse passes in this slice only if \(p=q=0\). Its exact physical coverage is \(3/4+2^{-(2m+2)}\). The conservative missing mass is at most \(1/4\), with no factor \(2^m\).

The true sign on a physical coordinate simplifies to \((-1)^{ef(z^{\mathsf T}x+h^{\mathsf T}y)}\), giving \(\Phi=3/4+2^{-(2m+2)}\) by two bilinear sums on the singular slice. In this fixture the retained signed score already equals that value; exact cancellation of the remaining terms is not required for the certificate. Both original phase polynomials are cubic, and the certificate alone still proves \(\Phi>1/3\).

### 4.2 A high-degree individual inverse, and a full low-degree coordinate change

Use the same \(m\) on both halves and one unit upper bidiagonal matrix \(A(t)=B(t)\) with distinct spectator bits on the superdiagonal. For general \(m\), its inverse entry from first to last is the product of \(m-1\) spectator bits: the individual inverse has unbounded Boolean degree. Use \(\ell(y,h,t)=y\), \(m(x,z,t)=(I+A(t))x\). Then the simultaneous pivots obey
\[
 p=A^{-1}(x+y),\qquad q=p+x.
\]
They are exactly reparametrized by \(x=p+q,\ y=A(t)p+x\), a low-degree coordinate map requiring no high-degree inverse evaluation. Take \(Q_f=h^{\mathsf T}((I+A(t))p+y)+r(t)\), \(Q_g=z^{\mathsf T}(q+x)\) in the respective phase formulas. The physical overlap is the uniform signed bias of \(r\); for \(r=t_1t_2t_3\) it is \(3/4\). This is exact full coverage and a cubic realization, not an approximation of the high-degree inverse itself. More arbitrary fixed-degree terms can be included in the \(Q\)'s without breaking the coordinate certificate.

### 4.3 Fibre addresses are genuinely different from listing ordinary inverses

Keep \(A=B\) from the preceding example, but use \(\ell=y,\ m=x\), \(Q_f=h^{\mathsf T}p,\ Q_g=z^{\mathsf T}q\). Now \(p=q=A^{-1}(x+y)\); \(\Phi=1\). With the initial decoder that uses both pivots, at most \(k\,2^{-m}\) of the physical basis can be covered by \(k\) candidate inverse maps, since only a \(2^{-m}\) fraction of such parameter words ever have a preimage. This is a limitation of that fixed parameter coding, even at unit output bias. Instead use parameters \((p,z,x,h,t)\), set \(q=p,\ y=A(t)p+x\), and decode using \(x\). The same theorem now gives full coverage with one quadratic map. This does not establish that a low-degree fibre-address system is always available.

## 5. Checks and prior scope

Run \(\texttt{python3 verify_factor_verified_fourier_coordinates.py}\) with the central Pauli checker in the same directory. It obtains exact normalized overlaps by two independent partial Walsh transforms on 72 small random instances, including singular individual pencils and incomplete coordinate coverage. It checks selected amplitude flatness, injective decoding, duplicate elimination, and the \(1-\mu\) physical error bound, in addition to the three analytic families. The exact checker does not benchmark the conservative low-degree generator constants.

[Aaronson and Ambainis](https://arxiv.org/abs/1411.5729) give BQP-completeness for an explicit polynomial-length **multi-fold** Forrelation promise problem. [Bravyi, Gosset, Grier and Schaeffer](https://arxiv.org/abs/2102.06963) give a different randomized additive estimator for suitable graph-based Forrelation. The partial-Fourier variational target used here has only two phase vectors and a chosen group of Hadamards, and requires verified coverage by low-degree encoders/decoders for the deterministic guarantee. The preceding [nilpotent quotient method](FactorNonlinearNilpotentQuotient.md) used exact polynomial elimination of quadratic systems; this coverage argument allows incomplete, jointly singular, and even individually nonflat sectors in a normalized physical overlap. The general multi-fold compilation/coverage step, and hence the ordinary \(P=BQP\) question, remain open here.
