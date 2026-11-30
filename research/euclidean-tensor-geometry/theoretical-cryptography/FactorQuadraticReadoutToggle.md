# Compile a fixed single-bit bias from the readout's relative reversible map
**Result.** For a fixed all-plus input, a cubic phase followed by a nonlinear reversible circuit can have an exact scalar contraction without requiring a small-state description of the reversible circuit. The certificate is on the **conjugated readout toggle**, not on the full reversible circuit or its unitary operator. The positive example has 96 wires, 760 Toffoli gates and a non-negligible exact bias. This is not asserted to describe either frozen alternating word.

## Direct formula for the measured scalar
Let the input be \(|+\rangle^{\otimes n}\), apply a true Boolean phase \((-1)^{f(x)}\) with \(\deg f\le3\), then a specified classical reversible permutation \(P\), for example a Toffoli/CNOT/NOT circuit. Measure \(X_t\), equivalently a final \(H_t\) then \(Z_t\). Set \(T_t(y)=y+e_t\). The exact output bias is
\[
 b=2^{-n}\sum_x(-1)^{f(x)+f(\tau(x))},\qquad
                 \tau=P^{-1}T_tP .
\]
It follows by pairing each amplitude with the amplitude whose output label has the target bit toggled. Thus high-degree pieces of \(P\) that commute with this measurement can cancel without knowing any amplitudes.

A useful structure is an exact representation
\[
             \tau(x)=x+a_0+\sum_{i=1}^r a_i q_i(x)
\]
where each \(q_i\) has Boolean degree at most two and the vectors \(a_i\) can have any physical support. There is no need that the individual gates alter only these displacement directions, nor that the full forward permutation has low Boolean degree. The rank \(r\) is the binary coefficient rank of the nonconstant coordinate functions of \(\tau(x)-x\).

To compute \(b\), condition on \(q(x)=u\in\mathbb F_2^r\). In that summand the displacement is the constant \(a(u)=a_0+\sum_i u_i a_i\). A cubic Boolean polynomial changes by at most a quadratic under a fixed translation, so \(f(x)+f(x+a(u))\) is quadratic. The exact condition on the potentially nonlinear selector functions costs only their finite character sum:
\[
 1_{\{q(x)=u\}}=2^{-r}\sum_{v\in\mathbb F_2^r}(-1)^{v\cdot(q(x)+u)}.
\]
Consequently there are at most \(4^r\) ordinary binary quadratic Gauss sums. Each is calculated by elimination with exact sign and powers of two. This is an exact physical **single** measurement contraction; no trace-distance approximation to the full state is used.

## A verifiable input certificate, not a symbolic-identity oracle
Given the actual reversible gate list, propagate only \(T_t\) back through it, storing the Boolean polynomials \(d_j(x)\) in the current relative transformation \(x+d(x)\). A Toffoli (or lower order) gate uses target \(p\), distinct control set \(C\), and \(m(x)=\prod_{i\in C}x_i\), so \(G(x)=x+e_p m(x)\) and is its own inverse. Conjugating \(x+d(x)\) by \(G\) changes the difference vector to
\[
          d(Gx)+e_p\left(m(x)+\prod_{i\in C}(x_i+d_i(Gx))\right).
\]
This expression needs only substitution of \(x_p+m(x)\) into the sparse square-free polynomials and a local product of the few control coordinates. It is exact even if the unobserved parts of the forward permutation are complicated. Enforce given support/work caps at each step, using binary symmetric differences to combine cancellations before checking final degree. If the scan succeeds its relative map is witnessed by the actual gate list; otherwise it refuses rather than assuming a low-degree form from sample values. Compute the final nonconstant coefficient rank by binary elimination.

Under a polynomial ANF work cap, the construction plus measurement needs \(\operatorname{poly}(n,\text{input size},\text{cap})\,4^r\) exact time, with polynomial bit lengths. The cap and a small \(r\) are separate checked conditions; the theorem is not a claim of efficiently recovering sparse relative maps from every circuit.

## A concrete nonlinear case
In the 96-wire example a first reversible prefix adds \(t x_a x_b\) to one collection of target wires and \(t x_c x_d\) to another. Each three-control update is implemented with four ordinary Toffolis using a borrowed scratch bit, restored without assuming its input value. Then a 400-gate arbitrary reversible suffix has no use of \(t\) as a control but may use it as a target, so that suffix commutes with \(T_t\) while still moving and mixing many other output labels. Its entire effect cancels in the relative readout scan. The remaining relative displacement has two truly quadratic control functions and many nonzero physical components.

The complete case uses 1,650 actual cubic phase terms and 760 ordinary Toffolis. Its exact conjugation has rank \(r=2\), maximum intermediate coordinate support 2 and degree 2 in the measured relative map, and takes 16 quadratic sums. The exact physical bias is
\[
                         79164837199871/140737488355328 ,
\]
approximately 0.5625. Thirty small independent physical-label checks compare **every** output-to-input permutation pair with the certified \(\tau\), and compare the contracted bias to the full signed array, not just the final scalar.

This can simulate many true gates that affect the forward state; it is not an assumption that the gate count or the displacement support of the forward operation is small. For the unmodified frozen phase/H alternations, no such phase-then-relative-permutation scalar certificate is supplied here. In particular this positive construction does not imply that those two examples or general BQP computations are efficiently simulable. No frozen benchmark is justified until a comparable relative structure is actually recognized there.
