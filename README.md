# Algebraic degrees of Dickson exponential sums over prime fields

Let \(p\) be an odd prime, \(d\ge1\), and \(b\in\mathbb F_p^\times\). Let \(D_d(x,b)\) be the Dickson polynomial of the first kind, specified by \(D_0=2\), \(D_1=x\), and \(D_j=xD_{j-1}-bD_{j-2}\). Fix a primitive \(p\)-th root of unity \(\zeta_p\), and put
\[
S=\sum_{x\in\mathbb F_p}\zeta_p^{D_d(x,b)}.
\]

**Theorem.** The generated field and algebraic degree are exactly
\[
\begin{array}{c|c|c}
\text{condition} & \mathbb Q(S) & [\mathbb Q(S):\mathbb Q]\\ \hline
\gcd(d,p^2-1)=1 & \mathbb Q\quad(S=0) & 1\\
d\ \text{even} & \mathbb Q(\zeta_p) & p-1\\
d\ \text{odd},\ \gcd(d,p^2-1)>1 & \mathbb Q(\zeta_p)^+ & (p-1)/2 .
\end{array}
\]
The rows are disjoint because \(p\) is odd. The conclusion is uniform in the nonzero parameter \(b\). There is no bound on \(d\) relative to \(p\).

This answers the question about \(S_1(D_d(x,b))\) asked in [Daqing Wan, *Exponential Sums over Finite Fields*, §7.3.1, p. 1262, remark after Example 7.36](https://www.math.uci.edu/~dwan/expsum.pdf#page=38) ([published article](https://doi.org/10.1007/s11424-021-0066-8)). The surrounding prime-field section introduces polynomials of degrees \(1\) through \(p-1\), and the remark asks for the degree for \(b\ne0\). The result here includes that range. It concerns the ordinary generated field over \(\mathbb Q\) for exponential sums over \(\mathbb F_p\), not trace sums over extension fields.

## 1. Stabilizers and fiber parity

For \(y\in\mathbb F_p\), let \(m(y)=|\{x:D_d(x,b)=y\}|\). Identify the Galois group of \(\mathbb Q(\zeta_p)\) with \(\mathbb F_p^\times\), with \(t\) acting by \(\zeta_p\mapsto\zeta_p^t\). It fixes \(S\) if and only if \(m(ty)=m(y)\) for every \(y\). In fact a difference of the two sums is a polynomial in \(\zeta_p\) of degree at most \(p-1\). If it vanishes, that polynomial is a constant multiple of \(\Phi_p(T)=1+T+\cdots+T^{p-1}\). Its coefficient sum is zero, so the multiple is zero. Likewise \(S=0\) if and only if every \(m(y)=1\): for the sum itself, the coefficient sum \(p\) forces the multiple of \(\Phi_p\) to be one.

The recurrence gives \(D_d(-x,b)=(-1)^dD_d(x,b)\). If \(d\) is even, all \(x\ne0\) occur in pairs \(\{x,-x\}\) in their respective fibers. Therefore the unique odd-multiplicity fiber is at \(D_d(0,b)=2(-b)^{d/2}\), a nonzero value. Any multiplier preserving the fiber counts must fix that value, hence must be one. Also \(D_d\) cannot be a permutation in this even case. This proves the second row. If \(d\) is odd, the change of variable \(x\mapsto -x\) shows that \(-1\) fixes \(S\).

## 2. The two torus sums

The recurrence also gives
\[
D_d(u+b/u,b)=u^d+(b/u)^d\quad(u\ne0).
\]
For every \(x\in\mathbb F_p\) the roots of \(U^2-xU+b\) lie in \(\mathbb F_{p^2}^\times\), and are either both in \(\mathbb F_p^\times\) or both of norm \(b\). Count the multiset union of \(\mathbb F_p^\times\) and \(\{u:u^{p+1}=b\}\). The map \(u\mapsto u+b/u\) then counts each \(x\) twice. For a double root the same root occurs once in each of the two sets. If \(\gcd(d,p^2-1)=1\), the \(d\)-th power map is injective on \(\mathbb F_{p^2}^\times\). If two Dickson values agree, the two unordered pairs of powered roots agree, since their sums agree and their products are both \(b^d\). Injectivity makes the original unordered pairs agree. Therefore \(D_d\) permutes \(\mathbb F_p\), proving the first row.

It remains to consider \(d\) odd and \(\gcd(d,p^2-1)>1\). Use the \(\mathbb F_p\)-valued power moments
\[
M_r=\sum_{x\in\mathbb F_p}D_d(x,b)^r .
\]
For any stabilizing \(t\), invariance of the multiplicities gives \(t^rM_r=M_r\). We identify one or two indices \(r\) at which \(M_r\ne0\).

Put \(g_\pm=\gcd(d,p\pm1)\), \(L_\pm=(p\pm1)/g_\pm\). Using the twice-counted union described above,
\[
M_r=\frac12\left(
   \sum_{u\in\mathbb F_p^\times}(u^d+b^du^{-d})^r+
   \sum_{u^{p+1}=b}(u^d+b^du^{-d})^r
   \right)
\]
in \(\mathbb F_{p^2}\). In the binomial term indexed by \(j\), the exponent of \(u\) is \(d(r-2j)\). The split torus contributes only if \(L_-\mid r-2j\), and then the power sum on that torus is \(p-1=-1\) in \(\mathbb F_p\). On the norm-\(b\) coset the corresponding criterion is \(L_+\mid r-2j\), and the power sum in that case is \(b^{d(r-2j)/(p+1)}\): write the coset as a chosen norm-\(b\) element times the norm-one group and use \(p+1=1\) in \(\mathbb F_p\). The central term \(r=2j\), if present, cancels between the two tori.

For the two terms with \(r-2j=\pm L_\pm\), suppose \(r\ge L_\pm\) and the parities agree. Their contribution, including the factor \(1/2\), is
\[
\epsilon_\pm\binom r{(r-L_\pm)/2}
  b^{d(r-L_\pm)/2} A_\pm,
\qquad
\epsilon_-=-1,\quad \epsilon_+=1,\quad
A_-=1,\quad A_+=b^{dL_+/(p+1)}. \tag{1}
\]
Indeed their binomial coefficients agree. The two remaining powers of \(b\) agree because in both cases \(A_\pm^2=b^{dL_\pm}\) in \(\mathbb F_p\): in the split case \(p-1\mid dL_-\), and in the nonsplit case \(dL_+\) is a multiple of \(p+1\), so \(dL_+-2dL_+/(p+1)\) is a multiple of \(p-1\).

## 3. The two moments do not cancel

Because \(d\) is odd, the two integers \(g_\pm\) are odd. Thus \(L_\pm\) are both even and have different \(2\)-adic valuations, so they are distinct. Write \(L\) for the smaller, \(L'\) for the larger, and let \(A,\epsilon\) be the constants in (1) for the smaller one. At least one of \(g_\pm\) is at least three, so \(2\le L\le(p+1)/3\).

At \(r=L\), only the two noncentral terms from the smaller torus survive. Hence \(M_L=\epsilon A\ne0\). If \(L=2\), this already forces \(t^2=1\).

If \(L\ge4\), take \(r=L+2\). This index satisfies \(1<r<p-1\) since \(L\le(p+1)/3\) and \(L\ge4\) entails \(p\ge11\). Also \(r<2L\), so no nonzero multiple beyond \(\pm L\) from the smaller torus can occur. If \(L'>r\), formula (1) gives \(M_r=\epsilon r b^d A\ne0\). The only other case is \(L'=r\). Then
\[
M_r=\epsilon(r b^d A-A'),\qquad
\left(\frac{A'}{b^d A}\right)^2
   =\frac{b^{dL'}}{b^{2d}b^{dL}}=1.
\]
The ratio is \(1\) or \(-1\), and \(1<r<p-1\), so this moment is nonzero as well. In particular simultaneous torus resonances at this second index do not cause cancellation.

The two nonzero moments force \(t^L=t^{L+2}=1\), whence \(t^2=1\). Both \(1\) and \(-1\) stabilize the sum, by oddness. Also the nonzero moment at \(r=L<p-1\) proves that \(D_d\) is not a permutation, since a permutation has zero power moment at every index \(1\le r<p-1\). The fixed field of this stabilizer is the maximal real subfield, proving the last row.

## Checks and related work

As a finite check separate from the proof, direct recurrence evaluation and fiber counting were compared with the stabilizer criterion for all 24 odd primes \(p\le97\), all \(1\le d\le p^2-1\), and two representatives for the square classes of \(b\). These give 131,536 parameter cases, including 35,704 permutations. In the remaining cases all 6,754,000 multiplier tests agreed. Square-class reduction uses \(D_d(ax,a^2b)=a^dD_d(x,b)\) for \(a\ne0\), obtained from the recurrence. The Dickson value function on \(\mathbb F_p\) is periodic in \(d\) modulo \(p^2-1\), by the identity in §2.

Wan's Theorem 7.28 gives a general bound from the zero-fiber size and identifies particular exact degrees. The torus parametrization used here is classical; [Brazelton, Harrington, Litman and Wong](https://doi.org/10.1016/j.jnt.2024.04.016) use the split and nonsplit decomposition to study the sizes and sums of **distinct** Dickson values. Here the multiplicities of the values determine the Galois stabilizer, and the first two torus resonances control it in the odd nonpermutation case.
