# Finding diagonal theta certificates at the padded boundary

The [diagonally damped theta theorem](diagonal-theta-curvature.md) makes every point of a declared rectangular Gaussian residue law relatively approximable once the different coordinate dampings are supplied. This note removes that extra input. Finding an exact certificate on its possibly singular boundary is unnecessary: a controlled dilation of the quadratic form creates a rationally accessible convex-feasibility certificate, while changing each theta value by only the requested relative error.

## 1. Result and precise scope

Let \(B\succ0\) be a given rational matrix or \(\pi\) times a given rational matrix, and let \(b/(2\pi)\in\mathbb Q^n\) be given. Write
\[
   \mathcal F(B,b)=\sum_{k\in\mathbb Z^n}e^{-k^\mathsf T B k+i b\cdot k},\quad
   C(s)=2\sum_{\ell\ge1}\frac{e^{-(2\ell-1)s}}{(1-e^{-(2\ell-1)s})^2}.
\]
Assume that there exists some real diagonal \(D=\operatorname{diag}(s_i)\), \(s_i\ge1\), such that
\[
 B-D\succeq0,\qquad 2\,\operatorname{diag}(\sqrt{C(s_i)})\,(B-D)\,
                       \operatorname{diag}(\sqrt{C(s_i)})\preceq I. \tag{1}
\]
The diagonal is **not** supplied and no strict margins are promised in (1).

**Theorem.** On this promise there is a randomized approximation scheme for \(\mathcal F(B,b)\) to relative error \(\epsilon\) in time polynomial in the bit length and \(1/\epsilon\). The diagonal search part is deterministic. The same statement holds for every specified point of a completely given Gaussian modulo a rectangular integer grid, assuming existence of (1) only for the corresponding coarse-grid dual precision. In both cases values on the original input are estimated, although an intermediate numerical approximation is computed at a nearby matrix.

There is no claim to an exact decision procedure for feasibility of (1) at an exactly specified boundary, or to approximation outside the promise. This is a statement about given forward theta sums and distributions only.

The dependence on the companion note is limited to its positive integral (2), the uniform estimate \(|\log\theta_s(u)|\le3\) for \(s\ge1\), its FPRAS given a certificate including at the boundary, and its transfer to a finer rectangular grid. A fixed copy of that dependence is [this commit](https://github.com/mxym/math/blob/5e57dae5ee03c68c70df4ece7f407c55684e22a8/research/euclidean-tensor-geometry/theoretical-cryptography/diagonal-theta-curvature.md).

## 2. The seemingly nonlinear certificate has a convex feasible set

Put
\[
  \lambda(s)=2C(s),\qquad u(s)=1/\lambda(s),\qquad
                   a(s)=\frac1{s+u(s)}=\frac{\lambda(s)}{1+s\lambda(s)} .
\]
The second inequality of (1) is exactly \(B\preceq\operatorname{diag}(s_i+u(s_i))\), hence by inversion
\[
       B-\operatorname{diag}(s_i)\succeq0,\qquad
       B^{-1}-\operatorname{diag}(a(s_i))\succeq0. \tag{2}
\]
We next show that \(a\) is strictly convex, decreasing, and 64-Lipschitz on \([1,\infty)\). The number 64 is only a convenient uniform constant.

The series
\[
       \lambda(s)=4\sum_{j\ge1}\frac{j e^{-j s}}{1-e^{-2j s}}
\]
has a positive exponential expansion. Let \(m=-(\log\lambda)'\) and \(v=(\log\lambda)''\ge0\), the mean and variance of the rate in this positive expansion. Then \(u'=mu,\ u''=(m^2-v)u\). Consequently the numerator governing the sign of \(a''\) is bounded below by
\[
 \begin{split}
 2(1+u')^2-(s+u)u''
   &\ \ge\ 2+4mu+m^2u(u-s). \tag{3}
 \end{split}
\]
If \(u\ge s\) this is positive. It is also positive if \(ms\le4\), because the right side is \(2+mu(4-ms)+m^2u^2\).

For \(s\ge3\), let \(r=e^{-s}\le1/16\). The geometric estimate on the original \(\ell\)-series gives
\[
      s\lambda(s)\le\frac{4s e^{-s}}{(1-e^{-s})^2(1-e^{-2s})}<1.
\]
Indeed \(s e^{-s}\le3e^{-3}<3/16\) and the denominator is \(>3/4\). Thus \(u>s\) there. For \(1\le s\le3\), differentiating the \(j\)-series and using \(r=e^{-s}\) gives the elementary bound
\[
 m(s)\le
 \frac{1+r^2}{(1-r^2)^2}\,
 \frac{\sum_{j\ge1} j^2 r^j}{\sum_{j\ge1}j r^j}
 =\frac{1+r^2}{(1-r)^3(1+r)}. \tag{4}
\]
The right side is increasing in \(r\), as is clear from the two-factor expression before simplification. On the following successive intervals, the listed rational upper bound \(r_0\) follows for the left endpoint by the elementary exponential series, and its substitution in (4) times the right endpoint is strictly less than \(4\):
\[
\begin{array}{c|ccccc}
\text{interval}&[1,9/8]&[9/8,7/5]&[7/5,19/10]&[19/10,13/5]&[13/5,3]\\
r_0&3/8&1/3&1/4&1/6&1/12 .
\end{array}
\]
Thus (3) answers the convexity question throughout. Also \(a'=(\lambda'-\lambda^2)/(1+s\lambda)^2<0\). All terms of \(\lambda\) and \(-\lambda'\) decrease with \(s\); \(\lambda(1)<5\) from \(C(s)\le6e^{-s}\), and \(m(1)\le4\) from (4). Hence \(|a'|\le45<64\).

It follows that the second constraint of (2) is a concave matrix superlevel constraint and the first is affine. In particular (2), with any specified separate PSD margins, is a convex feasibility problem. The claim uses inverses before testing convexity; the more obvious inequality \(B\preceq\operatorname{diag}(s_i+u(s_i))\) alone does not exhibit it.

## 3. Polynomial-time search given quantitative slack

We detail the numerical search because the damping widths and the eigenvalues of the matrix may vary exponentially in their bit encoding. Suppose a matrix \(B=\omega A\), \(\omega=1\) or \(\pi\), has a feasible diagonal with a known rational \(\gamma>0\) of slack in both constraints of (2) and above the lower bounds \(s_i\ge1\). A deterministic algorithm, polynomial in the input length and \(\log(1/\gamma)\), finds a diagonal of the form \(\omega\operatorname{diag}(x_i)\) with \(x_i\in\mathbb Q\) satisfying (2). Here and below one may decrease a slack parameter by a fixed factor.

Use \(x_i=s_i/\omega\). The two matrices to test are the rational affine matrix \(A-\operatorname{diag}(x_i)\) and
\[
                A^{-1}-\omega\operatorname{diag}(a(\omega x_i)).
\]
Their Lipschitz constants in Euclidean norm are bounded by \(1\) and \(16\cdot64\). A rational lower bound for the box search can be chosen just above \(1/\omega\) at distance \(O(\gamma)\), with upper bounds at twice a rational bound on \(\|B\|\) plus one; if \(\gamma\) is large first decrease it to at most one. These bounds have polynomial bit length. The body with (say) \(\gamma/8\) margins in the two new variables contains a Euclidean ball of radius \(\Omega(\gamma)\) when the promised pre-scaling body with \(\gamma\) margins exists. This follows from the Lipschitz bounds, \(\omega\in[1,4]\), and the slacks above the domain endpoints.

For clarity, a separation-or-accept oracle at a specified level \(\delta\) works as follows. All candidate points outside the box have a rational coordinate cut. Inside the box, test the first matrix with threshold \(\delta/2\) exactly by rational congruence. Test the second at the same threshold using a rational approximation at operator error at most \(\delta/8\). If both tests pass, the output is a true certificate with positive slack. If either fails, a rational negative quadratic vector for the matrix minus \(\delta I/2\) follows by rational symmetric elimination. For the rational matrix this immediately gives a central cut retaining all points of the target body with margin \(\delta\). For the second, write the violating convex scalar function as
\[
        F_w(x)=\frac{\sum_i w_i^2\omega a(\omega x_i)-w^\mathsf T A^{-1}w}{\|w\|^2}.
\]
The true value at the candidate is \(>-5\delta/8\), whereas every target point has \(F_w\le-\delta\). By convexity its gradient separates them with margin at least \(3\delta/8\) before normalizing the cut. Approximating the gradient to Euclidean error \(<\delta/(16R)\), with \(R\ge1\) a bound on the diameter of the box, still gives a valid rational central cut. No cut is needed if a relaxed point has already been accepted. If the purported separator is zero, the promised target body cannot exist.

To evaluate \(a(s),a'(s)\) use the positive exponential series for \(\lambda,\lambda'\) on \(s\ge1\), truncated with geometric tails including polynomial factors in the rate. The formula \(a'=(\lambda'-\lambda^2)/(1+s\lambda)^2\) and its counterpart for \(a\) use denominators at least one; the extra precision for multiplying by \(s\) only costs \(O(\log(2+s))\) bits. Very large positive exponents can be discarded once they are below the requested absolute precision. Inversion of \(A\) and finding the rational quadratic vector use rational linear algebra of polynomial bit length. Thus the cut oracle is polynomial in the data, \(\log R\) and \(\log(1/\delta)\). The rational ellipsoid feasibility method [2] keeps the target body. If the promised ball is present it must reach an accepted point before the usual polynomial volume bound, since otherwise it would have an enclosing ellipsoid smaller than that ball. Accept by the indicated tests, not by trusting approximate equality at the boundary.

## 4. Robustification without a slack assumption on the original matrix

Now suppose only the existence of (1). Put \(r=1+\eta\), with \(0<\eta\le1/4\) rational, and consider \(B'=rB\) and the unobserved diagonal \(rD\). For \(r\ge1\) and \(s>0\),
\[
                r^2 C(rs)\le C(s), \tag{5}
\]
termwise: each summand of \(C\) has a constant multiple of \(1/\sinh^2((2\ell-1)s/2)\), and \(\sinh(rt)\ge r\sinh(t)\) for \(t>0\) by convexity. Thus the matrix \(K'\) of (1) for \(B',rD\) is bounded above by \(I/r\) (apply a diagonal congruence to \(K\preceq I\)). This gives
\[
    \operatorname{diag}(rs_i+u(rs_i))-B'
                   \succeq (1-1/r)\operatorname{diag}(u(rs_i))
                   \succeq (\eta/16) I, \tag{6}
\]
using \(u(s)=1/(2C(s))>1/6\) for \(s\ge1\). If \(U\ge\max(1,\|B'\|)\) is a known rational bound and \(g=\eta/16\), inversion implies
\[
     B'^{-1}-\operatorname{diag}(a(rs_i))
                  \succeq B'^{-1}-(B'+gI)^{-1}
                  \succeq \eta/(32U^2)\, I. \tag{7}
\]
This avoids any bound on the potentially enormous inverse-curvature value \(u(rs_i)\). Also \(B'-rD\succeq0\). Subtract \(\tau=\eta/(256(64+1)U^2)\) from every \(rs_i\). This gives margin \(\tau\) in the first constraint, while (7) loses at most \(64\tau\). The new damping remains at least \(1+\eta/2\). In particular the two constraints of (2) and the lower bound have known positive slacks at least \(\tau\), of polynomial bit length in the declared data and \(\log(1/\eta)\). Using \(\gamma=\tau\) in Section 3 now finds a certificate for \(B'\) deterministically. Neither the existence proof of the slacked matrix nor its search used a known original \(D\).

## 5. The dilation costs only the requested relative error

Let \(A_0=\pi^2 B^{-1}\) and \(y=b/(2\pi)\). By Poisson reciprocity \(\mathcal F(B,b)\) is, up to the usual determinant factor, the shifted sum
\[
                 Z(A_0,y)=\sum_{z\in\mathbb Z^n}
                          e^{-(z-y)^\mathsf T A_0(z-y)}.
\]
To compare these sums uniformly over shifts, set \(F(t)=\log Z(tA_0,y)\), a decreasing convex function for \(t>0\). The positive product formula of the companion note, with \(|\log\theta|\le3\), shows
\[
       F(1/2)-F(1)
        =\tfrac n2\log 2+\log\frac{\mathcal F(2B,b)}{\mathcal F(B,b)}
        \le 7n.
\]
Indeed \(D\) and \(2D\) make the two product integrands well-defined positive factors bounded between \(e^{-3n}\) and \(e^{3n}\); their absolute values do not need bounds growing with \(B\). On \(3/4\le t\le1\), the preceding chord and convexity give \(0\le-F'(t)\le28n\). As \(1/r\) lies in this interval, the determinant scaling and this derivative bound give
\[
              \big|\log\mathcal F(rB,b)-\log\mathcal F(B,b)\big|
                   \le29n\eta. \tag{8}
\]
Choose \(\eta=\epsilon/(1000(n+1))\). Find the certificate on \(B'\) and run the companion FPRAS there with a small fraction of the desired tolerance. Its estimate together with (8) supplies relative \(\epsilon\) accuracy for \(\mathcal F(B,b)\). The bit-length and runtime claims follow from Sections 3–4 and the companion scheme.

For the rectangular Gaussian law, apply the argument to the coarse dual matrix \(B_*\). The companion finer-grid transfer carries the found certificate on \(r B_*\) to \(r B_0\) for the denominator. Both original factors meet the existence promise, by the same transfer applied existentially, and each loses only the error in (8). Amplify each estimate to success probability at least 7/8 before dividing, and use the known grid determinant factor. This closes the stated forward probability result.

## Source boundary

- Barvinok, [Computing the Theta Series](https://www.theoryofcomputing.org/articles/v022a009/), Theorems 3.1–3.2, supplies the original scalar damping and integration method. This note uses the previously stated diagonal extension rather than making any claim to the scalar method. The specific increment here is the convex reciprocal constraint and the removal of an externally supplied certificate, including at the estimated original boundary.
- Grötschel, Lovász and Schrijver, [The ellipsoid method and its consequences in combinatorial optimization](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1981a.pdf), provides the standard rational weak-separation/feasibility machinery [2]. The application uses the analytic convexity and input-bit gap above; it does not claim a new ellipsoid algorithm.
- The companion checker `verify-diagonal-theta-certificate-search.py` verifies the small finite inequalities and illustrative matrix relations on synthetic data; it is not a production implementation.
