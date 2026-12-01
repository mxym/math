# Stable depolarization continuation: a white-box reduction and two distinct obstructions

The target is the complete constant-gap decision problem for zero-input quantum circuits. This note studies one specific possible bridge: use a fixed amount of independent local depolarization, preserving the *physical* accepting bit, and extrapolate its polynomial in the noise survival parameter from efficiently accessible high-noise coefficients. There is a deterministic bit-polynomial algorithm if a compiler gives a polynomial analytic bound along the whole path. Single-bit readout and excellent real-noise robustness do not supply that bound. Changing the output to low rank restores an analytic norm bound but can destroy the physical gap.

The setting is different from average-input or random-circuit guarantees. For related Pauli-path simulation see [Schuster, Yin, Gao and Yao](https://arxiv.org/abs/2407.12768) and [González-García, Cirac and Trivedi](https://arxiv.org/abs/2407.16068). The independent-error threshold literature, e.g. [Aharonov--Ben-Or](https://arxiv.org/abs/quant-ph/9906129), concerns physical robustness, not bounds on the complex interpolation used here. For a distinct sampling obstruction in quantum error mitigation see [Takagi et al.](https://arxiv.org/abs/2109.04457).

## 1. Full-circuit coefficient access

Let \(G_1,\ldots,G_T\) be an explicit finite-algebraic gate table, of arity at most the fixed \(k\), from \(|0^n\rangle\) to single output \(Z_f\). This includes the [real universal Hadamard--Toffoli setting](https://arxiv.org/abs/quant-ph/0301040); unused wire labels can be removed or compressed. At each actual location with support \(S\), apply the ideal gate followed by
\[
 {\cal D}_{S,z}=\Pi_S+z(I-\Pi_S),\qquad
 \Pi_S(A)=2^{-|S|}I_S\otimes\operatorname{Tr}_S A .
\]
No noise is applied at unlisted locations. For real \(0\le z\le1\), this is joint depolarization on the gate's support, with identity probability \(z\); it is not the product of independently depolarized wires. The same formula defines an entire polynomial in the common complex parameter \(z\). Denote the actual \(Z_f\) bias by \(b_C(z)\); ordinary probability of output 1 is \((1-b_C(z))/2\).

**Coefficient lemma.** The first \(d+1\) Taylor coefficients at 0 can be calculated in \((4^k-1)^{O(d)}\operatorname{poly}(T,n,d)\) bit operations for the displayed fixed gates. In the backward Pauli expansion, skip any gate whose support has identity in the current Pauli. Otherwise conjugation produces a local traceless Pauli combination and the depolarizer multiplies it by \(z\). There are at most \(4^k-1\) children, and their coefficients have Euclidean norm one. Every branch that survives to input contributes its depth in these *active encounters*, not the total number of gates. Stop immediately before a branch would acquire its \((d+1)\)-st factor of \(z\). At input keep only Pauli strings of \(I,Z\), with the correct signs. Naive scanning of the gate list per branch suffices; for \(H,X,\mathrm{CNOT},\mathrm{Toffoli},I\) the local transfer coefficients are in a fixed number field with uniformly bounded denominators. Products and sums at exploration depth \(d\) have polynomial bit length. For any fixed finite algebraic gate set the same argument uses its fixed compositum.

As a direct limited positive result, the total magnitude of degree-\(j\) leaves is at most \((\sqrt{4^k-1})^j\). This gives a worst-case deterministic additive approximation at any fixed \(0\le r<1/\sqrt{4^k-1}\) to inverse-polynomial error, with no disorder or random inputs. It need not preserve the noiseless gap.

**White-box bridge.** Fix rational \(0<r_*<1\) and \(\delta>0\), a constant gap \(\gamma>0\), and polynomial \(M\). Suppose a uniform deterministic polynomial compiler constructs an explicit bounded-arity word \(W_C\) from every promised input \(C\), with \(b_{W_C}(r_*)\) on the correct side of zero by at least \(\gamma\) (flip the accepted sign if desired), and
\[
       |b_{W_C}(z)|\le M(|W_C|)
       \quad\hbox{on the fixed complex \(\delta\)-neighborhood of \([0,r_*]\).}
\]
Then \(\mathrm{PromiseBQP}\subseteq\mathrm{PromiseP}\); in particular \(\mathrm{P}=\mathrm{BQP}\) for total languages. Neither premise replaces the source word by a supplied evaluated amplitude. The simulator needs only the new word and the known constants, not a certificate that lists gate derivatives.

One can extrapolate along a fixed chain of disks. For example choose rational radius \(R<\delta\), centers in \([0,r_*]\) with successive separation at most \(R/8\), and with the final center \(r_*\). Write each series in the variable \((z-c)/R\). Its coefficients are bounded by \(M\) by Cauchy. Given coefficients through degree \(K\) with errors at most \(e\), translate that polynomial to the next center and keep only degrees through \(j=\lfloor K/8\rfloor\). On the disk of scaled radius \(1/4\) at the next center, the old variable has modulus at most \(3/8\). The old tail contributes at most \(2M(3/8)^{K+1}\), and existing coefficient errors contribute at most \(2e\). By Cauchy on this smaller disk, each new coefficient error is at most \(4^j[2M(3/8)^{K+1}+2e]\). For \(j\ge1,\ K\ge8j\), an error budget \(4M2^{-K}\) is carried to below \(2M2^{-j}\), leaving room for rounding to budget \(4M2^{-j}\). There are a constant number of translations, so initial and final degrees are \(O(\log(M/\varepsilon))\) at error \(\varepsilon<\gamma\). Initial coefficients are supplied by the coefficient lemma. Dyadic rounded coefficients, rational translations and powers require only polynomial bit cost; the scaling radius is a known constant. The same reasoning works with an enclosing fixed disk and direct Taylor truncation.

## 2. First-contact mixing forbids a low-rank physical replacement

This part applies to all gate tables and arbitrary, even entangled, readout effects \(E\), not just a one-qubit observable. Drop unused wires, let \(m\) count distinct touched wires, and use Hilbert--Schmidt norm without dimension normalization. If a gate first touches \(f\) completely fresh wires, the preceding complex operator is \(\rho_{\rm old}(z)\otimes|0^f\rangle\langle0^f|\) on old and newly contacted wires (other untouched product factors can be suppressed). The projection \(\Pi_S\) has norm on this operator at most \(2^{-f/2}\) times its previous norm. Indeed, the partial trace over the old part of \(S\) has norm at most \(2^{(|S|-f)/2}\) on Hilbert--Schmidt space, while tensoring the normalized identity on \(S\) multiplies norm by \(2^{-|S|/2}\). Because \(\Pi_S\) and \(I-\Pi_S\) are orthogonal, at \(|z|\le1\) this location multiplies the bound by
\[
  (|z|^2+(1-|z|^2)2^{-f})^{1/2}.
\]
Ideal local conjugation preserves norm and commutes with the local projection. Every other location is a contraction. At least \(m/k\) first-contact locations occur, so the final complex operator satisfies
\[
 \|\rho_C(z)\|_2
 \le \prod_{j:f_j>0} (|z|^2+(1-|z|^2)2^{-f_j})^{1/2}
 \le \left(\frac{1+|z|^2}{2}\right)^{m/(2k)} .
\]
The same estimate bounds \(|\operatorname{Tr}(E\rho_C(z))|/\|E\|_2\) for Hermitian \(E\). A physical effect \(0\le E\le I\) of polynomial rank (or just polynomial \(\|E\|_2\)) cannot have acceptance bounded below by a constant on real \(r_*<1\) when \(m\gg\log T\). More quantitatively, such acceptance \(\ge c\) forces \(\|E\|_2\ge c[2/(1+r_*^2)]^{m/(2k)}\). In particular the noiseless echo reduction to a rank-one return is not a constant-noise gap reduction under these exact rules. This is not a prohibition on partial readouts with exponentially large global norm, on resets of already contacted wires, or on new models of noise.

## 3. Native majority breaks bounded continuation in every fixed tube

Use only \(X,\mathrm{CNOT},\mathrm{Toffoli}\), and when useful an explicit idle \(I\); every actual operation is separately noisy on its listed support. There is no noiseless majority primitive. For independent diagonal input bits with \(Z\) biases \(A,B,C\), the three gates
\[
  \mathrm{CNOT}_{a\to b},\quad
  \mathrm{CNOT}_{a\to c},\quad
  \mathrm{Toffoli}_{b,c\to a}
\]
return bias on \(a\) equal to \((z^3 A+z^3 B+z^2 C-z^3 ABC)/2\). To check the distinct powers, the backward output \(Z_a\) gains one factor \(z\) at the final location. Its Toffoli expansion is \((Z_a+Z_aZ_b+Z_aZ_c-Z_aZ_bZ_c)/2\), so every term meets the second location. After second CNOT conjugation, the \(Z_aZ_c\) term becomes \(Z_c\), which misses the first location. The other terms meet all three, and first CNOT conjugation leaves precisely \(Z_a,Z_b,Z_c,Z_aZ_bZ_c\). These identities hold at complex \(z\) by linearity, or by polynomial identity from real \(z\).

Independent equal triple biases \(a\) therefore give a physical recursion
\[
        F_z(a)=\lambda(z)a-\mu(z)a^3,\qquad
        \lambda(z)=z^2(1+2z)/2,\quad \mu(z)=z^3/2 .
\]
Disjoint subtree leaders are independent before a merge, even if correlated with their own garbage. Blocks never interact again except through their leaders, so this recursion is exact without conditioning. Fix \(u=200\) (any sufficiently large even constant works). At each leaf, first use two disjoint chains of \(u\) actual \(X\)'s on distinct zero bits and a single \(X\) on a third bit. Their biases are \(z^u,z^u,-z\). Apply the majority word once to obtain leaf bias
\[
             a_0(z)=\frac{z^3}{2}\bigl(2z^u-1+z^{2u+1}\bigr).
\]
At depth \(D\) use \(3^D\) such leaf gadgets in a ternary tree and define \(a_D(z)=F_z^D(a_0(z))\). The word has \(T_D=(2u+4)3^D+3(3^D-1)/2\) native gate locations.

For every real \(r\in[9999/10000,1]\), Bernoulli's inequality makes \(a_0(r)>1/2\). On \([1/2,1]\), \(F_r\) is increasing, has \(F_r(1/2)\ge1/2\), and \(F_r(1)\le1\); hence \(a_D(r)\ge1/2\) at all depths. If desired, append either a noisy idle or a noisy \(X\) on the leader, giving opposite physical outcomes of biases \(+r a_D(r)\) and \(-r a_D(r)\), comfortably within the \(1/3,2/3\) acceptance promise throughout this real interval. The noiseless word has the same decision. Their low-degree coefficients of the bias are identically zero below \(2D+4\), since the leaf has order 3, each merge increases it by 2, and the terminal gates increase it by 1.

Nonetheless there is a fixed \(q\in(99/100,9999/10000)\) such that **for every open neighborhood \(V\) of \(q\)** one fixed \(z_V\in V\) has \(|a_D(z_V)|\ge \exp(c_V T_D)\) for all sufficiently large \(D\), with \(c_V>0\). The same is true after the nonzero terminal factor. In particular no common polynomial bound on any fixed complex tube covering \([0,9999/10000]\) follows from real gap robustness. The point can be taken arbitrarily close to the real axis; this does not depend on requiring a large round disk.

Here is an escape proof. The strictly increasing bracket in \(a_0(z)\) has one simple positive zero \(q\) in the stated interval: at \(99/100\) use \((1-.01)^{200}\le e^{-2}<1/4\), and at the other endpoint use Bernoulli's inequality. Then \(\lambda(q)>1\) and \(\mu(q)>0\). In a fixed complex neighborhood of \(q\), arrange \(|\mu(z)|\ge2/5\), \(|\lambda(z)|\le2\). For any \(|w|\ge4\) this gives \(|F_z(w)|\ge |w|^3/4\); once an iterate has magnitude 4, the sequence of magnitudes divided by 2 is bounded below by successive cubing.

Start instead at the target \(4i\) and iterate the inverse at \(q\) along the positive imaginary axis. There is a unique inverse there because \(F_q(iy)=i(\lambda(q)y+\mu(q)y^3)\). The inverses shrink at least geometrically; their derivatives are nonzero. Follow finitely many of these inverse solutions analytically in \(z\) by the implicit function theorem until reaching an arbitrarily small vicinity of zero. In this vicinity the local analytic inverse of \(F_z\) has derivative \(1/\lambda(z)\) at zero and, after shrinking the common neighborhoods, contracts modulus by some \(\theta<1\) uniformly in \(z\). Thus one can define analytic preimages \(h_d(z)\) of \(4i\), with \(F_z^d(h_d(z))=4i\), converging uniformly to zero on a fixed smaller closed disk about \(q\). Choose a closed subdisk inside \(V\) whose boundary avoids the simple zero of \(a_0\). For all sufficiently large \(d\), \(|h_d|<|a_0|\) on its boundary; Rouché's theorem gives \(z_V\) inside with \(a_0(z_V)=h_d(z_V)\). Its \(d\)-th iterate is \(4i\), so for \(D\ge d\),
\[
                      |a_D(z_V)|\ge 2\cdot 2^{3^{D-d}} .
\]
Since \(T_D=\Theta(3^D)\), this yields the stated exponential lower bound. The real-axis physical bound and the complex growth concern exactly the same native word family.

## 4. What is open

A specially designed compiler with a stable analytic response could still suffice by section 1. The example is white-box and can itself be recognized and solved directly, so it is not a separation, not a lower bound on every extrapolation method, and not a claim about any particular quantum fault-tolerant compiler. It rules out obtaining the necessary fixed-neighborhood bounds **just** from unitality, bounded support, one-bit readout, and gap preservation at a fixed positive noise level. The universal first-contact bound explains why imposing low global effect norm in its place would remove the constant physical signal on wide words. The remaining potentially useful bridge would require an identifiable compiler invariant not implied by these physical conditions.
