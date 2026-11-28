# The erasure-dimension boundary for exact integer convolution fibres

A padded convolution can be exactly injective, with a uniformly well-conditioned polynomial inverse, yet exact completion after erasures can be computationally hard. The distinction is between the **total** number of omitted scalar coordinates and the fact that only a fixed number per temporal step are omitted. The latter does not control a global fibre. The model below is finite integer matrix algebra; no real observation system is involved.

## 1. Model and result

Let \(F(z)=\sum_{j=0}^D F_j z^j\) be a \(d'\)-by-\(d\) integer polynomial matrix. The time-\(t\) input is \(x_t\in\mathbb Z^d\) for \(0\le t<n\), with \(x_t=0\) otherwise. The output is the full padded convolution
\[
                           y_t=\sum_{j=0}^D F_j x_{t-j},
                         \qquad 0\le t<n+D.
\]
An instance gives an integer interval for each scalar input coordinate, with finite binary integer endpoints, and exact integer values for specified scalar output coordinates. Any unlisted scalar output coordinate is called erased. All input boxes and output constraints are explicitly listed; \(n\) is not a succinct horizon. The fibre consists of the integer inputs satisfying these conditions. Intervals can be singletons and their endpoints may be signed. An empty interval makes the fibre empty.

**Theorem.**

* If \(F\) has full column rank over \(\mathbb Q(z)\), then for every fixed bound \(e\) on the **total** number of erased scalar outputs, the exact fibre count, existence, uniqueness, and lexicographic rank and unrank of input words are deterministically computable in time polynomial in the bit length of the instance. The matrix \(F\) need not be fixed if it is given by its explicit coefficient matrices. The exponent of the polynomial is not asserted independent of \(e\).
* There is one fixed \(6\)-by-\(6\) integer polynomial matrix \(F\) of degree four whose entries and inverse entries have all coefficients in \(\{0,\pm1\}\) and whose determinant is one. For this \(F\), erasing just the **first coordinate** at every input time \(0\le t<n\), and no other coordinate, makes existence NP-complete and exact counting #P-complete under parsimonious reductions. Every observed output is fixed to **zero**, including the fully observed padded tail. The only instance-dependent objects in the hard problem are the number of temporal steps and the per-coordinate input boxes. The full operator has symbol singular values bounded above and away from zero by absolute constants on the unit circle. In particular they are not the source of the complexity.
* There is another fixed example with only two channels and degree one, with the same form of erasure mask and all-zero retained outputs, for which **all** feasibility instances are deterministically polynomial bit time, but exact counting is #P-complete under polynomial-time Turing reductions. In this example the retained equations reduce to differences of adjacent hidden integer states.
* For a fixed square polynomially invertible symbol, the exact count also remains tractable with arbitrarily many erasures when their overlap components under the inverse have bounded size and the retained intervals have bounded numerical width. This includes retained tolerances rather than only exact retained values. The overlap criterion and the width bound are given in Section 6.
* For fixed \(d,d',D\), the model has exact dynamic programming with polynomial bit complexity when the maximum **numerical width** of an input interval is bounded by a fixed constant, even if erasures are arbitrary and interval origins have arbitrarily many bits. More generally the dependence on that width is polynomial with exponent depending on the fixed \(d,D\). Thus the displayed hardness using large binary-coded widths is not a strong NP-hardness claim.

The first part assumes exact equality at each retained output, not tolerance intervals. The lower bound concerns completions of an explicitly specified masked operator and ordinary integer boxes, not finite-field decoding or any task outside this model.

## 2. A few erased scalars give a low-dimensional integer polytope

Multiplication by \(F(z)\) maps \(x(z)=\sum_{t<n}x_tz^t\) injectively to the complete output polynomial. Indeed \(F\) has a left inverse over \(\mathbb Q(z)\) by full column rank. In particular the full padded finite rational matrix \(\mathsf F\) is injective. Let \(G\) be its retained rows. For every \(v\in\ker G\), \(\mathsf Fv\) can have nonzero entries only in the \(e\) erased coordinates. The map from \(\ker G\) into this \(e\)-dimensional coordinate space is injective, hence
\[
                              \dim_{\mathbb Q}\ker G\le e .                 \tag{1}
\]
This argument does not need any bound on real conditioning.

Use polynomial-bit integer normal form with the unimodular transformation matrices to solve \(Gx=b\) over the integers. To spell out the step, if \(UGV=S\) is Smith form, put \(w=V^{-1}x\). Each nonzero pivot \(S_{ii}\) must divide \((Ub)_i\), and each zero row must have right side zero. If these tests fail there are no integer solutions. Otherwise the pivot coordinates of \(w\) are fixed integers and the remaining coordinates are arbitrary integers. Thus the full set is represented without multiplicity as
\[
                       x=x_0+Kz,\qquad z\in\mathbb Z^r,\quad r\le e,
\]
where the columns of \(K\) are independent, all data are explicit with polynomial bit lengths, and \(r=\dim_{\mathbb Q}\ker G\). The case of no equations can be treated directly. The input box translates to a bounded rational polytope in \(\mathbb R^r\): boundedness follows from the injectivity of \(K\). Apply fixed-dimensional integer-point counting; \(r=0\) just tests the one vector. This gives the exact count even when the original box or the number of points is exponentially large. The bit length of the count is at most \(1+\sum_i\log_2(1+u_i-\ell_i)\), where \([\ell_i,u_i]\) are the input intervals, up to rounding to an integer.

For access in lexicographic order, count completions after fixing the previously selected coordinates and adding or tightening an upper bound on the next coordinate. This only adds box constraints to the same fixed-dimensional polytope. Binary search in that coordinate interval using cumulative counts gives unrank; rank sums the counts for strictly smaller values at each successive coordinate. The number of searches and their lengths are polynomial in the explicit input size and bit lengths of the endpoints. The same argument gives a canonical feasible word and exact uniqueness when nonempty.

## 3. A fixed unimodular filter with one erased channel

Write the input at time \(t\) as a scalar \(a_t\) and five auxiliary scalars \(h_{\ell,t}\). Define the column \(g(z)\) of five fixed degree-at-most-four scalar polynomials by
\[
\begin{array}{c|l|l}
 \ell&g_\ell(z)&\text{equation when this residual is forced to zero}\\ \hline
 0&1-z^4&a_t=a_{t-4}\\
 1&1-z&a_t=a_{t-1}\\
 2&1-z^4-z^3&a_t=a_{t-4}+a_{t-3}\\
 3&1-z^4-z^3-z&a_t=a_{t-4}+a_{t-3}+a_{t-1}\\
 4&1-z^4-z^2&a_t=a_{t-4}+a_{t-2}.
\end{array}
\]
Use
\[
                         F(z)=\begin{pmatrix}1&0\\ g(z)&I_5\end{pmatrix},
               \qquad F(z)^{-1}=\begin{pmatrix}1&0\\ -g(z)&I_5\end{pmatrix}.
                                                                         \tag{2}
\]
Thus the full output reveals \(a\) and gives all the remaining inputs by subtracting \(g*a\), already an exact polynomial inverse. For \(|z|=1\), the Euclidean norm of \(g(z)\) is at most \(\sqrt{42}\) by the separate coefficient sums \(2,2,3,4,3\). Both operator norms in (2) are at most \(1+\sqrt{42}\), which also bounds the inverse singular values. These are statements for the unmasked operator.

Under the fixed mask erase \(y_{0,t}=a_t\) at \(0\le t<n\), and require the five visible outputs to be exactly zero. At every such time,
\[
                            h_{\ell,t}=-(g_\ell*a)_t .                    \tag{3}
\]
Consequently each auxiliary coordinate is determined by \(a\) and never adds choices. If its input interval is \([0,0]\), its equation in the table is enforced. If its interval is \([-4W,4W]\) and each scalar \(a_t\) is in \([0,W]\), no condition is imposed on the sequence by that coordinate. The coefficient sums bounded by four prove this directly. This choice of intervals programs which equations are enforced, without any change to the filter, masks or visible outputs.

## 4. A parsimonious reduction from subset sums

Let \(w_1,\dots,w_m\) be the nonnegative binary-encoded item weights and \(T\ge0\) the binary target. Solutions are subsets of the **labelled** items, so equal weights do not identify subsets. We can take \(m\ge1\). Set \(W=\max(1,T,\sum_i w_i)\). Fix the intervals of all data scalars \(a_t\) to lie in \([0,W]\) unless additionally pinned or narrowed below. Use cycles of four time slots, in order holding
\[
                (b,\,u,\,d,\,s)=(\text{current selector},\
                      \text{current weight prefix},\
                      \text{copy of the prefix},\ \text{accumulated sum}).
\]
Copying a register from the preceding cycle uses the lag-four equation \(g_0\), with padded zeros before the first cycle.

For each item \(i\) introduce an initialization cycle:
* At its first slot give \(b\) the interval \([0,1]\) with no gate. This is the only new choice.
* Pin \(u=0\), and in the next slot enforce \(g_1\) so \(d=u\).
* In the fourth slot enforce \(g_0\), so the old accumulated sum is retained.

Next introduce one cycle per digit of \(w_i\) from most to least significant (use one zero digit for item weight zero).
* Copy \(b\) from the prior cycle by \(g_0\).
* At the \(u\)-slot use \(g_2\) for a zero digit and \(g_3\) for a one digit. Here lag four is the preceding \(u\), lag three the preceding \(d\), and lag one the current \(b\). Hence
\[
                           u=2u_{\rm old}+\text{digit}\cdot b .
\]
* Set \(d=u\) by \(g_1\).
* In the \(s\)-slot copy \(s\) by \(g_0\) except on the last digit of this item, when \(g_4\) adds the **current** \(u\) at lag two.

In the last digit cycle of the last item pin \(s=T\). After the program append four scalar data slots constrained to be zero, use no gates on these four slots, and retain the same mask. The inputs \(h_{\ell,t}\) have width zero at every prescribed gate and the free bound \([-4W,4W]\) otherwise. On the four actual zero slots, free auxiliaries in (3) absorb any residual from the preceding history. On the fully observed padded output tail, all terms in \(g*a\) are zero since the last four \(a_t\) are zero, and \(h_{\ell,t}=0\) by padding. Also the scalar output \(a_t\) is zero there. There is therefore no unintended end condition.

In every feasible input the selected bits, and no other choices, determine the sequence of all registers by induction. Prefixes of \(w_i\) times \(b\) lie between zero and \(w_i\), and the sums between zero and \(\sum_i w_i\), so the finite bounds never discard a true trajectory. Conversely every selection of bits with sum \(T\) gives the unique input with its intended registers and the auxiliaries (3). The length is \(O(m+\sum_i \log(2+w_i))\), and all interval endpoints have polynomial bit lengths. This is a bijection of witnesses.

For completeness counting labelled subset sums is parsimoniously #P-hard even on these nonnegative binary inputs. Starting from a 3-CNF, use base ten and one digit per Boolean variable and one per clause. Supply a true number and a false number for each variable, each with a one in its variable digit and clause digit equal to the count of occurrences made true by that choice. For each clause provide two separate fillers with digits one and two in that clause and zeros elsewhere. The target has ones in the variable digits and fours in the clause digits. Even the sum of all numbers has each digit at most six, so no subset causes carries. The variable digits force exactly one choice each. In a clause with \(j\) true occurrences, there is exactly one way to fill its deficit \(4-j\) by the two fillers when \(j=1,2,3\), and no way when \(j=0\). This gives one subset per satisfying assignment. The usual parsimonious reduction to 3-CNF, via unique gate output assignments, yields #P-hardness. Zero-length exceptional formulas can be mapped directly to trivial instances. The same reduction gives NP-hardness for feasibility.

Membership of existence in NP and of counting in #P follows because the integer in each finite interval is uniquely encoded by its offset from its lower endpoint in a fixed-length binary block (erroneous excess offsets are rejected). The complete witness length is polynomial and checking all equalities uses exact integer arithmetic. This proves both complexity statements under the stipulated fixed mask and all-zero retained values.

## 5. A degree-one count/decision separation

Now take
\[
                    F(z)=\begin{pmatrix}1&0\\1-z&1\end{pmatrix},
\]
with input \((a_t,h_t)\) and its padded output, and use the same mask erasing only \(a_t\) at input times and requiring every other output to be zero. The padded row imposes \(a_{n-1}=0\). At all input times the condition is \(h_t=a_{t-1}-a_t\), with \(a_{-1}=0\). In an arbitrary instance of this fixed problem, the feasible values of \(a_t\) form an integer interval obtained from the feasible interval for \(a_{t-1}\) by adding \([-\max h_t,-\min h_t]\), then intersecting with the input box for \(a_t\). For integer intervals Minkowski addition gives every intermediate integer value, so the propagation is exact, not a relaxation. Intersect the last interval also with \(\{0\}\). This decides feasibility in polynomial bit time. Witnesses may be recovered backward by choosing any predecessor in the relevant two intersecting intervals; the dimension and filter are fixed. The same proof works for arbitrary specified integer visible outputs by translating the increments, but zero is sufficient here.

Nevertheless let
\[
                         C_{\mathbf u}(T)
               =\#\{x_i\in\{0,\ldots,u_i\}:\ \sum_{i=1}^m x_i=T\}.
\]
To realize this count, use \(m\) accumulation inputs and a final reset to \(a_m=0\). Restrict \(a_{i-1}-a_{i-2}\in[0,u_i]\) via the \(h_{i-1}\) intervals for \(1\le i\le m\), and fix \(a_{m-1}=T\); use \([0,W]\) for the other pre-reset \(a\)'s, with \(W=\max(T,\sum_i u_i,1)\) for a nonnegative query. The reset uses a free \(h_m\) interval containing \([0,W]\). After the reset, the fully observed padded tail is automatically zero. The correspondence is bijective, and all quantities are binary encoded.

This is the classical two-row contingency-table count: put \(x_i\) in the first row and \(u_i-x_i\) in the second, with column sums \(u_i\) and row sums \(T,\sum_i u_i-T\). Its hardness is already Dyer–Kannan–Mount, Theorem 1. For a self-contained alternate Turing reduction, here is a signed finite difference. For a labelled subset-sum input of weights \(w_i\ge0\) and a target \(T\in[0,\sum_iw_i]\), choose \(M=1+\sum_i w_i\) and set \(v_i=M+w_i\), \(u_i=v_i-1\). For \(0\le k\le m\), the coefficient in
\[
                           \prod_i(1-X^{v_i})
\]
at exponent \(s_k=kM+T\) equals \((-1)^k\) times the number of \(k\)-item subsets of weight sum \(T\): the sum of the unshifted weights is strictly below \(M\), so no different cardinality can contribute. On the other hand
\[
 \prod_i(1-X^{v_i})
     = (1-X)^m \sum_{t\ge0} C_{\mathbf u}(t)X^t.
\]
The desired coefficient is the finite difference
\(\sum_{j=0}^{m}(-1)^j\binom mj C_{\mathbf u}(s_k-j)\), taking negative arguments as zero. Multiply by \((-1)^k\) and sum over \(k\) to recover the total labelled subset count with \(O(m^2)\) oracle queries. Query bit lengths and the final arithmetic are polynomial. This proves #P-completeness of the fixed two-channel count under Turing reductions, without a decision hardness claim or a parsimonious reduction for this easier-feasibility filter. In particular a path of adjacent, unit-coefficient difference constraints is already enough to separate decision and counting in the binary-box model.

## 6. Bounded inverse overlap with arbitrary erasure count

Suppose \(F\) is fixed and square and its inverse \(J=F^{-1}\) is also a polynomial matrix with integer coefficients of fixed degree \(D_J\). Allow a finite integer interval for each retained scalar output, now of numerical width at most a fixed constant \(W_{\rm obs}\), instead of exact equality. Erased coordinates can have arbitrary integer values. For each erased coordinate compute a finite outer interval by ordinary signed interval propagation through the **forward** formula from the input boxes. This does not discard any legal output.

Reparametrize the original problem by the padded output word \(y\). Extend it by zeros and impose the input boxes and zero input padding on \(x=J*y\). After time \(n+D+D_J-1\) the latter is automatically zero, so there are only polynomially many constraints. This parametrization is bijective, since polynomial multiplication by \(F\) and \(J\) are inverses. Each scalar input box now bounds a fixed local linear form in \(y\).

Form an undirected graph on erased scalar output coordinates, with an edge when two coordinates enter the same scalar linear form for a coefficient of \(J*y\) with nonzero coefficients. Include the forms corresponding to input padding as well as the input boxes. Suppose every connected component has at most \(c_\ast\) vertices, for fixed \(c_\ast\), but allow arbitrarily many components. Any individual form involving erasures then involves only one component. The time indices of the erased coordinates in a component have diameter at most \((c_\ast-1)D_J\), since an edge spans at most \(D_J\) in time. Every retained output that appears in an input constraint affected by this component therefore lies between the earliest erased time minus \(D_J\) and the latest erased time plus \(D_J\). All these time ranges have bounded length depending just on \(c_\ast,D_J\).

For every assignment of the retained coordinates in that fixed-size range, count the feasible erased coordinates of the component using a bounded rational polytope of dimension at most \(c_\ast\), including its previously computed outer intervals. Use fixed-dimensional lattice point counting. This gives a nonnegative integer weight on a bounded-length retained window. There are only boundedly many assignments per such window because both the number of channels and \(W_{\rm obs}\) are fixed. Input constraints involving no erased coordinate become ordinary local indicator factors. Conditional on the retained word, the remaining choices in distinct components have no joint constraint; hence the total count is the sum over retained words of the product of all these weights and indicators. A chronological dynamic program retaining a fixed number of recent time slots computes that sum. To implement it, charge each fixed-window factor once at the last time of its range, and include fixed padding where the range would run outside the retained word. All counts and arithmetic have polynomial bit lengths by the original product bound on the number of input words (or by multiplying outer coordinate bounds for intermediate sums). The rank/unrank procedure again adds input box bounds; these do not enlarge the inverse overlap graph, so they have the same complexity.

Thus bounded inverse overlap, rather than the total number of disconnected uncertainties, suffices even with nearby retained tolerances. This sufficient condition is about the **connected component size**, not the degree or pathwidth of the graph: the degree-one hard-count example has a long path of erased-state influences. This part does not assert an analogue for non-polynomial spectral inverses.

## 7. Bounded input width and interpretation

For bounded widths one can instead read the sequence chronologically, keeping the last \(D\) full input vectors as a dynamic-programming state. At each time enumerate the at most \((1+W_0)^d\) current vectors, where \(W_0\) is the largest numerical interval width, and check the known output coordinates at that time. Here \(W_0\) refers to the actual instance, not the construction's \(W\). The relation depends only on the state and current vector. A state at a fixed time can use offset representations in the known boxes and there are at most \((1+W_0)^{dD}\) possibilities. After the last input, feed \(D\) fixed zero vectors to check the padded outputs. Each path corresponds to exactly one word, so counting paths in the acyclic timeline gives the exact answer and the same prefix count method gives lexicographic access. All values and counts have polynomial bit lengths apart from the stated state-space dependence. The argument puts no restriction on the number of erased coordinates or on whether a particular retained relation is frequently tested.

In summary, a **global** nullity bound from a fixed total erasure count gives low-dimensional exact arithmetic. The local condition “only one missing coordinate per step” permits a large hidden sequence despite an integer FIR inverse for the full output. The hardness comes from box constraints and interactions along that one sequence, not a loss of spectral gap in the original symbol. The result does not assert the same upper bound for retained tolerances, or hardness for all fixed filters or a fixed total number of erasures.
