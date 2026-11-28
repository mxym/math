# Consecutive moments do not identify weighted Bernoulli sums at their parameter count

Fix \(k\) independent nondegenerate Bernoulli increments with unknown positive step lengths, plus a deterministic translate. An exact observation of the first \(2k+1\) moments has the correct number of coordinates and is generically locally invertible. Nevertheless it has genuinely different, regular branches on an open set. Even the next consecutive moment does not give worst-case uniqueness, for any \(k\ge2\). A different choice of one more observation suffices generically, and fixed linear compression followed by one adaptive scalar suffices at every point. The obstruction is produced by an exact continuation mechanism, not by parameter counting or numerical fitting.

## 1. Model and results

Write
\[
 X=c+\sum_{j=1}^k a_j B_j,\qquad a_j>0,\quad
 \Pr(B_j=1)=p_j\in(0,1),\qquad B_j\text{ independent}.
\]
Use unordered factors. Positivity of the steps is the usual orientation convention: reversing a step flips its probability and adds its old step to \(c\). Let the initial moment list of length \(m\) mean \(\mathbb E X^j\), \(1\le j\le m\). The list is equivalent to the first \(m\) cumulants, defined by the Taylor series of \(\log \mathbb E e^{tX}\) at \(t=0\), by triangular polynomial changes with coefficient one on each new raw moment.

**Theorem.**
1. For every \(k\ge2\) there are two distinct laws of this form with identical first \(2k+2\) moments, but different moment of order \(2k+3\). At each configuration the map of the first \(2k+1\) moments has full Jacobian rank \(2k+1\), so the ambiguity of the dimension-length prefix persists on a nonempty open set of its moment transcripts. The pair-difference map of the first \(2k+2\) moments also has full row rank at the constructed pair.
2. The first \(2k+1\) moments are locally identifying at almost every configuration and have finite fibres over almost every valid transcript, in the sense made precise below. No fewer continuous scalar observations can yield local injectivity on an open parameter chart of distinct factors.
3. Put \(D=2^{k+1}\). For each fixed \(k\), all but finitely many real choices of \(b\) give the following generic identifying list of \(2k+2\) scalar observations: the first \(2k+1\) ordinary moments, together with \(\mathbb E(X+b)^{D-1}\). In particular the final shift may be fixed in advance; if the initial list has a known finite fibre, it can instead be chosen after that list so as to separate the entire fibre.
4. All configurations, including critical ones, can be identified by \(2k+2\) scalar observations of another form: take \(2k+1\) fixed rational linear combinations of the ordinary moments through order \(D-1\), and adaptively take one shifted moment of order \(D-1\) with an integer shift. Every transcript of the fixed combinations has only finitely many possible laws. This bound is on the number of exact scalars, not their cost.
5. The first \(D-1\) ordinary moments always identify the law. Consequently for \(k=2\) the worst-case consecutive threshold is exactly **seven**. For \(k=1\) it is exactly three. For \(k\ge3\) the worst-case consecutive threshold is between \(2k+3\) and \(2^{k+1}-1\); this theorem does not decide it.

Everything here concerns exact moments of one law in an abstract finite-support model. There is no claim of uniformly efficient reconstruction, robustness of high-order moments, a sampling algorithm, or optimality among all possible adaptive or nonlinear observations. An observation of one linear combination of moments is counted as one scalar expectation of a polynomial, not as an inexpensive way to compute that expectation from raw inputs.

We will also use that the law itself identifies its oriented factors. Here is a short argument. The entire transform \(\mathbb E e^{zX}=e^{cz}\prod_j(1-p_j+p_j e^{a_jz})\) has factor zeros with imaginary parts \((2\ell+1)\pi/a_j\). The smallest positive imaginary part among all zeros is supplied exactly by the factors with largest \(a_j\). At that height their real parts are \(\log((1-p_j)/p_j)/a_j\), with multiplicities. Remove the resulting factors algebraically from two equal transforms and repeat; the remaining exponential identifies \(c\). This also covers repeated steps, including coincident lower-order zeros with other factors.

## 2. The sharp two-factor starting pair

For one increment put
\[
 u=a^2p(1-p)>0,\qquad v=a(1-2p)\in\mathbb R .
\]
These coordinates range independently: \(a=\sqrt{4u+v^2}\), \(p=(1-v/a)/2\). This is a smooth bijection on the stated domains. In an exponential tilt of that increment, the probability becomes \(p_t=pe^{at}/(1-p+pe^{at})\). The corresponding pair satisfies \(u'=uv,\ v'=-2u\). The cumulant of order two is \(u\), and successively differentiating under this pair of equations gives
\[
 \begin{split}
 \kappa_2&=u,\quad \kappa_3=uv,\quad
 \kappa_4=uv^2-2u^2,\\
 \kappa_5&=uv^3-8u^2v,\qquad
 \kappa_6=uv^4-22u^2v^2+16u^3.
 \end{split}                                                     \tag{1}
\]
Cumulants of independent increments add; the translate only changes the first one.

For a pair of increments restrict the sum of the two \(u\)'s to 1. Write \(u_1=\alpha,\ u_2=1-\alpha\), and define
\[
 w=\alpha(1-\alpha),\quad M=\alpha v_1+(1-\alpha)v_2,\quad
 \delta=v_1-v_2,\quad r=w\delta^2,\quad z=(2\alpha-1)\delta,\quad
 T=r+4w.
\]
In particular \(z^2=(1-4w)(T-4w)/w\). The summed cumulants of orders two through six are
\[
 \begin{split}
 C_2&=1,\qquad C_3=M,\qquad C_4=M^2+T-2,\\
 C_5&=M^3-8M+(3T+4w)M-z(T+4w),\\
 C_6&=M^4+(6T-22+20w)M^2-4Mz(T+7w)\\
    &\hspace{25mm}+r^2+z^2r-44wr+16-48w .                       \tag{2}
 \end{split}
\]
For clarity, writing \(v_i=M+\Delta_i\), the weighted centered second, third and fourth moments are \(r,-zr,r^2+z^2r\). The sums with squared variance weights are \(\sum u_i^2v_i=M(1-2w)+wz\) and \(\sum u_i^2v_i^2=M^2(1-2w)+2Mwz+2wr\); also \(\sum u_i^3=1-3w\). Inserting these into (1) gives all terms of (2).

Take two weight parameters
\[
            w_1=1/4,\qquad w_2=1/16 .
\]
For \(T>1\) take \(z_1=0\), \(z_2=-\sqrt{12T-3}\), and
\[
                       M=-\tfrac43 z_2(T+1/4).                  \tag{3}
\]
These are feasible: at \(w_1\) set \(\alpha_1=1/2\) and \(\delta_1=\sqrt{(T-1)/w_1}>0\); at \(w_2\) take \(\alpha_2=(2+\sqrt3)/4\) and \(\delta_2=z_2/(2\alpha_2-1)<0\). In both cases \(v_1=M+(1-\alpha)\delta\) and \(v_2=M-\alpha\delta\). Use the unique translate making the first cumulant zero. From (2) the first four cumulants agree, and the difference of the fifth (first model minus second) is \(4(w_1-w_2)M+z_2(T+1/4)=0\) by (3). The sixth difference expands to
\[
                     \Delta(T)=16T^3-20T^2-\tfrac{19}{4}T+2 .  \tag{4}
\]
For example before expansion it is
\[
 20(w_1-w_2)M^2+4Mz_2(T+7w_2)
   +r_1^2-r_2^2-z_2^2r_2-44(w_1r_1-w_2r_2)-48(w_1-w_2).
\]
At \(T=4/3\) it is \(-53/27\), and at \(T=3/2\) it is \(31/8\). Its derivative \(48T^2-40T-19/4\) is strictly positive throughout that interval. Use its unique root \(T_0\) there. The two laws then agree through order six; they are different because their unordered \(u\)-lists are different and the law identifies the factors. Each law has at most four support points, so equality through order seven, including the known mass at order zero, would make them identical: the Vandermonde matrix on the at most eight points of the union annihilates no nonzero signed measure there. Thus their seventh cumulants differ.

We check the ranks needed for continuation. For a pair of increments, include \(u_1+u_2\) among chart variables, and at its level 1 use \(M,T,\alpha\), taking the branch of \(\delta\) with its chosen sign. Here \(r=T-4w>0\), so \(\delta\) varies smoothly. The translate is the independent mean variable. Equations (2) show that the first-five map has full rank if \(C_5\) has nonzero derivative along the \(\alpha\)-coordinate while fixing \(M,T\). At \(w_1\), \(dw/d\alpha=0\) and \(dz/d\alpha=2\delta_1\ne0\), which gives the claim. At \(w_2\), \(dw/d\alpha\ne0\) and on this branch \(z(w)=-\sqrt{T/w-4T-4+16w}\). At the selected point,
\[
       (-z_2)\frac{\partial C_5}{\partial w}
           = (12T-3)\tfrac{16}{3}(T+1)
                     -(128T-8)(T+1/4)
           = -64T^2+24T-14 <0 .
\]
This follows from \(\partial_wC_5=4M-4z-(T+4w)z'(w)\) at fixed \(M,T\) and (3). Thus both first-five ranks are full. The first five difference rows of the pair have full rank too (already varying one model suffices). Along the differentiable simultaneous path (3) the first five differences are all zero, but the sixth has derivative \(\Delta'(T_0)>0\). Hence its differential is independent of the five earlier rows, proving full difference rank six.

## 3. Raising the matching order without losing regularity

Suppose the rank and matching statements hold for \(k\), and set \(N=2k+2\). Let \(\theta,\theta'\) be the two old labelled parameter vectors (including means), and let \(d_j=\kappa_j(\theta)-\kappa_j(\theta')\). At the reference point \(d_1=\cdots=d_N=0\), \(d_{N+1}\ne0\); the old pair difference has row rank \(N\), and each individual first \(N-1\) map has rank \(N-1\).

Add one new independent increment to each law. Its step will be large and its probability small, in a coordinated manner. Fix a positive \(\lambda\ne1\); for a parameter \(t>0\) choose respectively
\[
    (a,p)=\big(t^{-1},\,x t^{N+1}\big),\qquad
    (a',p')=\big(\lambda t^{-1},\,y(t/\lambda)^{N+1}\big) .      \tag{5}
\]
Here \(x,y\) are amplitudes to be solved, and the old parameters may move slightly. For each fixed positive integer \(j\), the \(j\)-th cumulant of a unit Bernoulli is a polynomial \(C_j(p)=p+O(p^2)\) near zero. This follows by expanding \(\log(1+p(e^z-1))\) formally in \(z\); each extra power of \(p\) has coefficient a finite sum, and the coefficient of \(p\) is \(e^z-1\). For a generic step scale \(\lambda_0\), the contribution of a new factor at order \(j\) is therefore
\[
    a^j C_j(p)
          = x\,\lambda_0^{j-N-1} t^{N+1-j}
                        +O(t^{2N+2-j}),                         \tag{6}
\]
where \(x\) denotes its amplitude. All expansions have smooth coefficients in amplitudes and positive scale, and are finite Laurent polynomials in \(t\).

The equations that the new differences vanish in orders \(1,\ldots,N+2\) extend analytically to \(t=0\) after multiplying only the last equation by \(t\). The first \(N\) limiting equations are the old differences \(d_j=0\). The last two limiting equations are
\[
                         d_{N+1}+x-y=0,\qquad x-\lambda y=0 .
\]
Choose \(\lambda=2\) or \(1/2\) so that \(\lambda-1\) has the sign of \(-d_{N+1}\). Then \(y=-d_{N+1}/(\lambda-1)>0\), \(x=\lambda y>0\). Choose \(N\) old variables forming an invertible minor of the difference map, holding the other old variables fixed. At \(t=0\) the Jacobian in those \(N\) variables and the two new amplitudes is block triangular, with the old invertible block and the matrix \(\left(\begin{smallmatrix}1&-1\\1&-\lambda\end{smallmatrix}\right)\). The real analytic implicit function theorem gives a solution for all small positive \(t\), keeping the old factors nondegenerate and the new \(p,p'\) in \((0,1)\). The same full-rank minor remains nonzero; multiplying by \(t>0\) had not changed the rank of the actual new difference equations. The new difference at order \(N+3\), multiplied by \(t^2\), tends to \(x-\lambda^2y=\lambda(1-\lambda)y\ne0\) by (6). The old differences remain bounded. Thus the new pair agrees through \(N+2\), and not at \(N+3\).

For completeness the new individual minimal-length Jacobians are full as well. Fix \(t>0\); regard the new factor's amplitude \(x\) and scale \(\lambda_0\) as two local coordinates, which are valid by (5) with \(\lambda_0\) in place of 1 or \(\lambda\). Keep the first \(N-1\) rows associated to old variables as the old invertible block. In those rows the new columns are \(O(t^2)\) by (6), with the same order for their derivatives in \(x,\lambda_0\). The old columns in the final rows \(N,N+1\) stay bounded. Eliminate them by the old block (a Schur complement); the changes to the final two new-column rows are only \(O(t^2)\). Divide the first of those rows by \(t\). The resulting limiting two-by-two block is the derivative of \((x/\lambda_0,x)\) with respect to \((x,\lambda_0)\), which is invertible at \(x>0,\lambda_0>0\). This proves rank \(N+1\) in the first \(N+1=2(k+1)+1\) map on each side. We can now repeat the argument.

This induction proves the precise collision statement for all \(k\ge2\). The nearby first-\((2k+1)\) transcripts at the two configurations each contain an open neighborhood of their common value, by the inverse function theorem. Restrict to a smaller common neighborhood so that the two recovered laws remain distinct, as witnessed by their continuous higher moment difference. Hence the phenomenon is present on an open set, not confined to their pair or to a singular observation.

## 4. Generic rank and one additional shifted moment

For the generic rank assertion, work on the open labelled parameter space of dimension \(n=2k+1\). The first cumulant carries the translate with derivative one. For rows \(j=2,\ldots,2k+1\), take distinct positive steps \(a_i\) and let all \(p_i>0\) tend to zero. The columns of the Jacobian in \(p_i\) and in \(a_i\) after dividing the latter by \(p_i\) tend to \(a_i^j\) and \(j a_i^{j-1}\), respectively. The limiting matrix is invertible: a combination of rows that vanished would give a polynomial \(x^2 P(x)\), \(\deg P\le 2k-1\), with a double zero at each distinct positive \(a_i\). This forces \(P=0\). Hence the polynomial Jacobian determinant is not identically zero, and its zero set has lower dimension. Local identifiability follows from the inverse function theorem, modulo the finite permutation of factor labels. Conversely, on an open ordered chart with distinct steps the full law identifies the parameters, and by invariance of domain no continuous injection from that chart into fewer than \(n\) real coordinates is possible (embed the smaller Euclidean space into \(\mathbb R^n\)). This is only a local dimension lower bound.

The set of critical values of the first-\(n\) polynomial observation map is a semialgebraic null set by Sard's theorem and real quantifier elimination. In particular it has dimension less than \(n\). For any occurring transcript outside that set the fiber consists entirely of isolated points, by local invertibility at each preimage, and is semialgebraic, so is finite. Its preimage of regular transcripts is generic in the parameter domain too: outside the critical set the map is locally invertible, and the preimage of the lower-dimensional critical-value set there has lower dimension. Thus both the generic local and generic finite-fibre assertions hold without restricting all competing configurations to a chosen bounded region.

For two distinct finite laws \(\mu,\nu\) of the model, their union of supports has at most \(D=2^{k+1}\) points. Evaluating their signed difference on the first \(D\) monomials, including degree zero, cannot give all zero by the Vandermonde argument. Consequently
\[
             b\longmapsto
             \int (x+b)^{D-1}\,d(\mu-\nu)(x)
\]
is a nonzero polynomial in \(b\): expansion reads the distinct ordinary moment differences as its coefficients, up to nonzero binomial factors. There are only finitely many pairs of competitors with distinct laws after a given regular initial transcript, so a shift avoiding their polynomial roots separates all of them. This proves the adaptive final-observation assertion.

To fix the shift in advance, let \(C\) be the semialgebraic set of ordered pairs of configurations with the same regular initial transcript but distinct laws. Distinctness is itself a semialgebraic condition by the first \(D-1\) moments; permutations giving the same law do not belong to \(C\). The projection of \(C\) to the initial transcript has finite fibres, so \(\dim C\le n\). Add one shift coordinate \(b\) subject to equality of the displayed additional observation. Its fibre over each pair in \(C\) is finite because the polynomial above is nonzero. Thus the augmented set still has dimension at most \(n\), and projecting it to (first configuration, \(b\)) does not increase dimension. By the semialgebraic fibre dimension theorem, for all \(b\) outside a finite set the fibre of this last projection has dimension at most \(n-1\) in the first configuration: semialgebraic cell decomposition gives only finitely many exceptional point cells in the \(b\)-line, while cells above an open interval lose one dimension in a fixed \(b\)-section. Excluding that lower-dimensional bad set of configurations and the nonregular initial transcripts gives the claimed generic identification by any such fixed shift.

The Vandermonde argument also supplies the universal worst-case ordinary moment upper bound in the statement. For \(k=1\) the variance and third cumulant give \(u,v\) directly by (1), and the first cumulant gives the translate. Before the third moment \(v\) can vary at fixed \(u>0\) and fixed mean. This proves exactness of the three-moment threshold. The seven-moment threshold for \(k=2\) follows from §2 and \(D-1=7\).

## 5. A globally finite compression and one adaptive scalar

The preceding generic result left out critical values of the particular initial consecutive list. One can remove that restriction if the first observations are linear combinations instead of an initial prefix. This is an application of the linear geometric form of Noether normalization to the moment image.

Let \(n=2k+1\), \(M=D-1\), and regard the full raw-moment map as a polynomial \(\Phi:\mathbb C^n\to\mathbb C^M\) in the labelled step lengths, probabilities and translate. Its restriction to the stated real positive domain gives the raw moments of a valid law. Let \(V\subset\mathbb C^M\) be the Zariski closure of its image. It is irreducible and of dimension \(n\): a polynomial image cannot have larger dimension than its source, and the first \(n\) coordinates are algebraically independent because their Jacobian is nonsingular at some real point of the model, as proved in §4. For if a polynomial relation held, it would vanish on an open subset of \(\mathbb R^n\) under that local diffeomorphism. If \(M=n\), simply use the whole raw tuple as the first observations.

Otherwise, let \(\overline V\subset\mathbb P^M(\mathbb C)\) be the projective closure. The divisor at infinity is a closed subset of dimension at most \(n-1\) in \(H_\infty=\mathbb P^{M-1}\). A general projective linear space of dimension \(M-n-1\) in \(H_\infty\) does not meet it: requiring containment of a fixed point is a condition of codimension \(n\) in the Grassmannian of such spaces, and varying the point over a set of dimension at most \(n-1\) still leaves codimension at least one. The excluded set is closed, by projectivity of the incidence projection. In particular a rational linear map \(L:\mathbb C^M\to\mathbb C^n\) of rank \(n\) can be chosen with projectivized kernel in this open set: over \(\mathbb R\) a proper complex algebraic condition on matrix entries cannot hold at all real points, and rational matrices are dense. This fixed \(L\) depends on \(k\), not on the observed transcript.

Project from that center via \([z_0:z]\mapsto[z_0:Lz]\). The map has no indeterminacy on \(\overline V\). A fibre over an affine target \([1:w]\) is a projective closed subset of \(\overline V\) cut by \(Lz=wz_0\). It is disjoint from \(H_\infty\), because its points there would be in the excluded center. Every positive-dimensional projective variety meets a hyperplane, so this fibre is zero-dimensional or empty, hence finite. Thus every observation \(L\Phi\), not merely a regular one, has finitely many possible full moment vectors. Valid real laws form a subset of this fibre, and each valid vector identifies one law by the finite-support Vandermonde argument. The \(n\) coordinates of \(L\Phi\) are scalar expectations of \(n\) fixed rational polynomials, of degrees at most \(D-1\).

Apply the polynomial-in-shift separation of §4 to the finite set of valid candidates after those \(n\) observations. Every pair excludes finitely many integer shifts, so one adaptive integer shift suffices, even if the first observation is critical. Equivalently one may test shifts against the finite complex fibre of full moment vectors: a distinct pair of vectors necessarily gives a nonzero polynomial in the shift, independently of whether either represents a real law. This shows global identifiability in \(n+1\) exact scalar observations. This proof does not bound the cost of choosing the normalization, finding candidates, or computing high-order expectations when \(k\) varies.

The dimension lower bound \(n\) also holds for deterministic adaptive policies whose available observations are any countable library of real-analytic functions on the parameter domain (for example scalar expectations of rational-coefficient polynomials). To see it, work in one open connected ordered chart with distinct steps. For each fixed tuple of fewer than \(n\) such functions its analytic map has constant maximal derivative rank on a dense open subset, by any nonzero maximal minor; rank zero is immediate. The intersection over all such tuples is nonempty by Baire. At a point there, the particular tuple chosen by a proposed policy using fewer than \(n\) observations has a local positive-dimensional fibre by the constant rank theorem. Any point in that fibre follows the same choices and has the same transcript. Distinct parameters in this chart are distinct laws. This argument does not assume the selection policy is itself continuous and does not apply to uncountable libraries without extra hypotheses.
