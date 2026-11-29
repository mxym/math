# What the fixed paired-reference test can certify about non-Clifford gates

This supplements the [symbolic paired-support test](FactorPairedSymbolicSupport.md). That test provides a deterministic way to recover an exact fault spectrum on passing circuits, including a promised sparse noiseless or independently biased readout. There is a stronger consequence, and a limit: passing the test does not retain genuinely non-stabilizer evolution in a fixed physical run.

## 1. Collapse at every fixed mask, even with pinned shift variables

**Theorem.** Suppose the fixed test of the preceding note accepts for any set of formal shift coordinates. Then for **every** fixed physical mask, including the all-zero one, the ordinary one-copy state is a real stabilizer state after every primitive. The ordinary noiseless expectation is therefore exactly computable in deterministic polynomial time, with no sparsity promise. This consequence is for one fixed mask at a time; it does not compute averages over masks or lists of Fourier coefficients.

Let \(W_j\) be the direction space of the test's reference computational support at step \(j\). At the all-zero formal shifts and all-zero trajectory variables, the difference is \(d=0\), the Pauli frame is trivial, and the reference has positive, equal amplitudes on its affine support. Inductively:
* an affine gate pushes the support by its affine map;
* a diagonal phase contributes \(F(a)+F(a+0)=0\) to the reference, and its symbolic affine lift vanishes at the all-zero formal point;
* for the consecutive-\(HH\) shortcut, the reference is unchanged and the difference/frame increments vanish at that point;
* at an ordinary paired \(H_i\), projecting the reference onto reference \(X_i=+1\) has nonzero weight because the reference amplitudes are nonnegative. It is the chosen branch when the outcome is fair and the only possible branch when it is deterministic. Projection and reset to \(|+\rangle\) gives equal positive amplitudes on the support with direction \(W_j+\langle e_i\rangle\): project away that coordinate, then restore it freely. The old difference and all formal shifts and fair outcome bits are zero, so the new difference and frame are still zero at that point.

This proves the reference description, independently of how many shift coordinates were pinned, and identifies its support directions. In an actual one-copy run with mask \(w\), let \(S_{w,j}\) be its nonempty computational support. At the checkpoints between parsed units, every \(S_{w,j}\) lies in some affine coset of \(W_j\). This follows from the same support rules: basis permutations transform directions affinely, a diagonal changes no support, a standalone \(H_i\) can only add direction \(e_i\), and a consecutive-\(HH\) block is exactly a Pauli on that wire in every fixed mask. The temporary intermediate state inside that block causes no problem for the theorem, since both individual primitives are Clifford.

Now consider a diagonal phase \(F\) just before the relevant update, and denote its alternating cubic polarization by \(T_F\). Passing the paired symbolic test says that on the reference support directions \(W\), the residual phase \(F(a)+F(a+d)\) is affine at every formal assignment, since its reference part at zero is trivial. Equivalently
\[
                                T_F(d,W,W)=0                 \tag{1}
\]
for every difference \(d\) represented in the paired ensemble. In particular we may set all shift coordinates to zero, whether they were formal or pinned.

For each fixed physical mask \(w\), and any \(a,b\) in its actual support \(S_w\) at this prefix, the true shared-mask mixed state at zero shift gives \(d=a+b\) positive probability: the contribution \(\Pr(w)|\psi_w(a)|^2|\psi_w(b)|^2\) is positive. These are probabilities of computational-basis coordinates on two copies; there is no cancellation. Thus (1) holds for every such support difference, and by trilinearity it holds on their span \(V_w=\operatorname{span}(S_w-S_w)\). The earlier support containment gives \(V_w\le W\). Therefore \(T_F(V_w,V_w,V_w)=0\), so \(F\) restricted to the affine hull of \(S_w\) has degree at most two. If the incoming one-copy state is stabilizer, the phase \(D_F\) on it is exactly a diagonal Clifford phase on that affine support. The physical state remains stabilizer. Starting at the stabilizer input and inducting through these gates and all ordinary Cliffords proves the theorem.

The direct simulation does not need to search for the paired certificate. At a given mask, track the ordinary stabilizer tableau, use the affine support normal form to restrict the next \(F\), and check that its restriction is quadratic. Whenever it is, extend its phase to a quadratic on the whole computational space using an explicit linear coordinate section. This is polynomial work at each step. The theorem guarantees that this simulator cannot fail on a circuit accepted by the preceding test.

The converse is false on displayed gate lists. Start with \(H_x Z_x H_x\) and \(H_y Z_y H_y\) on separate zero wires, then use \(H_u,\mathrm{CCZ}(u,x,y),H_u\) and read \(Z_u\). For every fixed mask the \(x,y\) wires are classical basis bits before CCZ, and every primitive preserves the physical stabilizer state. The separated Hadamards are not consecutive-\(HH\) blocks, so the fixed paired reference retains all three independent support directions before CCZ. At zero shift \(d_x=d_y=0\), and the freshly introduced difference \(d_u\) is a fair old-reference measurement bit. The residual includes \(d_u a_x a_y\), varying quadratically on the base support, and cannot pass even after every shift is pinned.

This theorem is about the fixed test, not about the complexity of simulating arbitrary conditional stabilizer mixtures. In fact, even when every fixed mask preserves a stabilizer state, jointly aggregating many masks can be hard. The [exact squared-mass construction](FactorFaultMassCounting.md) has classical controls \(r\) that are fixed basis bits at each mask, so each of its cubic primitives is only quadratic on the actual physical states while its average squared readout remains counting-hard.

## 2. Enlarging to a finite list of reference tableaus can also be costly

Prepare \(H^{\otimes n}|0^n\rangle\) followed by CCZ on each of \(m\) independent triples, \(n=3m\). Put \(F(a)=\sum_{j=1}^m a_{3j-2}a_{3j-1}a_{3j}\). For the two-copy state at zero shift and after averaging the common uniform faults, the difference is uniform and conditioned on \(d\) the base is the single pure stabilizer state
\[
                  |\phi_d\rangle=2^{-n/2}\sum_a
                          (-1)^{F(a)+F(a+d)}|a\rangle .
\]
Indeed the same mask in both copies contributes \((-1)^{w\cdot d}\), constant in the base coordinate, and its average kills cross-difference coherences. The quadratic polarization of \(F(a)+F(a+d)\) uniquely specifies \(d\), one triple at a time. A Pauli acting on such a full-support real stabilizer state can change only the affine terms of the phase, not its quadratic polarization. Thus these \(2^n\) conditional states belong to \(2^n\) different Pauli orbits.

Suppose a representation keeps a classical difference label and, conditional on it, a mixture of Pauli transforms of \(K\) arbitrary real pure reference stabilizer states. This representation needs \(K\ge 2^n\) exactly, by the purity and distinct orbits just shown. More quantitatively, trace distance at most \(\epsilon<1/2\) from the indicated paired state requires
\[
                              K\ \ge\ (1-2\epsilon)\,2^n .
\]
For a difference \(d\) whose Pauli orbit is not represented, each permitted pure state has overlap squared at most \(1/2\) with \(\phi_d\). A proper affine support gives this by Cauchy–Schwarz against the full uniform amplitudes. A full-support state with a different quadratic polarization gives the stronger \(1/4\) by a rank-at-least-two quadratic Gauss sum. Measure the difference and then the corresponding projector onto \(\phi_d\). Let \(u\le K2^{-n}\) be the true probability of represented difference labels and \(p\) their probability in the approximant. The overlap of the two resulting distributions is at most \(\min\{u,p\}+(1-p)/2\le(1+u)/2\). Their total variation is at least \((1-u)/2\) and cannot exceed the input trace distance. This proves the inequality, allowing arbitrary reweighting of the classical labels.

In this example the larger group of affine monomial Clifford frames would have only \(m+1\) orbit types instead: full-support quadratic phases are equivalent under a linear change of variables and an affine phase exactly by their alternating rank, which here is twice the number of nonzero difference triples. So the count above specifically measures Pauli-reference orbits, not an arbitrary affine-frame or matrix-description count.

This does not exclude a compact **symbolic** representation with a data-dependent quadratic polarization, nor an evaluator that needs only one terminal scalar and never represents this intermediate density matrix. The contrast identifies precisely why a single common paired reference, or a short explicit list of them, cannot itself supply the desired general compilation. It does not rule out an equivalent decision circuit whose state never goes through the displayed intermediate form.

Run `python3 verify_factor_paired_reference_limit.py` in ordinary mode for exact examples and finite polarization/overlap checks.
