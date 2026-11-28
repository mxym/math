# Critical-face rank laws for tensor-direction matrices

Can a linearly dependent collection of prescribed forward directions be replaced by independent small blocks without changing its critical rank law? For fixed subspaces over a fixed finite field, the answer is yes at **every capacity face with fixed integer offsets**. The replacement uses the transitive partial order of the face, not just the visible off-diagonal blocks. The diagonal contributions have the usual iid finite-field corank laws; the interaction is a matrix whose dimensions do not grow with the input size.

Throughout, the map is a fully specified forward pushforward of a uniform source. There is no unknown input parameter to estimate. The conclusion is a rank and forward-distribution law for the ensemble below, not a security or computational conclusion for an encryption scheme.

## 1. Statement

Fix \(F=\mathbb F_q\), a finite label set \(I\), and nonzero subspaces \(U_e\le W\) spanning a fixed \(F\)-space \(W\). Put \(W_J=\sum_{e\in J}U_e\) and \(r(J)=\dim W_J\). Choose any basis \((u_{e,b})_b\) of each \(U_e\). For each \(n\), let
\[
 M_n:\bigoplus_{e\in I}F^{m_e}\longrightarrow W\otimes F^n,\qquad
 (x_e)_e\longmapsto\sum_{e,b}u_{e,b}\otimes G_{e,b}x_e,
\]
where all \(G_{e,b}\) are independent and uniform \(n\times m_e\) matrices over \(F\). Equivalently the columns of each group are uniform on \(U_e\otimes F^n\), independently. Assume \(m_e/n\to\gamma_e>0\) and
\[
        \gamma(I)=r(I),\qquad \gamma(J)\le r(J)\quad(J\subset I).
\]
Write \(\mathcal T=\{J:\gamma(J)=r(J)\}\). Group two labels together precisely when their membership in every \(J\in\mathcal T\) agrees. There is a canonical partial order \(P\) on the groups: \(i\preceq j\) means every tight set that contains group \(j\) also contains group \(i\). The tight sets are the unions of groups in the order ideals of \(P\).

For any linear extension, let \(E_j\) denote the \(j\)-th group and \(I_j=\bigcup_{i\le j}E_i\). With \(I_0=\varnothing\), set \(r_j=r(I_j)-r(I_{j-1})\). This number is \(\sum_{e\in E_j}\gamma_e\), so is independent of the extension. Assume each offset
\[
                \ell_j=\sum_{e\in E_j}m_e-nr_j
\]
is eventually a fixed integer. Write \(D_\ell\) for the limiting **right nullity** of a uniform \(N\times(N+\ell)\) matrix over \(F\), for \(N\to\infty\), so its support is \(d\ge\max(0,\ell)\).

**Theorem.** Sample independent \(d_j\sim D_{\ell_j}\) and let \(a_j=d_j-\ell_j\). Given these sizes, form the finite random matrix
\[
             L:\bigoplus_j F^{d_j}\longrightarrow\bigoplus_i F^{a_i}.
\]
Its blocks \(L_{ij}\) are independent uniform matrices on strict comparable pairs \(i\prec j\), and zero otherwise. Then
\[
 \dim\operatorname{coker}M_n\ \Longrightarrow\ \dim\operatorname{coker}L,
 \qquad
 \dim\ker M_n\ \Longrightarrow\ \dim\ker L.                         \tag{1}
\]
Both convergences are in total variation on the integers. In particular, if \(X\) is uniform on the domain, given \(M_n\) its forward law has total variation distance \(1-q^{-\dim\operatorname{coker}M_n}\) from uniform on the entire target; the same function of \(\dim\operatorname{coker}L\) gives the limiting distribution of that distance.

The claim holds for fixed \(q,W,I,\gamma\) and finite offsets. It does not assert uniformity in a growing number of groups, growing fields or offsets, or a lifting law over a nonfield ring.

## 2. The deterministic face and the visible spill

Submodularity of \(r\) and additivity of \(\gamma\) make \(\mathcal T\) closed under union and intersection. Its smallest member containing a given label is the predecessor set of that label in the membership preorder. Taking unions of those smallest members shows that the tight sets are exactly the order ideals on the quotient poset. A maximal chain in \(\mathcal T\) adds one group at a time and lists a linear extension. This is the standard tight-set description of a submodular base face.

In \(W_{I_j}/W_{I_{j-1}}\), the projected subspaces \(\widetilde U_e\) for \(e\in E_j\) are individually nonzero and their positive loads are strictly balanced: a tight proper subset would give a tight set strictly between \(I_{j-1}\) and \(I_j\); zero projected rank for a label contradicts its positive load. Select bases of the projected groups and choose lifts in the actual \(U_e\)'s. Complete these to bases of each \(U_e\) with vectors in \(W_{I_{j-1}}\). From the projected lists choose a quotient basis for each \(j\); its selected lifts span a complement \(W'_j\). Then \(W_{I_j}=\bigoplus_{i\le j}W'_i\) and
\[
          V_j:=\sum_{e\in E_j}U_e=W'_j\oplus R_j,\qquad
          R_j:=V_j\cap W_{I_{j-1}}.                                 \tag{2}
\]
The block of columns for \(j\) consists of a diagonal map \(D_j\) into \(W'_j\otimes F^n\) and spill \(B_j\) into \(R_j\otimes F^n\). A visible edge \(i\to j\) means \(\pi_i R_j\ne0\), where \(\pi_i\) projects onto \(W'_i\). For any union \(J\) of whole groups, \(W_J\) contains all \(W'_j\) included in the union, so \(J\) is tight exactly when \(W_J\) is their direct sum. By (2), that holds exactly when \(J\) contains every visible predecessor of each of its groups. Thus the transitive closure of the visible edges is \(P\). The individual visible edges may depend on the chosen splitting.

We will use a basis averaging fact. For a fixed projected layer, the convex hull of the grouped incidence counts of its vector-list bases is precisely the base polytope of the projected rank function with the nonnegative constraints. Indeed a linear objective giving all directions in a group the same weight is maximized by greedy rank growth in group-weight order, giving the support function on both sides. The strict proper-subset inequalities and positive coordinates put the layer load in a convex combination with **positive weight on every** projected vector-list basis: subtract a sufficiently small multiple of any one basis, renormalize within the polytope, and then average these combinations. Choosing such bases independently in each layer makes a distribution on *active bases* of any prefix: each is the union of the actual lifts of the chosen local quotient bases. The expected grouped counts are \(\gamma_e\) and every possible such choice has positive probability.

## 3. Prefix coker geometry

For a prefix, let \(A\) be its random matrix, \(C=\operatorname{coker} A\), and \(C_i\) the image of \(W'_i\otimes F^n\) in \(C\). We prove a statement that holds simultaneously for all supplied subspaces \(R\le W_{I_j}\), with probability \(1-o(1)\):
\[
             \operatorname{im}(R\otimes F^n\longrightarrow C)
                        =\sum_{i:\,\pi_i R\ne0}C_i.                 \tag{3}
\]

For a fixed \(t\), an independent ordered tuple of \(t\) left-kernel forms of \(A\) defines the evaluation map \(Z:W_{I_j}\otimes F^t\to(F^n)^*\). Denote its kernel by \(S\) and let \(A_e=\{z:U_e\otimes z\subseteq S\}\), where \(U_e\otimes z\subseteq S\) means inclusion of all pure tensors \(u\otimes z\) for \(u\in U_e\). The expected number of such tuples of any given \(S\) is at most
\[
                 q^{n(r(I_j)t-\dim S)-\sum_{e\in I_j}m_e(t-\dim A_e)}.       \tag{4}
\]
There are at most \(q^{n(r(I_j)t-\dim S)}\) evaluation maps killing \(S\). A map with kernel exactly \(S\) imposes \(t-\dim A_e\) independent conditions on each column of group \(e\); this follows by transposition of the restriction to \(U_e\otimes F^n\). Thus (4) counts even without the tuple independence restriction.

For any active basis of the prefix, the direct sum of its lines tensored with their \(A_e\)'s is inside \(S\). Averaging over active bases gives \(\dim S\ge\sum_e\gamma_e\dim A_e\). If equality holds all those active-basis tensor sums equal \(S\). Fix an active basis, and make one exchange in a projected layer, replacing a basis vector \(w\) of that layer by a listed vector \(v\) whose projected coordinate on \(w\) is nonzero. Equality of the two tensor-sum dimensions forces their spaces \(A_{e(w)},A_{e(v)}\) to have equal dimensions. Since \(v\otimes A_{e(v)}\subseteq S\), the coordinate on \(w\) of the full old active basis gives \(A_{e(v)}\subseteq A_{e(w)}\) (lower-layer components of \(v\) do not affect that coordinate). They are equal. In a fixed projected layer the graph of these exchanges together with links within each label is connected: otherwise the groups partition into disjoint nonempty sets whose projected spans are a direct sum, contradicting strict balance and total equality. Hence \(A_e=A_i'\) within each group \(E_i\), and, with the fixed splitting of (2),
\[
                              S=\bigoplus_{i\le j}W'_i\otimes A_i'.          \tag{5}
\]
Here one uses the particular active basis defining the complements. For fixed \(t\) there are finitely many \(S\)-types, and every type not of form (5) has strictly negative leading exponent in (4), hence is exponentially unlikely to occur.

The cokernel dimension is tight: the rank of the prefix is at least the sum of the ranks of its diagonal maps, by triangularity, and the individual diagonal nullities have the strictly balanced iid limiting law ([subspace result, §3](https://github.com/mxym/math/blob/055342b60a233c3c0381b943ee7d65522ce99e5a/research/euclidean-tensor-geometry/theoretical-cryptography/local-ring-tangent-cokernel-lifting.md)). For example, the rank inequality follows by selecting from each group columns giving a basis of its diagonal image; the selected columns are jointly independent by examining the highest occupied diagonal block. Thus one can bound the prefix cokernel dimensions and apply the fixed-\(t\) claim to a full left-kernel basis; remove the bound by tightness. There are only finitely many prefixes. Call a prefix good if its complete left tuple has (5), also allowing a zero-dimensional cokernel. Identifying \(F^t\) with \(C^*\), (5) says the annihilator of the image on the left of (3) is \(\bigcap_{i:\pi_i R\ne0}A_i'\), precisely the annihilator of its right side. This proves (3); it needs no independence of the images \(C_i\), which can intersect.

## 4. A uniform marked transition

Fix a good realization of the prefix before \(j\), of bounded cokernel dimension. Use its cokernel \(C\) and let
\[
             Y_j=\operatorname{im}(R_j\otimes F^n\longrightarrow C)
                         =\sum_{i\to j}C_i.
\]
Let \(d=\dim\ker D_j\) and \(G=\overline B_j|_{\ker D_j}\), with the bar denoting the quotient into \(C\). We need the joint law of \(d\) and \(\operatorname{im}G\), not just uniformity of an image of one fixed tuple.

For an independent \(t\)-tuple \(T\) of the diagonal domain, let \(T_e\) be its group component matrix. The strict-balance right-kernel moment proof in the linked §3 shows that the contribution from tuples with any \(\operatorname{rank}T_e<t\) in \(\mathbb E J_t(d)\) goes to zero, where \(J_t(d)=\prod_{b=0}^{t-1}(q^d-q^b)\), interpreted as zero for \(d<t\) and \(J_0=1\). For the remaining tuples all primitive \(G_{e,b}T_e\) have independent uniform \(F^t\)-rows. Conditioning on \(D_jT=0\) constrains these primitive rows by the projected direction sum alone. Via the full direction sum the kernel of that projected map has image exactly \(R_j\); this follows from (2) and that the primitive directions span \(V_j\). Thus the spills of the \(t\) tuple vectors are independently uniform in \(R_j\otimes F^n\), and in \(Y_j\) after quotient.

For \(Z'\le Y_j\) let \(e_{Z'}=\dim G^{-1}Z'\). Count the independent \(t\)-tuples in the diagonal kernel whose first \(s\le t\) vectors have image in \(Z'\). The count and its limiting mean are
\[
 \begin{split}
 q^{s(t-s)}J_s(e_{Z'})J_{t-s}(d-s)
          &\quad\text{(defined as zero when \(d<s\))},\\
 \mathbb E\!\left[q^{s(t-s)}J_s(e_{Z'})J_{t-s}(d-s)\right]
          &\longrightarrow q^{t\ell_j-s(\dim Y_j-\dim Z')}.                 \tag{6}
 \end{split}
\]
The convergence is uniform over good prefixes of bounded dimension: the full-type conditional calculation is exact for every prefix, and the other types are dominated by the same negligible unconditional diagonal contribution. Higher diagonal moments give uniform integrability. The candidate model \(d\sim D_{\ell_j}\) followed by a uniform map \(F^d\to Y_j\) gives the same moments.

For completeness, for each fixed \(s\), (6) determines all the \(J_u(d-s)\) moments of the measure with mass \(\mathbb E[J_s(e_{Z'})1_{\{d=k\}}]\) at \(k-s\), \(k\ge s\). The moments grow at most exponentially in \(u\). Its \(q\)-binomial transform admits the entire series with coefficient \(q^{u(u-1)/2}\mathbb E[J_u]/|GL_u(F)|\); on the positive real axis this follows by monotone summation of the finite binomial products, and elsewhere by absolute convergence. Evaluating at \(-q^{-h}\), \(h=0,1,\ldots\), the product \(\prod_{b<d-s}(1+zq^b)\) vanishes for \(d-s>h\) and has nonzero last coefficient at \(d-s=h\); the evaluations recover all masses recursively. Holding \(d\) fixed, the moments \(J_s(e_{Z'})\) give a finite triangular inversion for \(e_{Z'}\). In particular they identify \(\Pr(d=k,\operatorname{im}G\subseteq Z')\), which as \(Z'\) varies determines the joint image law by finite subspace-lattice inversion. With tightness and uniform integrability this identifies every subsequential limit and proves the uniform transition asserted above. This is the same marked-moment principle as the [two-layer theorem, §4](https://github.com/mxym/math/blob/75467043121e92b6c271c110fbb3413a4a2bb494/research/euclidean-tensor-geometry/theoretical-cryptography/finite-field-tensor-direction-rank-window.md), now conditional on the arbitrary marked prefix in (3).

We also need the **full** spill \(\overline B_j\) (without restricting to the diagonal kernel) to map onto \(Y_j\) with high probability. Its off-direction components span \(R_j\) by (2). Every nonzero linear functional on \(Y_j\) is nonzero on the image of at least one such direction tensored with \(F^n\). In that direction's group each column has an independent uniform scalar value under the functional, using the independence of primitive coefficient vectors. Consequently rank failure is at most \((q^{\dim Y_j}-1)q^{-\min_{e\in E_j}m_e}\), conditional on the fixed prefix. This argument is not conditioned on \(D_j\); we use the onto property together with (6) by discarding its vanishing exceptional probability.

## 5. Unrolling the finite process

Let \(H=\operatorname{im}G\le Y_j\). In the enlarged cokernel \(C'\), the old marked space \(C\) maps to \(C/H\), and all its marks \(C_i\) map by the same quotient. The new mark \(C_j'\), the image of \(W'_j\otimes F^n\), projects onto \(\operatorname{coker}D_j\) of dimension \(a_j=d-\ell_j\). Its intersection with the old mark space is \(\operatorname{im}\overline B_j/H=Y_j/H\) on the onto event. To verify these assertions, use
\[
      C'=(C\oplus(W'_j\otimes F^n))/\operatorname{im}(\overline B_j,D_j):
\]
a relation with zero new component comes from \(\ker D_j\); a vector of the old \(C\) is equivalent to a vector in the new mark precisely if it is in the image of \(\overline B_j\), modulo \(H\). Choosing a section inside the new mark gives
\[
       C'\cong(C/H)\oplus F^{a_j},\qquad
       C_j'=(Y_j/H)\oplus F^{a_j}.                                    \tag{7}
\]
The transition thus depends on the old marked configuration only through its isomorphism class, and uses an independent diagonal \(d_j\) and a uniform map with target \(Y_j\). This identifies the limiting process: restrict first to bounded dimensions, so only finitely many abstract marked configurations are possible; use the uniform convergence of (6) at each step, with bad prefixes and full-spill failures counted unconditionally. Finally let the dimension bound tend to infinity by tightness of all prefix dimensions. No prefix is sampled by conditioning on a future good event.

For an explicit comparison, let \(B_i^\circ=F^{a_i}\) be the new summand born at step \(i\). At any stage \(i\)'s mark is the image in the current quotient of the sum of birth spaces \(B_z^\circ\) with \(z\preceq i\). This follows by induction from (7) and the visible-edge rule: the sum of the marks of the direct visible predecessors already contains every strict ancestor's birth space image, and no other birth space is needed. In particular,
\[
                 Y_j=\operatorname{im}\left(\bigoplus_{i\prec j}B_i^\circ
                                             \longrightarrow C\right).
\]
A uniform map into \(Y_j\) is realized by first drawing a uniform map into this direct sum **before** quotienting: a surjective linear map sends uniform independent columns to uniform independent columns. Choose these prequotient matrices independently at every stage. They are exactly the independent blocks of \(L\); the final quotient is its cokernel. The domain-target excess for both \(M_n\) and \(L\) equals \(\sum_j\ell_j\), so the cokernel limit implies the kernel limit. Convergence of these integer laws is in TV by tightness and pointwise convergence on finite sets. The forward-distance formula is the elementary uniform-on-a-subspace formula.

A three-group example shows why direct edges alone give the wrong experiment. Take \(W=F^3\), under the order \(1,2,3\); group 1 has direction \(e_1\), group 2 has the two labeled lines \(e_2,e_2+e_1\), group 3 the lines \(e_3,e_3+e_2\). Choose loads \(1\) in group 1, and \(1/2\) on each line in the later two layers. Choose offsets \((-1,0,1)\). The visible edges can be just \(1\to2\to3\), but \(P\) also has \(1\prec3\). In the positive-probability diagonal outcome \(d=(0,0,1)\), the birth sizes are \((1,0,0)\). The correct conditional law has surjectivity probability \(1-1/q\); retaining only the visible edges would give zero. There is also an unconditional difference: one may couple the direct-edge and ancestor experiments in this chain so the rank with the extra \(1,3\) block cannot drop. In fact the direct matrix uses the column-2 map into row 1 and the column-3 map into row 2, so adding row 1 to column 3 cannot reduce the sum of their ranks, and it strictly increases it in the displayed outcome with nonzero new block.

## Sources, comparison and checks

* Fujishige, [A characterization of faces of the base polyhedron associated with a submodular system](https://www.jstage.jst.go.jp/article/jorsj/27/2/27_KJ00001202429/_article/-char/en), supplies the deterministic base-face/tight-lattice context. We do not claim that the tight partition or its partial order is new. The result here is the random rank law determined by it.
* Fulman and Goldstein, [Stein's method and the rank distribution of random matrices over finite fields](https://arxiv.org/abs/1211.0504), provide the iid rectangular rank law \(D_\ell\) (transpose for negative excess).
* Mészáros, [Universal constant order fluctuations for the cokernels of block lower triangular matrices](https://arxiv.org/abs/2411.11085) and [The rank evolution of block bidiagonal matrices over finite fields](https://arxiv.org/abs/2504.12275), analyze supplied random block structures. Here the large blocks can have correlated diagonal and spill coordinates, and both the finite replacement and its zero pattern are derived from subspace loads. We use no universality assertion for their random-entry models.
* The linked earlier line/two-layer note and strictly balanced subspace note provide the stated moment ingredients. The new steps are (3) for arbitrary prefixes of a face and the quotient-mark induction (7), including correlations/intersections between prefix images and transitive edges.

Run **verify_critical_face_rank_poset.py** with Python 3 and no external packages. It checks exact small face/visible-poset identities, left-annihilator equality types including tensor test dimension two, and finite quotient transition identities, as well as the transitive-edge fixture. Those checks illustrate individual identities; the asymptotic statement is proved above.
