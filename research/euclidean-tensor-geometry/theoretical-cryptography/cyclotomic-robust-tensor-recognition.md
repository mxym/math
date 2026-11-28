# Robust tensor coordinates and all Euclidean symmetries of cyclotomic trace lattices

## 1. Results and input conventions

For \(m=2^a\prod_{i=1}^r p_i^{e_i}\) with distinct odd primes \(p_i\), write
\[
 b=2^{\max(0,a-1)}\prod_i p_i^{e_i-1},\qquad d=\phi(m)=b\prod_i(p_i-1).
\]
Use the full ring \(\mathcal O_m=\mathbb Z[\zeta_m]\) with the positive-definite canonical trace inner product \(\operatorname{Tr}(x\overline y)\), counting both complex conjugates. A shortest **direction** is the pair \(\{v,-v\}\) on a shortest line. One representative is supplied per direction in the metric input, with arbitrary orientations. All matrix entries below are normalized by the common squared length \(d\), so the true diagonal is 1. The rank \(d\) is supplied for the error guarantee.

**Theorem.**
1. The full group of Euclidean lattice automorphisms is
\[
                \left(C_2\times\prod_i \mathfrak S_{p_i}\right)^b
                        \rtimes\mathfrak S_b ,
 \tag{1}
\]
where the outer permutations move the \(b\) isomorphic orthogonal blocks. This group concerns the Euclidean additive lattice; most of its elements need not preserve field multiplication.
2. Given the supplied shortest-direction Gram table with arbitrary additive entrywise error at most \(1/(100d)\) after normalization, one can deterministically reconstruct its true tensor coordinate labels and all inner-product signs (up to the symmetries in (1)), in polynomial bit time. For \(r\ge1\), the block labels and missing tuples are still recoverable if at most one entire direction per block has been deleted before supplying the data. For a missing direction no representative orientation is prescribed. The tolerance is sufficient, not asserted optimal.
3. Even the **exact unlabelled absolute spectrum in one row** of the complete shortest-direction table, including that direction itself, determines all \(p_i\) and \(b\), and hence the normalized conductor, by a factorization-free polynomial algorithm. Multiplicative collisions among the correlations need not be absent.

Here the shortest-direction table is given, not obtained by finding shortest vectors of a black-box lattice, and the noisy reconstruction uses the stated promise. It gives no general lattice-isomorphism algorithm from arbitrary basis input and no inference from protocol samples.

## 2. The standard shortest frame and its metric

The prime-power trace computation gives an orthogonal decomposition into \(b\) identical blocks, each similar to \(\bigotimes_i A_{p_i-1}^{*}\). For completeness, in \(\mathbb Q(\zeta_{p^e})\) group the basis as \(\zeta_{p^e}^{u}(\zeta_{p^e}^{p^{e-1}})^v\) for \(0\le u<p^{e-1}\), \(0\le v<p-1\). Across different \(u\)'s the trace of the corresponding root ratio vanishes. Within the block its Gram is \(p^e(I-J/p)\); this follows immediately from the three values of the Ramanujan sum at a difference divisible by \(p^e\), by \(p^{e-1}\) but not by \(p^e\), or by neither. The two-power factor is a scaled orthogonal lattice. For relatively prime prime powers, the product bases are integral since their roots generate \(\zeta_m\) by Bezout and the ranks multiply, and traces of pure products factor. These observations give the decomposition claimed above, including the empty tensor for \(r=0\).

Each local reference frame is the regular simplex \(\{P_p e_v:0\le v<p\}\), where \(P_p=I-J/p\) projects onto the coordinate-sum-zero subspace. Its frame Gram is \((P_p)_{vv'}\), so the ratio of the off-diagonal inner product to squared norm is \(-1/(p-1)\). The full reference frame, before arbitrary signs, has one root in each occupied tuple of each block. Thus two different blocks are orthogonal, and a same-block normalized inner product is
\[
              G(u,v)=\prod_{i:u_i\ne v_i}\frac{-1}{p_i-1}.
 \tag{2}
\]

These are precisely the shortest directions. For any nonzero algebraic integer \(z\), the arithmetic-geometric mean gives
\[
               \operatorname{Tr}(z\overline z)
                  \ \ge\ d\,|\operatorname{N}(z)|^{2/d}
                  \ \ge\ d .
\]
Equality forces all conjugates to have modulus one, hence \(z\) is a root of unity by Kronecker's argument: the monic polynomials of all positive powers have bounded integer coefficients and bounded degrees, so two powers coincide. Roots of unity in this field are precisely the powers of \(\zeta_m\) up to sign. Indeed if a root of order \(j\) lies in the field, the compositum has conductor \(\operatorname{lcm}(m,j)\) and the same degree. In the ratio of the two totients, an increase of an existing prime exponent gives a factor at least 2, and introducing a new prime gives a factor at least 2 unless it is a single factor 2 introduced at odd \(m\). Conversely the possible sign is present. Therefore the number of directions is \(b\prod_i p_i\), at most \(d^2\) because \(p\le(p-1)^2\) for \(p\ge3\). Each frame spans its whole integral block, since choosing any \(p-1\) simplex vectors gives an integral basis in each factor and their products give the tensor basis.

## 3. Detecting Hamming adjacency without resolving collisions

Let \(C(u,v)=|G(u,v)|\). The connected components of the nonorthogonality graph are precisely the orthogonal blocks: every within-block entry is nonzero by (2), and outside the block all are zero. Each nonzero absolute entry is at least \(1/\prod_i(p_i-1)=b/d\ge1/d\).

Within one block, for distinct \(u,v\) compare the products \(C(u,z)C(z,v)\) over third vertices. There is a universal gap:
* If \(u,v\) differ in just one coordinate, every third vertex \(z\) incurs an additional factor at most \(1/2\) in \(C(u,z)C(z,v)/C(u,v)\). Changing the distinguished coordinate to a third value costs \(1/(p_i-1)\); changing any already equal coordinate costs \(1/(p_j-1)^2\). At least one such cost is unavoidable since \(z\) is neither endpoint.
* If \(u,v\) differ in \(k\ge2\) coordinates, choose \(z\) by taking a nonempty proper subset of their changes. Then \(C(u,z)C(z,v)=C(u,v)\). There are \(2^k-2\ge2\) distinct such witnesses.

This converts even the **weighted** multiplicative correlation table into the ordinary mixed-alphabet Hamming graph: join the pair exactly when every third-vertex ratio is less than \(3/4\). An empty list of third vertices satisfies this test. Coincident subset-products of the weights do not affect it.

With the announced additive error, the block decomposition is still found exactly by thresholding absolute entries at \(1/(2d)\), since all genuine nonzero entries are at least \(1/d\). Inside a block each positive absolute entry has relative error at most \(1/100\); the ratio for a true edge is bounded above by \((1.01)^2/(2\cdot0.99)<3/4\), and a witness ratio for a nonedge is at least \((0.99)^2/1.01>3/4\). All comparisons can be made with rational cross products, not logarithms. If there is at most one missing vertex per block, at least one witness survives for every nonedge. Thus even the deleted case gives the exact induced Hamming adjacency among the supplied vertices.

## 4. Reconstructing the labels and classifying the automorphisms

For a complete block choose a base vertex \(o\). Its neighbors form disjoint cliques of sizes \(p_i-1\), one clique per coordinate varied at \(o\). Set its coordinates to zero and use each clique to name the other symbols of that coordinate. Given any vertex \(x\) and a neighbor \(v\) in the \(i\)-th clique, the graph distance difference
\[
                          d_H(x,v)-d_H(x,o)
\]
is \(-1\) exactly when \(x_i=v_i\ne0\), \(+1\) when \(x_i=0\), and \(0\) otherwise. Thus the distances to the base and neighbors label every vertex. This is an explicit mixed-alphabet Hamming reconstruction, with only block choice, alphabet numbering, and permutations of equally sized axes left ambiguous. For the cyclotomic factors the odd primes are distinct.

For clarity, if one vertex is missing in a block with \(r\ge2\), one can use a maximum-degree base vertex. Some base vertex is at distance at least 2 from the missing vertex, so maximum degree is the full degree, and every maximum-degree base has all its neighbors still present. Distances among the remaining vertices are unchanged. For a pair differing in \(k\ge2\) coordinates, changing those coordinates in a fixed order and in its reverse yields two internally disjoint geodesics, so at least one avoids the deleted vertex. Edges themselves still have distance one. Therefore the same labeling applies and any unused tuple is the missing one. Such a block is not complete because the neighbors of an intact base from distinct axes are not adjacent. For a one-axis block with \(r=1\) the graph is complete even after deletion, but the odd alphabet size distinguishes the cases: if the observed size is even add one, and if odd there is no deletion. The case \(r=0\) consists of isolated singleton blocks and in our reconstruction claim only the full table is required.

Within every labeled block recover the signs relative to the base: compare the signs of the known formula (2) and of the observed entries to \(o\). Noise is too small to change any of these signs. Fixing the base orientation gives all other orientations, and the signs of all pairs then agree with the full reference metric. This reconstructs the exact normalized Gram from the promised noisy input. In the deleted case an absent vector may be assigned either representative of its predicted line. Cubic time in the number of stored rows suffices for the ratio scan; graph distances and integer/rational arithmetic are polynomial as well.

For the group assertion, an isometry taking the lattice to itself must permute the shortest directions and preserve the exact graph. Hamming reconstruction or the standard graph product automorphism theorem forces its permutation within a block to arise from exactly the product of the \(\mathfrak S_{p_i}\)'s, and the orthogonal blocks may also be permuted. Conversely all these permutations are realized by Euclidean integral maps: the local simplex permutations act by coordinate permutations before projection, and the full tensor and direct-sum actions preserve the generating frame and lattice. Composing an isometry with the inverse of these maps, it fixes every shortest direction. Write its signs as \(\epsilon_v\) on the reference vectors. Every same-block inner product is nonzero, so preserving them implies \(\epsilon_u\epsilon_v=1\) for each such pair. There is just one free overall sign per block. Spanning proves that these possibilities account for the whole group (1), including the signed permutation group in the two-power case.

## 5. An exact one-row signature without tensor labels

Suppose a complete absolute row of the normalized shortest-direction table is given as an unordered multiset. Count the nonzero entries \(L_0\). By (2) this is \(\prod_i p_i\), so the number of blocks is the total row length divided by \(L_0\). For convenience write \(q_i=p_i-1\), and let \(n(t)\) be the multiplicity of the reciprocal value \(1/t\) for \(t\ge1\), finding the exact integer reciprocals from the rational data. For each subset \(S\) of changed coordinates, \(t=\prod_{i\in S}q_i\), and the number of label tuples differing from the fixed row precisely on \(S\) is also \(t\). Consequently
\[
                  \sum_t\frac{n(t)}t\,[t]
                        =\prod_i(1+[q_i]) ,
 \tag{3}
\]
where the formal basis is indexed by the positive integers with \([a][b]=[ab]\). All normalized coefficients on the left are nonnegative integers. A correlation collision is allowed: for example alphabets \(3,7,13\) have \(2\cdot6=12\), and the coefficient of \([12]\) on the right is 2.

Recover a factor by taking the least occurring index \(q>1\); it must be one of the remaining \(q_i\), since any product of two or more larger-than-one factors exceeds the least factor. Cancel \(1+[q]\) recursively in ascending index: if the current coefficients are \(f(t)\), the remaining coefficients are
\[
             g(t)= f(t)-1_{\{q\mid t\}}g(t/q).
\]
The support of \(g\) lies within the old support because all product coefficients are nonnegative. Thus sorted sparse tables suffice, even if some factors collide or repeat. Repeat until only \([1]\) remains. This only uses multiplication, ordering and exact divisibility by recovered small integers. It also works vacuously for the empty odd-prime tensor. Neither factoring the conductor nor factoring a discriminant is used. Equivalently the full ordered-pair absolute spectrum with the diagonals can be divided by the number of directions (all rows have the same multiset) before applying the method.

The recovered odd primes, together with \(b\), reconstruct the normalized conductor: \(e_i=1+v_{p_i}(b)\); the dyadic exponent is 0 if \(b\) is odd (the convention dropping a single 2) and \(1+v_2(b)\) otherwise. These exponents are obtained by repeated division by known integers. This is an arithmetic fingerprint of the supplied metric information. The mere statement that dimension and discriminant determine a cyclotomic conductor, if the discriminant is factored, is also immediate from the usual cyclotomic discriminant formula and is not asserted as a new observation.

## 6. Prior scope and checks

[Beck–Hoşten, §2](https://arxiv.org/abs/math/0508136) give cyclotomic root polytopes and their prime-power and tensor structure. [Chien–Waldron–Flynn, §6](https://doi.org/10.1016/j.laa.2015.02.021) give the trace/Ramanujan frame projection; the root-generating frame itself is standard. [Bailey–Cameron–Praeger–Schneider, Theorem 3.4 and its discussion](https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/23555/Bailey_2021_Geometry_of_diagonal_groups_TAMS_AAM.pdf?sequence=1) give the Cartesian recognition and symmetry of mixed-alphabet Hamming graphs. The point here is their metric-independent extraction from the multiplicatively weighted correlation table with quantitative separation, the consequence for all additive Euclidean isometries, and the separate collision-tolerant one-row signature. This is not a new Cartesian graph factorization theorem.

Run the companion standard-library Python 3 checker for generated exact Ramanujan Grams, signed permuted noisy inputs and deleted directions, and a genuine subset-product collision in the one-row signature. It uses rational arithmetic for every comparison.
