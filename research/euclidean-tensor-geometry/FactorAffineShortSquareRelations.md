# A uniform counting bound for short affine square relations

Consider banks of affine integer residuals evaluated at a varying integer \(N\). For positive values of any fixed number of pairwise nonproportional residuals, their product can be a square at only subpolynomially many \(N\) of polynomial height. This gives a limited obstruction to finding a second representation of the same discriminant by comparing two short residual lists. It is neither a factorization algorithm nor a lower bound on general factorization.

## 1. Fixed-list theorem

**Theorem.** Fix integers \(k\ge2\) and a real \(C>0\). For \(H\ge2\), let
\[
 f_i(T)=a_iT+b_i,\qquad 1\le a_i\le H^C,\quad |b_i|\le H^C
 \quad(1\le i\le k)
\]
have integer coefficients, with \(a_i b_j-a_j b_i\ne0\) for \(i\ne j\). The number of integers \(1\le N\le 2H^2\) such that all \(f_i(N)>0\) and \(\prod_{i=1}^k f_i(N)\) is a square is \(O_{k,C,\varepsilon}(H^\varepsilon)\) for every fixed \(\varepsilon>0\). Thus the subpower bound is uniform in the coefficient choices, but \(k,C\) are fixed.

**Restrict the square classes.** Write \(f_i(N)=d_i u_i^2\) with \(d_i\) a positive squarefree integer and \(u_i>0\). Any prime occurring in \(d_i\) must occur to odd exponent in at least one other \(f_j(N)\). It therefore divides their nonzero constant determinant, since
\[
 a_j f_i(N)-a_i f_j(N)=a_j b_i-a_i b_j .
\]
Consequently
\[
 d_i \ \bigm|\ P_i:=\prod_{j\ne i}|a_j b_i-a_i b_j|.
 \tag{1}
\]
Each \(P_i\) has polynomial size in \(H\) for fixed \(k,C\), and \(\tau(P_i)=H^{o(1)}\) uniformly by the standard subpower bound for the divisor function. We only need specify \(d_1,d_2\), so there are \(H^{o(1)}\) possible pairs. For a fixed pair of classes, elimination of \(N\) gives
\[
   A u_1^2-Bu_2^2=C_0,\qquad
   A=a_2d_1>0,\quad B=a_1d_2>0,\quad C_0=a_2b_1-a_1b_2\ne0.
 \tag{2}
\]
All the displayed quantities, including \(u_1,u_2\), have polynomial size in \(H\), with fixed exponents. A solution determines at most one \(N\).

**Uniform bounded-box norm count.** Multiplying (2) by \(A\) gives \(x^2-Dy^2=M\), where \(x=A u_1\), \(y=u_2\), \(D=AB>0\), and \(M=A C_0\ne0\). Suppose \(D,|M|,|x|,|y|\le H^{C'}\) for a fixed \(C'\), enlarging the exponent to absorb fixed factors as needed. If \(D\) is a square, the factors \(x-\sqrt D\,y\) and \(x+\sqrt D\,y\) are nonzero integers of product \(M\), giving \(O(\tau(|M|))\) possible pairs.

Otherwise work in the ring of integers of the real quadratic field \(\mathbb Q(\sqrt D)\), without assuming that \(D\) itself is squarefree. Each \(\alpha=x+y\sqrt D\) is an algebraic integer of norm \(M\), so its principal ideal has norm \(|M|\). There are at most \(\tau(|M|)\) ideals of that norm: for each \(p^e\parallel |M|\), an inert or ramified rational prime contributes at most one choice locally, and a split one contributes \(e+1\). For any fixed such ideal, generators differ by a unit. Their absolute values in the real embedding are bounded above by a fixed power of \(H\), and bounded below by the reciprocal of a fixed power of \(H\), since the other embedding also has polynomial magnitude and \(|M|\ge1\). Distinct absolute values of generators of the same ideal have multiplicative spacing at least the golden ratio. Indeed if the quotient of their absolute values is \(u>1\), after changing a sign it is the real value of a positive unit, with conjugate \(1/u\) or \(-1/u\). Its integral trace implies \(u+1/u\ge3\) in the first case or \(u-1/u\ge1\) in the second. There are \(O_{C'}(\log H)\) possible magnitudes and at most two elements of each magnitude in an embedding. Thus in either case the number of \((x,y)\) in the box is
\[
   O_{C'}(\tau(|M|)\log H)=H^{o(1)}.
\]
Multiplying by the \(H^{o(1)}\) choices in (1) proves the theorem.

## 2. Bank bound and exact-discriminant obstruction

Suppose every integer \(N\) in a fixed range within \([1,2H^2]\) is assigned one out of at most \(L\) predeclared banks, each of at most \(K\) affine forms satisfying the height and positive-leading-coefficient bounds above. The assignment can be arbitrary; the point is that each individual bank is fixed, with only \(L\) possibilities at the scale. Count only subsets of at least two and at most a fixed \(k\) whose forms are pairwise nonproportional and whose values are all positive. Among all \(N\) in the range, the number with at least one such subset whose product is square is at most
\[
    L K^k\, H^{o(1)},
 \tag{3}
\]
with constants uniform in banks and assignments for fixed \(k,C\). To see this, apply the theorem at each arity from \(2\) through \(k\), then take the union over subsets and banks.

For example, if \(L\le H^{\lambda+o(1)}\), \(K\le H^{\kappa+o(1)}\), and \(\lambda+k\kappa<2\), (3) is \(o(H^2/\log^2 H)\). For comparison, the number of products of primes in two prescribed disjoint constant-proportion intervals of size \(H\), e.g. \([H,6H/5]\) and \([3H/2,8H/5]\), is \(\asymp H^2/\log^2H\) by the prime number theorem and unique factorization. Hence all but a vanishing proportion of those products have no counted short relation.

For \(k=2\), the relation just says the two positive values have the same squarefree kernel. In particular, for each \(s=\lfloor\sqrt N\rfloor\) one can preselect an arbitrary list of at most \(K\) distinct \(x\) with \(0\le x\le s\), and compare the squarefree kernels of \(N-x^2\) when they are positive. There are \(O(H)\) such labels \(s\) in the indicated product range. If \(K\le H^{1/2-\eta}\) for fixed \(\eta>0\), then all but a vanishing proportion of the products above have no such collision anywhere in the list. This includes the first \(K\) integer offsets below \(\sqrt N\), but does not require that choice. For this special case one may avoid ideals: if two residuals have the reduced ratio \(u^2/v^2\), then \(v^2-u^2\) is a nonzero signed divisor of the difference of the two center squares. For each such divisor, factor \((v-u)(v+u)\), which gives at most divisor-many possible pairs; each pair fixes \(N\). This yields the same subpower bound per pair of centers.

The two-form result also bounds collisions of the nonproportional residuals \(a_iN-x_i^2\) with positive integer multipliers in the polynomial-height model. A collision is only a necessary equation for comparing two representations with a common squarefree discriminant, not evidence that they are inequivalent or supply a proper split. Proportional forms may have square ratios identically and are excluded; zero or nonpositive residuals are not used. Formula (3) does not rule out larger relation lengths, completely \(N\)-adaptive affine generation with no bound on the number of possible banks, or methods that use residues, subgroup information, or other representations.

## Context and checks

Counting generators through ideal factorization in generalized Pell equations is standard; see [Conrad, *Generalized Pell Equation*](https://math.stanford.edu/~conrad/154Page/handouts/genpell.pdf), and related bounds in [Gyarmati, *On the density of integers with consecutive divisors*, Theorem 2](https://gyarmatikati.web.elte.hu/publ/osztok4.pdf). In [Bui–Pratt–Zaharescu (2024)](https://doi.org/10.1017/S0305004123000488), products of selected additive shifts are also reduced to generalized Pell systems, in a different problem about the first square product and heights of large integral points. The same-discriminant representation problem originates with Euler; [McKee (1996)](https://doi.org/10.1112/blms/28.4.351) uses multiple representations of one form, not this requirement that independently selected affine residuals collide. The note uses these classical ideas for a uniform bounded-height count and the finite-bank obstruction, not as a priority claim.

An exact arithmetic audit examined 95,851 positive evaluations of randomly generated banks of arities two through five; it checked the determinant and norm identities on the 78 observed relations, another 599 constructed relations, and 379 two-residual collisions from square-root buckets. These checks are not used in the proof.
