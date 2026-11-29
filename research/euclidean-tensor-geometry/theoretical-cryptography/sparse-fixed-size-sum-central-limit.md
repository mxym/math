# Central limit law for sparse sum-count statistics, with one input fixed

Two independently sampled sparse subsets produce a forward distribution of sum multiplicities. This note gives a central-scale limit theorem for arbitrary bounded functions of those multiplicities, including parity. It holds on arbitrary finite abelian groups with fixed sample sizes, and describes the conditional law when one random subset is frozen. For a restricted output block the only possibly non-Gaussian part is the linear multiplicity count. All higher Poisson modes are asymptotically an independent Gaussian vector.

The proof uses a deterministic rank bound for sparse incidence diagrams, then a transfer from independent subset membership to fixed cardinality. The model is fully specified and forward only. There are no schemes, keys, recovery procedures or decoder experiments. A central limit theorem does not determine rare-event probabilities.

## 1. Statement

Let \(G_n\) be finite abelian of size \(n\to\infty\). Independently choose uniform subsets \(A,B\) of sizes \(w,t\) with
\[
 w/\sqrt n\longrightarrow a>0,\qquad t/\sqrt n\longrightarrow b>0,\qquad
 \lambda_n=wt/n,\quad \lambda=ab.
\]
Let \(C_x=|\{(u,v)\in A\times B:u+v=x\}|\). Let \(W=W_n\subseteq G_n\) be any deterministic output block, with
\[
   \theta_n=|W|/n\longrightarrow\theta,\qquad
   \beta_n=\frac1{n^2}\sum_{\substack{h\ne0\\2h=0}}|W\cap(W+h)|\longrightarrow\beta .
\]
For any test \(f:\mathbb N\to\mathbb R\), let \(T_{n,f}\) be the centered aggregate divided by \(\sqrt n\):
\[
 T_{n,f}=\frac1{\sqrt n}\left(\sum_{x\in W}f(C_x)-|W|\mathbb E f(C_0)\right).
\tag{1}
\]
The centering is exactly the same conditional on \(A\), since the one-site law is always \(\operatorname{Hypergeom}(n,w,t)\). Give \(P\) the Poisson law of mean \(\lambda\) and set \(D_j f=\mathbb E[\Delta^j f(P)]\) for forward differences. Define
\[
\begin{split}
  \Gamma(f,g)={}&
     \theta\big(\operatorname{Cov}(f(P),g(P))
                         -\lambda D_1 fD_1g\big)
       +\beta\,\frac{\lambda^2}{2}D_2 fD_2g .
\end{split}
\tag{2}
\]
The finite-\(n\) random scalar used below is
\[
 V_n(A)=\lambda_n\sum_{\chi\ne1}
             \frac{|\widehat W(\chi)|^2}{n^2}
                           \frac{|\widehat A(\chi)|^2}{w},
 \qquad \widehat U(\chi)=\sum_{u\in U}\chi(u).
\tag{3}
\]
It is nonnegative. As shown in the [preceding covariance theorem](https://github.com/mxym/math/blob/6b257661fd929d340eeaacdd1e3f2e1ca932c829/research/euclidean-tensor-geometry/theoretical-cryptography/fixed-size-sum-covariance.md), \(V_n\) is the leading conditional variance of the linear count \(T_{n,\mathrm{id}}\), where \(\mathrm{id}(k)=k\).

**Theorem.** Fix a finite list of functions \(f_1,\ldots,f_m\), each bounded in absolute value by \(C R^k\) on integer \(k\ge0\) for some finite \(C,R\). In particular they may be uniformly bounded. Let \(d_i=D_1 f_i\) and \(\Gamma_{ij}=\Gamma(f_i,f_j)\). For every fixed \(u\in\mathbb R^m\),
\[
 \mathbb E\!\left[\exp\!\left(i\sum_i u_iT_{n,f_i}\right)\,\middle|\,A\right]
          -\exp\left(-\tfrac12 u^{\mathsf T}\Gamma u
                      -\tfrac12(u\cdot d)^2 V_n(A)\right)
     \ \longrightarrow\ 0\qquad\text{in }L^2(A).
\tag{4}
\]
Thus the higher modes \(T_{n,f_i}-d_iT_{n,\mathrm{id}}\) have a centered Gaussian limit conditionally on a typical \(A\), in the sense of convergence in probability against bounded continuous tests. They also factor from the linear mode in conditional characteristic functions.

For the unconditional limit, group conjugate nontrivial characters together. Each real character has class weight \(|\widehat W(\chi)/n|^2\), and each complex pair has twice that weight. Along a subsequence with limits of the sorted lists of each type, write the limits as \(\omega_i^{\rm r},\omega_j^{\rm c}\). Then
\[
  (T_{n,f_i})_{i=1}^m
       \ \Longrightarrow\  H + d\,\sqrt V\,Z ,
 \qquad
 V=\lambda\!\left(\theta(1-\theta)
       +\sum_i\omega_i^{\rm r}(Z_i^2-1)+\sum_j\omega_j^{\rm c}(E_j-1)\right).
\tag{5}
\]
Here \(H\sim N(0,\Gamma)\), \(Z,Z_i\) are standard real normals, the \(E_j\) are mean-one exponentials, and all the displayed sources are independent. The series converge in \(L^2\), and \(V\ge0\). In particular this limit is Gaussian if the largest class weight vanishes, or if \(d=0\); if a weight has a positive limit and \(d\ne0\), the corresponding unconditional law is not Gaussian.

For \(W=G_n\), the linear statistic is deterministic before centering, so \(V_n=0\) exactly. For \(f={\bf1}_{\rm odd}\) this gives the conditional and unconditional limit
\[
 T_{n,{\bf1}_{\rm odd}}\ \Longrightarrow\
    N\!\left(0,\frac{1-(1+4\lambda)e^{-4\lambda}}4
                   +2\beta\lambda^2 e^{-4\lambda}\right).
\tag{6}
\]
In cyclic groups \(\beta=0\) for the whole output. In groups of exponent two it tends to 1. Centering in (1) is by the exact one-site expectation; replacing it by its limiting Poisson approximation need not be accurate at scale \(\sqrt n\). Indeed, put \(a_n=w/\sqrt n,\ b_n=t/\sqrt n\). The first-order single-site expansion from the preceding covariance theorem is
\[
 \mathbb E f(C_0)=\mathbb E f(P_{\lambda_n})
     -\frac{\lambda_n(a_n+b_n)}{2\sqrt n}(D_2 f)_{\lambda_n}
     +O(n^{-1}).
\tag{6a}
\]
It follows from its one-variable log generating function: the order-\(n^{-1/2}\) term is \(-\lambda_n(a_n+b_n)(z-1)^2/2\). Fixed-radius Cauchy estimates give (6a) for the stated exponentially bounded tests.

## 2. The incidence rank lemma

All matrices in this lemma have integer rows of the form \(a+b-s=0\), with disjoint parts for the variable names \(a,b,s\). Distinct rows have distinct supports. At a fixed \(s\), the rows form a matching between the \(a\)-part and the \(b\)-part: no two involve the same \(a\) or the same \(b\). Every \(a,b\) variable appears in at least two rows. An \(s\)-variable is called low if it appears once, and high if it appears at least twice. Discard variables occurring in no rows.

**Rank lemma.** A connected component with \(v\) variable vertices has rank at least \(v/2\) over any field. If equality holds, it consists either entirely of low variables in the \(s\)-part, or of exactly two high \(s\)-variables with identical sets of \(a\)- and \(b\)-endpoints. In the latter case their matchings coincide, except for a possible cross-match of two edges in characteristic two. In particular a component mixing low and high variables, or a high-only component not consisting of one such pair, has rank strictly greater than \(v/2\) over every field.

*Proof.* Use the bipartite incidence graph between the row nodes and their variable nodes. In a connected component, start with any row, then repeatedly add a row meeting seen variables and introducing at least one new variable. This reaches all \(v\) variables and gives independent rows over every field, since each newly added row has a fresh variable. The first row supplies three variables and every subsequent one supplies at most two. The number of rows chosen is therefore at least \(\lceil(v-1)/2\rceil\).

If \(v\) is odd and the rank is less than \(v/2\), the chosen basis is a tree in the incidence graph, so a selection of \(k\) basis rows with \(c\) connected components has \(2k+c\) incident variable nodes. It has at least \(k+2c\) variable leaves: there are \(3k\) incidences, so at most \(k-c\) variables can have degree at least two. Every leaf survives in the support of any combination using nonzero coefficients on precisely these rows. When \(k\ge2\) the support therefore exceeds three; when \(k=1\), a row with that support has to be the same row. Thus there are no extra rows. The entire tree has at least \(k+2\) variable leaves, and at most \(k\) of them can be \(s\)-variables. This contradicts the assumed \(a,b\) degrees.

Now let \(v\) be even and the rank be \(v/2\). The chosen rows are again a basis; their connected incidence graph is unicyclic. Indeed for \(k=v/2\) rows the incidence edge count is \(3k\) and the node count is \(k+v=3k\). In any set of basis rows not containing its unique cycle the preceding forest bound applies. A selection of \(k\) rows containing the cycle with \(c\) components has \(2k+c-1\) variable nodes and at least \(k+2c-2\) variable leaves, by the same incidence count. A combination yielding an additional row must therefore use the cycle, have \(c=1\), and use at most three basis rows. The possibilities are as follows.

* Two rows on a cycle share precisely two variables. By the matching property they cannot share a color \(s\) and an endpoint, so the shared variables are \(a,b\). The coefficients of either shared variable are the same in both rows. Both shared entries cancel together, leaving support two, or neither cancels, leaving support four. No new row is made using just these two rows.
* In a cycle with three rows, the three shared variables have distinct part types (any two of them occur in a common row). There are exactly three private variables. Canceling all three shared entries in a combination requires each pair of the three nonzero coefficients to sum to zero. This is possible only in characteristic two. The only new row has the three private variables as its support. It completes the two opposing cross-matches on the same two endpoint sets.
* If three rows consist of two cycle rows \((a,b,s),(a,b,s')\) and a tree row attached to their union, it attaches at a single old variable. Attaching at \(a\) or \(b\) cannot work: the coefficients on the other shared variable must sum to zero, so the third coefficient cannot also cancel the attachment variable. Attaching at \(s\) gives a row \((a',b',s)\) with fresh endpoints. Here the only new support is \((a',b',s')\), the counterpart with the other color. The case with \(s,s'\) exchanged is the same.

These checks exhaust the possible additional rows. Any branch of the basis outside the cycle has, at a terminal row, two private variable leaves, at least one of type \(a,b\). Except for a single-row attachment of the last kind, such leaves cannot occur in any additional row from the list. To make this precise, root the off-cycle incidence trees at their attachment to the cycle. A maximal-depth terminal row has two private variable leaves; its depth is inconsistent with any listed combination unless it is attached directly at one of the two private color nodes of a two-row cycle. Thus only those single-row attachments are permitted.

For a cycle with at least four rows there are no additional rows; with no attachments allowed, all private variables must be colors, so all colors have degree one. The same low-only outcome holds for a two-row cycle alone. For a three-row cycle with no attachments the two private endpoint variables force the unique cross-match completion, giving two high colors. Finally, in a two-row cycle with direct attachments, each fresh pair of endpoints forces its counterpart row, and every row then belongs to one of the two original colors with identical matchings. This proves the lemma. \(\square\)

## 3. Bernoulli membership: exactly which moment terms survive

Write \(p=w/n,\ q=t/n\), and first choose membership independently at all group locations, with those probabilities. Let \(\xi_a={\bf1}_{a\in A}-p\), \(\eta_b={\bf1}_{b\in B}-q\). For \(j\ge2\) set
\[
 U_j=\sum_{s\in W}\ \sum_{\substack{D\subseteq G_n\\ |D|=j}}
                 \prod_{a\in D}\xi_a\,\eta_{s-a}.
\tag{7}
\]
For the centered linear term use instead
\[
 U_1=\sum_{a,b\in G_n}({\bf1}_W(a+b)-\theta_n)\xi_a\eta_b
                    =\sum_{s\in W}C_s-\theta_n |A||B|.
\tag{8}
\]
In the equality, the linear and constant terms cancel because each row or column sum of the coefficient kernel is zero. Replicas, when needed, share \(A\) but use independent \(B\)'s; the \(b\)-variable names then include their replica label.

Expand a moment of \(k\) factors from (7)–(8), normalized by \(n^{k/2}\). In a term, each factor is assigned its own \(s\)-variable, even if two such variables may later take equal values. A factor \(U_j\) has \(j\) rows, which form a matching among its named endpoint variables. A factor \(U_1\) has one row with bounded weight \({\bf1}_W(s)-\theta_n\). A moment term with any \(a,b\) variable used once vanishes by centering and independence. For a fixed remaining identification diagram with \(v\) distinct endpoint variables among the two parts, its expectation per assignment is bounded in absolute value by \(O_k(n^{-v/2})\): every centered Bernoulli variable of multiplicity at least two has absolute moment at most a constant times its inclusion probability. There are finitely many identification diagrams for fixed factor degrees. One can first enumerate ordered matchings and later divide by \(j!\); this changes none of the bounds.

Let \(M\) be the integer equation matrix of the diagram, with \(v+k\) columns. For any integer matrix with \(d\) columns, the number of solutions over a finite abelian group \(G\) is at most \(\prod_\ell n_\ell^{d-r_\ell}\), where the product is over primes, \(n_\ell\) is the order of the \(\ell\)-primary part of \(G\), and \(r_\ell\) is the rank modulo \(\ell\). This follows from Smith normal form: on the \(\ell\)-part, each diagonal invariant factor not divisible by \(\ell\) is a unit and fixes one full variable. Dropping distinctness constraints, output-block restrictions, or weights of magnitude at most one can only increase the upper bound on absolute contributions. The rank lemma gives \(r_\ell\ge(v+k)/2\) for all primes. Consequently each diagram is \(O(n^{k/2})\) before normalization. If any component mixes low and high factors, or is high-only but not a matched pair of equal endpoint supports, the rank is at least \((v+k)/2+1/2\) for every prime. Its normalized contribution is \(O(n^{-1/2})\).

Thus in the limit all higher factors are paired with a factor of the same degree, and in the same replica. Each pair consists of the same square-free monomial of \(\xi,\eta\); the matchings may differ only as allowed by the actual group, and their multiplicities are kept in the square coefficient. Low factors are free to have their own diagrams, but no component connects them to high factors. This proves the mixed moment factorization: the normalized higher moments are the Wick moments of independent Gaussians, and mixed moments factor from those of all the normalized linear statistics, up to \(o(1)\). Here is a counting justification for this last step. For each choice of formal high-factor pairs, first sum all identical-monomial terms for the pair independently of the remaining factors, multiplying the exact pair variance sums and the exact low-factor moment sum. If endpoint restrictions between the resulting components are omitted, the additionally counted terms contain a nonpaired high-only or mixed component and are bounded by the strict-rank estimate just proved. In the relaxed product, an endpoint shared by groups is assigned a product of centered moments rather than one moment. A nonvanishing product is still bounded by a constant times one inclusion probability per distinct endpoint, which is the only bound required by that estimate. Terms with endpoint supports disjoint across formal pairs are counted by exactly their own pairs, even if their actual sum labels are equal. Centering still eliminates any low singleton not attached to a high component. Hence omitting the restrictions changes normalized sums by \(o(1)\); this does not replace signed low weights by unsigned weights in the main term. The same diagram bound gives bounded moments of every fixed even order, including for the linear statistics alone.

It remains to calculate each variance. For a given \(j\)-set \(D\) of \(a\)'s and a \(j\)-set of \(b\)'s, an admissible translate \(s\) is unique modulo the translation stabilizer \(T_D=\{h:D+h=D\}\). In (7) its multiplicity is the number of elements of \(W\) in that coset. For \(j\ge3\), all but \(o(\binom n j)\) sets \(D\) have trivial stabilizer. Indeed stabilization by a nonzero element of order \(e\ge2\) requires \(e\mid j\) and that \(D\) be a union of \(j/e\) of its cosets. The union bound over at most \(n\) elements is \(O_j(n^{1+j/e})=o(n^j)\) for each admissible \(e\). The stabilizer size always divides \(j\). Thus the sum of squared monomial coefficients is \(|W|\binom n j+o(n^{j+1})\). For \(j=2\), a nontrivial stabilizer has order two. For each nonzero \(h\) with \(2h=0\) there are \(n/2\) two-element sets of difference \(h\); the extra contribution to the squared coefficients for each such set is \(|W\cap(W+h)|\), by counting ordered pairs of distinct elements of \(W\) in the same stabilizer coset. Therefore that squared sum is exactly
\[
  |W|\binom n2+\frac n2\sum_{\substack{h\ne0\\2h=0}}|W\cap(W+h)|.
\]
Orthogonality of distinct square-free monomials gives
\[
 \frac{\operatorname{Var}(U_j)}n\longrightarrow
       \frac{\lambda^j}{j!}\big(\theta+\beta\,{\bf1}_{j=2}\big),
                          \qquad j\ge2,
\tag{9}
\]
since each monomial has variance \([p(1-p)q(1-q)]^j\).

## 4. Transfer to fixed sizes, without changing the fluctuations

We use the exact covariance and linear limit of the preceding forward [covariance theorem](https://github.com/mxym/math/blob/6b257661fd929d340eeaacdd1e3f2e1ca932c829/research/euclidean-tensor-geometry/theoretical-cryptography/fixed-size-sum-covariance.md). Its covariance argument applies also to any fixed tests of at most exponential growth: in the proof using the probability generating functions, take the fixed Cauchy radius larger than the exponential growth bases (and larger than their product for a diagonal term). The sum of absolute coefficient errors with these weights has the same vanishing bound. In particular for fixed polynomial \(f,g\) their normalized fixed-size aggregates have covariance
\[
 \theta_n\operatorname{Cov}_{P_{\lambda_n}}(f,g)
   -\lambda_n\theta_n^2 (D_1f)_{\lambda_n}(D_1g)_{\lambda_n}
   +\beta_n\frac{\lambda_n^2}{2}(D_2f)_{\lambda_n}(D_2g)_{\lambda_n}+o(1).
\tag{10}
\]
The error is uniform when the two scaled widths range in fixed compact subintervals of \((0,\infty)\), as in the two-site argument. The same applies to a finite collection of polynomials with coefficients in a fixed compact set.

For nested uniform samples, the factorial count has an exact conditional scaling. If \(A',B'\) are independent uniform thinning of \(A,B\) to sizes \(w'\le w,\ t'\le t\), then
\[
 \mathbb E[(C'_x)_j\mid A,B]=
               \frac{(w')_j(t')_j}{(w)_j(t)_j}(C_x)_j .
\tag{11}
\]
At a fixed \(x\) distinct representations have distinct \(a\)'s and distinct \(b\)'s, which proves this formula by inclusion probabilities. It also holds after summing over \(W\) and subtracting the exact corresponding means.

Thus for a fixed polynomial \(f\), the two centered normalized aggregates in a nested coupling have \(L^2\) difference \(o(1)\) if their size ratios tend to one. To see this, write \(f\) in the factorial basis. The basis multipliers in (11) tend to one. The conditional expectation of the smaller centered aggregate differs from the larger centered aggregate by a vanishing \(L^2\) term because each fixed factorial aggregate has bounded variance by (10). The two variances themselves differ by \(o(1)\), also by (10) and continuity in the widths. The identity for the second moment of their difference proves the claim, uniformly in the close widths. If the width pairs are not ordered coordinatewise, compare both to the common coordinatewise maximum. A polynomial with coefficients tending to those of \(f\) has the same conclusion, again by bounded variances for each basis coefficient.

Generate the Bernoulli subsets of §3 by choosing their independent binomial cardinalities \(N_A,N_B\), and then using independent random permutations of the locations for nested subsets. Here \(N_A-w,N_B-t=O_{\mathbb P}(n^{1/4})\), so both are within \(o(\sqrt n)\) of their prescribed sizes with probability tending to one. When using several replicas, share the permutation and size for \(A\); use independent permutations and sizes for each \(B\). Applying (11) and (10) in a typical width window transfers any finite list of fixed polynomial normalized aggregates from the random sizes to the deterministic sizes with \(o_{\mathbb P}(1)\) error. This applies to (8) exactly, since its centering is \(\theta_n N_A N_B\).

For (7) we identify the polynomial first and control its conditional mean. At a fixed output site, the \(n\) products \(\xi_a\eta_{s-a}\) fall into four types indexed by the indicator pair \((i,j)\in\{0,1\}^2\), with values \(\gamma_{ij}=(i-p)(j-q)\). Conditional on \(N_A,N_B\), the polynomial generating the elementary symmetric functions of these products is \(P_n(z)R_n(z)^{C_s}\), where
\[
 P_n(z)=(1+z\gamma_{10})^{N_A}(1+z\gamma_{01})^{N_B}
                             (1+z\gamma_{00})^{n-N_A-N_B},\qquad
 R_n(z)=\frac{(1+z\gamma_{11})(1+z\gamma_{00})}
                  {(1+z\gamma_{10})(1+z\gamma_{01})}.
\tag{12}
\]
This follows by counting the four types, whose cardinalities are \(C_s,\ N_A-C_s,\ N_B-C_s,\ n-N_A-N_B+C_s\). As \(N_A/w,N_B/t\to1\), \(P_n(z)\to e^{-\lambda z}\) and \(R_n(z)\to1+z\) uniformly on a fixed small disc. For \(P_n\) use \( -N_A q-N_B p+npq\to-\lambda\) and the vanishing sum of the quadratic terms in its logarithm. For each fixed \(j\), the coefficient \([z^j]P_n(z)R_n(z)^c\) is a polynomial in \(c\) of degree at most \(j\), since \(R_n(0)=1\). Its coefficients therefore tend to those of the corresponding monic-up-to-\(1/j!\) Poisson–Charlier polynomial
\[
                 Q_j(c)=[z^j] e^{-\lambda z}(1+z)^c .
\tag{13}
\]
This coefficient convergence is seen by applying the disc convergence at \(c=0,\ldots,j\) and interpolating, or by formal expansions. Equation (7) is exactly the sum of that elementary symmetric coefficient over sites in \(W\).

The conditional mean of \(U_j\) is \(|W|\binom n j M_j(N_A;p)M_j(N_B;q)\), where
\[
            M_j(N;p)=\sum_{i=0}^j\binom ji(-p)^{j-i}(N)_i/(n)_i.
\]
Indeed this is the product of the two conditional expectations of the distinct membership factors. On the typical size range,
\[
    M_j(N_A;p)=(N_A/n-p)^j+O_j(p^j/N_A)
                  =O_{\mathbb P}(n^{-j/2-1/2}),\qquad j\ge2,
\]
and likewise for \(N_B\). The first estimate uses the finite-order expansion \((N_A)_i/(n)_i=(N_A/n)^i(1+O_j(1/N_A))\); the second uses the binomial fluctuations and \(j\ge2\). Hence the conditional mean of \(U_j\) is \(O_{\mathbb P}(1)\), negligible after division by \(\sqrt n\). By (12), after this centering the conditional polynomial aggregate is asymptotically the aggregate of \(Q_j\). The transfer via (11) now applies to all the high modes as well. The argument uses no unquantified approximation of the fixed-size event by Bernoulli sampling.

## 5. The joint limit and the conditional statement for polynomials

For the linear statistics in fixed size, the preceding theorem gives conditional characteristic functions \(\exp(-u^2V_n(A)/2)+o_{L^1}(1)\). In its notation \(V_n=\lambda_n(m_n\theta_n(1-\theta_n)+X_W(A))\); this equals (3) exactly by Parseval. For independent \(B\) replicas the conditional characteristic functions multiply, so along any subsequence with the convergent weight lists their joint limit is a vector of independent standard normals multiplied by the **same** \(\sqrt V\). The law of \(V\) is the one in (5). Its finite exponential moment at a positive argument follows from the summable weights and from the exponential moments of a squared normal or an exponential near zero. In particular the joint linear limit has a moment generating function in a neighborhood of zero and is moment-determinate.

By the coupling in §4, the Bernoulli linear modes have this same joint weak limit. The bounded even moments established in §3 give convergence of their mixed moments to those of the limit (use an even moment of order higher than the desired product for uniform integrability). The moment factorization from §3 and (9) therefore gives joint convergence for every finite list of Bernoulli higher and linear modes, with the higher modes independent of all the limiting linear ones. For completeness, the bounds give tightness; every subsequential limit has exactly the factored moments, and the product of the Gaussian higher law and the linear mixture is moment-determinate because its moment generating function exists near zero. Thus the joint law is identified. The transfer in §4 gives this convergence for fixed-size modes \(\{T_{n,Q_j}:j\ge2\}\) and \(T_{n,\mathrm{id}}\), also across all replicas of interest. The higher modes are mutually independent across distinct degrees and replica indices.

To turn this into the conditional assertion, write \(H_n\) for any fixed finite vector of the higher modes, \(L_n=T_{n,\mathrm{id}}\), and
\[
 K_n=\mathbb E[e^{i u\cdot H_n+i vL_n}\mid A],\qquad
 J_n=\mathbb E[e^{ivL_n}\mid A].
\]
Let \(c=\exp(-u^{\mathsf T}\Gamma_H u/2)\), with \(\Gamma_H\) the high-mode limit covariance. Use two conditionally independent replicas. In the expansion of \(\mathbb E|K_n-cJ_n|^2\), the expectations of the three types are joint characteristic functions of the two replicas. Along a subsequence with limiting weight lists they converge respectively to
\(c^2 \phi,\ c\phi,\ \phi\), where \(\phi=\mathbb E e^{iv(L^{(1)}-L^{(2)})}\) for the common-scale linear mixture. Hence \(\mathbb E|K_n-cJ_n|^2\to0\). Every subsequence has a further one with limiting weight lists, because the total weights are bounded and sorted. This proves the \(L^2\) factorization on the original sequence without requiring convergence of these lists. The linear conditional approximation also holds in \(L^2\) since both sides are bounded. This proves the desired characteristic function claim for polynomial tests. In this argument the common linear environment is not incorrectly replaced by independent mixing variables across the replicas.

## 6. Completion in the Poisson basis

From the generating function in (13) and \(\mathbb E(1+z)^P=e^{\lambda z}\), one obtains
\[
      \mathbb E[Q_i(P)Q_j(P)]= {\bf1}_{i=j}\lambda^j/j!,\qquad
      \mathbb E[f(P)Q_j(P)]=\lambda^j D_j f/j!.
\tag{14}
\]
For the first identity multiply the two generating functions and take expectation to get \(e^{\lambda zy}\). For the second use the Poisson shift identity \(\mathbb E[f(P)(P)_k]=\lambda^k\mathbb E f(P+k)\) and expand the coefficient of \(z^j\). These polynomials are complete in \(L^2(P)\): if \(g\) is orthogonal to all polynomials, then \(\mathbb E[g(P)z^P]\) is entire by Cauchy–Schwarz, all derivatives at \(z=1\) vanish, and hence every \(g(k)\) vanishes. In particular \(Q_0=1,\ Q_1(c)=c-\lambda\), and removing the constant and linear terms removes exactly the zeroth and first modes.

For a fixed test of at most exponential growth use polynomial approximants in \(L^2(P)\), taking the partial sums in (14) so that for degrees at least one they have precisely the same \(D_1 f\) as \(f\). The variance bound (10), with its weighted-Cauchy extension, makes the normalized aggregate difference arbitrarily small in \(L^2\): its limiting variance is bounded by \((1+\beta)\mathbb E|f(P)-f_{\rm poly}(P)|^2\), using (14) for the second-difference term and discarding the negative first-difference term. For each fixed approximant, continuity in \(\lambda_n\to\lambda\) applies by uniform Poisson exponential moments on compact mean ranges. Thus approximating first at a fixed degree and then sending that degree to infinity proves the replica limits and the conditional characteristic function conclusion for the stated tests. The high variance forms from (9) sum to exactly (2) by (14).

The conditional Gaussian limit for the high modes against bounded continuous tests follows, for instance, from the two-replica weak limits for those modes alone: for a bounded continuous test, the square of its conditional expectation error has an unconditional expansion in one- and two-replica expectations, which converge by independent joint Gaussian limits. Equation (5) follows from (4) and the linear spectral limit. If any limiting weight is positive then \(V\) has positive variance, and its Gaussian scale mixture cannot be a Gaussian of the same variance, by strict Jensen for its characteristic function; adding an independent Gaussian does not change this non-Gaussian conclusion in a direction with nonzero \(u\cdot d\). Finally \(\operatorname{Var}{\bf1}_{\rm odd}(P)=(1-e^{-4\lambda})/4\), \(D_1{\bf1}_{\rm odd}=e^{-2\lambda}\), and \(D_2{\bf1}_{\rm odd}=-2e^{-2\lambda}\), giving (6).

## 7. Prior models and limitations

[Kawachi](https://doi.org/10.34385/proc.65.C01-7) derives concentration from correlations for independently Bernoulli-sampled sparse polynomials. [Mesnard–Tillich–Vasseur, Appendix B](https://eprint.iacr.asia/2025/2218.pdf) give exact fixed-support parity variances and use a Gaussian approximation; [Bitzer et al., Model 2](https://opencryptology.org/2025/2259/versions/20260428T172000Z.pdf) study a conditioned independent hypergeometric model. [Jeong–Miller](https://arxiv.org/abs/2309.01801v3) prove image-size and local multiplicity results for linear forms of a Bernoulli subset of an integer interval. These are distinct from a conditional central limit law for the actual two-subset convolution with fixed cardinalities on finite groups. The preceding covariance note establishes the second moments and the spectral linear law used here. The new step is the incidence rank equality and its use to control all orders of the higher modes, including replicas, rather than to assume a Gaussian weight law from its variance.

The theorem is a central-window statement. It is not a large-deviation estimate, law for an arbitrary deterministic frozen subset, distributional independence of all output sites, or a statement about a concrete scheme. Sampling with replacement changes nonlinear central limits in this scaling. For example for \(W=G_n\) and bounded \(f\), the preceding note's independent displacement theorem and (4) show that replacing only \(B\) by \(t\) independent draws, and centering by that model's own mean, adds the independent term \(aD_2 f\,(\mathcal P-b^2/2)\) to the normal limit, with \(\mathcal P\sim\operatorname{Poisson}(b^2/2)\).

The accompanying finite verifier checks small incidence diagrams over several finite fields, the exact weighted stabilizer variance count, factorial thinning, and the Poisson–Charlier orthogonality identities. These checks do not substitute for the all-rank argument.
