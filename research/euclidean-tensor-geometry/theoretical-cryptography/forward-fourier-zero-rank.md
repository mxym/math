# Fourier-zero rank and exact comparison of forward convolutions

Fix a prime \(p\). A supplied **forward law** on \(V=\mathbb F_p^d\) is the law of a specified shift plus \(\sum_i B_i X_i\), where all matrices and all rational local probability tables of the independent \(X_i\) are input. Local tables are explicit. This note compares two such given laws; it does not fit a hidden model, recover unknown inputs or study an implementation.

There is a sharp distinction between one-coordinate and two-coordinate local sources for **exact** equality:

1. If every supplied pushforward has rank at most one, equality is in deterministic bit-polynomial time even with Fourier zeros. More generally, when the non-subspace Fourier masks depend jointly on a rank-\(s\) linear projection, the algorithm takes \(p^s\operatorname{poly}(\text{input size})\). A precise, computable \(s\), with period and linear-mask reductions, is given below.
2. For a **fixed** rational two-coordinate table, allowing this table at arbitrary supplied linear maps gives a dichotomy for every prime. If its nonzero Fourier mask is a subspace, equality is in P. Otherwise equality is coNP-complete, even when every factor uses that same table. An explicit strictly positive hard table can be chosen arbitrarily close to uniform. The two compared laws can be \(P\) and its additional averaging along one specified line.
3. Exact computation of \(\sum_x P(x)^2\) is already \(\#P\)-hard with only one-coordinate blocks, all using one fixed strictly positive law with **no Fourier zeros**. This is a separate task from equality. The reduction uses one exact collision value and polynomial-time arithmetic.

## 1. Fourier representation and a computable rank

Use \(\chi_a(x)=\exp(2\pi i(a\cdot x)/p)\). With \(L_i=B_i^{\mathsf T}\) and shift \(b\), the supplied law satisfies
\[
 \widehat P(a)=\chi_a(b)\prod_i \widehat{\mu_i}(L_i a).             \tag{1}
\]
Fourier inversion makes equality of laws equivalent to equality of these products for all \(a\). Because \(p\) is fixed, each evaluation is exact bit-polynomial in the supplied table and matrix lengths: evaluate in the fixed cyclotomic field \(\mathbb Q(\zeta_p)\), adding the input rationals and multiplying a polynomial number of fixed-degree algebraic numbers. For example, taking a common denominator for each table first costs at most the sum of its input denominator bit lengths; products add these bit lengths up to a fixed-degree growth term. Thus a differing character is an NP witness for inequality. This bound does not require any promise about zeros.

For one supplied law, restrict each mask \(S_i=\{y:\widehat{\mu_i}(y)\ne0\}\) to \(W_i=\operatorname{im} L_i\). This reachable mask contains zero. A mask that is a linear subspace of \(W_i\) imposes a linear condition \(L_i a\in S_i\); intersect these to get a subspace \(H_P\subset V\). The other masks are called irregular. For each irregular mask put
\[
 T_i=\{z\in W_i:S_i+z=S_i\}.
\]
This is an additive subgroup, hence a linear subspace over the prime field. It is computable by comparing translations in the explicit table, and is the largest subgroup through which the mask can be quotiented: the indicator of \(S_i\) is a function of \(y+T_i\), and factoring it through any linear quotient implies that the kernel of that quotient lies in \(T_i\). This quotient is only for zero/nonzero information; it need not preserve the nonzero Fourier *values*. Apply the same construction to the other law \(Q\).

Set
\[
 R:V\longrightarrow\bigoplus_{i\ {\rm irregular\ in\ }P{\rm\ or\ }Q} W_i/T_i,
 \qquad a\longmapsto (L_i a+T_i)_i,
 \quad s=\operatorname{rank}R.                                  \tag{2}
\]
A small optional reduction is to replace \(s\) by the maximum of the ranks of \(R|_{H_P}\) and \(R|_{H_Q}\): only values in \(R(H_P)\cup R(H_Q)\) need to be processed, at most \(2p^s\) at this smaller rank. The ranks and witnesses in the image are computed by ordinary elimination. Subspace recognition for each mask can be done by comparing its cardinality with the cardinality of its linear span.

For a value \(z\) enumerated in (2), the fiber \(F_z=R^{-1}(z)\) is affine. Every irregular mask has constant indicator on this fiber on its own side. Thus the supported character set for \(P\) on this fiber is either empty or \(F_z\cap H_P\); similarly for \(Q\). Test equality of these two affine spaces by elimination. If different, the forward laws differ. If both empty, skip. Otherwise the common supported affine space has a parametrization \(a=a_0+Eu\) with \(u\) ranging freely in some \(\mathbb F_p^h\).

On such a nonempty common space all individual factors are nonzero. To compare the products exactly, apply the [integral prefix-span compression](integral-prefix-span.md) to \(u\) written one base-field digit per step. The local machine for \(L_i a\) starts at \(L_i a_0\) and adds the supplied appropriate column of \(L_iE\) times the next digit. It has no more states than the length of its local table. Two extra machines, of at most \(p\) states each, handle the two shift characters. At the terminal stage the local output labels are the supplied nonzero Fourier values, using inverses for the second law. States not reachable on this affine space may be assigned arbitrary nonzero labels, since they do not affect any tested word. The labels lie in the abelian multiplicative group of the fixed cyclotomic field. The integral prefix lemma supplies polynomially many actual digits to test and includes torsion; direct evaluation using (1) avoids expanding any algebraic number to an exponential power. In brief, it retains actual prefixes generating the same additive integer lattice of concatenated one-hot states. A rational basis alone is insufficient, but subsequent proper integer-lattice enlargements each divide a saturation index by at least two, and a Hadamard bound limits their number. Taking all fibers gives the claimed deterministic bound.

For a rational probability table on \(\mathbb F_p\), one nontrivial Fourier zero implies uniformity: an input coefficient polynomial of degree at most \(p-1\) vanishing at a primitive \(p\)-th root must be a scalar multiple of \(1+X+\cdots+X^{p-1}\). Hence its Fourier mask is either the full line or \(\{0\}\), and both are subspaces. The same holds for the reachable mask of any rank-one map: on its image line the Fourier table is that of a rational one-coordinate marginal. Thus rank at most one is an \(s=0\) case. The same algorithm works for sources of arbitrary explicitly tabulated rank if their reachable masks are all subspaces, not just for uniform directions.

## 2. Exact fixed-table dichotomy

### 2.1 An explicit hard table and a short graph reduction

Take a fixed rational constant \(0<\alpha<1/p\) and the probability table
\[
 \mu(x,y)=p^{-2}\Big[1+\alpha p\,\mathbf 1_{\{x=0\}}
                               (p\mathbf1_{\{y=0\}}-1)\Big].
                                                                    \tag{3}
\]
This sums to one and is positive at every point. Its Fourier values are
\[
 \widehat\mu(u,v)=
 \begin{cases}
  1,&(u,v)=(0,0),\\
  0,&u\ne0,\ v=0,\\
  \alpha,&v\ne0 .
 \end{cases}                                                      \tag{4}
\]
Indeed the contribution of the perturbation follows by summing all character pairs with \(v\ne0\); the inverse sum is \(p\,\mathbf 1_{\{x=0\}}(p\mathbf 1_{\{y=0\}}-1)\). The total variation from the uniform two-coordinate table is \(\alpha(p-1)/p\), with the sole positive difference at \((0,0)\). Thus \(\alpha\) can be fixed arbitrarily small in all reductions.

Use dual variables \(a=(h,x_1,\ldots,x_n)\) and let \(Q\) be \(P\) further convolved with the uniform law on the first primal coordinate line. Then
\[
         \widehat Q(a)=\mathbf1_{\{h=0\}}\widehat P(a).
\]
Consequently \(P\ne Q\) exactly when some character with \(h\ne0\) survives every zero mask of \(P\). All Fourier masks are invariant under nonzero scalar multiplication of the entire character in the constructions, so it is enough to use the slice \(h=1\).

**Odd primes.** Given a simple graph, add one block with map \(L_e(a)=(h,x_i-x_j)\) for each edge \(e=ij\). These maps each have rank two. By (4), on \(h=1\) a Fourier value survives exactly when the vertex labels form a proper \(p\)-coloring. Proper \(p\)-coloring is NP-complete for fixed \(p\ge3\), since adjoining a clique of size \(p-3\) adjacent to every original vertex converts 3-colorability to \(p\)-colorability. This proves hardness of inequality.

**The binary prime.** Reduce from monotone not-all-equal constraints of arity three. For a triple \(i,j,k\) of distinct variables use
\[
                   L(a)=(h+x_i+x_j,\ x_j+x_k).
\]
On \(h=1\), this is \((1,0)\), the unique forbidden nonzero pair in (4), exactly when \(x_i=x_j=x_k\). Otherwise the factor is nonzero. Both rows are independent. If repetitions are allowed in the source convention, a not-all-equal triple with two distinct variables \(u,v\) is \(x_u\ne x_v\) and uses the rank-two map \((h,x_u+x_v)\); an all-equal repeated variable makes the entire instance unsatisfiable and can instead be sent to a fixed no-surviving-character instance. For example the two maps \((h,x)\) and \((h,x+h)\) together kill every character with \(h=1\). The transposes of all these dual maps are actual supplied primal maps for the same probability table (3); there are no signed weights masquerading as probability laws.

For this particular table the uniform factor is itself a rank-one pushforward of (3): its Fourier argument is \(h(1,0)\). These are polynomial many-one reductions to inequality, and the witness upper bound from §1 gives coNP-completeness of equality. No hardness assertion about approximate equality at a prescribed distance is implied.

### 2.2 Every irregular two-coordinate table is hard

Let \(\mu\) be any fixed rational table on \(\mathbb F_p^2\) and \(S\) its Fourier nonzero mask. Galois conjugation \(\zeta_p\mapsto\zeta_p^\lambda\) shows that \(S\) is a union of zero and nonzero parts of projective lines. If \(S\) is a subspace, apply §1. Otherwise it contains \(k\) supported projective lines, with \(2\le k\le p\); in particular a forbidden line is available. Taking a fixed nonzero \(v_0\) on a forbidden line, one additional pushforward of the **same** table at dual argument \(h v_0\) produces precisely the extra uniform line averaging above. This uses only the zero/nonzero pattern of \(\mu\), not the values at surviving frequencies. In characteristic two the irregular case has exactly one forbidden line and the previous binary proof applies after an invertible change of the two local coordinates.

For \(p\ge3\), choose a direction \(v\neq0\) to serve as the affine line at infinity and \(u\) independent of \(v\). If \(k<p\), choose \(v\) on a forbidden line; if \(k=p\), choose \(v\) on a supported line. Then
\[
        A=\{z\in\mathbb F_p:u+zv\in S\}
\]
has \(2\le |A|\le p-1\), since \(u+zv\) represents each projective line other than that of \(v\) once. A factor with dual map \(h u+(c h+d\ell)v\) enforces \(c+d\ell\in A\) on \(h=1\), where \(\ell\) is a homogeneous linear form in the remaining coordinates and \(d\ne0\). This map has rank two whenever \(\ell\) is not identically zero.

**Two-symbol restriction lemma.** The intersection of suitable affine inverse images of \(A\) is exactly \(\{0,1\}\). In fact, for each \(t\notin\{0,1\}\) there are distinct \(x,y\in A\) such that \((1-t)x+ty\notin A\). If not, every map \(F_x:y\mapsto (1-t)x+ty\) sends \(A\) onto itself by injectivity. For two distinct \(x,x'\in A\), the permutation \(F_xF_{x'}^{-1}\) is translation by \((1-t)(x-x')\ne0\). As \(p\) is prime, that would force the nonempty \(A\) to be all of \(\mathbb F_p\), a contradiction. Therefore the inverse image of \(A\) by \(z\mapsto x+(y-x)z\) can retain 0 and 1 and remove \(t\). Use one such map per \(t\); this is a constant-size dictionary at fixed \(p\).

Now take an instance of monotone 1-in-3 satisfiability. On the \(h=1\) slice first restrict every variable to \(\{0,1\}\) using the lemma. For a clause write \(\ell=x_i+x_j+x_k\). Enforce both \(\ell\in\{0,1\}\) and \(\ell-1\in\{0,1\}\), using the same lemma for the two arguments. Since \(p\ge3\), their intersection is exactly \(\ell=1\). For Boolean variables this is precisely one true variable, even at \(p=3\), when the value 3 reduces to zero, not one. Repeated variables may be retained as repeated summands. If a clause has \(\ell\) identically zero (three copies of one variable at \(p=3\)), the source instance is unsatisfiable and can be sent to a fixed inconsistent instance, for example forcing one fresh Boolean variable both to 0 and to 1. The singleton constraints in that example use shifted Boolean masks just as the clause above. Apart from the final rank-one averaging factor, every map used here can thus have rank two.

A character in the \(h=1\) slice survives all factors precisely for source satisfying assignments. Scaling covers every other \(h\ne0\) slice. Hardness of monotone 1-in-3 satisfiability and the character-witness bound complete the fixed-table dichotomy. It also applies to any fixed finite dictionary of rational two-coordinate tables: all masks subspace give the first case, and a single irregular table already gives the second.

## 3. Exact collision is harder even with no zeros

Use the fixed one-coordinate law \(\nu=\tfrac12 U_{\mathbb F_p}+\tfrac12\delta_0\). Its Fourier values are 1 at zero and \(1/2\) elsewhere; all probabilities and all Fourier values are strictly positive. For any supplied list of homogeneous scalar linear forms \(\ell_1,\ldots,\ell_m\) on the dual ambient space, take \(r\) independent copies of the corresponding \(\nu\)-pushforward for each form. Let \(w(a)\) be the number of forms that are nonzero on \(a\). Parseval gives
\[
      p^d\sum_x P(x)^2
          =\sum_{a\in\mathbb F_p^d} 2^{-2r w(a)}
          =\sum_{w} N_w B^{-w}, \qquad B=2^{2r},                 \tag{5}
\]
where \(N_w=\#\{a:w(a)=w\}\). Choose \(r=d\lceil\log_2p\rceil+1\), so \(N_w<B\). For any known upper bound \(M\) on the weights, multiplying the exactly supplied value in (5) by \(B^M\) gives an integer whose residue modulo \(B\) is exactly \(N_M\). There is no rounding or numerical approximation. All input repetitions and arithmetic bit lengths are polynomial.

For \(p\ge3\), take \(x_i-x_j\) for each edge of a graph and \(M=m\), its edge count. The extracted coefficient is the number of proper \(p\)-colorings. The same clique join used above gives the fixed-\(p\) count from the 3-coloring count up to the known factor \(p! / 3!\), since each available ordered palette for the clique leaves exactly three colors for the original graph. For \(p=2\), use three forms \(x_i+x_j,x_j+x_k,x_k+x_i\) for every not-all-equal triple. Each satisfied triple contributes exactly two nonzero forms, and each unsatisfied triple contributes none. Take \(M=2\) times the number of triples. The extracted coefficient is exactly the number of satisfying assignments. The statement remains true for repeated variables, since zero forms may be discarded and the bound retained. This proves the claimed \(\#P\)-hardness via a single exact collision evaluation, with no zero-bearing factors. It does not contradict the deterministic equality algorithm.

## Related results and verification

* [Schaefer (1978)](https://doi.org/10.1145/800133.804350) and [Creignou and Hermann (1996)](https://doi.org/10.1006/inco.1996.0016) supply the decision complexity of monotone not-all-equal and 1-in-3, and the counting complexity of the non-affine not-all-equal relation. [Garey, Johnson and Stockmeyer (1976)](https://doi.org/10.1016/0304-3975(76)90059-1) and [Linial (1986)](https://doi.org/10.1137/0607036) supply the graph-coloring antecedents.
* [Barthe, Jacomme and Kremer](https://doi.org/10.1145/3373718.3394746) study equivalence of more general finite-field probabilistic programs, including polynomial computations and conditioning. Their setting should not be conflated with independent fixed small linear forward factors. [Jaeger, Vertigan and Welsh (1990), *On the computational complexity of the Jones and Tutte polynomials*](https://doi.org/10.1017/S0305004100068936) give classical graph-polynomial hardness. The graph-cut enumerator in (5) is a familiar Potts/Tutte quantity; the point of (5) here is the one-call exact reduction inside the same probability representation, including the binary hypergraph case, and its distinction from the tractable equality decision.
* The companion checks use small exact prime-field Fourier tables, independent explicit primal convolutions, support-rank examples, graph and not-all-equal instances, and exact no-carry coefficient extraction. They are sanity checks, not a substitute for the reductions.
