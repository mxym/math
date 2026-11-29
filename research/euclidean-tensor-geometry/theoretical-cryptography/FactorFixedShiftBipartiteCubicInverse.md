# A fixed scalar shift for constant-precision bipartite cubic inverse hardness

There is a **single fixed positive algebraic constant** \(z_*\in(2.68,2.69)\) such that the following promise problem is PromiseBQP-complete: for an explicitly row-succinct simple connected bipartite cubic graph with signed adjacency \(H\) (all edge weights \(+1\) or \(-1\)), compare one marked diagonal of \((z_* I-H)^{-1}\) to a rational threshold at a sufficiently small **constant absolute error**. The hard instances satisfy
\[
      z_*I-H\succ0,\qquad
      \|z_*I-H\|<6,\qquad
      \|(z_*I-H)^{-1}\|=O((\log N)^3).
\]
The shift is independent of the circuit and the graph order; it need not be part of the input. This combines constant precision, a fixed shift, and bipartite uniform signed cubic support. The earlier [uniform cubic result](FactorUniformSignedCubicInverse.md) and its [bipartite subdivision](FactorBipartiteUniformSignedInverse.md) had constant error with an instance-dependent shift, or a fixed algebraic shift with an inverse-polynomial readout gap. Here the graph itself calibrates the near-resonant scalar clock. The global girth is four; no growing global girth, unsigned hardness, or complexity-class separation is asserted.

## 1. A variable-depth transparent cap at a fixed shift

Let \(C\) denote the ten-vertex bipartite two-port cap of the [subdivision theorem](FactorBipartiteUniformSignedInverse.md). It has opposite-colored degree-two ports, all other vertices cubic, spectrum in \([-\sqrt5,\sqrt5]\), and its port resolvent is \(c_0(z) I_2\) at \(z>\sqrt5\), where
\[
                   c_0(z)=\frac{z}{z^2-2}.
\tag{1}
\]
The following operation preserves transparency. Given two such caps with scalar port values \(x(z),y(z)\), add two fresh vertices, each joined by one positive edge to the corresponding port in each input cap. Old ports become cubic, the fresh degree-two vertices are the new ports, and the bipartitions can be oriented consistently. Eliminating the old caps gives the new scalar port value \(1/(z-x-y)\) and precisely zero transmission. The graph is simple, connected and bipartite.

As a starting cap apply the operation twice with two identical inputs each time, so its value is
\[
     d_0(z)=\frac1{z-2c_1(z)},\qquad
     c_1(z)=\frac1{z-2c_0(z)}.
\]
Thereafter at each step use one copy of the previous cap and one copy of \(C\). The resulting cap \(C_L\) still has opposite ports and scalar value
\[
                  d_{L+1}(z)=\frac1{A(z)-d_L(z)},\qquad
                  A(z)=z-c_0(z),
\tag{2}
\]
with \(46+12L\) vertices. Define the small attractive fixed point
\[
                 t(z)=\frac{A(z)-\sqrt{A(z)^2-4}}2
\]
where \(A(z)>2\). On \(2.68\le z\le2.69\), \(A\) is increasing, \(t\) decreasing, and \(d_0\) decreasing, since each of the defining positive scalar denominators is increasing. By direct rational bounds at the endpoints,
\[
    .659<t(z)<.670,\qquad .672<d_0(z)<.684 .
\tag{3}
\]
These can be checked without numerical radicals using \(t+1/t=A\), decreasing in \(t\in(0,1)\). Thus \(0<t<d_0<1<t^{-1}\). The map (2) sends \((t,t^{-1})\) into itself and the iteration decreases to \(t\). Its cross ratio \((d-t)/(d-t^{-1})\) is multiplied by \(t^2\) at each step. In particular \(d_L(z)-t(z)=\Theta_z(t(z)^{2L})>0\) for fixed \(z\) in this interval.

The function \(z(z-t(z))-3\) is strictly increasing there, and its endpoint values bracket \(s_0=1+\sqrt2\): at \(2.68\) use \(t>.669\), and at \(2.69\) use \(t<.660\). Define \(z_*\) as the unique point satisfying
\[
                        z_*(z_*-t(z_*))-3=s_0 .
\tag{4}
\]
This is a fixed algebraic number. Writing \(y=z^2\) and eliminating \(t=z-(s_0+3)/z\) from \(t(A-t)=1\) gives \((2+\sqrt2)y^2-(20+9\sqrt2)y+36+16\sqrt2=0\); its rational norm yields \(z^8-22z^6+159z^4-432z^2+392=0\). Equation (4) selects the small-root branch and the indicated interval. All constants are specified independent of the input. The entire sequence of cap matrices is uniformly below \(z_*\) at the upper edge. Indeed, choose a fixed small \(\gamma>0\) with \(z_*-\gamma\) still in \((2.68,2.69)\). At that evaluation point the two starting parallel-cap Schur denominators are positive, the base caps themselves have a fixed spectral gap, and (2), (3) keep every succeeding Schur denominator positive. Induction by block positivity shows every cap has top at most \(z_*-\gamma\). By bipartiteness the same magnitude bound applies at the lower edge.

Substitute \(C_L\) for the fixed cap in the exact [subdivision transform](FactorBipartiteUniformSignedInverse.md). At the **fixed physical shift \(z_*\)** the induced original-graph shift is now
\[
       s_L=z_*(z_*-d_L(z_*))-3=s_0-\Delta_L,\qquad
       \Delta_L=z_*(d_L(z_*)-t(z_*))=\Theta(t(z_*)^{2L})>0 .
\tag{5}
\]
On the old vertices, both independent Schur copies are \((s_L I-H_{\rm old})/\zeta_L\), where \(\zeta_L=z_*-d_L(z_*)\) is bounded away from zero and infinity. This follows from the same \(BB^*=3I+H_{\rm old}\) incidence identity. The two removed blocks have uniform gaps and the bridge norms remain bounded, so the original inverse norm promise, up to a fixed factor, and the scaling of marked readout by \(\zeta_L\), hold for all \(L\).

## 2. Integer clock padding realizes a constant-readout interval

Use the previous [clock and marked cable](FactorUniformSignedCubicInverse.md), before subdivision. Its band edge is \(s_0=1+\sqrt2\), its one-port terminal cap value is denoted
\[
                        c_{\rm old}(s)=\frac1{s-2/(s+1)},
\]
and write \(r=\sqrt2\), \(\tau(s)=2c_{\rm old}(s)\), and
\(\ell_0=r-\tau(s_0)=(3\sqrt2-2)/7\). In particular \( .31<\ell_0<.33\). The baseline compact clock has \(2(T+1)\) sites, first bond \(1\), then alternating \(\sqrt2,1,\ldots,1\), and the two endpoint corrections \(\tau(s)\). The scalar even and odd endpoint resolvents are \(g_+=d+f\) and \(g_-=d-f\) in the earlier notation. We prove that, for each sufficiently small \(\Delta=s_0-s>0\), there is an **integer** padded length \(T=2m=\Theta(\Delta^{-1/2})\) at which \(s\) lies above the baseline top and
\[
                             \frac72<g_+(s)<4.
\tag{6}
\]

Fold the compact clock in the even sector. Its last half-chain site is an even-position site, and the cut bond for \(T=2m\) is \(1\), giving a \(+1\) last diagonal addition in the even adjacency. Test subtraction of \(G^{-1}\) at the first site of its positive Schur matrix (with \(G>0\), or \(G=\infty\) for the baseline). This is equivalent to enlarging the left boundary correction to \(\tau_G=\tau(s)+G^{-1}\). Eliminate all the odd-position sites of the half-chain, whose diagonal is \(s>0\), and multiply the resulting matrix by \(s/r>0\). The remaining sites \(0,\ldots,m\) have off-diagonal \(-1\), common diagonal \(2\cos\theta=(s^2-3)/r\), and additional endpoint subtractions
\[
          p_G(s)=\frac{s\tau_G-2}{r},\qquad
          q(s)=\frac{s-1}{r}
\tag{7}
\]
at the left and the right, respectively. For example the unscaled first diagonal is \(s-\tau_G-1/s\) and the last is \(s-1-2/s\). Here \(\theta>0\) is small and \(\theta=\Theta(\sqrt{\Delta})\).

For \(G=7/2,4,\infty\), near \(s_0\) one has \(p_G<1\) because \(1/G<\ell_0\). Define angles \(\chi_G\in(0,\pi/2)\) and \(\psi\in(0,\pi)\) by
\[
    \cot\chi_G=\frac{\cos\theta-p_G}{\sin\theta},
          \qquad
    \cot\psi=\frac{q-\cos\theta}{\sin\theta}.
\]
Then \(u_k=\sin(k\theta+\chi_G)\) solves the homogeneous tridiagonal recurrence and the left fictitious boundary \(u_{-1}=p_G u_0\). The trial right boundary \(u_{m+1}=q u_m\) occurs at the real critical length
\[
                      m_G(s)=\frac{\psi-\chi_G}{\theta}.
\]
In the window considered below all \(u_k\) through \(m+1\) are positive. The leading pivots before the final site are ratios of consecutive \(u_k\)'s, hence positive, and the sign of the last pivot is the sign of \(u_{m+1}-q u_m\). Dividing by \(u_m>0\) gives \(\sin\theta(\cot(m\theta+\chi_G)-\cot\psi)\). Thus on that window the matrix is positive exactly when \(m<m_G(s)\); if \(m>m_G(s)\) it has a negative direction. This does not assert a positivity criterion for lengths many half-wavelengths beyond the window.

Since \(q=1+O(\theta^2)\), \(\psi=\pi/2+O(\theta)\), and \(\chi_G/\theta\to1/(1-p_G(s_0))\). Also \(m_{7/2}<m_4<m_\infty\). By (7) and \(r+2=s_0r\), the width of the desired real interval satisfies
\[
 \lim_{s\uparrow s_0}(m_4-m_{7/2})
       =\frac{r}{s_0}
           \left(\frac1{\ell_0-2/7}-\frac1{\ell_0-1/4}\right)>5 ,
\]
using \(\ell_0<.33\) and \(r/s_0>1/2\). Thus \((m_{7/2},m_4)\) contains integers for all sufficiently small \(\Delta>0\); such an \(m\) is \(\Theta(\Delta^{-1/2})\) from the displayed asymptotics. Its baseline even matrix is positive since the \(G=4\) modified matrix is positive. The odd half is a positive terminal pin perturbation of that baseline even half and is also positive. By the rank-one positivity criterion \(S-G^{-1}E_0\succ0\) iff \(g_+<G\) for a positive \(S\), the two strict critical-length inequalities give (6). The caps eliminated above remain a fixed distance below \(s\), so this also certifies the compact baseline positivity before eliminating them.

## 3. Uniformity, actual gap, and readout

Choose \(L=O(\log(\text{source size}+2))\) large enough that the interval of integers in Section 2 is above the necessary number of clock slots. For instance, a large fixed multiple of that logarithm plus a fixed constant works, by (5) and the \(m_G=\Theta(t(z_*)^{-L})\) scale. It also keeps \(m\) and hence the output address length polynomial in the source size. Search positive integers up to \(O(\Delta_L^{-1/2})\), testing (6) by exact tridiagonal pivots and the even endpoint cofactor at \(s=s_L\). All numbers lie in the fixed algebraic field generated by \(z_*,\sqrt2,t(z_*)\), so the \(O(L)\) scalar recurrences and polynomial-size continuants have polynomial bit complexity, including algebraic comparisons. The interval proof guarantees that the search succeeds, with no search over the quantum gate output.

The source interference circuit in the [clock construction](FactorUniformSignedCubicInverse.md) has an even number of Hadamard slots: a circuit and its inverse contribute equal counts after replacing Toffolis and absorbing diagonal signs, and the two outside Hadamards add two. One may pad by arbitrarily many \(H_jH_j\) pairs. Pad the number of bits to \(\Theta(m)\), use an identity pair on every bit to guarantee graph connectivity, and fill the remaining slots to \(T=2m\) by additional pairs. The lower bound on the chosen \(m\) can be made a fixed large multiple of the original source size to allow all this padding. It preserves the amplitude \(\mathcal A=1-p\) and gives \(\log N_{\rm old}=\Theta(T)\).

Now apply the gap and readout analysis of the fixed-shape clock. With \(\Delta_L=\Theta(T^{-2})\) and a positive even half, the [Dirichlet–Neumann versus Dirichlet–Dirichlet comparison](FactorUniformSignedCubicInverse.md) shows \(g_-(s_L)\le1/\ell_0+O(1/T)<3.3\): its proof only used positivity of the even half, not the equality \(g_+=4\). Thus \(f=(g_+-g_-)/2>.1\) and \(d+f<4\). The compact top eigenvector's even endpoint spectral mass is \(\Omega(T^{-3})\) by the earlier nonincreasing-flux estimate, so its pole in \(g_+(s_L)<4\) implies a gap \(s_L-\rho_T=\Omega(T^{-3})\). The actual two-port cable subtracts the same safe rank-two correction of norm \(<.12\), with the baseline marked inverse norm at most \(d+f<4\); hence the actual gap retains order \(\Omega(T^{-3})\). The marked inverse is the same monotone function \(F(f\mathcal A)\) whose derivative with respect to its argument is at least \(bd\) with \(b>.01\) and \(d>(7/2)/2\). This gives constant separation from \(F(f/2)\) on both promised values of \(\mathcal A\). These steps require the shifts only in a fixed neighborhood of \(s_0\), which (5) ensures.

Finally transform the actual clock graph using \(C_L\) as in Section 1. All final edges are \(\pm1\), all vertices are cubic and the graph is connected and bipartite. The marked inverse and its threshold are multiplied by the bounded positive \(\zeta_L\); choose a rational threshold of adequate constant accuracy. The inverse norm remains \(O(T^3)\), since the removed cap and subdivision gaps are uniform, while the order changes by a factor \(74+18L\). Thus \(\log N=\Theta(T)\) still. The fixed \(z_*\) can be evaluated to polynomial bit precision as a constant algebraic number in the standard sparse-Hamiltonian quantum membership argument. The reduction and membership are ordinary and uniform, not oracle statements.

This is one extension of the same signed inverse reduction: the extra ingredients are an explicit transparent recursive cap and the fixed-width interval of allowed clock lengths. Nothing here removes dependent gate signs, increases global girth beyond four, or resolves \(\mathsf P\) versus \(\mathsf{BQP}\).


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_fixed_shift_bipartite_cubic_inverse.py
~~~

The checker encloses the fixed algebraic shift by certified rational square-root intervals, verifies four integer clock choices by exact rational leading minors and readout bounds, and independently constructs and eliminates eight physical recursive caps. The asymptotic spectral and complexity claims come from the proof, not interpolation of those finite checks.
