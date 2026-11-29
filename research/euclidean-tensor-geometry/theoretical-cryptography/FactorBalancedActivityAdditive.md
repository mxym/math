# Additive static phase simulation by activity rank alone

[FactorPauliActivityRank](FactorPauliActivityRank.md) gives exact white-box evaluation for shared-angle circuits in terms of the affine activity rank and an additional fourth-moment rank. For **additive** evaluation the second rank can be removed entirely, even with arbitrary interleaving and any fixed per-label occurrence cap. This directly concerns the [four-use single-bit PromiseBQP-complete model](FactorFourUseStaticBQP.md). It does not show that arbitrary BQP compiles with logarithmic activity rank.

**Theorem.** For Clifford gates and independent uniform phase labels of maximum multiplicity $K$, let $k$ be the binary affine rank of the backward activity-vector map on its linear terminal support, as below. With $K$ fixed, one terminal probability's zero mode has a deterministic additive-$\epsilon$ estimator in time $2^{O_K(k)}\operatorname{poly}_K(\text{input size},1/\epsilon)$. At $K=4$, one may use an exponent $\log 3/\log(4/3)$ in the per-fiber error tolerance. Exact evaluation at $K=4$ is #P-hard even on some commuting circuits with $k=0$.

## 1. A fixed activity fiber has only a linear residual sign

Use the notation of the linked activity-rank note. After transporting Cliffords, index backward rotations by signed Hermitian Paulis $P_1,\ldots,P_t$. With sine choice $y_j\in\mathbb F_2$, the anti-commutation flags are $h=h_0+Dy$ and $D_{ji}=\omega(P_j,P_i)$ for $i<j$, zero otherwise. The endpoint $X$-zero condition is affine in $y$. For the uniform zero mode one can additionally impose, before computing $k$, the affine conditions that the number of active occurrences and the number of sine choices at each label be even. Every other path integrates to zero. The optional affine closure of the earlier note is also valid. The rank $k$ may use this tightened support, or more conservatively the original terminal support.

Fix one remaining mask $h$. Set $y_j=0$ at inactive positions and impose $h_0+Dy=h$. In the active positions of one label with $a$ active occurrences, write $E_a$ for the even-parity space of sine bits; $a$ is even, and $a=0$ contributes the trivial space. The ambient space of this fiber is $E=\bigoplus E_a$, of dimension $d_E$. The still-allowed paths form an affine subspace $S=y_0+L$ of $E$, from the remaining linear conditions. Empty fibers are ignored. Every $u\in L$ has $Du=0$ and zero final change in the $X$-part of the Pauli label.

Define the ordered Pauli product
\[
 J(y)=(-iP_t)^{y_t}\cdots(-iP_1)^{y_1},
 \qquad
 H(y)=i^{-|y|}J(y).
\]
Here $|y|$ is integer Hamming weight. Commuting the second word past the first and canceling duplicate factors gives
\[
 J(u)J(v)=(-1)^{u\cdot v+v^\mathsf{T}D u}\,J(u+v).
\]
The first sign is from $(-iP_j)^2=-I$, and the second from crossing the earlier factor in the first word with a later factor in the second. If $u\in L$, the second sign is one, and the identity $|u|+|v|-|u+v|=2|u\cap v|$ cancels the first sign after the change to $H$. Thus $H(u)H(v)=H(u+v)$ for all $v$ when $u\in L$.

For $u\in L$, $H(u)$ is $Z$-only up to scalar, and gauges to a sign on the all-zero state; it squares to the identity by the same law. Its expectation is therefore a linear character $(-1)^{\chi(u)}$ on $L$. At $y=y_0+u$ the endpoint sign of the valid propagated Pauli is
\[
                  \alpha\,(-1)^{\chi(u)} i^{|y|},            \tag{1}
\]
where $\alpha=\langle0|H(y_0)R_0|0\rangle$ is a real sign, since $y_0$ has even weight and its final propagated Pauli is Hermitian and diagonal. All values of $\chi$ on a basis of $L$ and $\alpha$ are computed by signed Pauli multiplication. There is no residual quadratic phase on this fiber after the $i^{|y|}$ factor is removed.

## 2. Fourier balancing of each signed angle moment

Consider a label with $a>0$ active occurrences (even). On the local even space $E_a$ define
\[
 f_a(y)=i^{|y|}\,\mathbb E_\theta\!
                    \left[\cos^{a-|y|}\theta\,\sin^{|y|}\theta\right].
\]
Its normalized Fourier transform on $E_a$ is particularly simple. Represent a character by $s\in\mathbb F_2^a$, modulo addition of the all-ones vector. Then
\[
 \widehat f_a(s) = 2^{-(a-1)}\,\mathbf1[|s|=a/2].             \tag{2}
\]
Indeed before averaging $\theta$, sum the even terms of the expansion of
$\prod_{j=1}^a(\cos\theta+i(-1)^{s_j}\sin\theta)$, which is the real part of $\exp(i\theta(a-2|s|))$. Its average is the balanced-frequency indicator. Complementing $s$ preserves the balance. For $a=0$, the Fourier transform is one on the unique character.

Use (1) and Fourier invert the product of all the $f_a$. Summing a character over $y_0+L$ yields zero unless its restriction to $L$ agrees with $\chi$; in that case the factor is $2^{\dim L}(-1)^{s(y_0)}$ after taking the residual $\chi$ correctly relative to $y_0$. The resulting exact contribution is
\[
 A_h=\alpha\,\mathbb E_{s\in V}
                 [(-1)^{s(y_0)}\,\mathbf1[\text{balanced on every label}]],
 \quad V=\{s\in E^*:s|_L=\chi\}.                              \tag{3}
\]
Indeed each surviving term of the Fourier product has coefficient $2^{-d_E}$ and $|V|=2^{d_E-\dim L}$. No exponentially large reweighting occurs in this normalized affine expectation. The rank parameters and the space $V$ come from linear algebra on the explicit transported axes; a circuit oracle granting only magnitudes is not used.

## 3. Deterministic additive evaluation of the balanced dual

Use free linear coordinates on each label's dual, by choosing the representative with final bit zero. Its balance test is a predicate on at most $K-1$ affine forms on $V$. At a node an affine subspace $W\subseteq V$ carries its exact unconditional mass. If all tests hold identically on $W$, evaluate the remaining linear sign by one affine calculation. Otherwise identify a feasible bad local pattern and split on the test's affine forms, discarding **all** bad children. This uses only a constant-size truth table and Gaussian elimination, because $K$ is fixed. A bad feasible pattern has conditional mass at least $2^{1-K}$: the image of a uniform affine space under at most $K-1$ linear forms is uniform on an affine image. If the node is altogether bad, close it immediately. Thus after $\ell$ nontrivial splits the total still-unresolved mass is at most $(1-2^{1-K})^\ell$. It bounds the signed truncation error regardless of signs.

At $K=4$, the $a=2$ test is one affine equality. For $a=4$ first impose the affine equality $s(1111)=0$: in the chosen three-bit representative this means even parity. The remaining balance is just nonzero on that two-dimensional local subspace. Apply all such easy affine equalities before testing the residual nonzero conditions, keeping the appropriate mass relative to $V$. A nontrivial split on the two forms discards at least one quarter of the conditional mass and has at most three surviving children. This gives the claimed exponent using $\ell$ with $(3/4)^\ell\le\epsilon_h$.

There are at most $2^k$ masks. Set each fiber tolerance $\epsilon_h=\epsilon/2^k$, sum all their estimates, and convert bias to the specified bit probability with the fixed affine factor. All mass and sign calculations are dyadic; the count in the denominator is a known power of two. Including the binary linear algebra and the number of retained nodes, this proves the stated $2^{O_K(k)}$ times fully polynomial additive estimate. For $K\le3$, every local balance test is affine and the algorithm is exact, consistent with the previous rank receiver.

## 4. Exact hardness already at zero activity rank

Use computational controls $x$ in $|+\rangle^{\otimes n}$, and a probe in $|+\rangle$. For any pair of binary affine forms $a(x),b(x)$, compute and uncompute parity phases on the probe bit $t$ with one independent four-use label:
\[
 t-(t\oplus a)-(t\oplus b)+(t\oplus a\oplus b)=-2ab(-1)^t .
\]
Thus on the cross term of the probe density matrix the angle average yields one if $a(x)b(x)=0$, and zero otherwise, as in the known coarse probe primitive of the four-use theorem. All transported phase axes contain $Z$ on the same probe, with only $Z$ operators on the controls; affine constants only flip a sign. They commute pairwise, and every one anticommutes with the terminal $X$ probe readout. Hence $D=0$ and $k=0$. Taking one independent label per pair of forms, the output bias is exactly the uniform probability that every pair has $ab=0$. The control state need not be physically measured: its diagonal weights alone survive the probe expectation.

This probability can encode exact #3SAT counts with a known power-of-two denominator. A Boolean relation $t=xy$ is equivalent to the three constraints
\[
 t(1-x)=0,\qquad t(1-y)=0,\qquad (x+t)(y+t)=0
\]
over $\mathbb F_2$; at $t=1$ the first two force $x=y=1$, and at $t=0$ the last excludes $x=y=1$. An affine condition is legal by pairing a form with the constant one. Build a Boolean circuit for a formula using AND, affine operations, and fresh wires, impose these local constraints, and fix its answer bit to one. Every satisfying input has exactly one satisfying auxiliary assignment, and no rejected input has one. With all input plus auxiliary bits uniform, exact bias recovers the count via a single known binary scaling. All rotations remain in the commuting probe family. This explains why the improved handling of fourth moments is additive, not an exact elimination of the additional complexity.

The model uses the standard Pauli propagation and binary stabilizer phase conventions cited in the linked activity-rank note, and the counting convention of [Valiant](https://doi.org/10.1137/0208032). The balancing argument and normalization are explicit above. A deterministic polynomial compiler keeping the BQP decision gap and reducing the activity rank to $O(\log n)$ in the four-use family would suffice for $P=BQP$. No such compiler is proved.

Run `python3 verify_factor_balanced_activity_additive.py` for exact moment Fourier, phase-fiber, rank-free additive, and commuting counting checks.
