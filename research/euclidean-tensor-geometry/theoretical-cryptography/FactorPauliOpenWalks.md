# Open nonbacktracking walks and low-weight Pauli transition amplitudes

This extends [the closed-walk certificate](FactorPauliReturnWalks.md) from the return matrix element to a specified output mask. Retain the preceding setup: the ordered circuit is \(V=\prod_e(I+i\tau_e P_e)/\sqrt{1+\tau_e^2}\), each \(P_e\) flips the two endpoints of a loopless bounded-degree multigraph edge, the ordered phases pass one of the two stated locality tests, and the rational matrix \(T\) of weighted nonbacktracking steps passes the return-walk tests at fixed \(R>1\) and \(0<\alpha<1\). Use the **whole** graph for this test: an open transition may use a bridge, even though a return term cannot. Write \(\omega_e=Rw_e/(1-\alpha)\) for its upper weights, and let
\[
       K_{u v}=\sum_{a:\operatorname{tail}(a)=u}\omega_a
                    \sum_{b:\operatorname{head}(b)=v}
                       (I-T)^{-1}_{a,b}\qquad (u\ne v).
\]
For a specified even mask \(B\) of size \(2p>0\), put
\[
 C_B=\max_{u\in B}\sum_{v\in B\setminus\{u\}}K_{u v},
 \qquad M_B=\left(\frac{C_B}{1-\alpha}\right)^p,
 \qquad A_B=\langle{\bf1}_B|V|0\rangle .
\]
The values \(K,C_B,M_B\) are nonnegative rational and exactly computable. With the phase-locality test based on a matrix \(L\), define \(A_*=\langle0|V_*|0\rangle\) where \(V_*\) has the same order and generators but rotation parameters \(\tau^*_e=(-1)^{{\bf1}_B^TL_e}\tau_e\). With the disjoint-commutation test use \(V_*=V\). The closed-walk certificate yields \(A_*\ne0\), and trivially \(|A_*|\le1\).

For every \(0<\varepsilon<1\) there is a deterministic estimate satisfying
\[
                 |\widehat A_B-A_B|\le \varepsilon |A_*|.
\]
If \(L_{\rm in}\) is the bit input size, time is polynomial in \(L_{\rm in},\,1/\varepsilon\) times \(D_{\Delta,R,\alpha}^{\,p}(1+M_B)^{O_{\Delta,R,\alpha}(1)}\) for a constant \(D_{\Delta,R,\alpha}\). In particular this gives polynomial bit time for fixed-weight masks with a polynomial open-walk bound. More significantly, throughout **both uniform gate regimes of the closed-walk note** it works for any specified mask of Hamming weight \(O(\log L_{\rm in})\) in polynomial bit time. There is no assumption that the amplitude being estimated is itself nonzero or has polynomial magnitude; the error is relative to a separately controlled return amplitude. All masks of odd weight give exactly zero.

## 1. Separation of marked supports and even components

Let \(b={\bf1}_B\) and use the complex scaling variable \(\zeta\) before restoring the unchanged normalizing prefactor \(\prod_e(1+\tau_e^2)^{-1/2}\). By the same ordered Pauli expansion as for the return, a selected set contributes to \(\Xi_B(\zeta)\) precisely when its flip-incidence vector is \(b\). Those selected sets have odd degree exactly at \(B\). Decompose the selected edges uniquely into the union \(S\) of the nonempty connected components touching \(B\), and the union of all other components. The latter components are even, and \(S\) is a disjoint union of at most \(p\) connected marked components, each with an even positive number of vertices in \(B\). Conversely any admissible \(S\) and any even set on the graph induced by \(V(G)\setminus V(S)\) produce one allowed selected set. Denote by
\[
                    a_S=\left(\prod_{e\in S}i\tau_e\right)
                          \langle b|\prod_{e\in S}^{\rm in\ order}P_e|0\rangle
\]
its exact ordered coefficient, before \(\zeta^{|S|}\).

For disjoint-commuting Paulis, \(S\)'s ordered product can be separated from the even parts because all cross pairs commute and each even component acts diagonally on zero. For the second locality test, take one solution of \(J=J_{\rm loc}+X^TL+L^TX\) as in the preceding note. If \(t\) is the selector of an even residual set disjoint from \(S\), its crossed phase with \(s\), the selector of \(S\), is
\[
                 s^T Jt=(Xs)^TLt+(Ls)^TXt=b^TLt,
\]
since the local term vanishes and \(Xt=0\). This is exactly the edgewise rephasing of its \(\tau_e\)'s in \(V_*\). There may be additional crosses **between marked components**, and those are kept in \(a_S\); they are not discarded or assumed to multiply. Thus
\[
       F_B(\zeta):=\frac{\Xi_B(\zeta)}{\Xi_*(\zeta)}
        =\sum_{S\ \mathrm{admissible}}\zeta^{|S|}a_S
                 \frac{\Xi_{*,\,G-V(S)}(\zeta)}{\Xi_*(\zeta)} .     \tag{1}
\]
Here \(\Xi_*\) is the return polynomial with the stated rephasing, and the other return polynomial keeps only induced edges, with their original order and labels. All such returns obey the same nonvanishing and deletion-ratio control on the closed disk of radius \(R\), since no absolute weight changes. In particular \(F_B\) is analytic on a neighborhood of the closed disk and \(A_B=A_*F_B(1)\).

## 2. Marked Euler trails and the row-sum bound

For \(|\zeta|\le R\), telescoping the closed deletion ratios bounds the summand in (1) in modulus by
\[
      \prod_{e\in S}(Rw_e)\,(1-\alpha)^{-|V(S)|}
      \le(1-\alpha)^{-p}\prod_{e\in S}\omega_e .               \tag{2}
\]
Indeed \(S\) has exactly \(2p\) odd vertices, of degree at least one, while every other involved vertex has degree at least two. Hence \(2|S|\ge2|V(S)|-2p\).

Every such \(S\) can be decomposed edge-disjointly into exactly \(p\) nonempty trails pairing the vertices of \(B\), with no unused edges. Within one marked component, attach an auxiliary vertex by one edge to each of that component's odd vertices. Every degree in the augmented component is even. Start an Euler tour at the auxiliary vertex and cut it at its visits there, deleting the auxiliary edges. Every remaining segment has two distinct marked endpoints, and each marked vertex is used as an endpoint once. Taking the marked components together gives the claim. The trail does not immediately reverse the same edge, because no edge is reused. Parallel occurrences cause no problem. Fix a deterministic choice of such a decomposition, orient every trail from the smaller to the larger endpoint, and order by its paired vertices. The resulting tuple determines \(S\) by union, so different supports map to different tuples. Upper bounds may now allow repeated edges and intersections, since all absolute weights are nonnegative.

The weight of every trail of length \(\ell\) from \(u\) to \(v\), including the weight \(\omega_a\) of its first edge \(a\), is included in \(\sum_{a:\mathrm{tail}(a)=u}\omega_a\sum_{b:\mathrm{head}(b)=v}(T^{\ell-1})_{a,b}\). This explains why the **off-diagonal** inverse entries count it, even for a single-edge trail when \(\ell-1=0\). Reversing a trail preserves its product, though symmetry of \(K\) is not needed. By (2),
\[
 \sup_{|\zeta|\le R}|F_B(\zeta)|
 \le (1-\alpha)^{-p}
       \sum_{\text{perfect pairings }P\text{ of }B}
            \prod_{\{u,v\}\in P,\ u<v}K_{uv}
 \le \left(\frac{C_B}{1-\alpha}\right)^p .                   \tag{3}
\]
For the last inequality, choose the least remaining marked vertex at each step. Summing over its possible partners costs at most \(C_B\), by its row sum on the original \(B\). Induction on the number of pairs yields \(C_B^p\) without enumerating the pairings and without a factorial prefactor. This difference allows logarithmic, rather than just constant, masks in the uniform regimes.

## 3. Truncation and polynomial bit time

By Cauchy's estimate from (3), the degree-\(k\) Taylor truncation of \(F_B\) at 1 has error at most \(M_B R^{-k}/(R-1)\). If \(M_B=0\) the transition is zero. Otherwise take \(k=O_R(1+\log((M_B+1)/\varepsilon))\). The series prefix is computed exactly in the fixed field extended by \(i\).

Only marked supports \(S\) of at most \(k\) edges can affect the prefix of (1). For every component, choose its least marked vertex as a root. Trying the possible root sets costs at most \(2^{2p}\). Assign positive component sizes of total at most \(k\) to the chosen roots; there are at most \(2^{k+p}\) possibilities. Bounded degree now permits enumeration of each connected edge set anchored at its root by a traversal of a spanning tree in the line graph, in singly exponential time in its size. Discard components that share vertices, duplicates, and any support without parity \(B\). Thus the total enumeration time is at most a polynomial factor times \(D_\Delta^{\,k+p}\). No global search over the \(\binom{n}{k}\) edge supports is used.

For each retained \(S\), compute the exact truncated logs of \(\Xi_{*,G-V(S)}\) and \(\Xi_*\) by the connected-support coefficient procedure in the closed-walk proof. Their difference has constant term zero and its truncated formal exponential gives the series of their quotient. Multiply by \(a_S\zeta^{|S|}\) and add. All operations use degree at most \(k\) power series with polynomial bit lengths in \(L_{\rm in}\), \(k\), and \(p\): coefficient weights use at most \(k\) rational or fixed-field factors, formal division by integers contributes at most factorial-size denominators to this order, and the number of summed terms has a logarithm \(O_{\Delta}(k+p+\log L_{\rm in})\). Gaussian elimination for \((I-T)^{-1}\) and the phase test has polynomial bit time as before. Even if \(M_B\) is large, its exact rational representation has polynomial length since \(p\le n\); its numeric magnitude enters only the stated runtime.

Approximate the return \(A_*\) to relative error at most \(\varepsilon/[4(M_B+1)]\) by the closed algorithm, and use the prefix of \(F_B\) to absolute error at most \(\varepsilon/4\). Multiplying gives the claimed bound because \(|F_B(1)|\le M_B\). This is deterministic; no sampling statement is implied.

## 4. Explicit uniform examples and boundaries

For the uniform subcubic \(\pi/8\) regime of the closed theorem (girth at least 60), \(\|T\|_\infty\le35/38\) and \(\sum_{a:\operatorname{tail}a=u}\omega_a\) is bounded by a fixed constant. Summing \(K_{uv}\) over all possible endpoints \(v\) sums a subset of the columns of the same inverse, so each such row total is \(O(1)\). For the strong matching regime (girth at least 10, matching \(|\tau|=2\), others at most \(1/20\)), the row sums of \(T^2\) are bounded by \(4(7/6)^2/10<1\) and \(T\)'s row sums are bounded by a constant. Thus \(\|(I-T)^{-1}\|_\infty\le(1+\|T\|_\infty)/(1-\|T^2\|_\infty)=O(1)\). Both cases give \(M_B\le \mathrm{const}^{\,p}\). With \(p=O(\log L_{\rm in})\), all factors in the runtime bound are polynomial; no promise about the actual selected amplitude's size is needed. The same reasoning applies in any open-walk regime with a uniformly bounded \(K\) row sum.

This strengthens return-only approximation for the specified gate class, rather than solving a general circuit-simulation question. [Mann–Minko](https://doi.org/10.1103/PRXQuantum.5.010305) treat near-identity gates and discuss rewriting a general matrix element as a return. That rewriting does not automatically satisfy a small-gate or closed flip-walk test, because the output flip has norm-sized action. The open walk bound, the ordered rephasing across marked/even components, and the pairing row-sum estimate above instead use the original gate order and graph. Open contours joining marked vertices are a classical device for real ferromagnetic correlations, as in [Campanino–Ioffe–Velenik](https://arxiv.org/abs/math/0304348); the estimate here keeps ordered noncommuting complex phases and does not assume correlation positivity. The high-girth walk counting and connected-log method remain related to [Patel et al.'s Ising disk work](https://escholarship.org/uc/item/2q5853zz) and [Patel–Regts](https://arxiv.org/abs/1607.01167). We make no new claim about those general methods, about arbitrary large masks, or about P versus BQP itself.

Run `python3 verify_factor_pauli_open_walks.py` next to the closed-walk checker. It compares 127 random-mask transition series by direct state propagation and marked-support decomposition (including 51 four-terminal and 25 six-terminal cases), independently checks the open bound and the formal log-quotient operation, and includes a nonlocal example where ignoring the rephased return gives wrong coefficients.
