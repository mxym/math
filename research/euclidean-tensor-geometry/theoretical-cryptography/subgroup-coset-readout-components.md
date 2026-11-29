# Independence of supplied coset readouts under positive subgroup weights

A set of separately supplied group constraints can be too large to sum over even when each constraint has a short description. For the positive model below there is nevertheless an exact polynomial-time test of which readouts split into independent blocks, even after other readouts are marginalized or conditioned on. The test uses subgroup indices, not the partition function. A two-copy argument also determines which individual activity monomials can first produce dependence.

All groups, subgroups, and weights describe a forward probability law. There are no observations from an external system, unknown parameters, or claims of any cryptographic algorithm or security consequence.

## 1. Readout and activity theorems

Let \(G\) be a finite group, not necessarily abelian. A label \(i\) specifies a subgroup \(K_i\le G\), and different labels may specify the same subgroup. Let \(E\) be the soft labels and \(M\) the readout labels, with disjoint names. Given \(\lambda_i>0\) for \(i\in E\), draw \(X\) from the law
\[
  \mu_\lambda(x)=\frac{1}{|G|Z_\lambda}
       \prod_{i\in E}\bigl(1+\lambda_i\,{\bf1}_{K_i}(x)\bigr).
  \tag{1}
\]
Here \(Z_\lambda\) is the normalizer relative to the uniform law. Define \(Y_j=XK_j\) in the set of left cosets. For a set of labels \(S\), write \(K_S=\bigcap_{i\in S}K_i\), with \(K_\varnothing=G\). A partition \(\{I_1,\ldots,I_s\}\) of a label list \(I\) is **index-additive** when
\[
                  [G:K_I]=\prod_{h=1}^s[G:K_{I_h}].
  \tag{2}
\]
There is a unique finest such partition. It can be found using \(O(|I|^2)\) subgroup-index queries and integer operations. We call its blocks the **index components**. Components of a list depend on which labels are included.

**Readout theorem.** Given disjoint lists \(E,M,C\) of soft, readout and conditioning labels, put \(H=K_C\); if nothing is conditioned on, \(H=G\). Form the index components of the list \(E\cup M\) **in \(H\)**, replacing each \(K_i\) by \(H\cap K_i\). Intersect these components with \(M\) and discard empty intersections. The resulting partition is the finest partition into mutually independent readout blocks, conditional on the vector \((Y_j)_{j\in C}\) in the usual sense of independence for **every** value of positive probability. It is already the finest at the single neutral value \(Y_j=K_j\) for all \(j\in C\). In particular, changing the strictly positive \(\lambda_i\) does not change the partition. A soft strength zero is handled by deleting that label. Any supplied initial hard subgroup can first replace \(G\), with all subgroups intersected with it.

In an invariant-factor presentation of a finite abelian \(G\), with subgroups given by generator lists or as kernels of supplied homomorphisms, this is deterministic bit-polynomial, even if \(|G|\) is exponentially large. It also gives a polynomial algorithm in an explicitly given group table. The statement is about testing the factorization, not computing \(Z_\lambda\) or each marginal probability.

**Activity theorem.** Take just two marked labels \(a,b\) in addition to \(E\). Let \(D_{ab}(\lambda)\) be the covariance of \({\bf1}\{Y_a=K_a\}\) and \({\bf1}\{Y_b=K_b\}\) in (1), multiplied by \(Z_\lambda^2\). This is a polynomial with nonnegative coefficients. The coefficient of \(\lambda_T^2\lambda_D\) for disjoint \(T,D\subseteq E\) is positive exactly when \(a,b\) belong to the same index component of \(D\cup\{a,b\}\) in \(K_T\), replacing each subgroup by its intersection with \(K_T\). Here \(\lambda_B=\prod_{i\in B}\lambda_i\). Thus the support test for a **specified coefficient** is polynomial without evaluating that coefficient.

For fixed \(c_i,\alpha_i>0\), set \(\lambda_i=c_i t^{\alpha_i}\) and let \(t\downarrow0\). If the two readouts are not independent, their neutral-event covariance is asymptotic to \(c\,t^\beta\) with a strictly positive \(c\), where
\[
 \beta=\min\left\{\sum_{i\in D}\alpha_i:\ 
        a,b\text{ are in the same index component of }D\cup\{a,b\}
        \text{ in }G\right\}.
  \tag{3}
\]
The leading term is a positive sum over exactly the minimizing squarefree monomials. If the set in (3) is empty the covariance vanishes identically and the full readouts are independent. We do not claim that the optimization in (3) or exact coefficient evaluation is bit-polynomial. When \(G\) is a finite-field vector space and all listed subgroups are hyperplanes, (3) minimizes the soft weight of a circuit of the associated column matroid containing \(a,b\), excluding the two marked labels from the cost.

## 2. The component and strictness mechanism

We record a cube fact, including its equality case, so the proof can be followed using ordinary FKG. A positive weight \(w(S)\) on subsets of a finite set \(I\) is log-supermodular if \(w(S)w(U)\le w(S\cup U)w(S\cap U)\). Put an edge between \(i,j\) in the graph of \(w\) if
\[
          w(R+i+j)w(R)>w(R+i)w(R+j)
  \tag{4}
\]
for some \(R\subseteq I\setminus\{i,j\}\). Across any cut with no edge, all corresponding mixed log differences vanish. To see the resulting factorization, sum the first differences of \(\log w\) while adding elements on one side: these differences are unchanged on adding any elements on the other side. Thus the weight separates across the cut, up to the constant \(w(\varnothing)\). Conversely such a product has no crossing edge. The components are therefore the finest factorization of \(w\), and multiplying by per-coordinate activities does not change them.

For completeness, increasing real functions \(f,g\) on the cube have strictly positive covariance under normalized \(w\) exactly when some component contains an essential coordinate of \(f\) and an essential coordinate of \(g\). An essential coordinate is one whose flip changes the function somewhere. If no component is shared, the two functions depend on independent component lists. For the other direction, in a conditioning of all coordinates but two endpoints of (4), the conditional binary covariance is nonnegative, and positive in the context in (4). The two coordinate means are increasing functions of the conditioned coordinates: fixing all but one conditioned coordinate and the two endpoints, conditional FKG compares the mean before and after flipping that coordinate. Association of their conditional means and the covariance decomposition therefore give strictly positive marginal covariance along each edge. More generally for increasing \(F_1,F_2\) and any binary coordinate \(B\), conditional FKG gives
\[
 \operatorname{Cov}(F_1,F_2)
 \ \ge \frac{\operatorname{Cov}(F_1,B)\operatorname{Cov}(F_2,B)}
                {\operatorname{Var}B}.
  \tag{5}
\]
Indeed \(E[F_\ell\mid B]\) is affine in \(B\), and the conditional covariance term is nonnegative. For an essential coordinate \(B\) of \(F\), compare \(F(1,Z)\) and \(F(0,Z)\) under \(Z\mid B=1\): by full support the first expectation is strictly larger. Moreover \(E[F(0,Z)\mid B=1]\ge E[F(0,Z)\mid B=0]\) by FKG applied to \(F(0,Z)\) and \(B\). This proves \(\operatorname{Cov}(F,B)>0\). Using (5) first along a graph path and then at its other endpoint proves the strictness criterion. These are the Boolean-cube component forms of familiar positive-dependence facts; see below for precise attribution.

For a group list, let
\[
                       w(S)=[G:K_S]^{-1}.
  \tag{6}
\]
It is positive and log-supermodular. In fact \(K_{S\cup U}=K_S\cap K_U\) and the set product \(K_SK_U\) is contained in \(K_{S\cap U}\); its size is \(|K_S||K_U|/|K_S\cap K_U|\) even for nonnormal subgroups. A cut \(A,B\) gives no edge in the graph exactly when it is index-additive. One direction follows by evaluating the factorization at \(A\cup B\). For the converse, consider the injective map
\[
      G/K_{A\cup B}\longrightarrow (G/K_A)\times(G/K_B),\qquad
      xK_{A\cup B}\longmapsto(xK_A,xK_B).
\]
Under the index equality it is bijective. Uniform \(x\) has independent cosets at this cut. Its membership tests for sublists of \(A,B\) are functions of the two respective cosets, so \(w(S)=w(S\cap A)w(S\cap B)\) for every \(S\subseteq A\cup B\). This proof applies to any number of blocks in (2), and proves the claimed uniqueness of the finest partition.

For the index-only algorithm, start with an empty list and add one label \(i\) at a time. An old component cannot split: any new factorization restricts to a factorization of \(w\) on the old list. A new component not containing \(i\) cannot combine two old components, since the weight on those old labels already factors and the new weight factors across this new component and its complement. Therefore all changes occur by merging old components with \(i\). For each old component \(B\), compare \([G:K_B]\,[G:K_{I\setminus B}]\) to \([G:K_I]\), where \(I\) is the enlarged list. Keep \(B\) separate if equal; otherwise merge it with \(i\). If equal it is separable by the cut result above; if not equal it cannot be a component on its own. This is \(O(|I|^2)\) comparisons and oracle calls. For abelian groups, intersections, kernels and subgroup indices are integer linear algebra on the ambient diagonal relation lattice and the supplied vectors. Hermite and Smith normal forms give bit-polynomial computation, without prime factorization or floating-point logarithms. One direct implementation uses dual generators: for each group character annihilator \(K_j^\perp\), \([G:K_S]=|\sum_{j\in S}K_j^\perp|\); find annihilators by solving the supplied generator congruences, and compute the order of their generated subgroup by a lattice index. For a multiplication table it suffices to count the intersection by scanning the group.

## 3. Why the block test survives hidden coordinates and conditioning

First use no conditioning. Under the uniform law on \(G\) the cosets of the component intersections are independent by (2). Every soft weight factor depends on one such coset, so reweighting by (1) keeps these cosets independent. The readout vector over a component is a function of its coset, giving the claimed split.

To prove finestness, attach a positive activity \(t_j\) to **every** readout \(j\in M\). Temporarily reweight (1) by \(\prod_{j\in M}(1+t_j{\bf1}_{K_j}(x))\). Expand the soft and new factors; introduce a binary open variable for each factor, with a selected factor allowed only if \(x\) lies in its subgroup. The marginal mass of the set of open factors \(S\) is proportional to \(w(S)\) times its activity product. Given \(x\), the open variables are independent, and an added readout variable is zero off its neutral readout value; at that value its chance of being open is \(t_j/(1+t_j)\). If any proposed partition of the **original** readout vector is independent, it remains independent after this per-readout reweighting, and the added open variables are independent across the proposed blocks. But two added variables in the same index component have strictly positive covariance by (4)–(6), regardless of the activities, a contradiction if a proposed cut separates them. It is essential to attach all markers for general multiblock partitions: pairwise no-tilt tests need not suffice. For example, two independent uniform bits and their sum are pairwise independent but form a single block.

Now condition on any realizable value \((x_0K_j)_{j\in C}\). Its fiber is \(x_0H\), with \(H=K_C\); write \(x=x_0 h\). The mark \(x_0hK_j\) in this fiber is a bijective relabeling of \(h(H\cap K_j)\). The set of \(h\) satisfying the \(i\)th soft constraint is either empty or a single left coset of \(H\cap K_i\): for one realizing \(h_i\), the coset is \(h_i(H\cap K_i)\). Hence each soft reweighting, even when translated or constant, remains a function of the same component coset in \(H\). The sufficient splitting argument still works at every value. At the neutral value represented by \(x_0=1\), all factors are again centered subgroup weights, so finestness follows from the same open-variable argument. The neutral value always has positive mass. This proves the equivalence for standard conditional independence rather than merely one implication at a selected value. It does not say the same finestness persists at each individual non-neutral value. For instance over \(\mathbb F_2\) on coordinates \(x,y,z\), take two equal-strength soft constraints \(x+y=0\) and \(x+y+z=0\). Conditional on \(z=1\), the two factors multiply to a constant in \(x,y\) so these two marks are independent; at \(z=0\) they are not.

## 4. Two copies give coefficient-by-coefficient support

For positive log-supermodular \(w\) and an increasing real statistic \(f\) on \(2^I\), set \(P_f(z)=\sum_{S}w(S)f(S)z_S\). A useful explicit refinement of the polynomial FKG calculation is this: the coefficient of \(z_T^2z_D\) in \(P_{fg}P_1-P_fP_g\) is positive exactly when an essential coordinate of the restriction of \(f\) to \([T,T\cup D]\) shares a component with an essential coordinate of the restriction of \(g\) to this interval. The component graph uses the restricted weight \(w(T+U)\) on \(U\subseteq D\). All coefficients are nonnegative.

Indeed, the pairs of indices contributing to that monomial have common intersection \(T\) and complementary differences \(U,D\setminus U\). Define
\[
 Q(U)\ \propto\ w(T+U)w\bigl(T+(D\setminus U)\bigr),
 \qquad U\subseteq D,
\]
with normalizer \(N\). The coefficient, by averaging the terms indexed by \(U\) and by its complement, is
\[
 \frac{N}{2}\operatorname{Cov}_{Q}\left(
    f(T+U)-f(T+(D\setminus U)),\
    g(T+U)-g(T+(D\setminus U))\right).
  \tag{7}
\]
Complement symmetry makes both means zero. The two differences are increasing. Their essential coordinate sets are exactly the corresponding restriction sets, since the two contributions when flipping one coordinate are nonnegative. The log-supermodular weight \(Q\) has the same graph as the restricted \(w\): each mixed log difference is the sum of two nonnegative ones, evaluated at opposite contexts. Thus ordinary FKG and the equality analysis of §2 give the asserted coefficient support. Björner's proof of polynomial FKG already establishes nonnegativity for each complement fiber; the present calculation retains and uses its strict support.

Apply (7) to the extended soft list with the two marked labels \(a,b\) and activities \(s_a,s_b\), with statistics \(f={\bf1}\{a\in S\}\), \(g={\bf1}\{b\in S\}\). For \(A\subseteq\{a,b\}\) let \(Z_A=\sum_{S\subseteq E}w(S\cup A)\lambda_S\). Expanding the two marked activities shows
\[
 P_{fg}P_1-P_fP_g=s_a s_b(Z_{\{a,b\}}Z_\varnothing-Z_{\{a\}}Z_{\{b\}})
                =s_a s_b D_{ab}(\lambda).
\]
Here \(Z_\varnothing=Z_\lambda\), by expanding (1). In (7) the disagreement coordinates are therefore \(D\cup\{a,b\}\) and the common coordinates are \(T\). The restricted weights, up to the constant \(w(T)\), are exactly the group weights in \(K_T\). The split of the two mark coordinates is given by their index components there. This proves the activity theorem including its coefficient-by-coefficient support.

If a mixed-power coefficient for disjoint \(T,D\) is positive, then \(a,b\) must also lie in the same component in the **full restriction** to \(T\cup D\cup\{a,b\}\) without contraction. Every edge from the contracted list comes from a context with all of \(T\) present in the full restriction, so the connecting path still exists. Thus the squarefree coefficient on \(T\cup D\) is also positive. For \(T\ne\varnothing\) and all \(\alpha_i>0\) its \(t\)-order is strictly smaller. Also \(Z_\lambda\to1\). Formula (3) and its strict leading constant follow. For hyperplanes the subgroup index is \(q^{\operatorname{rank}}\), so index components are exactly linear-matroid components. The standard common-circuit characterization of matroid components gives the final specialization in §1.

## 5. Relevance, and limits of the factor class

A concrete source of (1) is a supplied finite linear model on the residues of independent centered integer Gaussians, conditioned on any specified homogeneous system of constraints modulo \(p=2\) or \(3\). Proof: the residue law is positive, invariant under sign, and has all nontrivial character values positive by one-dimensional Poisson summation. For these two alphabets it therefore has a strictly larger mass at zero than at its single sign class of nonzero elements. Each coordinate law is a factor \(1+\lambda_i{\bf1}\{x_i=0\}\) up to normalization, even with different widths. Conditioning on the supplied system amounts to restricting the ambient group to the kernel. A list of supplied further linear maps gives coset readouts. The theorem decides their full block structure, including conditional independence after revealing other supplied maps, without evaluating the Gaussian masses. The theorem is not an independence test for arbitrary higher-modulus Gaussian tables, for negative or inconsistent soft interactions, or for an unknown system. Unlike [positive group weight factorization](positive-group-weight-factorization.md), the present readout can marginalize an arbitrary kernel and need not be a supplied coordinate product. Unlike [submodule shock convolution](submodule-shock-cone-identity.md), the factors in (1) weight one uniform variable; they are not convolution factors.

The group law need not be a direct product of the soft subgroups, and the algorithm does not compute a decomposition of the group itself. For example in the symmetric group on three points the two distinct transposition subgroups have indices \(3,3\), with intersection index \(6<9\); their two uniform coset readouts are already dependent without soft factors. In contrast the subgroups of orders 2 and 3 have indices \(3,2\) and joint index \(6=3\cdot2\), giving independent uniform cosets even though the order-2 subgroup is not normal.

**Sources and scope.** For the general Tutte/random-cluster expansion, see [Sokal, The multivariate Tutte polynomial (alias Potts model) for graphs and matroids](https://arxiv.org/abs/math/0503607); the field-linear spin formulation is explicit in [Ruozzi, *Beyond Log-Supermodularity: Lower Bounds and the Bethe Partition Function*, §2](https://auai.org/uai2013/prints/papers/21.pdf). [Liu, Tran and Yoshinaga, *G-Tutte Polynomials and Abelian Lie Group Arrangements*](https://doi.org/10.1093/imrn/rnz092) places related abelian subgroup intersection counts in a polynomial framework. The proof uses the established FKG inequality and the same complement-interval grouping as [Björner, *A q-analogue of the FKG inequality*, proof of Theorem 2.1, especially (2.3)–(2.5)](https://arxiv.org/abs/0906.1389): coefficientwise nonnegativity alone is not a new general inequality. The equality mechanism in §2 is consistent with [Fallat et al., *Total positivity in Markov structures*, Theorem 6.1](https://arxiv.org/abs/1510.01290) and is the Boolean-cube instance of the general FKG equality theorem of [Chan and Pak, Theorem 1.6](https://arxiv.org/abs/2607.06275). The concrete conclusions here are the index-only full-readout and conditional partition, its incremental algorithm, and the strict activity-coefficient and leading-order support predictions. They do not require estimating the partition function. Nothing is claimed in the non-log-supermodular random-cluster range \(q<1\).

**Replay.** Run `node verify-subgroup-coset-readout-components.js` (standard-library-free JavaScript). It checks the index algorithm against the conditional-odds graph, joint independence directly at every realizable conditioning value in the small groups, and monomial coefficients by exact polynomial multiplication. The seven groups include two nonabelian tables; a separate BigInt check verifies the general polynomial support criterion for positive log-supermodular cube weights.
