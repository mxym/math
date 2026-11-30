# All-plus complete cubic banks have no exact physical guard at any depth
**Scope.** Start on \(n=3m>0\) wires in \(|+\rangle^{\otimes n}\). At every bank use a genuine computational-basis CCZ on each triple of a perfect matching, with a full \(K=H^{\otimes n}\) between consecutive banks. Gate tables may be chosen arbitrarily; no fixed colors, adjacent pair-linearity, genericity, or limit on depth is assumed. This is the physical chart for the alternating Fourier frame. The result concerns exact guards and exact state recurrence, not approximate guards, nonlocal encodings, or a separation of complexity classes.

**Theorem.** At every cut immediately after \(d\ge1\) complete banks, every amplitude in each of the uniform Z and uniform X product bases is nonzero. More precisely, with independently varying odd integers \(u_d(z),v_d(z)\),
\[
 \langle z|\psi_d\rangle=2^{-nd/2+m(d-1)}u_d(z),\qquad
 \langle z|K|\psi_d\rangle=2^{-n(d+1)/2+md}v_d(z).
\]
This also holds in a mixed chart obtained by putting \(H\)'s on a subset that is a union of whole triples of the last bank: for \(s\) transformed wires the common factor is \(2^{-(nd+s)/2+m(d-1)+s/3}\), with every scaled coefficient odd.

## A unique minimum-valuation path contribution

Write \(D_j(x_j)\) for the sum modulo two of the cubic products of bank \(j\), numbering from zero. Fix the final computational label \(x_{d-1}=z\). After pulling out \(2^{-nd/2}(-1)^{D_{d-1}(z)}\), the amplitude is the integer path sum of the signs
\[
 (-1)^{\sum_{j<d-1}D_j(x_j)+\sum_{j=0}^{d-2} x_j\cdot x_{j+1}}.
\]
There are \(q=n(d-1)\) free internal Boolean variables. Linear terms involving the fixed final value and any constants do not increase degree. Expand the sign of each nonconstant monomial \(M\) as \(1-2M\). Choosing \(k\) monomials that cover \(u\) **distinct** free variables contributes \((-2)^k\,2^{q-u}\) after summing all variables. The exponent satisfies
\[
 k+q-u\;\ge\;\max\{k,q-2k\}\;\ge\;q/3.
\]
Equality requires \(k=q/3\), \(u=q\), and every chosen monomial to have degree three, with no overlap of their supports. The only available degree-three monomials are the physical gates on whole free triples. Each free variable occurs in exactly one of these triples in its own bank, so equality holds on exactly **one** term: the complete set of all \(q/3\) internal cubes. Its coefficient divided by \(2^{q/3}\) is odd (indeed a sign); every other scaled term is even. This proves the first formula, also handling \(q=0\).
 
For the uniform X formula include one more final full \(K\) before fixing the output label; now all \(nd\) bank variables are free and their cubes again form the unique disjoint exact cover. For a partial final \(H\) on a union of whole triples, the last bank has exactly \(s\) free variables, all covered by its chosen whole triples. Its other variables are fixed, so the same proof applies with \(q=n(d-1)+s\) and the stated normalization. Quadratic Hadamard links never compete with the unique minimum term. No claim about leading terms on arbitrary partial triples is needed.

## Consequences for the padding problem

1. **No exact local or joint guard.** Each event specifying \(k\) coordinates in the uniform Z basis has probability at least \(2^{-k-m(d-1)}\), by summing \(2^{n-k}\) distinct squared point amplitudes; the uniform X version has lower bound \(2^{-k-md}\). Thus a nonempty Z-CCZ filler cannot be an identity on the reachable physical state because the \(111\) event on its triple has nonzero weight. Nor can an X-CCZ filler, because the \(|---\rangle\) event is nonzero. Positive branches are nonzero too, so this remains true up to a global sign. A whole single perfect bank is nonconstant on its full-support basis and cannot be a state-wise identity either. This rules out replacing the exact auxiliary guard used in the [three-rail construction](FactorAllPlusThreeRail.md) by any reachable three-wire **joint** guard in either required axis, not only by a one-wire basis pin. The bounds decay with depth and do not prohibit approximate guards.

2. **No pure physical wire, in any basis.** If one wire factored, its Z-basis coefficient ratio would be the ratio of two odd integers \(a,b\), by observing any fixed spectator Z label. Its X-basis coefficient ratio would then be represented by \(a+b,a-b\). Neither can vanish by X support, but for odd \(a,b\) these two even integers have different 2-adic valuations: one is divisible by four and the other is not. Their ratio therefore cannot be a ratio of two odd integers as required by the X formula. This argument is independent of the earlier three-fixed-color invariant and additionally handles physical pure states other than the named pins.

3. **No exact return of the whole physical state.** In the alternating frame put \(\phi_d=K^{(d-1)\bmod2}\psi_d\) for \(d\ge1\) and \(\phi_0=|+\rangle^{\otimes n}\). Removing the common normalization \(2^{-n/2}\), every moving-frame coefficient is an odd integer divided by the exact common denominator
\[
                   2^{m\lfloor d/2\rfloor}.
\]
This denominator strictly grows after each X-basis bank and is unchanged only in the single next Z-basis bank. Its change prevents exact equality even up to a sign, since all scaled numerators are odd. At equal denominators a nontrivial Z phase changes the full-support state, not just its global sign. Thus no positive-length **complete-bank macro** can return the entire reached state to its earlier value in this frame; in the ordinary physical chart consecutive values already have distinct common factors in the theorem. This is not a no-go theorem for a logical idle whose unobserved ancillary state changes.

Perfect coverage is substantive: on six wires, make the first physical bank only \((0,1,2)\); after the next full Hadamard the untouched wires \((3,4,5)\) are exactly \(|000\rangle\). The next genuine sparse CCZ on that second triple is a joint guard identity. The sparse compilation and this exact complete-bank obstruction are therefore compatible.

## Verification

The checker performed exact integer Walsh computations on 64 independently seeded complete-bank schedules, giving 310 depth checks in each uniform basis and 310 selected last-bank mixed-chart checks. It also checks a nonzero exact single-wire unfolding minor at every sampled wire and depth. A separate tiny path enumerator compared direct signs, expanded products, and independent Walsh numerators on 160 labels, including an explicit count of the unique lowest-order term. The four-direction pair-linear affine-plane schedule and the sparse exception are checked explicitly. No frozen full simulation or benchmark is required for a gate-table-independent exact statement.
