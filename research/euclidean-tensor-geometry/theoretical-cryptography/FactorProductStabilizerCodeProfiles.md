# Exact codimension profiles of stabilizer code mass on product blocks

The leakage assumption in the companion deterministic circuit simulations concerns stabilizer codes of dimension \(2^k\), not just stabilizer states or a scalar magic monotone. This note computes the **entire optimal code-mass profile** for heterogeneous one-qubit product inputs, and for products of arbitrary pure blocks of at most three qubits. It also gives a separation between bounded stabilizer Rényi entropies and low smooth stabilizer nullity.

For an \(n\)-qubit density \(\rho\) write
\[
 f_\rho(r)=\max_{\mathrm{rank}\,\Pi=2^{n-r}}\operatorname{Tr}(\rho\Pi),
 \qquad 0\le r\le n,
\]
where the maximum is over signed Pauli stabilizer projectors. Thus \(r\) is the number of independent constraints (the codimension exponent), not the number of logical qubits. The profile is invariant under Cliffords. For a pure vector \(\psi\), its best trace distance to a pure state contained in a width-\(k\) stabilizer code is \(\sqrt{1-f_\psi(n-k)}\), by projection onto that code.

## A. Arbitrary heterogeneous one-qubit factors, including mixed states

Let \(\rho=\bigotimes_{i=1}^n\rho_i\) and \(\alpha_i=\max_{P\in\{X,Y,Z\}}|\operatorname{Tr}(\rho_iP)|\). In decreasing order write \(\alpha_{(1)}\ge\cdots\ge\alpha_{(n)}\). Then
\[
 f_\rho(r)=\prod_{j=1}^r \frac{1+\alpha_{(j)}}2 . \tag{1}
\]
Freezing the indicated sites in signed best-axis eigenstates attains the maximum, and no entangled projector does better.

To see the upper bound, let \(L\) be the unsigned rank-\(r\) binary isotropic label space of the projector. The two coordinate functions at each site are vectors in \(L^*\). There exist \(r\) linearly independent coordinate functions at distinct sites. For any set \(I\) of sites, the rank contributed by their coordinates is \(r-\dim\{v\in L:\operatorname{supp}v\subseteq I^c\}\ge r-|I^c|\), because the indicated kernel is isotropic on the complement. This is the rank condition of [Rado's independent-transversal theorem](https://doi.org/10.1093/qmath/os-13.1.83) in its partial form. For completeness obtain it from the full form by putting the same \(n-r\) independent dummy vectors into every pair of coordinate sets, in an independent summand of \(L^*\). Every nonempty \(I\) then has available rank at least \(|I|\), and any full independent transversal has exactly \(r\) genuine coordinates.

On selected sites \(J\), index the elements of the signed stabilizer group by their \(r\) independent selected bits \(u\). A selected bit equal to one forces a nonidentity local term and hence an expectation factor of absolute value at most \(\alpha_j\). A zero bit gives a bound of one; unselected sites also give a bound of one. Averaging the signed expectation of all group elements therefore gives
\[
 \operatorname{Tr}(\rho\Pi)\le 2^{-r}\sum_{u\in\mathbb F_2^r}
        \prod_{\substack{j\in J\\u_j=1}}\alpha_j
   =\prod_{j\in J}(1+\alpha_j)/2,
\]
which proves (1).

All equality cases can be read from this termwise proof. Split sites into \(A=\{i:\alpha_i=1\}\), \(B=\{i:0<\alpha_i<1\}\), and \(C=\{i:\alpha_i=0\}\).
- If \(r\le |A|\), the optima are exactly rank-\(r\) subgroups of the full positive one-site stabilizers on \(A\). Indeed expectation one for the projector forces expectation one for each group element.
- If \(r>|A|\), every optimal group contains the full one-site signed stabilizer on each site of \(A\), and on \(\min(|B|,r-|A|)\) best sites of \(B\) it contains the chosen positive-expectation best-axis one-site generator. Ties in the choice of sites and axes are unrestricted. If \(r>|A|+|B|\) the remaining rank is any stabilizer subgroup on \(C\).

For the latter characterization choose an independent coordinate transversal of an maximizing group. Its sites must realize the top \(r\) values of \(\alpha\). Every term of the above product bound with positive right side must itself attain equality. For the unit pivot vectors on \(A\) the right side is one, so they are supported only on \(A\) and are its signed one-site stabilizers or their products; these units span all \(|A|\) independent ones. Freeze them and remove their factors from all other generators. For each unit pivot vector on \(B\), all factors other than its own must be identity once \(A\) is removed, since every remaining other \(\alpha<1\). Its own factor attains the best-axis bound. If more rank is needed, these constraints occupy all of \(B\); multiplying by the attached local axes removes any remaining factors on frozen sites. All extra Pauli expectations on \(C\) vanish, so an arbitrary allowed rank on \(C\) contributes exactly the remaining power of \(1/2\). This also handles \(r=0\) and empty sets.

## B. Pure blocks of one, two, or three qubits

For \(\rho=\bigotimes_i|\psi_i\rangle\!\langle\psi_i|\) with each arbitrary pure \(\psi_i\) on \(m_i\le3\) qubits, including entanglement **inside** each block,
\[
 f_\rho(r)=\max_{\substack{0\le r_i\le m_i\\\sum_i r_i=r}}
                \prod_i f_{\psi_i}(r_i). \tag{2}
\]
Thus the whole profile is computable by constant-size local enumerations and an ordinary deterministic max-product dynamic program. The maximizing projector need not be uniquely a product in this block setting; the assertion is exact value and existence of an optimal product projector.

### Small-block inequalities

If an optimizing codimension-\(r\) projector is applied to a pure \(m\)-qubit state, the normalized result is a pure state on its \(j=m-r\) encoded logical qubits. On those qubits the sum of the squared expectations of all nonidentity Paulis is \(2^j-1\), so one Pauli has absolute expectation at least \(1/\sqrt{2^j+1}\). Its best signed eigenspace provides the additional constraint
\[
 f(r+1)\ \ge\ \gamma_j f(r),
 \qquad \gamma_j=\tfrac12(1+1/\sqrt{2^j+1}) .
 \tag{3}
\]
In particular \(\gamma_1,\gamma_2>2^{-1/2}\), but \(\gamma_3=2/3\) is smaller.

For the delicate jump from zero to two constraints on a pure three-qubit state,
\[
 f(2)\ge \frac14\left(1+\alpha+\frac{(1+\alpha)^2}{1+5\alpha}\right)
             \ge\frac12,\qquad
 \alpha=\max_{P\ne I}|\langle P\rangle|\ge1/3 . \tag{4}
\]
To prove (4), Clifford-conjugate a signed maximum Pauli to \(Z\) on the first qubit. For every nonidentity two-qubit logical Pauli \(Q\) put \(a_Q=\langle I\otimes Q\rangle\), \(b_Q=\langle Z\otimes Q\rangle\), \(u_Q=|a_Q+b_Q|\), \(v_Q=|a_Q-b_Q|\). We have \(u_Q+v_Q=2\max(|a_Q|,|b_Q|)\le2\alpha\). The two \(Z\)-conditioned pure states give
\[
 \sum_Q u_Q^2=3(1+\alpha)^2,\qquad
 \sum_Q v_Q^2=3(1-\alpha)^2 ,
\]
with the second identity interpreted as zero when its branch has mass zero. Since \(v_Q\le2\alpha-u_Q\), comparison and subtraction show
\[
 3(1-\alpha)^2\le60\alpha^2-4\alpha\sum_Q u_Q+3(1+\alpha)^2
 \quad\Longrightarrow\quad
 \sum_Q u_Q\le15\alpha+3 .
\]
Hence \(\max_Q u_Q\ge(1+\alpha)^2/(1+5\alpha)\) by the ratio of second to first moments. The two commuting signed constraints \(Z\) and the best corresponding \(Q\) give the first inequality in (4). The second follows from
\((1+\alpha)^2-(1-\alpha)(1+5\alpha)=2\alpha(3\alpha-1)\ge0\).
The lower bound \(1/2\) is sharp: the standard [Hoggar fiducial](https://arxiv.org/abs/1609.03075) proportional to \((-1+2i,1,1,1,1,1,1,1)\) has all 63 nonidentity Pauli expectation magnitudes \(1/3\), so no two-constraint average of four Paulis can exceed \(1/2\). The magnitudes can also be verified directly by summing the signs in each Pauli shift. Equality in the bound \(f(2)\ge1/2\) forces \(\alpha=1/3\) by (4), hence all 63 squared magnitudes equal \(1/9\) by purity. Conversely that flat-magnitude condition is sufficient for equality by the same termwise upper bound.

Consequently every local allowed two-step ratio is \(\ge1/2\): use (4) for the initial three-qubit jump, and (3) otherwise. Every allowed three-step ratio is \(\ge2^{-3/2}\), by (4) then (3) on the last qubit. For any **convolution profile** on such blocks, the same two- and three-step statements hold: start with an optimal allocation and either allocate both (all three) to one available block with that many free logical qubits, or distribute the constraints among residual small blocks. For two steps, if no block has room for both then each chosen block has one free qubit. For three steps, if none has three then all remaining logical widths are at most two. Those single steps use \(\gamma_1,\gamma_2>2^{-1/2}\). Decomposing any step count \(s\ge2\) into twos and threes gives ratio at least \(2^{-s/2}\) wherever the steps fit. Also, if the convolution profile has just one free qubit left, its last one-step ratio is at least \(\gamma_1\).

### Bipartite combination

In a split into registers \(A,B\), every stabilizer projector is, up to separate Clifford conjugations on \(A,B\), a tensor of:
1. \(r_A,r_B\) single-register frozen-zero factors;
2. \(c\) classically correlated pairs with projector \(|00\rangle\!\langle00|+|11\rangle\!\langle11|\);
3. \(d\) Bell-state rank-one projectors on shared pairs;
4. free identity factors.

Here the total codimension is \(r_A+r_B+c+2d\). For the normal form, first take and diagonalize the group supported on each side separately; remove from all other rows the frozen-coordinate factors by multiplying these local constraints. Each remaining shared row projects injectively to both sides, and the two induced alternating forms agree by global commutativity. Choose a symplectic basis on their nondegenerate part and a basis of the radical. Symplectic completion on each side sends the pairs to \(X_A X_B,Z_A Z_B\), and the radical to \(Z_A Z_B\) on different pairs. Local Pauli conjugations fix generator signs. This is also the bipartite form used in [Bravyi et al., Corollary 2](https://quantum-journal.org/papers/q-2019-09-02-181/).

For each common computational string \(\gamma\) on the correlated pairs, apply the local frozen and \(\gamma\)-constraints and trace out local free coordinates, obtaining unnormalized positive matrices \(A_\gamma,B_\gamma\) on the Bell halves. The entire probability is
\[
 2^{-d}\sum_\gamma\operatorname{Tr}(A_\gamma^T B_\gamma)
 \le 2^{-d}\sum_\gamma \operatorname{Tr}A_\gamma\,\operatorname{Tr}B_\gamma
 \le 2^{-d} f_A(r_A)f_B(r_B+c).
 \tag{5}
\]
The last inequality uses summation of the \(A\)-branch traces and the maximum of the \(B\)-branch traces. No approximation of the \(\gamma\) distribution is involved.

Inductively both factors already have their convolution profiles. There are at least \(d\) free coordinates on both sides after the ranks \(r_A\) and \(r_B+c\). If \(d\ge2\), add \(d\) constraints on each side, and the product of the profile ratios is at least \(2^{-d}\). If \(d=1\) and either side has two free coordinates, add both constraints there, incurring at most the factor \(1/2\). Otherwise both sides have exactly one free coordinate and the product of the last-step ratios is \(>\!1/2\). The case \(d=0\) needs no additional constraints. In all cases (5) is bounded by a product-code allocation with the same total codimension. The reverse bound is direct construction of product projectors. This proves (2) by induction.

Bravyi et al. define their normalized \(F_m\) at every projector dimension and prove stabilizer-alignment and multiplicativity of the rank-one fidelity for such pure blocks. Equation (2) gives exact allocation of **all** ranks rather than their normalized alignment bound, while (1) also includes arbitrary single-site mixed inputs and the equality cases.

## C. Bounded Rényi magic is not low smooth code width

Let \(p_n>0\) with \(n p_n\to\lambda>0\), and consider the weak-angle product state
\[
 |\psi_n\rangle=(\sqrt{1-p_n}|0\rangle+\sqrt{p_n}|1\rangle)^{\otimes n}.
\]
The amplitudes can even be rational by taking signed half-angle parameters with \(p_n=(2m_n/(m_n^2+1))^2\), \(m_n\sim2\sqrt{n/\lambda}\). For large \(n\), the best single-site absolute expectation is \(1-2p_n\), so (1) gives
\[
 f_{\psi_n}(n-k)=(1-p_n)^{n-k}.
\]
Any fixed tolerance \(0<\delta<1\) with \(\lambda>-\log(1-\delta^2)\) therefore requires
\[
 \frac{k}{n}\ \ge\ 1+\frac{\log(1-\delta^2)}{\lambda}+o(1)
\]
to be within pure-state trace distance \(\delta\) of **any** state in such a code. For example \(\lambda=1,\delta=1/4\) gives a width at least \((1+\log(15/16)+o(1))n\).

By contrast for every fixed \(1<\alpha<\infty\), the usual pure-state [stabilizer Rényi entropy](https://arxiv.org/abs/2106.12587), in natural units, tends to \(2\alpha\lambda/(\alpha-1)\). In fact the site factor of \(2^{-n}\sum_P|\langle P\rangle|^{2\alpha}\) is
\(\big(1+(1-2p_n)^{2\alpha}+[4p_n(1-p_n)]^\alpha\big)/2
=1-2\alpha p_n+o(p_n)\).
Thus bounded stabilizer Rényi entropy, even simultaneously at every fixed finite order \(>1\), does not imply logarithmic width at a fixed trace tolerance. The states here are product states and are of course classically easy by another representation; this is a limitation of a proposed promise implication, not classical hardness or a P/BQP separation.
