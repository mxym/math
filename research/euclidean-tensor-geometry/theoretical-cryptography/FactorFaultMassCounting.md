# Exact squared fault-prefix mass can be counting-hard

For circuits over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), a \(Z\) fault after each exposed Hadamard defines the terminal scalar readout \(g(w)=\langle Z_o\rangle\) as a function of the physical fault mask \(w\). Each specified Walsh coefficient \(a_d\) is [an exact polynomial-time quadratic sum](FactorMaskStabilizerSectors.md). This does not make even the root mass \(\sum_d a_d^2\) exactly computable by a similar calculation.

**Result.** Exact evaluation of \(\mathbb E_w g(w)^2=\sum_d a_d^2\), for independent *uniform* fault bits, is \(\#P\)-hard under a polynomial-time instance construction and rational scaling. This remains true for basis input zero, a single terminal \(Z\), and circuits with \(g(0)=+1\) exactly. It remains true for one specified first-coordinate Fourier-prefix mass: the constructed circuits have all coefficients on the stated side of that prefix.

A second construction transfers even additive estimation to the acceptance probability of explicit classical branching programs, without postselection or dilution by extra witness bits (§4). Neither statement is a lower bound for inverse-polynomial additive estimation, a hardness result on inputs promised polynomial scalar support, or a complexity-class separation for ordinary bounded-error decision.

## 1. Making a random assignment from the physical masks

Given a binary quadratic system \(Q_1(r)=\cdots=Q_m(r)=0\) in \(n\) bits, start \(r_i\) in zero and apply a pair of exposed \(H\)'s to it. At every fixed mask, the first fault on that wire has become its computational basis value \(r_i\); the second adds only a basis phase. As the full mask varies uniformly, \(r\) is uniform in \(\mathbb F_2^n\). Keep these wires in the basis throughout. Separately apply \(H\) to one probe wire \(u\), and \(H\) to each test wire \(q_1,\dots,q_m\), from zero. The probe's single preparation fault contributes its own input sign \((-1)^{\omega u}\); the \(q_j\) have equal squared computational amplitudes for all fixed masks. Order the probe preparation first among all physical Hadamards, so \(\omega\) is the known first mask bit.

We want a diagonal branch phase \(u\sum_j q_j Q_j(r)\), where the \(u\)-independent nuisances and a possible additional term linear in \(u\) with coefficient independent of \(q\) are harmless for the squared \(X_u\) readout. The constant and linear monomials of \(Q_j\) need only CZ and CCZ.

## 2. The quartic term, with every Hadamard fault still exposed

A quadratic monomial \(r_i r_k\), \(i\ne k\), calls for the quartic phase \(u q_j r_i r_k\). Give this monomial its own zero work wire \(e\). Implement the following sequence:
1. Apply a Toffoli \(T(u,r_i;e)\) as \(H_e\,\mathrm{CCZ}(u,r_i,e)\,H_e\).
2. Apply \(\mathrm{CCZ}(e,q_j,r_k)\).
3. Apply the same displayed Toffoli again.

A Toffoli so implemented, with fault bits \((a,b)\) after its two Hadamards, is exactly \(Z_e^b X_e^a T(u,r_i;e)\): the first \(Z\) commutes with CCZ and becomes \(X\) through the second \(H\). Use faults \((c,d)\) on the second copy. On a computational branch the first work value is \(e=u r_i+a\), and the last is \(a+c\), independent of \(u\) and \(q\). All bits here are binary. The two Toffolis and the intervening CCZ contribute the phase exponent
\[
    u q_j r_i r_k\;+\;a q_j r_k\;+\;b u r_i\;+\;ba+d(a+c).
\]
The first term is intended, the second depends on \(q\) but not on \(u\), the third depends on \(u\) but not on \(q\), and the last is constant on the coherent branch values. A fresh work wire for each monomial suffices, and no subsequent operation requires it to return to zero. Its final computational value is wholly a function of faults, so it keeps no which-probe-branch information.

Consequently the joint state of probe and tests, at every physical mask, has uniformly weighted computational branches \((u,q)\) and phases
\[
    u\Big(\omega+L(r,w')+\sum_j q_jQ_j(r)\Big)+R(r,w',q),
\]
with \(w'\) all masks other than \(\omega\), \(L\) independent of \(q,\omega\), and \(R\) independent of \(u,\omega\) up to a global phase. The computed bits and final work values are fixed within the mask and cannot alter the interference. Append \(H_u\) and measure \(Z_u\); the fault on that \(H_u\) has no effect. Pairing the two probe branches at each fixed \(q\) gives
\[
 g(w)=(-1)^{\omega+L(r,w')}\,
         2^{-m}\sum_{q\in\mathbb F_2^m}(-1)^{\sum_j q_jQ_j(r)}
   =(-1)^{\omega+L(r,w')}\,{\bf1}_{Q_1(r)=\cdots=Q_m(r)=0}.       \tag{1}
\]
In particular every Fourier coefficient with first character bit zero vanishes, and the root squared mass equals that of the single specified prefix \(d_1=1\).

## 3. Exact hardness, and why it does not resolve retrieval

Squaring (1) removes the sign. Uniform averaging over all physical masks therefore gives exactly the solution count divided by \(2^n\), without any restriction or postselection on intermediate faults. The circuit construction uses \(O(n+m+\sum_j\text{monomial-count}(Q_j))\) gates and wires.

For the counting reduction, encode a Boolean circuit with one variable per gate output: AND gives a quadratic equation, XOR and NOT give affine equations, and one final equation fixes the accepted output. Every input has exactly one assignment to the gate variables. If an all-zero solution is required, first change the Boolean predicate to
\[
      (s=0\text{ and }x=0)\quad\text{or}\quad(s=1\text{ and }C(x)=1).
\]
This adds exactly one accepted input. Shift all variables by the known satisfying assignment at \(s=0,x=0\), including the deterministically evaluated gate variables, before constructing the quantum circuit. The shifted equations remain quadratic, have the all-zero solution, and preserve the count. Thus the no-fault instance has \(g(0)=1\), while the exact root mass still encodes the original count after known scaling and subtraction.

The ordinary [path encoding via binary equations](https://arxiv.org/abs/quant-ph/0408129) and the counting hardness of general cubic amplitudes (e.g. [Montanaro](https://arxiv.org/abs/1607.08473)) do not by themselves give this claim: the physical fault masks here are averaged, not chosen, and *each individual* Walsh coefficient is easy to compute exactly. The role of the compute–phase–uncompute implementation is to make nuisance physical fault phases harmless after squaring without hiding nonlinear primitives.

In a polynomial-support retrieval attempt, only sufficiently accurate additive estimates of subtree squared mass are needed, and this exact hardness argument does not rule those out. Nor does it say one must compute any squared mass exactly to preserve a decision margin. In particular the valid noiseless circuits in the hardness reduction are all trivially accepting; their hard quantity is a separate spectral aggregate.

## 4. A no-postselection reduction at additive precision for shallow classical predicates

There is a second implementation of (1) that avoids the exponentially rare computation-history assignments in the quadratic-system encoding. It applies to any explicit reversible permutation branching program on \(r\): each step chooses one of two width-\(v\) permutations according to a specified bit \(r_i\), possibly reusing a bit later. In particular [Barrington's width-five construction](https://people.cs.umass.edu/~barring/publications/bwbp.pdf) applies to any explicitly given, bounded-fan-in Boolean circuit of logarithmic depth, in polynomial construction time. This is not a replacement of general polynomial-time classical computation by such a program.

Represent a program position by its one-hot vector in \(\mathbb F_2^v\). For each bit choice, the update is an invertible linear matrix on this vector. Decompose it into elementary CNOTs: for matrices \(A_0,A_1\), use \(A_0\) unconditionally and the additional matrix \(A_1A_0^{-1}\) conditional on \(r_i=1\). The conditional elementary CNOTs are literal Toffolis on work-register bits \(t=(t_1,\ldots,t_v)\) controlled by a stable classical \(r_i\) and by a \(t_j\); they are expanded as above with all faults exposed. On a fixed mask, each such gate changes \(t\) by the intended linear update plus an \(u\)-independent offset in its target. It may add a sign depending on \(t\), but no sign involving the as-yet unused test bit \(q\).

Initialize \(t=u v_0\) by CNOTs, where \(v_0\) is the initial one-hot position. The forward program on fixed \(r,w\) now has branch value
\[
                            t=u A(r)v_0+b(r,w),
\]
with \(b\) independent of \(u\). Let \(c\) be the indicator row of the rejecting positions, so \(c A(r)v_0=0\) exactly on acceptance. Apply CZs to add the phase \(q\,c t\) with one fresh test wire \(q\) prepared by \(H\). Then reverse the program and initialization gates, with independent fresh fault bits on the reversed Toffolis. On the difference of the two probe branches, this reversal is exactly the inverse linear map, regardless of all offsets; the final \(t\) is independent of \(u\). It is also independent of \(q\), since the inserted phases did not change any bits. All phases from the two program traversals are independent of \(q\), so their relative phase between the two probe branches is merely one overall sign. The only relative \(q\)-dependent phase is \(q\,c A(r)v_0\). The literal \(H_u,Z_u\) readout therefore again has
\[
                 g(w)^2={\bf1}_{\mathrm{program\ accepts}\ r}.
\]
The first probe fault is still an anti-period, so this expectation is the same designated prefix mass. The count \(\mathbb E g^2\) gives the full unscaled acceptance probability of the branching program. To ensure \(g(0)=+1\) on both promise sides, add one uniform input bit \(s\) and let the modified classical predicate be \((s=0)\) OR the original predicate. The acceptance probabilities become \((1+p)/2\) with no more than constant loss of gap, and all-zero inputs are accepted.

The update at each classical layer need not actually be invertible. Allocate a fresh zero block for the next vector and add its desired linear value into that block with conditional CNOTs, leaving the old block intact. The complete work-register update is invertible, independently of whether the intended small transition is. Even different query bits at different classical positions are allowed: route the \(j\)-th one-hot coordinate to its zero-successor unconditionally, then conditionally add that coordinate to both possible successors to switch the destination when its query bit is one. The proof above uses only the difference across probe branches and follows unchanged, and all old blocks can be undone after the phase. Thus the result also covers arbitrary explicit polynomial-size deterministic layered branching programs, with repeated input bits, and polynomial-dimensional linear branching programs when the predicate is stated as one final linear test. In particular the construction is not relying on a special group identity in the underlying quantum gates.

It follows, for example, that a deterministic \(1/20\)-additive prefix-mass evaluator for all these valid circuits would deterministically distinguish probabilities at most \(1/3\) from at least \(2/3\) for arbitrary explicit bounded-fan-in log-depth classical predicates on uniform bits. This gives a concrete additional derandomization target, not a claimed lower bound against such an estimator and not an implication about arbitrary BPP. It also does not assert a bound on the original scalar support of the constructed circuits.

Run `python3 verify_factor_fault_mass_counting.py` in ordinary mode in this directory for literal fixed-mask gate enumeration and the exact aggregate identity.
