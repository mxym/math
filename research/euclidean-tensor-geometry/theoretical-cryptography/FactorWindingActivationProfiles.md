# Summing widespread winding data by accepted Pauli activation profiles

The [deterministic sparse retrieval procedure](FactorWindingSparseDeterministicRetrieval.md) needs a promise on the number of characters or their absolute tail. A different sufficient condition can have **exponentially many** nonzero winding characters, but still gives exact signed readout: it groups Pauli histories according to their gate-activation profiles, not individual coefficients. The condition comes with an explicit limit on automatic certification.

## 1. Model and conclusions

Start with an explicit Clifford+\(T\) circuit, basis input, and a terminal specified Pauli (one output \(Z\) suffices). In the [mixed winding form](FactorCliffordWinding.md), fix all data Hadamard masks to zero and vary the cyclic flags \(r\in(\mathbb Z/4)^m\) which replace the marked \(T\) rotations by Clifford \(S^{r_j}\). Let \(b(r)=b(0,r)\) be this **phase-only** Clifford comparator. Its values are \(0,\pm1\), and the remaining Fourier relation with the ideal readout is unchanged after summing out the binary mask frequencies.

A flag value is **successful** if \(b(r)\ne0\). Its activation profile \(c\in\mathbb F_2^m\) records at each marked rotation whether the current backward Pauli anticommutes with that rotation's axis. This is computed exactly from one successful flag value by a Clifford tableau, and uses unsigned labels. It depends only on \(r\bmod2\). Different successful values can have different profiles.

* If supplied a list of successful flag values representing all successful profiles, the original signed expectation is computable **exactly** in deterministic time polynomial in the circuit size and the list length. Exactly the same holds if given the profiles themselves. There is no bound on how many histories or Fourier characters have a given profile.
* The number of successful profiles is at most the spectral norm \(\|\widehat b\|_1\). In particular, given a successful seed and the true promise \(\|\widehat b\|_1<2\), the preceding algorithm applies with just that seed. The stronger promise \(\|\widehat{b(w,r)}\|_1<2\) also suffices, by restriction to \(w=0\), but is not necessary.
* Distinguishing phase-only norm \(1\) from norm at least \(2\) is \(\mathsf{NP}\)-hard on a displayed circuit family whose ideal expectation is **identically \(+1\)** and whose successful seed \(r=0\) is always supplied. On this family this also distinguishes one successful profile from more than one. Thus the sufficient promise is not an automatic efficient test for arbitrary circuit inputs.

The results are about this output-dependent grouping, not a general simulation theorem or a separation of unrelativized \(P\) and \(BQP\).

## 2. A fixed profile is an affine Gaussian sum at the true scale

Move fixed Cliffords to the output side, tracking phase-specified Pauli axes. One can move a fixed Clifford across a marked rotation by conjugating the rotation's axis; use the same axes for its source and comparator. Pulling the measured Pauli through the resulting output Clifford gives a known signed Pauli \(Q_0\). For a nonzero basis input one can first include its \(X\) preparation gates among the fixed Cliffords, or retain its known diagonal sign. In backward order write \(P_j\) for the signed Hermitian Pauli axis and \(\sigma_j=\pm1\) for its source \(T\) sign. Use the usual binary Pauli labels \(p_j,q\) and alternating symplectic pairing \([p_j,q]\). There is no fixed Clifford required between the rotations in these coordinates.

On unsigned labels the \(j\)-th comparison is
\[
        q\longmapsto q+e_j[p_j,q]p_j,\qquad e_j=r_j\bmod2.
\]
For a proposed profile \(c\), introduce an actual increment bit \(a_j\) and impose
\[
 a_j=0\ \ (c_j=0),\qquad
 [p_j,q_0+\textstyle\sum_{i<j}a_i p_i]=c_j\ \ (1\le j\le m),
 \qquad
 \left(q_0+\textstyle\sum_i a_i p_i\right)_X=0.                \tag{1}
\]
The subscript \(X\) is the \(X\) part of the Pauli label (also nonzero for a \(Y\) letter). These are explicit affine binary equations. Conversely every solution is a genuine successful branch: take \(e_j=a_j\) on active sites and arbitrary \(e_j\) on inactive sites, and induct along the rotations. There is one distinct Pauli branch per \(a\); unused choices \(e_j\) on inactive sites are not counted.

At the actual source angle, the usual [Pauli-path expansion](https://arxiv.org/abs/2407.16068) at an active site splits \(Q\) into \((Q+i\sigma_jP_jQ)/\sqrt2\). At an inactive site it does not split. Thus after summing all (1) with the fixed \(c\), its contribution has the form
\[
                  2^{-|c|/2}\sum_{a\ {\rm solves}\ (1)} i^{F(a)}. \tag{2}
\]
The exponent \(F\bmod4\) is an explicitly computable Clifford quadratic. Indeed the branch multiplies the signed Pauli in a fixed order by \((i\sigma_jP_j)^{a_j}\). In the convention \(i^\kappa X^xZ^z\), multiplying introduces only a constant or linear phase from local Pauli phases and an even pair phase from passing a \(Z\) letter across an earlier \(X\). The final pure-\(Z\) expectation on zero is its scalar phase. Upon binary affine substitution the integer lift of a parity is linear plus even quadratic modulo four, so this phase class is closed. A supplied nonzero basis word gives at most an extra even linear phase. Apply exact Clifford Gauss elimination on (1), including its true factor \(2^{-|c|/2}\). Both arithmetic bit length and cost are polynomial. Summing over the supplied distinct profiles proves the first conclusion.

## 3. A bound on the number of profiles from the spectral norm

Changing a cyclic flag from \(r_j\) to \(r_j+2\) adds a Pauli conjugation, up to scalar. It does not change unsigned labels, and for a successful comparator it changes the final sign by \((-1)^{c_j}\). Hence on the coset with prescribed low flag bits \(e\), the comparator is either zero everywhere or, as a function of high bits \(u\) in \(r=e+2u\), exactly one sign character with profile \(c\).

Projection onto high-bit character \(c\),
\[
           b_c(r)=\mathbb E_{u\in\mathbb F_2^m} b(r+2u)(-1)^{c\cdot u},
\]
therefore keeps the comparator only at successful flags of that profile and is zero elsewhere. Its ordinary cyclic Fourier coefficients are exactly those of \(b\) whose coordinate parities equal \(c\). Their supports are disjoint across different profiles. Each nonzero \(b_c\) attains magnitude one, so \(\|\widehat b_c\|_1\ge1\) by Fourier inversion. Summation proves the bound. Restriction of a full mixed flag/mask table to \(w=0\) sums over the binary frequencies and cannot increase the Fourier \(\ell_1\) norm.

For instance in the [point-query family](FactorWindingPhysicalQueryBound.md), each independent pair of marked phases can have two nonzero Fourier labels, yielding exponentially many globally, but the successful profile is fixed. The seed hypothesis matters there: that family does not guarantee that a nonzero flag point can be found quickly by value-only queries.

## 4. Testing the promise can itself encode satisfiability

We give the details because the matrices governing unsigned Pauli labels cannot simply be specified independently of their symplectic pairings.

### Realizing a triangular condition with a scratch-and-reverse circuit

Fix \(\ell\) Boolean increment variables \(a_i\), eligibility bits
\[
                 c_i=b_i+\sum_{j<i} \Gamma_{ij}a_j,
\]
and an explicit homogeneous linear target \(La=0\). Eligibility requires \(a_i=1\) only if \(c_i=1\). Introduce private scratch qubits \(1,\ldots,\ell\) and memory qubits, one per row of \(L\). Start the backward observable at \(Q_0=\prod_i Z_i^{b_i}\) (we use nonzero \(b\) below). This is obtained from a single final \(Z\) by a known fixed Clifford. Choose early axes
\[
                 P_i=X_i\prod_{j<i} Z_j^{\Gamma_{ij}} .
\]
They have \([p_i,q_0]=b_i\) and \([p_i,p_j]=\Gamma_{ij}\) for \(j<i\), so they realize the proposed eligibility bits. Follow in **reverse** index order by axes \(P_i'=P_i X_{\rm memory}^{L_i}\) where \(L_i\) is column \(i\) of \(L\). The added memory labels commute with all axes and the initial Pauli.

For a successful final diagonal label the increments at \(P_i'\) must equal \(a_i\): scratch coordinate \(i\) has no other source of \(X\). If they match, the scratch computation is exactly reversed, as each optional symplectic transvection is an involution. A required nonzero reversed increment is eligible because its early forward increment was eligible and adding its axis does not change that axis's own pairing. Consequently every legal early sequence can be reversed with matching labels. The final memory \(X\) coordinates are \(La\). This proves that successful paths correspond exactly to the stated eligible solutions of \(La=0\). It uses honest Pauli axes of a Clifford conjugated single-qubit rotation, not a freely chosen nonphysical commutation matrix.

### A switch making the ideal computation and a seed trivial

Express any \(3\)-SAT formula as a conjunction of implications \(A(x)=1\Rightarrow B(x)=1\) with affine binary \(A,B\), using extra variables if needed. For example \(y=ab\) is enforced by \(y\Rightarrow a\), \(y\Rightarrow b\), and \(a\Rightarrow(1+b+y)\). For a clause \(l_1\vee l_2\vee l_3\), take \(a=1+l_1,b=1+l_2\) and add \(y\Rightarrow l_3\). These assertions are exact in \(\mathbb F_2\). Introduce a switch \(s\), replace every constant one in the affine forms by \(s\), and add \(u\Rightarrow s\) for every other variable \(u\). At \(s=0\) the only solution is all zero; at \(s=1\) the constraints express exactly the original formula with its auxiliary variables. Include also the tautological implication \(0\Rightarrow s\), recording a check whose activity will distinguish the two cases.

Use one initial always-eligible increment for each variable, including \(s\). Then for each homogeneous implication \(A\Rightarrow B\) use an increment with eligibility \(c_j=B\) of those initial variables and enforce \(a_j=A\) by a row of \(La=0\). This realizes the switched system using the previous construction. The marker check \(0\Rightarrow s\) has different activation in the \(s=1\) branch even though its actual increment must stay zero.

Finally replace **every** early or late rotation about \(P\) by a pair of marked source rotations about \(P,-P\), nominally positive \(T\)'s in signed Clifford frames. All pairs cancel at the source, hence the ideal expectation on zero is \(+1\) (the initial backward \(Q_0\) is pure \(Z\)). At comparison flags the pair is \(S_P^{r_1-r_2}\) up to scalar. Its effective low flag bit is \(r_1+r_2\bmod2\), independent of the other pairs. Both marks have the same activation, since adding \(p\) cannot change \([p,q]\). Thus this does not change successful effective paths. The all-zero comparison flag value is always successful.

If the formula is unsatisfiable then all successful **actual increments** are zero, early and late. Hence all successful pairs have fixed activation \(c(P)\) evaluated on \(Q_0\), and a pair is restricted to even \(r_1-r_2\) exactly when \(c(P)=1\). These independent constraints give a subgroup of the phase flag group. On that subgroup the answer is a sign character, a product of \(i^{r_1-r_2}\) over the fixed active pairs, and it vanishes outside. Its spectral norm is one by Fourier orthogonality. If the formula is satisfiable there is an \(s=1\) successful branch with a distinct marker activity, in addition to the all-zero branch. Section 3 gives spectral norm at least two. All gate lists, marked positions, axes and Clifford conjugations have polynomial size. This establishes the claimed one-versus-two promise reduction without making the ideal decision value depend on satisfiability.

## Scope

The deterministic aggregation applies inside the supplied profile or low-norm/seed promise even when individual high-order characters are numerous. The hardness concerns testing that promise in the phase-only comparator, not the true circuit's output. In particular we have not proved either a universal gap-preserving compilation with few profiles or a uniform way to find all of them using the original gate list. This is separate from the [exact squared-mass precision boundary](FactorWindingMassPrecision.md), which concerns numerical evaluation of a sum of squares rather than activity diversity.

Run the companion verifier in normal Python mode for exact Pauli branches, affine slicing, comparator projections, and scratch-and-reverse tests.
