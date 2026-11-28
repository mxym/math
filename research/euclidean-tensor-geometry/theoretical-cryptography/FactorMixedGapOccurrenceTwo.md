# Occurrence-two mixed quadratic–cubic Boolean gaps

Even after quadratic monomials are allowed, the signed-gap decision can remain one-sided at occurrence two. The key is an exact dual basis for cubic factors under the quadratic Hadamard connector.

**Theorem.** Suppose a reduced Boolean ANF has only quadratic and cubic monomials, without a constant or singleton, and every variable occurs in at most two monomials. Its signed gap is nonnegative. It is zero exactly when the factor graph has a component consisting entirely of quadratic factors in an odd cycle. On all other inputs the gap is strictly positive, with a deterministic relative FPTAS in the explicit input length and \(1/\epsilon\). Repeated intersections between monomials are allowed. In particular this broadens the [pure cubic occurrence-two](FactorBooleanGapZeroFree.md) conclusion to arbitrarily placed quadratic terms, where the original incidence radius test can fail.

The same conclusion holds for any fixed upper arity, with factors of arity at least three treated as described in Section 3. A further explicit field test below allows some singleton terms, with known positive or negative sign and a relative estimate. None of these are assertions about occurrence two **with arbitrary** singletons, about occurrence three, or about unrestricted BQP.

## 1. Turn each original variable into an edge

Make a node for every monomial, of valence two or three, and put an edge between nodes for each variable shared by them. Edges are distinct even when they join the same two nodes. A variable that appears once ends in a boundary vector \(\mathbf{1}=(1,1)^{\mathsf T}\), representing summation over that free bit. An unused declared variable contributes a factor two. The ordinary (unnormalized) gap is exactly the contraction of this network, with the quadratic matrix and cubic tensor
\[
   K(x,y)=(-1)^{xy}
       =\begin{pmatrix}1&1\\1&-1\end{pmatrix}_{xy},
 \qquad
   T(x,y,z)=(-1)^{xyz}.
\]
Each index is summed once; no tensor normalization is hidden in this description.

Any component without a cubic node is a path of quadratic tensors with boundary vectors, or a closed cycle. Since \(K^2=2I\), a path has positive factor \(\mathbf1^{\mathsf T}K^\ell\mathbf1\); a cycle has factor \({\rm Tr}(K^\ell)\), positive at even length and zero at odd length. This includes the case of an isolated quadratic node as a path between its two free ends. Henceforth factor out these exact scalar contributions.

In a component with cubic nodes, maximal chains of quadratic nodes can be collapsed into \(I\) or \(K\) connectors, according to length parity, with a known positive power of two. At a chain that ends at the boundary, its vector becomes a positive power of two times \(\mathbf1\) or the pin vector \(e_0=(1,0)^{\mathsf T}\). Multiple edges and loops of the collapsed cubic-node graph are permitted and counted with their incidence multiplicities. There are three stubs at every cubic node, whether an internal edge, loop end, or boundary.

## 2. A rank-two expansion and the weighted Lee–Yang disk

Put \(u=\mathbf1\), \(v=e_1=(0,1)^{\mathsf T}\). The exact rank-two expansion of the cubic tensor is
\[
                    T=u^{\otimes3}-2v^{\otimes3}.
\]
Choose a latent selector bit at every cubic node, \(0\) for \(u\) and \(1\) for \(v\). In this basis the two connector matrices become
\[
          I\ \longmapsto\
                \begin{pmatrix}2&1\\1&1\end{pmatrix},
      \qquad
          K\ \longmapsto\
                \begin{pmatrix}2&0\\0&-1\end{pmatrix}.
           \tag{1}
\]
This follows by the four bilinear products of \(u,v\) with the connector. Every \(K\) edge therefore forces equality of its two selectors. Group the cubic nodes into components of the \(K\) edges; \(K\) loops do not change the groups but contribute weight. On a group with an \(e_0\) boundary the only allowed selector is zero. At a free \(\mathbf1\) boundary, the ratio of selector-one to selector-zero weight is \(1/2\).

For a group \(C\), let \(t_C\) be the number of cubic nodes, \(h_C\) the number of internal \(K\) edges, \(i_C\) the number of internal \(I\) edges, \(d_C\) its number of \(I\) edges to other groups, and \(b_C\) its number of free \(\mathbf1\) boundaries. Count edges and loops with multiplicity, each loop contributing two stubs in the stub count. On a group without a pin,
\[
                  3t_C=2h_C+2i_C+d_C+b_C .
\]
For an external \(I\) edge between selector bits \(a,b\), the matrix in (1) has the form \(2\,2^{-(a+b)/2}\,\beta^{|a-b|}\), where \(\beta=2^{-1/2}\). Pull out the factor two per edge and absorb the single-site factors into activities. Including the cubic-node weight \(-2\), the internal edge ratios, and the free boundaries, the resulting activity is
\[
       \lambda_C=(-1)^{t_C+h_C}2^{\,t_C-h_C-i_C-d_C/2-b_C}
                =(-1)^{t_C+h_C}2^{-(t_C+b_C)/2} .
           \tag{2}
\]
On a group pinned to zero set \(\lambda_C=0\). The baseline weight of selecting all groups zero is positive, and all factored scalars above are explicitly known. Therefore the remaining gap is that positive scale times
\[
      Z(1), \qquad
      Z(s)=\sum_{S\subseteq\{\text{groups}\}}
           \left(\prod_{C\in S}\lambda_C s^{t_C}\right)
                  \beta^{|\partial S|},
           \tag{3}
\]
where \(\partial S\) counts the external \(I\) edges cut by the set \(S\).

The ferromagnetic selector partition function in (3) has the Lee–Yang nonvanishing property whenever all complex vertex activities have modulus less than one. For this particular model one can see it directly: each edge has a two-incidence polynomial \(1+\beta z+\beta w+zw\), whose diagonal roots lie on the unit circle. By the [Grace–Walsh–Szegő disk theorem](https://annals.math.princeton.edu/2009/170-1/p14) it is nonzero in the open unit bidisk. For each vertex, contract all its incidence copies as in the [disk contraction lemma](FactorBooleanGapZeroFree.md); the unit disk is unchanged under these contractions. Isolated vertices contribute \(1+z\). This gives the stated multivariate property, including zero activities, without a graph-degree requirement.

Equation (2) implies \(|\lambda_C s^{t_C}|<1\) whenever \(|s|<\sqrt2\). Thus \(Z\) is zero-free throughout that disk. It is real and positive at \(s=1\) because \(Z(0)=1\) and the real segment never meets a zero. This proves exact positivity of all components containing cubics and hence the zero classification in the theorem.

## 3. Weighted interpolation keeps the coefficient work polynomial

After contraction a group may have high degree. Running an ordinary maximum-degree algorithm on the new graph would not prove the theorem. Instead the exponent \(t_C\) in (3) is the **size of the original cubic group**. With \(M\) cubic nodes the resulting polynomial has degree at most \(M\), and a Taylor approximation to \(\log Z(1)\) of order \(k=O(\log((M+1)/\epsilon))\) suffices by the root expansion in the disk of radius \(\sqrt2\).

As in the connected-support argument, form the formal multivariate logarithm in the group selection variables and use inclusion-exclusion on allowed supports. The contribution from a support \(S\) is zero if \(S\) is disconnected on the group graph, and every term involving all of \(S\) has order at least \(\sum_{C\in S}t_C\) after the substitution. The outside groups are assigned selector zero in a restricted partition function, so an external \(I\) edge to a group outside that support retains its cut weight, not its deletion. With this convention restricted partition functions still multiply across disconnected allowed sets: each outside neighbor induces a separate one-site factor and there is no interaction between disconnected allowed parts.

Enumerate every connected group support of total weight at most \(k\) by enumerating connected subsets of at most \(k\) cubic nodes in the **original collapsed connector graph** on cubic nodes, which has maximum degree at most three. If the chosen nodes form a union of whole \(K\) groups retain the induced support; otherwise discard it. Every required support appears, since its union is connected using \(K\) links within groups and \(I\) links between them. Depth-first tree walks give \(M\,3^{O(k)}\) enumeration, up to duplicates. For such a support compute its restricted polynomial by direct enumeration, then its truncated logarithm by formal division and integration; inclusion-exclusion takes only \(2^{O(k)}\) work per support.

All factors can be maintained exactly as dyadic rationals or in the fixed quadratic field \(\mathbb Q(\sqrt2)\). In fact on a selected free support the half-exponents from the activities and cut weights sum to an integer by the stub parity identity; either representation suffices. Numerical exponents in coefficients have polynomial bit length because at most \(k\) cubic nodes and their incident stubs enter at each low Taylor order. The analytic logarithm is \(O(M)\) in absolute value by the same root bound; exponentiating with polynomial bit work, then multiplying the exact known scalar, gives the relative FPTAS. Exact zero components are recognized beforehand.

The extension to higher but bounded arity replaces \(T=u^{\otimes3}-2v^{\otimes3}\) by the identical rank-two formula with the node's own arity \(r\ge3\). Equation (1) is unchanged. The stub count uses \(\sum_{j\in C}r_j\) instead of \(3t_C\), and the unpinned magnitude becomes \(2^{t_C-(\sum r_j+b_C)/2}\le2^{-t_C/2}\). The radius bound and zero criterion are therefore the same, while bounded upper arity keeps the precontraction degree constant for the enumeration.

## 4. A field condition that also admits singleton signs

A singleton ending an existing path gives the vector \(\zeta=(1,-1)^{\mathsf T}\) instead of \(\mathbf1\). A variable with only that singleton has zero gap by direct summation. In a component made of only quadratic and singleton nodes, the path/cycle factor is explicitly determined by matrix multiplication; some such factors can be negative or zero. In cubic-containing components, a collapsed \(\zeta\) boundary is either an even-path \(\zeta\) (ratio forcing selector one, with a negative multiplier) or an odd-path positive multiple of \(e_1\) (equal overlaps with \(u\) and \(v\), ratio one).

Treat these pins exactly. Conflicting zero and one pins on the same \(K\) group give zero. Otherwise include the weights of the fixed groups and their mutual \(I\) edges in an explicit nonzero real scalar. Each \(I\) edge from a free group to a pinned-zero group multiplies its activity by \(\beta\), and one to a pinned-one group by \(\beta^{-1}\), relative to its selector-zero baseline. Also include each free boundary ratio \(1/2\) or \(1\) as appropriate. Equivalently these effective activities are read directly by substituting the fixed bits in (1) and taking the ratio of the two remaining one-site weights after the cut interaction rescaling. This keeps the same partition form (3) on the free groups with the same size exponents. Its scalar's sign is determined by the fixed groups, scalar paths and pinned boundaries, without counting anything exponentially.

If the resulting activities satisfy \(\max_C|\lambda_C|^{1/t_C}\le1-\delta\) for some fixed \(\delta>0\), the same zero-free proof, weighted coefficient enumeration, and relative approximation apply and give the exact sign of the scalar. All conditions on activities are explicit powers of \(\sqrt2\). This statement makes no general tractability or positivity claim for singleton-containing inputs. For example \(x+y+xy\) has maximum occurrence two and negative gap; its singleton boundaries cannot be silently treated as \(\mathbf1\).

## Scope and verification

Occurrence-two monomial nets are instances of Boolean Holant. Related zero-free approximation frameworks include [Guo–Liao–Lu–Zhang](https://arxiv.org/abs/1807.09129) and [Bai–Cao–Wang](https://www.sciencedirect.com/science/article/pii/S0304397522001554). The tensor rank-two identity and the Lee–Yang stability step are elementary/standard ingredients. The integration here uses the two distinct connector matrices (1), exact grouping, and a weighted interpolation in the size of original cubic groups so that contractions do not introduce an exponential enumeration cost. The Taylor algorithm relies on the same method as [Patel–Regts](https://arxiv.org/abs/1607.01167). This is a sparse signed-gap result, not an equality or separation of classical and quantum complexity classes.

Run `python3 verify_factor_mixed_gap_occurrence_two.py` normally. The checks compare the direct truth-table signed gaps, independently collapsed tensor networks, and the grouped exact dyadic interpolation polynomials on small mixed supports, including odd quadratic cycles and selected singleton boundary cases.
