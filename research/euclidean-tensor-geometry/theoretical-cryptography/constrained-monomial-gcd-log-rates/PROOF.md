# The constrained logarithmic rate of monomial gcds

## 1. Model, finite optimization, and rate

Fix \(d\ge2\). For each \(\ell\) let \(A_\ell\) be a nonempty finite list in \(\mathbb Z_{\ge0}^d\), with \(\min_{a\in A_\ell}a_i=0\) for every coordinate \(i\). At least one of the monomial ideals \(I_\ell=(x^a:a\in A_\ell)\) is proper. All monomials have coefficient one. Fix positive integer weights \(w_\ell\), and define
\[
 |v|=\sum_i v_i,\qquad
 m(v)=\sum_\ell w_\ell\min_{a\in A_\ell}a\cdot v\qquad (v\in\mathbb R_{\ge0}^d).
\]
This homogeneous, coordinatewise nondecreasing function is superadditive and zero on every coordinate axis. For a tuple of positive integers \(U=(U_1,\ldots,U_d)\) put
\[
 X(U)=\prod_p p^{m((v_p(U_i))_i)}.
\]
This is the product of the indicated powers of the gcds of the monomial evaluations.

Let \(T\to\infty\), choose \(U_i\) independently uniformly on \([1,H_i(T)]\cap\mathbb Z\), and assume
\[
                    \frac{\log H_i(T)}{\log T}\ \longrightarrow\ h_i\in[0,\infty).
\]
The monomial data and the vector \(h\) are fixed. A coordinate with \(h_i=0\) may be bounded; no growth or relative-rate assumption within those zero coordinates is needed.

Let \(M=\max(1,\max_{\ell,a,i} a_i)\), set \(B=d(d-1)!M^{d-1}\), and define the finite type list
\[
        {\cal U}=\{a\in\mathbb Z_{\ge0}^d:\ |a|\le dB,\ m(a)>0\}.
\]
Put
\[
 \begin{split}
 \gamma(h)=\min_{x_a\ge0}\ &\sum_{a\in{\cal U}} (|a|-1)x_a\\
 {\rm subject\ to}\quad&
        \sum_a m(a)x_a\ge1,\qquad
        \sum_a a_i x_a\le h_i\quad(1\le i\le d),
 \end{split}                                                      \tag{1}
\]
with value \(+\infty\) if infeasible.

**Theorem.** If \(m(h)>1\), then
\[
                        \Pr(X>T)=T^{-\gamma(h)+o(1)}.             \tag{2}
\]
If \(m(h)<1\) the event is eventually empty. If \(m(h)=1\), the program is feasible and the upper bound
\(\limsup \log\Pr(X>T)/\log T\le-\gamma(h)\) holds, with \(\log0=-\infty\); there is no general matching lower bound at this boundary from the height exponents alone.

For fixed \(d\), a polynomial-size rational program for this value function can be constructed from the binary encoded monomial data and weights, independently of \(h\). In particular \(\gamma(h)\) is exactly computable in polynomial bit time for rational \(h\) with fixed \(d\), or declared infeasible. The function is convex, nonincreasing in each coordinate and piecewise affine on its feasible domain. The construction does not enumerate the potentially exponential length window up to \(dB\).

Finally, put
\[
 \alpha=\min_{a\in\mathbb Z_{\ge0}^d:\,m(a)>0}
                      \frac{|a|-1}{m(a)},\qquad
 {\cal V}=\{a:m(a)>0,\ |a|-1=\alpha m(a)\}.
\]
These are the canonical threshold and its critical vectors in the companion toric setting. On the feasible domain \(\gamma\ge\alpha\), with equality exactly when \(h\) dominates coordinatewise a point of
\[
                 \operatorname{conv}\{v/m(v):v\in{\cal V}\}.    \tag{3}
\]
Thus the first-order exponent can increase when the critical allocation simplex no longer meets the coordinate caps. No logarithmic prefactor or finer rare-event limit is claimed in that cold region.

## 2. Finite reduction and feasible geometry

The orthant is divided by the finitely many comparisons \((a-a')\cdot v=0\) within each input list. On each closed full-dimensional chamber cone \(C\), \(m\) is linear. Each primitive extreme ray \(r\) of \(C\) has \(|r|\le B\): a ray is cut out by \(d-1\) independent homogeneous rows of coordinate or comparison equations. Their entries have magnitude at most \(M\). The cofactor kernel vector divided by its common divisor is primitive, and each entry has magnitude at most \((d-1)!M^{d-1}\). The closed chambers cover the orthant including all boundaries.

Every lattice vector \(a\) in a chamber can be written as a nonnegative combination of at most \(d\) primitive extreme rays, by conic Carathéodory. Subtract the integer parts of those coefficients. The remaining vector is integral, is in the same cone, and has norm at most \(dB\). Thus \(a\) has a sum decomposition into nonzero lattice pieces from this norm window, where repetitions are allowed, and \(m\) is additive on this decomposition. Drop pieces of order zero. If \(m(a)>0\), at least one piece remains, and
\[
          \sum_{b\ {\rm retained}} m(b)=m(a),\qquad
          \sum_{b\ {\rm retained}} b\le a,\qquad
          \sum_{b\ {\rm retained}} (|b|-1)\le |a|-1.             \tag{4}
\]
The last inequality is the saving of at least one unit for a nonempty sum, using the coordinate inequality. In particular (1) is the same problem one would get by allowing any finite combination of all positive-order lattice vectors. There is no claim that just the extreme rays suffice: the remainder in this decomposition is needed in general.

Feasibility implies \(m(h)\ge1\), since \(m\) is nondecreasing and superadditive:
\[
               m(h)\ge m\big(\textstyle\sum_a x_a a\big)
                      \ge\sum_a x_a m(a).
\]
Conversely, if \(m(h)\ge1\), write \(h\) as a nonnegative real combination of rays in one chamber; on that cone \(m\) is linear. Ignore zero-order rays to obtain feasibility directly using types in \({\cal U}\). This works for real \(h\) including coordinate faces. A feasible program has a minimum since each \(x_a\le\sum_i h_i\) (all nonzero types consume nonzero coordinate budget); its objective is positive since \(|a|\ge2\). At a minimum \(\sum_a m(a)x_a=1\): otherwise uniform downscaling strictly reduces the objective and respects the caps. Its finite dual is
\[
    \gamma(h)=\max_{s\ge0,\ t_i\ge0}
            \{s-t\cdot h:\ s\,m(a)-t\cdot a\le |a|-1\
                                            (a\in{\cal U})\}.  \tag{5}
\]
These inequalities also hold for all integral \(a\) of positive order by decomposing as in (4) and using \(t_i\ge0\). For a shared zero-order vector the inequality is automatic. This dual equality follows from ordinary finite-dimensional LP duality, with a feasible bounded primal value.

The minimum of the type ratios \((|a|-1)/m(a)\) is already the overall \(\alpha\), by (4) and taking a weighted average with weights \(m(b)/m(a)\). An optimizer in the full lattice necessarily lies in the window: if it lies beyond \(dB\), its decomposition uses at least two nonzero pieces. If at least two pieces have positive order, the subtraction of their unit terms in (4) is strict. Otherwise the ignored nonzero pieces decrease the norm strictly. In either case the original vector cannot attain the smallest ratio. This gives finiteness of \({\cal V}\) without needing to identify the divisors here. At an optimum with total score 1, the objective in (1) is a convex combination of all type ratios, with coefficients \(m(a)x_a\). Hence it equals \(\alpha\) only if supported on \({\cal V}\); conversely any such allocation meeting the caps attains \(\alpha\). This proves (3). The dual feasible set in (5) is fixed, contains the origin, and is pointed (it lies in a nonnegative orthant), so finite maxima over it are attained at one of finitely many vertices. Thus on the feasible domain the value is a maximum of finitely many affine functions of \(h\) with nonpositive slopes.

## 3. Upper bound from a positive multivariate moment

Observe only primes shared by at least two coordinates, retaining their exact valuation vector \(a_p\). These profiles are finite; their vectors can have order zero, and all others do not contribute to \(m\). For a profile let \(R_i=\prod_p p^{(a_p)_i}\), so \(R_i\mid U_i\) and \(R_i\le H_i\). The probability of the exact profile is bounded by the probability of these divisibilities:
\[
         \Pr(\text{profile})\le\prod_i\lfloor H_i/R_i\rfloor/H_i
                              \le\prod_p p^{-|a_p|}.
\]
This nonnegative majorant requires neither a limit in the box nor a total variation approximation.

If \(s,t\ge0\), on the \(X>T\) event the factor \(T^{-s}\prod_iH_i^{t_i}\,X^s\prod_iR_i^{-t_i}\) is at least one. Summing over profiles gives the bound
\[
 \Pr(X>T)
 \le T^{-s}\prod_i H_i^{t_i}\,
        \prod_p\left(1+
          \sum_{\substack{a\in\mathbb Z_{\ge0}^d\\
                         \#\{i:a_i>0\}\ge2}}
                 p^{-(|a|-s\,m(a)+t\cdot a)}\right).            \tag{6}
\]
Whenever \(m(h)\ge1\), take a pair \(s,t\) maximizing (5), and multiply both by \(1-\varepsilon\), \(0<\varepsilon<1\). With the rescaled pair, for all shared \(a\) the exponent in the local sum is at least
\[
           |a|-(1-\varepsilon)(|a|-1)
                        =1+\varepsilon(|a|-1).
\]
This uses the extension of the dual inequalities to all shared vectors, including zero-order vectors. The Euler product in (6) is now finite: the number of vectors of a given norm is polynomial in the norm and the uniform pole gap after the first shared norm \(2\) is \(\varepsilon\). It is independent of \(T\). Hence the log-rate upper bound is at most \(-(1-\varepsilon)\gamma(h)\), and \(\varepsilon\downarrow0\) gives \(-\gamma(h)\).

If \(m(h)<1\), superadditivity, monotonicity, and homogeneity give the deterministic inequality
\[
    \log X =\sum_p m((v_p(U_i))_i)\log p
                \le m((\log U_i)_i)\le m((\log H_i)_i).
\]
The right side divided by \(\log T\) tends to \(m(h)<1\), proving eventual emptiness.

## 4. Matching lower bound with only finitely many large primes

Assume \(m(h)>1\). Choose a fixed \(0<\theta<1\) with \(m(\theta h)>1\). Express \(\theta h\) in one chamber as a combination of its rays and drop zero-order rays. The resulting allocation has score strictly greater than 1, strictly smaller consumption than \(h_i\) at each positive \(h_i\), and consumes zero at each zero \(h_i\). For any fixed \(\eta>0\), mix a sufficiently small positive amount of this allocation into a minimizer of (1). We obtain a finite allocation whose cost is at most \(\gamma(h)+\eta\), with strictly positive score margin and positive-coordinate slack. A zero cap still only uses types with zero in that coordinate. This is the only use of strict feasibility, and it does not require \(h\) to be rational.

List its nonzero types as \(a^{(1)},\ldots,a^{(k)}\) with positive factors \(x_1,\ldots,x_k\), so \(k\) is fixed as \(T\to\infty\). For every \(j\) choose a prime
\[
                     T^{x_j}\le p_j\le 2T^{x_j},
\]
requiring these choices distinct. The prime number theorem in these doubling intervals gives \(T^{\sum_j x_j+o(1)}\) ordered choices, even after deleting possible coincidences, since every interval count tends to infinity. Prescribe the divisibilities \(\prod_j p_j^{a^{(j)}_i}\mid U_i\). The side denominator is at most a fixed constant times \(T^{\sum_j a^{(j)}_i x_j}\). It is \(1\) in coordinates with \(h_i=0\); in every other coordinate the slack ensures it is less than \(H_i/2\) eventually. Its probability in the box is therefore bounded below by a constant times \(\prod_j p_j^{-|a^{(j)}|}\). All these witnesses imply \(X>T\) because distinct-prime orders add, monotonicity permits further valuations, and the chosen allocation has score \(>1\).

A single tuple \(U\) can witness at most a constant number of choices. Each chosen prime divides some coordinate of \(U\), and each is at least \(T^{\min_j x_j}\), whereas \(\prod_i U_i\le T^{\sum_i h_i+o(1)}\). Thus the number of possible prime divisors large enough is bounded by a constant, and so is the number of ordered \(k\)-tuples witnessing this allocation. Adding the probabilities of all choices and dividing by this bound gives
\[
             \Pr(X>T)\ \ge\
                T^{-\sum_j (|a^{(j)}|-1)x_j+o(1)}
                 \ \ge\ T^{-\gamma(h)-\eta+o(1)}.
\]
Letting \(\eta\downarrow0\) proves (2). Larger-dimensional overlap of cofactor profile events is not used in this construction.

## 5. Exact fixed-dimensional representation

In fixed ambient dimension the comparison arrangement has polynomially many full-dimensional chamber closures. They can be constructed by inserting pair-comparison hyperplanes one at a time in the simplex and keeping only strictly feasible interior sign choices. Each such feasibility test is a rational linear program maximizing a common signed slack subject to the simplex and strict-interior coordinate constraints. The elementary arrangement cell bound is polynomial for fixed dimension, and all coefficients and \(\log(dB)\) have polynomial bit length. A minimizer of each input list at an interior sample yields the explicit linear function \(m_C\) of that chamber.

For each closed chamber use the bounded rational polytope \(C\cap\{|v|\le dB,\ m_C(v)\ge1\}\). Because the orders have integer coefficients, its lattice points are exactly the positive-order types in that part of the window. By the fixed-dimensional integer-hull vertex enumeration algorithm, the vertices of its integer hull have a polynomial-size list computable in polynomial bit time, even if the box has exponential numeric size. For any \(a=\sum_j\theta_j r_j\) in the integer hull as a convex combination of its vertices, the normalized type has representation
\[
     \left(\frac{a}{m(a)},\,\frac{|a|-1}{m(a)}\right)
       =\sum_j\frac{\theta_j m(r_j)}{m(a)}
              \left(\frac{r_j}{m(r_j)},\,\frac{|r_j|-1}{m(r_j)}\right).
\]
The coefficients are nonnegative and sum to one. It follows that retaining the normalized vertices preserves the exact convex type set relevant to the score-one form of (1), for every height vector. Each retained point has polynomial bit size. Rational LP on this list therefore computes \(\gamma\); if desired, a polynomial-size all-height list of dual vertices can be obtained by enumerating independent active equations in its fixed dimension \(d+1\). This is an exact bit result for supplied rational data at fixed \(d\), not a polynomial-in-\(d\) claim. The general exponent statement for real \(h\) does not require this computation.

## 6. Cold and critical examples

Take \(I=(x^2,y^3)\). Its score on positive \((a,b)\) is \(\min(2a,3b)\). Since \(a+b-1\ge a\) and \(m(a,b)\le2a\), the ratio is at least \(1/2\). The unique uncut critical type is \((1,1)\) of order 2 and ratio \(1/2\). To check uniqueness directly, equality requires \(2(a+b-1)\le 2a\), so \(b=1\); then the only possibility under \(2(a+b-1)\le3b\) is \(a=1\). If \(h_x>1/2\) and \(1/3<h_y<1/2\), then \(m(h)>1\) but the critical type alone violates the \(y\)-cap. Use two normalized types \((1,1)\) and \((3,2)\); their \(x\)-budgets both equal \(1/2\), and their \(y\)-budgets and costs are respectively \((1/2,1/2)\) and \((1/3,2/3)\). Interpolation gives cost \(1-h_y\). It is optimal by the dual pair \(s=1,t_x=0,t_y=1\), since for every positive integral \((a,b)\),
\[
                       a+2b-1\ge \min(2a,3b).
\]
Indeed if \(a\le2b-1\) use the first term, and otherwise \(a\ge2b\) gives \(a+2b-1\ge3b\). Thus the box exponent is \(1-h_y>1/2\), strictly different from the Haar exponent.

At the feasibility boundary \(m(h)=1\), heights may conceal an essential constant. For the ordinary gcd in dimension \(d\), take \(h=(1,\ldots,1)\) and integer \(T\). When every \(H_i=T\), the tail is empty. When every \(H_i=\lfloor cT\rfloor\), with \(1<c<2\), the event consists of the all-equal tuples whose common value exceeds \(T\). Its probability is of order \(T^{1-d}\), and the program has value \(d-1\). Thus no equality statement on this boundary is valid just from the side exponents.

The independent-prime tail and the finite-box clipping/cofactor theorems in the companions address prefactors and joint laws when those laws persist at the uncut exponent. The present logarithmic rate covers every strict feasible height, including ones where the exponent is strictly larger. The proof is elementary apart from standard prime counts and fixed-dimensional integer-hull algorithms, and does not use the companion probability theorems.
