# Output-fibre cancellation and a finite-field exact simulation regime

A real quantum circuit can have exponentially many paths ending at the same output. Merely approximating the *average* sign of those paths does not generally approximate the Born probability: the interference normalization can amplify the error by an exponential factor. We give two deterministic, explicitly checkable regimes in which this issue can be avoided. Neither implies \(\mathrm P=\mathrm{BQP}\), and neither uses an oracle or advice.

1. For real Hadamard/CCZ circuits, a polynomial-time affine filter followed by exact Gaussian sums evaluates one Pauli-\(Z\) parity in \(2^\rho\operatorname{poly}(L)\) bit operations, where \(\rho\) is a computable, output-dependent contraction rank of the cubic phase tensor **after** the filter. The number of Hadamards, cubic terms, and even the unfiltered contraction rank can all grow without bound when the filtered rank is zero.
2. For circuits specified in an explicit characteristic-two extension-field representation, **a fixed number of field Fourier gates** and a polynomial degree bound on the tracked wire polynomials give deterministic exact simulation of any prescribed parity or algebraic output event. One such gate acts on an unbounded number of qubits; the argument counts points of a bounded-variable polynomial system, not \(2^{O(\# H)}\) paths. A three-round high-rank family also admits a direct character-sum estimate, including an exact one-coordinate parity formula.

**Relation to prior work.** [Montanaro](https://arxiv.org/abs/1607.08473) builds the cubic Hadamard path representation, identifies the normalization relevant to BQP (Proposition 8), and gives exact simulation by fixing a coordinate hitting set of cubic terms (Proposition 13). [Ji–Liu–Zhou](https://arxiv.org/abs/2606.18201) prove that Montanaro's separate minimum-circuit-width problem is NP-complete. [Amy](https://arxiv.org/abs/1805.06908) gives symbolic path-sum reductions, including eliminating Hadamard pairs by recognising interference patterns. Our parameter in §§1–2 uses common derivative kernels of the **measured output fibres**, not minimum circuit width or a raw variable hitting set. The fixed-characteristic arithmetic-geometry algorithms in §4 are due to [Lauder–Wan](https://arxiv.org/abs/math/0612147) and [Cheng–Rojas–Wan](https://doi.org/10.1016/j.jco.2022.101681); we use their existing point-counting theorems on the paired quantum paths. The standard Boolean polynomial translation of quantum paths also appears in [Dawson et al.](https://arxiv.org/abs/quant-ph/0408129).

## 1. Derivative directions and exact affine cancellations

Let \(C\) have gates in \(\{X,\mathrm{CNOT},H,Z,CZ,CCZ\}\), fixed computational-basis input, and \(h\) Hadamards. Use a fresh binary variable for the output of each Hadamard. The wire labels thereafter are affine functions of the path vector \(p\in V=\mathbb F_2^h\). A Hadamard on input bit \(u\) and output bit \(v\) contributes \(2^{-1/2}(-1)^{uv}\); the diagonal gates contribute signs of affine forms and their products. Hence the final (real) state is
\[
 2^{-h/2}\sum_{p\in V}(-1)^{f(p)}|Lp+c\rangle,\qquad
 f:V\longrightarrow\mathbb F_2,\quad \deg f\le3.
\]
The dense multilinear coefficients of \(f\), the binary matrix \(L\), and \(c\) are computable from the explicit circuit in polynomial bit time. For measured \(Z\)-parity with output vector \(a\), put \(\lambda(p)=a\cdot(Lp+c)\) and \(\lambda_0(p)=a\cdot Lp\). Expanding the square of the amplitude and pairing its two paths gives exactly
\[
 A:=\langle Z^a\rangle
 =2^{-h}\sum_{d\in D}\ \sum_{p\in V}
       (-1)^{\,f(p+d)+f(p)+\lambda(p)},\qquad D=\ker L .
 \tag{1}
\]
There is **no** extra factor \(2^{-\dim D}\). Equality of the two output strings, even when only one parity is measured, accounts for \(D\).

Let \(T(a,b,c)=\Delta_a\Delta_b\Delta_c f(0)\) be its alternating trilinear polarization, with \(\Delta_d f(x)=f(x+d)+f(x)\). This form is basis-independent; in multilinear coordinates it is the signed-free polarization of the cubic monomials over characteristic two. Its contraction \(\mathcal T_d=T(d,\cdot,\cdot)\) is the polar form of the quadratic \(\Delta_d f\).

The procedure maintains an affine set \(S=d_0+U\subseteq D\), initially \(D\), or detects that it is empty. From a basis of \(U\) and \(d_0\) compute
\[
 E(S)=\{e\in V: T(d,e,p)=0\ \text{for all }d\in S,\ p\in V\}.
\]
This is a linear subspace and is found by Gaussian elimination. For \(e\in E(S)\), translation \(p\mapsto p+e\) changes the exponent in (1) by the constant
\[
 \Delta_d\Delta_e f(0)+\lambda_0(e).
\]
If this is one, the inner sum vanishes. Further, for a fixed such \(e\), the polynomial \(d\mapsto\Delta_d\Delta_e f(0)\) is affine when restricted to \(S\): its polar form on the translation space \(U\) is \(T(e,\cdot,\cdot)|_{U\times U}=0\). For fixed \(d\), the same expression plus \(\lambda_0(e)\) is linear in \(e\in E(S)\), since its polar form there likewise vanishes and it is zero at \(e=0\).

Thus preserve only the simultaneous zeros of these affine functions for a basis of \(E(S)\). They can be computed exactly by evaluating each at \(d_0\) and its shifts by a basis of \(U\). This is a deterministic linear-system step, deleting only directions whose contributions are provably zero. Iteration to a fixed point takes at most \(h\) strict dimension drops (or termination by inconsistency). If \(S=\varnothing\), the answer is zero.

## 2. Collapse whole groups of directions, not just individual directions

For a nonempty final \(S=d_0+U\), set
\[
 R=\{r\in U:T(r,V,V)=0\},\qquad
 \rho=\dim U-\dim R .
\]
Choose a complementary space \(W\) to \(R\) in \(U\) by Gaussian elimination. The total for each \(w\in W\) is the Boolean exponential sum in the joint variables \((p,r)\in V\oplus R\) with exponent
\[
 f(p+d_0+w+r)+f(p)+\lambda(p).
 \tag{2}
\]
This is **quadratic in the joint variables**, not just quadratic when \(r\) is fixed. Its cubic polarization is the difference (over \(\mathbb F_2\), the sum) of \(T(p_1+r_1,p_2+r_2,p_3+r_3)\) and \(T(p_1,p_2,p_3)\); every term with at least one \(r_i\in R\) vanishes. Affine offsets do not change cubic polarization. Thus (2) is a single quadratic Gauss sum per coset, even for exponentially large \(R\).

For an explicit quadratic Boolean exponent, sum a chosen variable whose coefficient is an affine function of the others. This gives twice the sum restricted to that coefficient being zero, with no contribution if the condition is inconsistent. If the affine part is nonzero, eliminate one more variable by that linear condition; substitution preserves quadratic degree. Free variables contribute factors of two. This evaluates each integer sum with polynomially many bit operations. The bit sizes are polynomial in \(h+\log L\), including across the \(2^\rho\) cosets: all numerators count signed paths in a space of at most \(2h\) binary variables. After the factor \(2^{-h}\), (1) is exact. In particular \(\rho=O(\log L)\) suffices for the associated uniformly generated bounded-error decision problem to lie in P. No small-\(\rho\) statement is made for general circuits or all equivalent path descriptions.

A related error test uses individual derivative ranks. Let \(r(d)=\operatorname{rank}\mathcal T_d\). The normalized inner sum \(2^{-h}\sum_p(-1)^{\Delta_d f(p)+\lambda(p)}\) is zero or has magnitude \(2^{-r(d)/2}\). To see this, square the normalized sum and pair inputs by difference; only directions in the polar radical survive, and their remaining signs either cancel or all agree. Therefore omitting directions in \(B\subseteq S\) costs at most \(\sum_{d\in B}2^{-r(d)/2}\). For instance a certified common bound \(r(d)\ge 2(\dim U+t)\) off a retained set gives error at most \(2^{-t}\). Such a uniform rank certificate is a hypothesis, not an algorithm for finding all low-rank directions.

## 3. Three Fourier rounds and a high-rank finite-field family

The following calculations work over \(K=\mathbb F_{2^m}\) as well as \(K=\mathbb F_2\). Write \(q=|K|\), \(\chi(u)=(-1)^{\operatorname{Tr}(u)}\), and \(x\cdot y\) for the coordinate dot product over \(K\). If \(q=2\), \(\operatorname{Tr}\) is the identity. Let \(D_f\) be a diagonal sign gate with binary phase \(f(x)\) and \(F\) a simultaneous Fourier transform with entries \(q^{-n/2}\chi(x\cdot y)\) on \(n\) registers. The circuit starts at zero and has the gate order \(F,D_f,F,D_g,F\). For \(b,k\in K^n\) write
\[
 \gamma_f(b,k)=\mathbb E_x \big[(-1)^{\,f(x+b)+f(x)}\chi(k\cdot x)\big].
\]
A direct path calculation gives the final parity bias, for readout \(\chi(\ell\cdot z)\), as
\[
 A_\ell=\sum_{a\in K^n}\chi(a\cdot\ell)
                  \gamma_f(a,\ell)\gamma_g(\ell,a).
 \tag{3}
\]
Indeed the phase for the three path inputs \((x,y,z)\) is \(f(x)+g(y)+\operatorname{Tr}(x\cdot y+y\cdot z)\). Equality of final outputs imposes difference \((a,b,0)\); averaging over \(z\) imposes \(b=\ell\). The remaining terms separate in \(x,y\), including the constant \(\chi(a\cdot\ell)\). If \(\ell\ne0\), \(\gamma_f(0,\ell)=0\).

If both phases have Boolean degree \(\le3\) in any explicit binary basis and the quadratic derivative \(\Delta_\ell g\) has polar rank \(r\), then \(\gamma_g(\ell,a)\) is supported on an explicit affine space of \(2^r\) values of \(a\): its linear frequency must agree with the derivative's linear part on the radical, under the nondegenerate trace pairing. For those values, both factors of (3) are computable by binary quadratic sums. Thus the three-round parity is exact in \(O(2^r\operatorname{poly}(L))\), regardless of the size and structure of \(f\)'s set of cubic terms. This is a concrete example of the repeated affine filter. With only one phase layer, even an injective initial contraction \(d\mapsto\mathcal T_d\) on the pre-final Fourier variables is reduced to a single direction by the final Fourier variables. For example a phase formed by disjoint triples has initial contraction rank equal to their total number of binary coordinates.

**High rank with controlled interference.** For nonzero \(\alpha,\beta\in K\) on three field registers set
\[
 f(x)=\operatorname{Tr}(\alpha x_1x_2x_3),\qquad
 g(x)=\operatorname{Tr}(\beta x_1x_2x_3).
\]
Every nonzero directional quadratic derivative of either phase has binary polar rank \(2m\). For \(a\ne0\), the alternating form for \(f\) has, over \(K\) before taking trace, off-diagonal entries \(\alpha a_3,\alpha a_2,\alpha a_1\). This \(3\times3\) alternating matrix has rank two and kernel \(K a\). The nondegenerate trace pairing then gives rank \(2m\) over \(\mathbb F_2\).

Despite \(2^{2m}\) potentially surviving frequencies from the second phase alone, all nontrivial readout biases satisfy
\[
 |A_\ell|<5/q\quad(\ell\ne0),\qquad
 A_\ell=q^{-1}-q^{-2}\quad\text{if just one coordinate of }\ell\text{ is nonzero}.
 \tag{4}
\]
For the first statement test the radical shift \(x\mapsto x+ta\) in \(\gamma_f(a,\ell)\) for all \(t\in K\). Put \(u=\alpha a_1a_2a_3\). At \(x=0\) the derivative phase changes by \(\operatorname{Tr}(u(t+t^2)+t\,a\cdot\ell)\), since \((1+t)^3+t^3+1=t+t^2\) in characteristic two. Using \(\operatorname{Tr}(u t^2)=\operatorname{Tr}(\sqrt u\,t)\), viability requires \(a\cdot\ell=u+\sqrt u\). Similarly the other factor requires \(a\cdot\ell=v+\sqrt v\), where \(v=\beta\ell_1\ell_2\ell_3\). Thus \(u\in\{v,v+1\}\), since \(s+\sqrt s=0\) iff \(s\in\{0,1\}\). When at least two coordinates of \(\ell\) are nonzero, use them as the second and third coordinates and eliminate \(a_3\) via the affine condition \(a\cdot\ell=v+\sqrt v\). For each nonzero \(a_1\), either fixed \(u\) gives a quadratic equation in \(a_2\) with nonzero leading coefficient \(\alpha a_1\ell_2/\ell_3\), at most two roots. For \(a_1=0\) there are at most \(q\) possibilities in total, not \(q\) per \(u\). Thus at most \(4(q-1)+q\) candidates can contribute, and each has magnitude \(q^{-2}\) by the two ranks. This proves the strict \(5/q\) bound for this case.

For \(\ell=(l,0,0)\), \(l\ne0\), the second factor forces \(a_1=0\). For \((a_2,a_3)\ne(0,0)\), averaging over \(x_1\) in the first factor imposes a single nondegenerate affine equation in \((x_2,x_3)\), giving exactly \(1/q\). The second factor equals \(q^{-1}\chi(a_2a_3/(\beta l))\) by a two-variable character orthogonality calculation. Also \(\chi(a\cdot\ell)=1\). Thus (3) is
\(q^{-2}\big(\sum_{a_2,a_3\in K}\chi(a_2a_3/(\beta l))-1\big)=q^{-1}-q^{-2}\).
Permute registers for the other coordinate cases. Smallness of each parity does not assert small total variation distance of the full output distribution.

An [addendum on affine-coset biases](FactorOutputFibreCosetPrecisionAddendum.md) shows why selecting the lowest surviving derivative rank or asking for relative precision can already be hard in a restricted three-round family, even when the additive approximation is deterministic polynomial time.

## 4. Fixed-dimension field-path reduction to exact point counts

A field-level description achieves exact simulation beyond the binary rank bounds. Let \(K=\mathbb F_{2^m}\) be presented by an explicit binary irreducible polynomial. A register stores a field element with \(m\) qubits. Allow:
* a Fourier gate on a single field register, whose kernel is \(q^{-1/2}\chi(uv)\);
* explicit affine register permutations, and optionally reversible elementary polynomial shears, for example \(x_i\mapsto x_i+P(x_{\ne i})\), with others unchanged;
* diagonal phase gates \((-1)^{\operatorname{Tr}(P(x))}\) specified by field polynomials.

These have ordinary uniform qubit implementations. The Fourier gate is binary Hadamards and a linear transformation from the trace pairing. An affine permutation uses CNOT and \(X\); polynomial arithmetic and trace can be computed with reversible arithmetic and clean computation/uncomputation, as can each shear. Field arithmetic is polynomial in the bit description of coefficients and the irreducible polynomial. The theorem applies to the given register description, not to recognizing an equivalent field representation from arbitrary qubit gates.

Suppose the number \(k\) of such single-register Fourier occurrences is fixed, and the total degrees of tracked wire polynomials and accumulated phase are bounded by \(D=\operatorname{poly}(L,m)\). Gate polynomials and any requested algebraic event have explicit descriptions and polynomially bounded degrees. The tracking condition is automatic for affine permutations and diagonal phases of bounded degree. With nonlinear shears it must hold throughout symbolic substitution. For fixed \(k\), tracking dense polynomials in \(\le k\) variables, and checking their degree bounds, is deterministic polynomial time: at a substitution before cancellation one need not exceed the product of the displayed gate degree and the current wire degree. In particular input polynomials encoded by huge binary exponents with no degree bound are not covered.

Use one fresh field variable per Fourier gate and accumulate the polynomial of trace phases. The exact state is
\[
 q^{-k/2}\sum_{t\in K^k}\chi(P(t))\,|Y(t)\rangle ,
\]
where \(Y\) is the vector of final field wire labels. For any output event specified by common zeros of explicit field polynomials \(G_i(Y)\), define the set \(S\subseteq K^{2k}\) given by \(Y(t)=Y(t')\) and \(G_i(Y(t))=0\). One may take no event constraints. The unnormalized signed count for the parity \(\chi(\ell\cdot Y)\) within that event is
\[
 N_1-N_0,\quad  N_0=|S|,\quad
 N_1=\#\{(t,t',z):(t,t')\in S,\ z^2+z=P(t)+P(t')+\ell\cdot Y(t)\}.
 \tag{5}
\]
The map \(z\mapsto z^2+z\) has kernel of size two and image the absolute-trace-zero subspace. Indeed it is binary linear, \(\operatorname{Tr}(z^2+z)=0\), and the trace is a nonzero linear map. Each pair in (5) consequently contributes \(+1\) or \(-1\) to \(N_1-N_0\) according to its exact phase. Dividing by \(q^k\) gives the unnormalized parity expectation. For \(\ell=0\) it gives the event probability. With no additional event, a single binary linear output bit probability is \((1\pm A_\ell)/2\). A prescribed full output amplitude is handled the same way with single paths, condition \(Y(t)=y\), and prefactor \(q^{-k/2}\).

Systems in (5) have \(2k\) or \(2k+1\) field variables and polynomially bounded degree, even if the number of output registers or algebraic constraints grows. [Cheng–Rojas–Wan, Theorem 1.1](https://www.math.uci.edu/~dwan/computzeta.pdf) computes the zeta function of a system of \(s\) equations in \(r\) variables, each of degree at most \(d\), in \(s\,p(r^r d^r\log q)^{O(r)}\) deterministic bit operations for characteristic \(p\). Its first series coefficient is the exact \(K\)-point count. Here \(p=2,r\le 2k+1\); hence, including symbolic construction and exact normalization, the cost is polynomial in \(L,m,D\) for fixed \(k\). No smoothness assumption or unimplemented point-count oracle is needed for the **theorem**; the small verifier does not implement the cited large point-counting algorithm. One can also compute any prescribed joint event of \(O(\log L)\) separately specified binary linear bits by expanding its indicator into a polynomial number of parities. No efficient exact full-sampling claim is made for arbitrary bit-prefix conditionings.

The two-phase example of §3 has nine single-register field Fourier gates and degree at most three, so its parities are in fact exactly computable by (5), independent of (4), even though each nonzero cubic derivative has growing rank. The Boolean path simulators above do not automatically obtain this field compression for arbitrary Hadamard/CCZ circuits; their number of required field variables or degrees can be large. Approximate counting at the normalization needed for general bounded-error quantum circuits is still unresolved here.

## Checks

Run `python3 verify_factor_path_fibre_bqp.py` without optimization. It compares the binary path and derivative formulae against exact state evolution, checks the affine filter and grouped quadratic elimination, compares trace-cubic ranks and parity estimates in small extension fields, and directly enumerates the Artin–Schreier point-count translation on finite circuits. These checks test the identities and signs, not a replacement for the cited point-count complexity theorem.
