# Primal–dual signed Gauss blocks and a paid weighted-quadratic contraction

For the [conditional private quadratic blocks](FactorTerminalCubicBlocks.md),
a complementary dual calculation can keep signs while removing
Fourier terms forbidden by the radical of the public quadratic.
The exact cost is controlled by the smaller of a primal parity
rank and a dual nullity. More generally the dual form is a
single **independently weighted quadratic** even when both
exact counts are enormous. Factoring out the public Gaussian
attenuation, and optionally a product of selected pivot
probabilities, gives a deterministic additive algorithm at
the resulting physical numerical scale. This applies to a
fixed public quadratic with verified private blocks, not the
variable-quadratic echo census or arbitrary BQP circuits.

The primal/dual support calculation, its weighted upper bound,
and the four-Hadamard test below were supplied by a companion
project research note. They are independently replayed here.
The weighted phase conversion and partial-pivot contraction
are the additional steps of this note.

## 1. Keep the signed terms on the right affine space

After the private block sums, signs on the two possible
parity values can be pulled into the public quadratic.
Discard normalized constant-one factors, evaluate constants,
and let \(M_0\) be the product of the nonzero absolute
envelopes paid in that step. The remaining scalar is
\[
 \beta=\Gamma' M_0\,\mathbb E_z(-1)^{R(z)}
                         \prod_{j=1}^J h_j(a_j^\mathsf T z) ,
\]
where \(z\) is a fair uniform word, \(R\) is quadratic,
and \(h_j\) has entries \(1,q_j\) in either order,
\(0\le q_j\le1/2\). The \(a_j\)'s are public parity
directions, not necessarily independent. Their span
has rank \(k\). Let \(B_R\) be the polar of \(R\),
\(r=\operatorname{rank}B_R\), and \(K=\ker B_R\).

For selector \(s_j=0,1\), the Walsh coefficient of the
\(j\)th factor is \(c_j(0)=(1+q_j)/2\) or
\(c_j(1)=\pm(1-q_j)/2\), the latter sign depending
on which parity value is favored. Thus the absolute
selector weights form independent probabilities
\(\Pr(s_j=1)=p_j=(1-q_j)/2\in[1/4,1/2]\).
The sign of their product is a linear phase in \(s\).

Use a basis \(u_i\) of \(K\), and form
\[
         H_{ij}=a_j^\mathsf T u_i,\qquad
         b_i=R(u_i)+R(0).
\]
The data Gauss sum with added linear frequency
\(\ell_s=\sum_j s_j a_j\) is zero unless \(Hs=b\).
Indeed a shift by a radical vector multiplies
its sign by that character; exact support follows
also by eliminating the nondegenerate polar pairs.
On satisfying selectors the Gauss sum has
magnitude \(2^{-r/2}\) with its actual sign.
If the linear system is inconsistent the scalar
is exactly zero, before enumerating anything.

To calculate the sign uniformly as a quadratic
function of selector bits, choose a complement
\(W\) to \(K\). Its polar is nondegenerate.
Let \(v_s\) be the linear function of \(s\)
obtained by \(B_{R|W}(v_s,\cdot)=\ell_s|_W\).
Completing the square on \(W\) adds the sign
\(R(v_s)+R(0)\) to the already computed Gauss
sign of \(R|_W\). Include also the product sign
of the selected \(c_j(1)\)'s. This gives a
quadratic \(Q(s)\) on the entire selector space,
with the exact equation
\[
 \boxed{\displaystyle
 \beta=\Gamma'M_0\,2^{-r/2}
     \mathbb E_{s\sim\prod{\rm Bern}(p_j)}
                  (-1)^{Q(s)}\,{\bf1}_{Hs=b}.}                     \tag{1}
\]
On invalid selectors the extension \(Q\) is harmless.
This use of ordinary binary quadratic forms is
consistent with the signed stabilizer description of
[Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125).

Writing \(h=\operatorname{rank}H\), exact enumeration
uses \(2^{J-h}\) satisfying selector words if
consistent. The original primal algorithm enumerates
\(2^k\) public parity fibres. Use the smaller, with
polynomial overhead and polynomial-size dyadic
numbers for the original local Gauss coefficients.
Consistency is not enough to conclude nonzero:
the surviving signs in (1) can still cancel.

For any independent column set \(P\) of \(H\),
condition on the other selectors. At most one
assignment to \(P\) is consistent. Each forced
selector has probability at most
\(\alpha_j=1-p_j=(1+q_j)/2\). Therefore
\[
        |\beta|\le |\Gamma'|M_0\,2^{-r/2}
                                          \prod_{j\in P}\alpha_j.  \tag{2}
\]
Pick a full basis of minimum product by ordinary
weighted binary matroid greedy if only this bound
is needed; sorting the exact \(\alpha_j\)'s suffices.
The unweighted full-basis screen
\(2^{-r/2}(3/4)^h\) is no larger than the unweighted
primal \((3/4)^k\): restriction of parity covectors
to \(K\) kills at most \(r\) independent
directions, so \(k-h\le r\), and \(2^{-1/2}<3/4\).
The best weighted basis bounds on the two sides
need not be ordered; both can be tested.

## 2. A deterministic weighted contraction at the reduced scale

Equation (1) is not restricted to small \(J-h\).
Insert one independent fair bit per independent
residual equation and use the exact identity
\({\bf1}_{Hs=b}=\mathbb E_u(-1)^{u^\mathsf{T}(Hs+b)}\).
Then (1) is a single degree-two sign on independent
coordinates with all nonzero Bernoulli atom
probabilities at least \(1/4\), at physical scale
\[
                             S_0=|\Gamma'|M_0\,2^{-r/2}.
\]
Apply the
[weighted quadratic cut-rank contraction](FactorCubicFrameRounding.md).
Briefly, with a fixed atom floor \(\lambda>0\), a
one-bit-block cut of quadratic rank \(R_c\) bounds
the squared weighted magnitude by
\((1-2\lambda^2)^{R_c}\). If some cut certifies
smallness at the requested normalized tolerance,
return zero; otherwise the logarithmic cut ranks
give an exact signed dynamic program. This is a
deterministic additive approximation with time
polynomial in the written input and
\(\max(1,S_0/\epsilon)\), with the fixed atom-floor
constant in the exponent. It is not a relative
approximation. It can be polynomial where
\(|\Gamma'|M_0\) is exponentially large.

One can also pay part or all of the product in (2)
before that contraction. Let \(P\) be any independent
subset of syndrome columns, \(T\) the other selectors.
A binary row operation solves those pivot selectors
as \(s_j=L_j(s_T)\) for affine \(L_j\), and leaves
\(h-|P|\) independent residual syndrome equations
on \(s_T\). An inconsistent original system was
already removed. After substitution \(Q\) is still
quadratic, but \(\Pr(s_j=L_j(s_T))\) must be retained
in the mass. Exactly,
\[
 \Pr(s_j=L_j)=\alpha_j
      \mathbb E_{v_j\sim{\rm Bern}(p'_j)}
                       (-1)^{v_j L_j},\qquad
             p'_j=\frac{q_j}{1+q_j}.                              \tag{3}
\]
Indeed at \(L_j=0\) the right side is \(\alpha_j\);
at \(L_j=1\) it is \(\alpha_j(1-2p'_j)=p_j\).
In particular \(q_j=0\) has a deterministic
auxiliary bit and causes no new variable. Use
independent fair equation characters for the
remaining syndrome. Altogether this is another
exact independently weighted **quadratic**
signed representation, at scale
\[
                  S_P=S_0\prod_{j\in P}\alpha_j .                 \tag{4}
\]
No normalization by the *actual probability* of
the syndrome is performed.

For any fixed \(q_{\min}>0\), if absorbed pivots have
\(q_j=0\) or \(q_j\ge q_{\min}\), then all nondeterministic
variables in the new expectation have an atom floor
\(\min(1/4,q_{\min}/(1+q_{\min}))\).
Thus the same deterministic additive scheme takes
time polynomial in the written instance and
\(\max(1,S_P/\epsilon)\). One may absorb a minimum
product basis among eligible columns and leave other
equations in the fair-character form. For arbitrary
ratios (1), the exact dual and its screen (2) still
hold, and using no absorption always gives the
\(S_0\) approximation. The stronger time guarantee
at (4) is **not** claimed for ratios tending to zero
through nonzero absorbed pivots. Their rational
table entries still have polynomial bit length.

These conversions rely on a fixed public polar and
on an explicitly verified product of private
conditional Gauss factors. They do not apply to the
[general conditional echo chart](FactorSignedGaussCensus.md)
without another structural proof.

## 3. Two actual normalization checks

*Four-Hadamard path.* The real zero-to-zero matrix entry
of \(H^4\) on each of \(J\) wires is one. Keeping the
three intermediate fair words \(x,y,z\), rather than
simplifying \(H^2\) first, gives true path prefactor
\(2^J\) and sign \(\sum_j y_j(x_j+z_j)\).
The average over \(y_j\) gives \(h_j(t)={\bf1}_{t=0}\)
at \(t=x_j+z_j\). The public phase is zero, \(r=0\),
and \(k=h=J\). The primal certificate is one
and its default exact branch has \(2^J\) responses.
The dual has only \(s=0\), and the absorbed product
is \(2^{-J}\), exactly paying the physical scale.
This is a Clifford sanity check, not a hard circuit.

*Both exact counts large, but the physical public rank
pays the multiplier.* Take \(m\ge2\) public pairs
\((x_i,z_i)\) with \(R=\sum_i x_i z_i\), and
the \(m+1\) independent parities
\(x_1,z_1,x_2,\ldots,x_m\). Each normalized
factor has values \(1,1/2\), for example as the
signed average of two fair private bits with their
matching product enabled by the parity. Here
\(r=2m\), \(k=J=m+1\), and \(H\) has no rows.
The exact enumeration counts are both \(2^{m+1}\).
At \(\Gamma'=2^m,\ M_0=1\), the old primal
screen \(2^m(3/4)^{m+1}>1\), whereas the
new weighted scale \(S_0=1\).
The dual quadratic is exactly \(s_1s_2\)
on independent bits of parameter \(1/4\).
Its mean is \(7/8\), evaluated directly by the
weighted method in a rank-one cut.

This is a genuine physical signed representation:
prepare the independent \(s\)'s as reversible AND
of two fair bits each, and read the one-bit
interference of phase \(s_1s_2\). Its true value
is the right side of (1) at scale one. The reverse
Walsh identity for the matching \(R\) gives precisely
the displayed normalized representation on the public
bits with prefactor \(2^m\); no postselection is used.
The deliberately structured test shows rather
than assumes that an exponentially large factor
can be paid before approximation. It does not
claim a speedup over recognizing the simple
physical fixture itself.

## Replay

Run `python3 verify_factor_dual_gauss_blocks.py`
in the full research directory without `-O`.
It uses direct public summation against signed
affine dual enumeration on 350 exact instances,
including 33 inconsistent and 24 further signed
zero cases. On consistent systems it tests no,
full, and partial pivot absorption by the
weighted quadratic dynamic program, and checks
the physical tolerance on its cutoff branch.
The exact checks also cover \(H^4\) through
128 wires, the rank-paid constant-gap fixture
through \(m=48\), and a high cut-rank screening
regression at normalized error \(1/1024\).
