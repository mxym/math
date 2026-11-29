# Exact Bell syndrome uniformity is coNP-complete even under exponential near-uniformity

There is a uniform reduction from a graph with v≥1 vertices and e edges to N=12v+6e standard product-magic qubits partitioned into supplied pairs and d=3v independent commuting checks. Checks commute even within each pair. Let C_3(G) count proper labelled three-colourings, p_b be the syndrome law, and W=10v+4e. Then

    χ²(p || uniform) = C_3(G) 2^−W,
    max_b |2^d p_b−1| = C_3(G) 2^−(W/2).

A syndrome realizing the second equality is explicit. Every instance has maximum relative error at most 2^−(N/4), so all masses are positive and exponentially close to uniform. Nevertheless exact uniformity is coNP-complete, and the scaled exact chi-squared divergence 2^Nχ² is #P-complete under polynomial-time function reductions. Both hardness claims hold with check generator weight at most 36.

This concerns **verifying a structure**, not solving a normalized constant-gap decision. The rank deficit in the constructed family is linear in N, not one or bounded. The known polynomial [uniformity test at fixed logical deficit](FactorUniformityGapDeficit.md) does not apply.

## 1. Label variables and the no-X filter

Label a supplied pair by c=(x,z)∈F₂² and let its signed word be H(c)=(XX)^x(ZZ)^z. This is an exact group homomorphism in c, with H(00)=I, H(10)=XX, H(01)=ZZ, and H(11)=−YY. The two resource qubits are identical and have expectations ⟨X⟩=0, ⟨Y⟩=⟨Z⟩=1/√2. Thus the only forbidden label for a nonzero moment is f=(1,0), that is XX. Write the allowed palette as C={00,01,11}; the corresponding signed moments are 1,+1/2,−1/2.

At each vertex j take three binary latent variables: a tag t_j and a binary pair c_j representing a colour. Build a linear map from these 3v bits to the whole list of pair labels, as follows.

* Two guard pairs at j have labels (c_(j,0),t_j),(c_(j,1),t_j). If t_j=0, nonzero moment forces both colour bits zero; if t_j=1 these pairs are always allowed.
* Arbitrarily order the vertices cyclically, and put one pair (t_j,t_next(j)) at each j, with the one-vertex cycle allowed. No X on the cycle means each t_j=1 implies the next tag is 1. Therefore all tags agree. These implications do not have to be enforced by a dense linear generator.
* For each vertex use one triple of pair labels built from c_j and t_j as described below. For each edge ij use another triple built from c_i+c_j+f t_i and t_i, using either fixed endpoint i. When all tags are 1, the first label of the vertex triple must lie in C, and the first label of the edge triple is in C exactly when the two colours differ.

For the triple construction choose an invertible order-three binary map A which permutes the three nonzero elements of F₂². For c and tag t use labels

    c, A c+(A+I) f t, A² c+(A²+I) f t.

On the t=1 branch these are successive applications of c ↦ f+A(c+f), an affine cycle of C fixing f. Thus an admissible triple contains one label of each kind I,Z,Y, with total Pauli weight four on physical qubits and total moment −1/4. On the t=0 branch the labels are still valid homogeneous linear forms in the original bits, so the origin maps to the identity word.

Take the Pauli checks to be the images of the 3v standard coordinate vectors of the latent-bit space, with local signs as in H. This is a list of independent commuting checks. It is independent because both components of each colour guard give the corresponding colour bit and tag, so the linear map is injective. All images commute and multiply homomorphically, since each pair word does and pairs are disjoint. The number of pairs is 2v+v+3(v+e)=6v+3e. A check corresponding to a colour bit touches at most 1+3+3Δ pairs, with Δ the maximum graph degree (its guard, its vertex triple, incident edge triples). A tag check touches at most 2+2+2+3Δ pairs (two guards, incoming/outgoing on the cycle, two affine vertex terms, and incident edge triples). Hence check generator weight is at most 12+6Δ, in particular at most 36 at Δ≤4.

## 2. Exact global moments and an aligned syndrome

Expand the syndrome probabilities as the binary Fourier series in the check-group labels:

    2^d p_b = sum_u (−1)^(b·u) ⟨H(full_label(u))⟩.

A nonidentity coefficient is nonzero iff no pair carries f. The tags then all agree. If all are zero, the guards force the entire vector zero. If all are one, the vertex and edge constraints require exactly a proper labelled three-colouring. There is exactly one such word for each colouring; no further hidden assignments are chosen.

Each surviving nonidentity word has physical weight 4v from the guards, 2v from the cycle, and 4(v+e) from the triples, totalling W=10v+4e. Its magnitude is 2^−(W/2). Its sign is (−1)^(e+sum of all colour bits): each triple contributes one minus, each of the v cycle pairs contributes one minus, and each guard contributes a minus precisely when its colour bit is one. The number of all constant signs is v+e+v, of parity e. As all surviving tags are 1, this sign is the restriction of the explicit linear character

    u ↦ (−1)^((e mod 2) t_first + sum of all colour bits).

Choose b_star to be that character in the supplied generator coordinates. Then the nonconstant terms in the Fourier series all align positively. The triangle inequality establishes the claimed maximum relative deviation, with equality at b_star. Parseval gives the claimed chi-squared value. Using C_3(G)≤3^v,

    max_b |2^d p_b−1| ≤ 3^v 2^(−5v−2e) < 2^(−N/4),

since 3<4 and v≥1. In particular every mass is strictly positive, including the aligned one. This is a construction with exponentially small but exactly meaningful variations, not a large-gap reduction.

## 3. Complexity and bounded degree

A certificate of nonuniformity is simply a nonzero check combination whose product has no local X. It is verified by signed tableau multiplication or unsigned symplectic labels; signs of the combination cannot make a nonzero magnitude vanish. This proves membership of exact uniformity in coNP for the stipulated standard-magic input model. The graph reduction shows hardness because it is exactly uniform iff there is no proper three-colouring. For the integer 2^Nχ², a #P machine selects a nonzero check combination and rejects unless it avoids X. A surviving word of weight w contributes 2^(N−w) accepting extensions by free binary choices with the other choices fixed. Thus 2^Nχ² is in #P for arbitrary valid instances with independent checks. Dividing the reduced answer by the known integer factor 2^(N−W) recovers C_3(G).

Three-colorability is NP-complete (also at bounded degree; see [Garey, Johnson and Stockmeyer](https://doi.org/10.1016/0304-3975%2876%2990059-1)); exact counting of K_3 homomorphisms is #P-complete by [Dyer and Greenhill](https://onlinelibrary.wiley.com/doi/abs/10.1002/1098-2418%28200010/12%2917%3A3/4%3C260%3A%3AAID-RSA5%3E3.0.CO%3B2-W). The following explicit degree reduction also preserves the count up to a known constant, so no bounded-degree counting theorem is needed. At a vertex with r>0 incident edges introduce one incidence terminal u_i per edge and internal connector vertices a_0,...,a_r. For each i impose equality of (a_(i−1),u_i,a_i) by adding two adjacent helpers connected to all three terminals. Proper three-colouring forces the three terminal colours identical, and there are exactly two ways to order the other colours on the helpers. Reattach each original edge at its two incidence terminals and leave isolated vertices as single sites. Connector degree is at most four, each incidence degree three and each helper degree four. All gadgets have independent extension marks once the original colours are specified, so the new number of colourings is 2^(2e) times the old count. This proves both degree-four hardness claims under the stated reductions, and hence the weight-36 bounds for the Pauli reduction.

Related constructions in [exact Bell syndrome evaluation](FactorBellColourSyndrome.md) and [uniform Bell readout](FactorUniformBellReadout.md) respectively encode counts into a selected syndrome's support probability and into an exact normalized observable **given** a structurally uniform check list. Here it is the **uniformity of the complete syndrome list** that is coNP-complete; every syndrome is exponentially well calibrated, and both the squared norm and an aligned relative probability recover the counting quantity. [Grier, Pashayan and Schaeffer](https://arxiv.org/abs/2610.02037) also prove hardness of related nearest stabilizer product-state and paired-column rank optimization problems; their target is an optimum overlap or rank, not the exact magic syndrome Fourier mass under this near-uniform promise. None of these exact tasks can be substituted for the normalized constant-gap P versus BQP problem.

Replay: `python3 verify_factor_bell_uniformity_hardness.py`. The script compares all latent words on all labelled graphs through four vertices with independent proper colour enumeration; separately convolves the exact independent Bell-outcome probabilities in the actual syndrome coordinates on representative graphs, and checks the degree-reduction gadget.
