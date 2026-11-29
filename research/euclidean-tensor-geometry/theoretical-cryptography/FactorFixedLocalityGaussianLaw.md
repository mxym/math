# Variance-sensitive Gaussian energy laws at arbitrary fixed locality

Let \(H=\sum_X h_X\) be a Hermitian observable on bounded-dimensional sites, each term acting on at most \(k\) sites, with \(k\) fixed. No geometric locality, bounded unweighted degree, or commutation is assumed. On a product state \(\rho\), write
\[
 \mu=\operatorname{Tr}(\rho H),\quad f^2=v=\operatorname{Tr}(\rho(H-\mu I)^2),
                  \qquad \lambda=\max_i\sum_{X\ni i}\|h_X\|.
\tag{1}
\]
Here the **full** supplied local incidence is used for the static energy law, not only the number-changing incidence that suffices for time-evolution cutoff. No cancellation across low-order terms is imposed in \(\lambda\), but \(v\) is the actual global variance.

**Theorem.** If \(v>0\), the distribution of the spectral measurement of \((H-\mu)/f\) in \(\rho\) has Kolmogorov error from a standard Gaussian at most
\[
                           C_{d,k}\,(\lambda^2/v)^{1/4}.
\tag{2}
\]
In particular \(\lambda/\sqrt v\to0\) suffices for Gaussian convergence even if the variance is arbitrarily subextensive and the interactions are spatially dense. The bound is not asserted optimal. It complements the stronger \(N\)-rates available for large extensive variance under the usual local lattice hypotheses. The Gaussian approximation, with directly computable \(\mu,v\), is a deterministic fixed-accuracy spectral-threshold estimator in the promised large-variance range. No statement about finding a ground state, arbitrary discontinuous low-variance measurements, or P versus BQP follows.

The proof uses a vacuum creator adapted to the *entire* \(k\)-local observable. Its approximate canonical commutator, including the physical terms that do not create from the vacuum, directly controls the characteristic function.

## 1. The source and the two commutators

First take a pure product \(u=\bigotimes_i u_i\), and let \(M\) count departures from the local reference rays, with projectors \(P_j\). Apply [the pure creator splitting](FactorFixedLocalityIncidenceSimulation.md) to the **full** \(h_X\), subtracting its vacuum scalar before splitting. Thus
\[
              H-\mu I=C+C^\dagger+R,\qquad C=\sum_{\emptyset\ne Y,\ |Y|\le k} C_Y ,
\tag{3}
\]
where \(C_Y=|w_Y\rangle\langle u_Y|\) on \(Y\) creates an excitation on all of its sites, and \(R=\sum_X R_X\) has Hermitian local summands \(R_X u_X=0\). The pure creation vectors for distinct \(Y\)'s are orthogonal in \(Cu\). In particular \(C^\dagger u=0,\ Ru=0,\ \|Cu\|=f\). Both the incidence of the \(C_Y\)'s and that of the \(R_X\)'s are \(O_{d,k}(\lambda)\), as in (4)–(5) of the companion note. This remains true with scalar preserving pieces present, since each local scalar is bounded by \(\|h_X\|\).

In that note's sector proof, also include shift zero after subtracting the vacuum mean. The residual Schur estimate includes shift zero, while the pure creators and annihilators have nonzero shifts. Consequently for any Hermitian \(k'\)-local observable \(B\), not necessarily a number-changing one, the proof gives
\[
 \|P_{j+r}(B-\langle u,Bu\rangle I)P_j\|
         \le C_{d,k'}\bigl(\sqrt{j+1}\,\|(B-\langle B\rangle)u\|
                                  +(j+1)\lambda_B\bigr),\quad |r|\le k',
\tag{4}
\]
where \(\lambda_B\) bounds its full local term incidence. This applies to any supplied decomposition; scalars with empty support need not be charged. For \(R\) itself the source vanishes.

We need the sources of two higher commutators.

**First commutator.** The Hermitian \([C^\dagger,C]\) has a \((2k)\)-local decomposition of incidence \(O(\lambda^2)\): expand in pairs of creators; disjoint supports commute; summing incident overlap norms is bounded by the same counting as (7) of the companion note. The vacuum scalar is \(f^2\). Its possible nonvacuum output on \(u\) comes only from \(C_Y^\dagger C_Zu\) with \(Y\subsetneq Z\). The nonempty surviving support is \(T=Z\setminus Y\); on that support this is a partial vector contraction with norm at most \(\|w_Y\|\|w_Z\|\). For \(a_Y=\|w_Y\|\), set \(g=\max_i\sum_{Y\ni i}a_Y=O(\lambda)\). By Cauchy--Schwarz,
\[
 \left(\sum_{Y\cap T=\emptyset}a_Y a_{Y\cup T}\right)^2
   \le \left(\sum_Y a_{Y\cup T}\right)
                          \left(\sum_Y a_Y^2 a_{Y\cup T}\right)
   \le g\sum_Y a_Y^2 a_{Y\cup T}.
\tag{5}
\]
In these sums \(Y,T\) are nonempty and indices outside the support list have coefficient zero. The last inequality follows by choosing any site in fixed \(T\). Sum (5) over nonempty \(T\); for each fixed nonempty \(Y\), the sum of \(a_{Y\cup T}\) is at most \(g\) by choosing a site in \(Y\). Orthogonality of different surviving supports then proves
\[
              \|([C^\dagger,C]-f^2 I)u\|\le g f .
\tag{6}
\]
This controls commutators between different creation orders, not just each order separately.

**Second commutator.** Let \(B_0=[C^\dagger,R]\), with the same overlap-only local incidence bound \(O(\lambda^2)\). It kills \(u\) because both \(R\) and \(C^\dagger\) do. Its adjoint on \(u\) is \(RCu\). The vector \(Cu\) is supported in sizes at most \(k\), and \(R\) has source zero, so (4) or its residual proof gives \(\|RCu\|\le C\lambda f\). The Hermitian real and imaginary parts of \(B_0\) therefore have scalar zero, and source at most \(C\lambda f\) each. Taking Hermitian parts does not increase the order of interaction or its incidence by more than a fixed constant.

Put \(A=(H-\mu I)/f\), \(a=C^\dagger/f\) and \(\delta=\lambda/f\). Equations (3), (6), (4) and the second commutator bound give
\[
 [a,A]=I+E,\qquad
   \|P_{j+r} E P_j\|
             \le C\left(\delta\sqrt{j+1}+\delta^2(j+1)\right),
                              \quad |r|\le2k .
\tag{7}
\]
Indeed \(f^2 E=[C^\dagger,C]-f^2I+[C^\dagger,R]\), local after its scalar subtraction. For every fixed shift \(r\), outputs from different input sizes are orthogonal. Using the finite bandwidth yields for an arbitrary vector \(\xi\)
\[
        \|E\xi\|\le C\left(\delta\|(M+1)^{1/2}\xi\|
                              +\delta^2\|(M+1)\xi\|\right).
\tag{8}
\]
We also have \(a u=0\) and \(\langle u,A\,\cdot\rangle=\langle u,a\,\cdot\rangle\) as linear forms, since both \(C^\dagger u=0\) and \(Ru=0\).

## 2. Real-time excitation moments on the standardized scale

Let \(\psi(t)=e^{itA}u\). From (4) for the standardized \(A\), its size-\(j\) off-diagonal sector norm is at most \(C(\sqrt{j+1}+\delta(j+1))\) for each of its finitely many shifts. For \(p=1,2\) put \(y_p(t)=\langle\psi(t),(M+1)^p\psi(t)\rangle\). A commutator with the weight changes a size-\(j\)-to-\(j+r\) block by the factor \((j+r+1)^p-(j+1)^p\), of magnitude \(O_{p,k}((j+1)^{p-1})\). Applying \(2|b c|\le|b|^2+|c|^2\) to the neighboring sector norms and then summing gives
\[
        |y_p'(t)|\le C\left[
                           \delta y_p(t)
                        + \langle(M+1)^{p-1/2}\rangle_{\psi(t)}\right]
                    \le C\bigl(\delta y_p(t)+y_p(t)^{1-1/(2p)}\bigr).
\tag{9}
\]
The last inequality is Hölder on the spectral measure of \(M\), and \(y_p\ge1\). Starting with \(y_p(0)=1\), divide the differential inequality by \(2p\,y_p^{1-1/(2p)}\); integration gives
\[
 y_p(t)^{1/(2p)}\le C(1+|t|)\exp(C\delta |t|)
                      \qquad(p=1,2).
\tag{10}
\]
Thus for \(\delta\le1\) and \(|t|\le \delta^{-1/2}\), the two norms in (8) are \(O(1+|t|)\) and \(O((1+|t|)^2)\), respectively. All operators here are finite dimensional. There is no unbounded oscillator domain or limit construction.

## 3. An inhomogeneous Gaussian characteristic equation

Let \(\varphi(t)=\langle u,e^{itA}u\rangle\). For \(t\ge0\), using \(au=0\) and differentiating a product of exponentials,
\[
\begin{split}
 \varphi'(t)
 &=i\langle u,a e^{itA}u\rangle,\\
 [a,e^{itA}]u
 &= i\int_0^t e^{i(t-s)A}[a,A]e^{isA}u\,ds\\
 &= i t e^{itA}u+i\int_0^t e^{i(t-s)A}E\psi(s)\,ds .
\end{split}
\]
The sign in the equation for \(\varphi\) is consequently \(\varphi'+t\varphi=e(t)\). Unitarity and (8)–(10) give
\[
 |e(t)|\le C\bigl[\delta(t+t^2)+\delta^2(t+t^3)\bigr]
               \qquad(0\le t\le\delta^{-1/2}).
\tag{11}
\]
Starting at \(\varphi(0)=1\), the difference from its homogeneous solution \(e^{-t^2/2}\) is the convolution of \(e(s)\) on \(0\le s\le t\) with \(e^{-(t^2-s^2)/2}\). For \(t\le1\) bound it by \(C\delta t^2\). For \(t\ge1\) one uses
\(t^2-s^2\ge t(t-s)\), so the convolution mass is at most \(2/t\). Hence
\[
 |\varphi(t)-e^{-t^2/2}|
       \le C\begin{cases}
            \delta t^2, &0\le t\le1,\\
            \delta t+\delta^2t^2,&1\le t\le\delta^{-1/2}.
          \end{cases}
\tag{12}
\]
Negative \(t\) is obtained by complex conjugation. Esseen's smoothing inequality against the standard Gaussian CDF bounds the Kolmogorov error by
\(C[\int_0^T|\varphi(t)-e^{-t^2/2}|\,dt/t+1/T]\).
Use \(T=\delta^{-1/2}\) to get \(O(\delta^{1/2})\), as claimed. For \(\delta>1\) the stated bound follows from the trivial Kolmogorov distance at most one by adjusting constants. This proof compares characteristic functions of the **actual** \(A\), with no separate long-time Duhamel loss from replacing \(R\).

For a mixed product take an independent local purification, viewing \(H\) as tensored with identities. The spectral measure, \(\lambda,\mu,v\) are unchanged and the local dimension only squares. Given local rational input data, \(\mu,v\) are computable by one- and two-term product contractions, since each support union has bounded size. Under a known large-variance ratio making (2) smaller than the requested fixed error budget, the appropriate Gaussian CDF can then be evaluated in polynomial bit time. This gives an additive estimate at an arbitrary moving energy threshold within that variance range, not exact decisions at exponentially close thresholds.

For an example with subextensive variance and genuine noncommutation, take qubits from all zero, add \(\sum_{i=1}^{p_n} X_i\) for \(p_n\to\infty\) as slowly as \(\lceil\log n\rceil\), and add the dense three-site interactions
\(\frac1{n^2}\sum_{i<j<k}Q_iQ_j X_k\), where \(Q_i=|1\rangle\langle1|\). The three-site part kills the original vacuum and has bounded incidence. The variance is exactly \(p_n\). No fixed-degree lattice or extensive variance hypothesis applies to this example, yet (2) tends to zero.

For comparison, [arXiv:2307.05200](https://arxiv.org/abs/2307.05200) obtains an \(O(N^{-1/2})\) Berry--Esseen bound for product states in an extensive-variance regime with bounded local overlaps; [Cramer et al., arXiv:2605.03829](https://arxiv.org/abs/2605.03829) treat lattice systems and finite correlations, with the familiar nearly optimal extensive-rate form. These results are stronger in relevant overlapping large-variance models. The conditions here allow general bounded **weighted incidence** and subextensive variance; the rate depends on \(\lambda/f\) rather than the number of sites. The creator splitting builds on [the fixed-locality incidence theorem](FactorFixedLocalityIncidenceSimulation.md); (5)–(7) and the characteristic equation are the additional ingredients. No priority is claimed for Gaussian energy laws in general.

The accompanying exact checker verifies mixed-order commutator sources and the finite Taylor form of the characteristic equation, including nonzero residual terms, on bounded-size examples.
