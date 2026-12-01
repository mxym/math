# Raw conditional summaries and a quadratic positive carrier

This follows the [clipped local cross-term reduction](FactorClippedLocalCrossTerm.md). We test a low-information aggregation and then switch to a different probability representation which does not query clipped conditionals. The statements concern explicit real circuits, not oracle circuits.

## 1. Raw-coordinate conditional closure loses the gap

At the canonical pre-readout cut in the clipped construction, the comparison branches are `Xi(e_0)` and `Xi(v)`, with the same reference amplitude in the plus-flag component. For a seed `s`, raw data label `x`, and inner flag `g`, let `eta=(p_0-p_1)/(p_0+p_1)`. The known reference `q0` uses uniform independent seed/data bits and the known inner-flag coin. The candidate considered here retains the conditional law of `eta` under **raw coordinate restrictions**, then updates the retained summaries from subsequent native gates. Its failure is not a bound on an algorithm allowed to inspect any global relation in the earlier word.

Choose `a=1^n` on the active data wires, `A=X^{tensor n}`, and a source output wire `f` among them. The two source words are `A` and `X_f A`, with source acceptance 1 and 0. Their real echoes `C^T Z_f C` share the final word `A^T`. Immediately before it the source vectors are respectively `-e_a` and `+e_a`. Use the same flattening seed bits and the same small flag parameters `alpha,beta` in both compiled words (pad input descriptions if necessary). The common suffix compiles identically in the two runs.

In the flat frame, the only difference between the comparison-one foregrounds at the chosen cut is the sign of the character
~~~text
chi_a(s,x)=(-1)^{q_s(a)+a dot x}.
~~~
Its raw-bit support comprises the `n` data labels, all `n` corresponding linear seed bits and all `n(n-1)/2` quadratic seed bits on those wires. After conditioning on any assignment to fewer than `n(n+3)/2` raw bits (including arbitrary flag or clean-work bits), there remains a free uniform bit of this parity. For each fixed inner flag the amplitudes, and hence the conditional ratio `eta`, are functions of this sign, with the same two values in reverse order between the two runs. Consequently the two entire conditional laws under `q0` agree for every such restriction. This includes all their moments, and any weighting of the law by a function of a permitted coordinate subset. It would not include a query of the parity itself.

This example need not use clipping error: all logical gates in these sources are signed monomials. Inside the constant-size Givens factorization of a source gate, the logical foreground started at a basis vector and remains supported on a constant number of basis states. Thus each flattened amplitude is at most a fixed constant times `D^{-1/2}`, for every seed. Sufficiently small absolute `beta` keeps every component positive on its support in both comparison branches, including after the fixed final readout rotation. The extra transport cuts are basis permutations, and so do not introduce negative entries. The actual clipped states equal the honest states.

After the common suffix the foregrounds are `-e_0` and `+e_0`. In the first case `eta=plus or minus 2 alpha beta` depending on the flag; in the second case `eta=0`. Thus `E_{q0} eta^2/(4 beta^2)` is respectively `alpha^2` and 0. The usual reversible amplification retains a constant readout gap. Knowing only the specified summaries at the cut and the common suffix cannot yield the answer. Inspecting this particular earlier word, or tracking its global parity, makes it easy; the example does not preclude that type of white-box algorithm. Averaging the leading quadratic fluctuation without time evolution, on the other hand, gives `E_s ||F_s(v-e_0)||^2=||v-e_0||^2`, which is exactly the source quantity, not a computed shortcut.

## 2. A nonnegative quadratic carrier with exact readout

Here is a different candidate: dispense with `eta` and try to propagate a **positive probability density** with a one-bit final test. Let `D=2^n`. The carrier is a random vector `X` with law `P`, symmetric under global sign, second moment `E XX^T=I`, and squared length `D`. For real unit `v`, define
~~~text
dQ_v/dP(x) = (1+x dot v)^2/2.
~~~
The density is nonnegative and integrates to one. Direct expansion, using the global sign symmetry and second moment, gives `E_{Q_v} X=v`.

For a compact carrier take `X_y=(-1)^{q_s(y)}`, with uniformly random degree-at-most-two Boolean coefficients including the constant and all linear coefficients. This uses `O(n^2)` explicit random bits; the constant gives global sign symmetry, and distinct labels are pairwise orthogonal by the linear coefficients. The coordinates are all signs. Under `Q_{e_0}` the seed can be drawn exactly by setting its constant to zero and drawing the other coefficients uniformly. Under `Q_v`,
~~~text
Q_v(X_0=-1)=(1-v_0)/2.
~~~
For `v=C^T Z_f C e_0`, this is exactly the ordinary source acceptance, with its original constant gap. Thus a uniform algorithm taking the local gate table and providing efficiently sampleable state-independent positive kernels which implement `Q_v -> Q_{U v}`, to sufficiently small inverse-time TV error per gate, would give a randomized polynomial simulation. The input sample and output test require neither amplitudes nor conditional sampling. Deterministic polynomial aggregation of the resulting acceptance probability would give the corresponding deterministic solution. Some updates are manifestly accessible: affine permutations of labels and diagonal quadratic signs just relabel the Boolean coefficients. This does not include general interference.

### A single Hadamard obstructs the fixed compact carrier

Let `U=H` on one data bit and choose a basis pair `i,j` differing only there, with images `(e_i+e_j)/sqrt(2)` and `(e_i-e_j)/sqrt(2)`. The input mixtures of `Q_{e_i},Q_{-e_i}` and of `Q_{e_j},Q_{-e_j}` both equal `P` because each coordinate has square one. The two target mixtures after the gate have respective densities
~~~text
1+X_i X_j/2,     1-X_i X_j/2
~~~
with respect to `P`. Their total variation distance is exactly `1/2`. Any state-independent Markov kernel maps the identical input mixtures to the same output. Convexity and the triangle inequality imply worst-case total variation error at least `1/4` among the four signed basis inputs. This does not assume reference stationarity, and works for any isotropic globally symmetric sign carrier, not only quadratic signs. Those signed input states are real computational basis states with a relative sign to the fixed reference, not physically distinct global phases being measured without a reference.

Even retaining **only all coordinate means** in this encoding has a gap. Let `X~P`, draw `Y` by an arbitrary kernel on the sign carrier, and put `M=E[Y X^T]`. If for all real unit `v` we had `||E_{Q_v K}Y-Uv||_2<=eps`, differencing the +/− inputs gives `||M-U||_op<=eps`. Pointwise, `<Y,UX><=D/sqrt(2)`: each output pair of `UX` has one zero and one magnitude `sqrt(2)`. Hence `tr(U^T M)<=D/sqrt(2)`, implying `eps>=1-1/sqrt(2)`. If instead the assumption is absolute error `eps` for every coordinate and every signed basis input, the same calculation on the `2D` nonzero entries of `U` gives `eps>=(sqrt(2)-1)/2`. These coordinate means can each be converted to the fixed bit-zero test by appending an affine coordinate permutation, so requiring an intermediate kernel to serve all such continuations is genuinely stronger than reproducing just one preselected readout.

### What an exact moving carrier would have to do

Allow different isotropic sign-symmetric probability laws `P,P'` on the radius-`sqrt(D)` sphere. Suppose a kernel `K`, not depending on the encoded vector, exactly takes `Q_v` based on `P` to `Q'_{Uv}` based on `P'` for every real unit vector. The average of the encodings of signed vectors in any orthonormal basis is the corresponding reference law, so `P K=P'`. Under the joint reference coupling `(X,Y)`, subtracting the lifted densities at `v,-v` yields `E[X|Y]=U^T Y`. Since the squared norms on both sides have equal expectation `D`, equality in conditional Jensen forces `Y=U X` almost surely. Conversely that samplewise rotation works with `P'=U_*P`. Thus an exact state-independent update cannot discard other coordinates and independently refresh them while retaining this encoding.

In particular no fixed finitely supported isotropic sphere law is exact for all real gates containing a one-rebit rotation with complex eigenvalue `(3+4i)/5`: invariance would make nonzero sample orbits finite, but the eigenvalue is not a root of unity, since its sum with its inverse is the noninteger rational `6/5`. A uniform real sphere law does allow exact measure-preserving rotations. Its threshold decoder still has a constant signal: the expectation of `sgn(X_0)` under `Q_v` is `E_P|X_0| v_0` by coordinate symmetry. The factor is at least `1/sqrt(3)`, from `E X_0^2=1`, `E X_0^4=3D/(D+2)`, and Hölder. This mathematical transport rotates the whole sample vector of dimension `D`; it is not a polynomial-time update for a succinct carrier description. Using a co-moving law simply keeps the same requirement in the definition of a terminal coordinate.

These are scoped results for a specified probability family and universal intermediate coupling or summary. They do not imply a lower bound against word-dependent, input/readout-specific classical algorithms, nor a separation of total or promise complexity classes. For broader but differently formulated positivity conditions see [Ferrie and Emerson](https://arxiv.org/abs/0711.2658) and [Montina](https://arxiv.org/abs/0711.4770). The [companion exact finite verifier](verify_clipped_summary_positive_tilt.py) checks the parity projection, lift and the half-TV mixture defect, not the complexity implications.
