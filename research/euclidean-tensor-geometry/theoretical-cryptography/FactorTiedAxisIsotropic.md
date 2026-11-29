# Correlated axis flatness is not fixed-magic flatness

The global syndrome gaps for product magic rely on independent local axis choices. If each adjacent pair is constrained to choose either ZZ or YY together, then even rank N−1 admits a nonzero intersection profile of size exactly 2^−(N/2), with an unbounded number of pair flips from a good point to a bad one. The same code has exponentially **larger** product-axis collision.

This is a counterexample to using the product-axis stability proof unchanged with tied choices, relevant to attempts to simulate small angles by correlated fixed-angle resources. The ideal two-basis squared Pauli law of such a tie cannot itself be the moment law of a quantum state on that pair. More generally we characterize exactly when a mixture of two Pauli Lagrangian indicators can be the squared Pauli law of a state, and give a sharp two-basis quantitative obstruction. Neither conclusion rules out general joint resource compilation, nor provides an arbitrary-BQP simulator.

## 1. A rank-one logical deficit with an exponentially small tied-axis exception

Use m blocks of two binary coordinates (N=2m physical sites), writing each X label in block i as x_i∈F₂². Let D consist of the x with total block sum zero (two independent scalar constraints). Put K=span(z*) in the Z-label space, where z* has the same two-bit block vector h=(0,1) everywhere. Take the symmetric block matrix B with zero diagonal blocks, block C above the block diagonal, and C^T below, where

    C = [[1,1],[0,1]].

Define L as the set of labels (x,z) with x∈D and z=Bx+λ z*, λ∈F₂. Symmetry gives isotropy of the graph component; also x·z*=0 by the defining block sum. The pure Z word z* is independent of the graph component. Thus L is isotropic of rank 2m−1. Signs of its generators do not affect the squared moments or intersections.

For every selected block choose the local measurement axes YY or ZZ. Let T be the set of blocks in the YY choice. A word that fits this tied choice has x_i=0 on all blocks outside T, and z_i=x_i on blocks in T. Thus the x of the blocks in T still sum to zero. Denote their successive prefix sums in the original order by s_0=0,s_1,...,s_|T|=0. From the block matrix,

    x_i = s_i+s_(i−1),
    z_i = C s_i+C^T s_(i−1)+λh

on this list. The requirement z_i=x_i becomes

    A s_i + A^T s_(i−1) = λh,
    A=I+C=[[0,1],[0,0]].

If T is nonempty, the first block's equation with s_0=0 forces λ=0 by the second coordinate. Then every second coordinate of s_i is zero and every first coordinate of s_(i−1) is zero. The endpoint s_|T|=0 makes the whole path zero. There is no nonidentity compatible word. If T is empty, x=0 and the pure Z word z* is the unique nonidentity match. In particular the tied-axis expectation of 2^dim(intersection)−1 is exactly 2^−m; the all-YY point requires m simultaneous block flips to reach the sole bad assignment.

For comparison choose Y/Z independently on the physical sites. Each word with no X-only site contributes 2^−|z| to the squared Fourier sum. From λ=0 alone, restrict the prefix s_i to the two states 0 and e_1=(1,0). The allowed two-block transitions form a nonzero cycle 0→e_1→0 of weight (1/2)(1/4)=1/8, besides 0→0→0 of weight one. These factors follow by substituting the displayed formulas for x and z and checking x⊆z. Independently choose one of these two paths on each consecutive pair of blocks, staying at zero after an unpaired block. Including the identity, the independent squared sum is at least (9/8)^floor(m/2). Thus the actual product-axis chi-squared defect is at least (9/8)^floor(m/2)−1, not the tiny tied-axis value. This construction does not conflict with the [independent-axis stability theorem](FactorUniformityGapDeficit.md).

## 2. A pure-state test for mixtures of two Pauli Lagrangians

Let D_0,D_1 be maximal isotropic unsigned Pauli spaces on b qubits, and 0<η<1. Consider a proposed function of Pauli labels

    f(g) = η·1_[g∈D_0] + (1−η)·1_[g∈D_1].

This equals |tr(ρ P_g)|² for some physical state ρ if and only if D_0∩D_1 has dimension at least b−1. The conclusion allows any signs of actual Hermitian Pauli representatives.

First the proposed function has sum 2^b, so Pauli orthogonality implies tr(ρ²)=1; any realizing state is pure. Every common Pauli has absolute expectation one and hence fixes the state with its prescribed eigenvalue. An exact Clifford code decoder can map these common checks into fixed computational qubits. On the remaining r=b−dim(D_0∩D_1) qubits the two quotient spaces are transverse Lagrangians. By choosing dual symplectic bases, make them the standard pure Z and pure X spaces. The cases r=0 and r=1 are possible: a joint stabilizer in the former, and a pure XZ-plane Bloch vector with squared Z and X coordinates η and 1−η in the latter, tensored with the fixed stabilizer sites.

For r≥2, write the pure state amplitudes in its Z basis as ψ_x. Having no Pauli moments outside the two quotient spaces says the density matrix is a sum of a diagonal matrix and a linear combination of the X shifts. For each fixed nonzero binary difference v, the off-diagonal entry ρ_(x,x+v)=ψ_x conjugate(ψ_(x+v)) is therefore independent of x. At least one such off-diagonal entry is nonzero by the proposed positive X moments. For that v, all amplitudes are nonzero. Then for *every* nonzero v there is a positive constant m_v with |ψ_x||ψ_(x+v)|=m_v for every x. Put a_x=log|ψ_x|. For any two distinct nonzero p,q, the equations a_x+a_(x+p)=log m_p and a_x+a_(x+q)=log m_q, applied in both orders, imply log m_p=log m_q and a_(x+p+q)=a_x. Every nonzero shift is a sum of two distinct nonzero shifts when r≥2, so all amplitudes have equal magnitude. But then every nonidentity Z moment vanishes, contrary to η>0. This proves necessity. In particular span{Z_1,Z_2} and span{Y_1,Y_2} are transverse, so the ideal physical law for the tied-axis example is impossible on a pair.

## 3. Sharp quantitative obstruction for equal moment weights in two transverse bases

There is an explicit dimension-dependent margin for the equal-weight case. For two transverse Pauli Lagrangians on r≥1 qubits (d=2^r), the largest possible minimum absolute moment over their 2(d−1) nonidentity members is exactly

    t_d = (√d+2)/(2(√d+1)).

For the upper bound, suppose the minimum t exceeds 1/3 (otherwise the bound is immediate). In either Lagrangian, the signs assigned to its moment values must be multiplicative in a consistent Hermitian group convention. In fact any two distinct nonidentity generators P,Q in the group commute and are independent. Flip their eigenvalue names so that their means are positive. If the corresponding product mean were negative, the probability of both negative outcomes would be at most (1−3t)/4<0. This proves the sign character condition, including all independent pairs; identities and repeated elements are automatic. Hence there is one basis vector with all nonidentity mean signs aligned, and its probability is at least [1+(d−1)t]/d.

The two stabilizer bases are mutually unbiased (after the simultaneous symplectic change of basis, they are the computational and Walsh bases). For any two normalized vectors of overlap 1/√d, the sum of their projectors has top eigenvalue 1+1/√d. The probabilities of the two aligning basis vectors thus sum to at most 1+1/√d in any state. Combining with the lower bound above gives t≤t_d.

The bound is attained by the normalized sum of the all-zero and all-plus basis vectors in the simultaneous standard frame, and conjugating back. The Walsh transform exchanges these vectors, and in either basis the probabilities have one distinguished largest value and d−1 identical others. Every nonidentity moment then has the same positive value t_d, by elementary subtraction. On two qubits this gives 2/3, strictly below the tied model's required 1/√2. At least one squared moment therefore differs downward by at least 1/18 from the ideal equal-weight law; the six-moment margin is sharp. On larger transverse blocks the obstruction is no smaller. The result concerns this specified proposed law, not arbitrary block magic states or all possible correlation mechanisms.

Replay: `python3 verify_factor_tied_axis_isotropic.py`. The script checks the code directly through small full dimensions, independently verifies the block prefix transfer for product-axis weights, and checks the sharp basis probability constants by exact quadratic-field arithmetic.
