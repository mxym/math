# Localized interference in the nonnegative clipped recurrence

Input is an explicit gate table over a fixed finite set of efficiently computable real gates of arity at most three. From the all-zero input, write the honest unitary states as `psi_t` and the unnormalized, nonnegative mathematical recurrence as `z_t=(U_t z_{t-1})_+`. Set `S=sum_t ||(psi_t)_-||_2^2`. The scalar inequality `|a_+-v|^2<=|a-v|^2+|v_-|^2` gives `||z_t-psi_t||_2<=sqrt(S)`, and `||z_t||_2<=1`. Any marked squared mass thus changes by at most `2 sqrt(S)`. Clipping is analysis, not a quantum operation.

We strengthen [the near-positive compiler](FactorNearPositiveRebit.md) in two ways. The same fixed quadratic phase family has a uniform tail at every even order, allowing `S<=2^{-Omega((log L)^2)}` for gate-table bit length `L`, still with the full standard BQP promise gap. Also, the signal can be isolated in **one cross term** of a specified one-rebit gate, with both input diagonal masses fixed at `1/2`. Estimating this cross term for the actual clipped trajectory at the required inverse-polynomial precision is PromiseBQP-complete. Finally, at that cut the normalized answer can be written as one low-variance conditional second moment over a known reference distribution. The required conditional values are not the same as ordinary Born samples and are not supplied as an oracle.

## 1. The fixed quadratic family has all even moments

Let `D=2^n`, `u=H^n|0>`, and `F_s=H^n diag((-1)^{q_s})`, where `q_s` ranges uniformly over squarefree Boolean polynomials of degree at most two, with zero constant. Then `F_s|0>=u`. For any real unit vector `v`, any coordinate `x`, and integer `j>=1`, we have
~~~text
E_s |(F_s v)_x|^{2j} <= N_j D^{-j},
N_j = product_{i=1}^{j-1}(2^i+1) <= e*2^{j(j-1)/2}.
~~~
Expand the even moment. A tuple of `2j` input points survives exactly when the evaluation sum of each linear and quadratic monomial vanishes. Its coordinate columns, together with the all-ones column, then span a self-orthogonal subspace of binary length `2j`. In the all-ones orthogonal hyperplane, quotient by the all-ones line to obtain a nondegenerate symplectic space of dimension `2j-2`. Extend the image of the column space to a Lagrangian; taking its inverse image gives a self-dual code `W`. There are `N_j` such choices: counting nonzero vectors inside Lagrangians in dimension `2d` gives `A_d(2^d-1)=(2^{2d}-1)A_{d-1}`. The bound on the product uses `product(1+2^{-i})<=e`.

Each self-dual `W` has a generator of the form `[I_j B]` in some ordering. Self-orthogonality gives `B B^T=I_j` over the binary field, so either half uniquely determines the tuple of input points in `W^n`. Cauchy-Schwarz across the halves bounds the sum of products of absolute input amplitudes by `(sum_y |v_y|^2)^j=1`; the extra Fourier signs can be ignored in this upper bound. Summing over the codes proves the inequality. This is a moment bound for the fixed full-support quadratic ensemble, not a design assumption; compare [Gross, Nezami and Walter](https://arxiv.org/abs/1712.08628) for moments of the full stabilizer ensemble.

For fixed `B>0` it follows that
~~~text
beta^2 E_s sum_x |(F_s v)_x|^2 1[|(F_s v)_x|>1/(B beta sqrt(D))]
<= N_j B^{2j-2} beta^{2j}.
~~~
At small `B beta`, take `j=floor(2 log_2(1/(B beta)))`. The upper bound is `2^{-Omega((log(1/beta))^2)}`. This choice is only for the proof; it does not change any gates.

## 2. The compiled one-gate cross term

Let the source circuit be real, with acceptance `p` and the standard `1/3,2/3` promise. Ordinary fixed complex gate sets can be realified by a single extra rebit holding real and imaginary components, with no change of the acceptance convention. For the real source circuit `C`, take `V=C^T Z_f C` and `v=V|0>`, so `v(0)=1-2p`. Introduce a comparison bit `l`, a flag `g`, and the seed `s`. For `alpha^2+beta^2=1`, `alpha>=1/2`, let `K=#seeds` and set
~~~text
Xi(w)=K^{-1/2} sum_s |s>(alpha |+>_g u+beta |->_g F_s w),
Psi=(|0>_l Xi(|0>)+|1>_l Xi(v))/sqrt(2).
~~~
Write `r` for all coordinates other than the comparison bit. The two diagonal masses are each exactly `1/2`, and the signed cross term is
~~~text
h(Psi)=sum_r Psi_{0r} Psi_{1r}=(alpha^2+beta^2(1-2p))/2=1/2-beta^2 p.
~~~
Apply the fixed rotation `R=[[c,-d],[d,c]]` with `c=4/5,d=3/5` to `l`. For any nonnegative input `z`, clipping does not change the output row `l=1`, which has two positive entries. Its actual clipped output mass is precisely
~~~text
d^2 sum_r z_{0r}^2+c^2 sum_r z_{1r}^2+2cd h(z),
h(z)=sum_r sqrt(p_{0r}p_{1r}),    p_{lr}=z_{lr}^2.
~~~
For the honest circuit this is `1/2+cd(1-2 beta^2 p)`. The clipped diagonal input masses differ from the known values by at most `2 sqrt(S)`. Since `h(z)=<z,X_l z>/2`, its error from the signed reference is at most `sqrt(S)`. Thus only the cross term depends appreciably on the source answer.

### Synthesis on the native gate table

For small dyadic `b` choose `b<=beta<=pi b` by a fixed positive-trajectory flag preparation. Start with H at angle `pi/4`, and wrap the normalized angle (physical angle divided by `pi/2`) into the first quadrant by using either of the two fixed rotations of normalized angle `xi=sqrt(2)-1` and `xi-1`. The continued fraction of `xi` has all partial quotients two, so there is a convergent denominator `q` between `8/b` and `24/b`. The first `q` rotated points are within `1/q` of a translated grid of mesh `1/q`; one hits `[1/2-2b,1/2-b]`. The scan uses exact quadratic-field comparisons and `O(1/b)` steps. The angle in this target interval yields the stated `beta` bound. The flag and all H preparations are nonnegative at every named gate. The two fixed preparation rotations are efficiently computable reals; we do not add arbitrary further synthesis cuts.

The seed, data and comparison bit start uniformly in plus states. In the encoded update apply the source echo only to the minus component in the comparison-one branch. To see that the extra control need not insert signed intermediate cuts, expand a fixed local source gate as follows. Tensor with an idle rebit if needed for determinant +1, then factor into fixed real two-plane rotations. An affine permutation puts a rotated pair on one target bit with the other bits fixed. Expanding these diagonal coordinate projectors as products of `(I plus or minus Z)/2` rewrites the generator as a constant sum of commuting skew Paulis `X^a Z^b` with `a dot b=1`. The angles therefore form a fixed finite list. For each term conjugation by `F_s` gives, up to a computable sign, a skew Pauli with labels `(a_s,b_s)=(b+B_s a,a)`, where `B_s` is the binary polar matrix of `q_s`. This follows by computing the phase difference `q_s(x+a)+q_s(x)` and then interchanging X and Z with H. Choose an invertible map with first row `b_s` and all other rows a basis annihilating `a_s`; the map sends the X and Z labels to bit 1. An affine shift fixes the sign if needed. Reversible binary elimination records such seed-controlled permutations in polynomially many NOT/CNOT/Toffoli gates. The middle instruction is the single fixed three-rebit gate
~~~text
I + |1><1|_l tensor |-><-|_g tensor (exp(theta X_1 Z_1)-I).
~~~
Then invert the permutation and uncompute the seed work. The unchanged branches see an identity at the middle instruction. Work computing the map can depend on the seed alone at that instruction, so every native cut within the block is a permutation of one of the two canonical endpoints. In particular there is no separate synthesis cut that exposes the negative flag component.

Before the final rotation, a negative coordinate must come from the tail of the nontrivial foreground in section 1. After rotation, each of the four comparison/flag outputs has a common positive term at least `(c-d)alpha/(2 sqrt(KD))`, a bounded reference term at most `beta/(2 sqrt(KD))` in magnitude, and a remaining term at most `beta |(F_s v)_x|/(2 sqrt(K))` in magnitude. If `beta<=(c-d)/4`, negative mass is possible only on the tail with `B=4/(c-d)`. Summing squared negatives proves the same bound `N_j B^{2j-2} beta^{2j}` at every single-copy native cut.

### Full output gap and white-box complexity

Use `k=ceil(1000 b^{-4})` disjoint copies and accept if the number of comparison ones is at most `floor(k tau)`, where rational `tau` approximates `1/2+cd(1-beta^2)` within `cd b^2/12`. The two cases have Bernoulli means at least `cd b^2/4` away on opposite sides. Hoeffding gives error at most `exp(-2k(cd b^2/4)^2)<1/6`. Counting and comparison can be reversible with `O(k log k)` elementary Boolean gates and a single final computational-basis output bit. No intermediate measurements, postselection, or answer-dependent operations are needed. For a product, negative squared mass is bounded by the sum of the factors' negative squared masses by the union bound under the product Born law; the final comparison permutes coordinates. If `Q(M)` bounds one-copy transport for source size `M`, take `b` a largest dyadic below `1/(Q(M)+1)` and a fixed small absolute bound. Then `T=O(b^{-5})`, `L=O(b^{-5}log(1/b))` and
~~~text
S <= T k N_j B^{2j-2} beta^{2j} <= 2^{-Omega((log L)^2)}.
~~~
By decreasing the absolute bound if necessary we can enforce `S=o(b^8)` with any desired constant, or use fixed order `j=12` to see this directly. All parameters and bit precisions are computed from the description alone. The clipped full circuit retains a constant physical gap too.

The threshold problem takes an explicit prefix, comparison bit, rational `lambda`, and unary `q>=1`. Promise `S<=1/(64q^2)` and either `h(z)<=lambda-1/q` or `h(z)>=lambda+1/q`. Membership in PromiseBQP is by estimating half the honest `X_l` expectation to error `1/(4q)`; clipping changes it by at most `1/(8q)`. Gate approximation in the membership algorithm need not preserve small negativity at new cuts. Hardness uses the single-copy prefix with `q=ceil(16 b^{-2})` and rational `lambda` within `b^2/64` of `1/2-beta^2/2`. The two cases are separated from that center by at least `beta^2/6`, so rounding and clipping leave more than `1/q` after choosing the absolute bound on `b`. A deterministic polynomial solution would imply ordinary `P=BQP`, through a reduction on promise problems. This is not a claimed converse for total classes.

## 3. The local conditional statistic and its access cost

Let `m_r=p_{0r}+p_{1r}` and `eta_r=(p_{0r}-p_{1r})/m_r`, zero at zero mass. The exact identity is
~~~text
||z||^2/2-h(z)=(1/2) sum_r m_r (1-sqrt(1-eta_r^2)).
~~~
The conditional pair at a chosen fiber is sufficient for a correct local update: sample the fiber with its current mass, apply the gate to the two conditional square roots, square the clipped result, and include a cemetery outcome for any lost mass. One ordinary independent Born sample cannot supply this information. Indeed a fixed state-independent stochastic kernel would give the average on the equal mixture of two point probabilities, whereas the square-root update gives `1/2+cd` on the conditional pair `(1/2,1/2)`, not the average `1/2`. If two independent labels really are drawn **conditioned on the same fiber**, their sign product has mean `eta_r^2`, but its variance can be order one before division by `beta^2`. Independent ordinary samples do not implement this coupling.

In the compiler one may avoid sampling even the unknown fiber marginal. On the clean pre-gate cut, put `a_r=Psi_{0r}>0` on canonical support, define the known probability law `q0_r=2a_r^2` (zero elsewhere), and put `w_r=(Psi_{1r}-a_r)/a_r`. The law is uniform on seed and data, with a known flag coin and zero work. In fact `a_r=(alpha plus or minus beta)/(2 sqrt(KD))`; the difference in the numerator comes only from `beta(F_s v-u)`. The fourth moment from section 1 and Hölder give `E_{q0}|w|^v=O(beta^v)` for moment orders `v=1,2,3,4`. For the honest squared amplitudes, use superscript `H` on `m,eta`; we have `m^H/q0=1+w+w^2/2` and `|eta^H|<=sqrt(2)|w|`. Thus
~~~text
sum m^H (eta^H)^4=O(beta^4),
sum |m^H-q0| (eta^H)^2=O(beta^3).
~~~
For the first bound, with signed amplitudes `a,y`, use `m^H(eta^H)^4=(a-y)^4(a+y)^4/(a^2+y^2)^3<=4(a-y)^4/a^2`. For the second bound, use the displayed expression for the relative mass and the second-power estimate. The elementary remainder
~~~text
0 <= 1-sqrt(1-x)-x/2 = x^2/(2(1+sqrt(1-x))^2) <= x^2/2
~~~
and the squared norm identity show `E_{q0}(eta^H)^2/4=beta^2 p+O(beta^3+sqrt(S))`: replacing the honest signed amplitudes by absolute values changes the overlap by at most `2 sqrt(S)`.

For the actual clipped bias `eta` use `m^H>=q0/2` and
`|eta-eta^H|<=2(|p_{0r}-Psi_{0r}^2|+|p_{1r}-Psi_{1r}^2|)/m^H_r` on reference support, also in the zero clipped mass case. The two full squared laws differ in l1 by at most `2 sqrt(S)`. Therefore the first absolute difference and the second/fourth moment differences under `q0` are `O(sqrt(S))`. We get the concrete target
~~~text
E_{q0} eta^2/(4 beta^2) = p + O(beta+sqrt(S)/beta^2),
E_{q0} eta^4 = O(beta^4+sqrt(S)).
~~~
Since `S=o(b^8)`, the estimator from directly queried `eta` has bounded variance after normalization. Pointwise additive error at most `gamma beta` for a sufficiently small absolute `gamma` only adds `O(gamma+gamma^2)` bias, by `E_{q0}|eta|=O(beta)`, and preserves the fourth-moment bound. This gives a bounded-error classical algorithm with a constant number of easy reference draws **if** the conditional query is efficiently evaluable from the explicit word. Random reference draws do not prove a deterministic bound. A deterministic polynomial aggregation of the normalized moment to suitably small constant error would decide the entire complete promise problem. We give neither that algorithm nor a separation. This is not a black-box sample lower bound. For related work reducing some Born sampling problems to amplitude evaluation, see [Bravyi, Gosset and Liu](https://arxiv.org/abs/2112.08499); no such amplitude or conditional evaluator is assumed here.

The companion verifier, [`verify_clipped_local_cross_term.py`](verify_clipped_local_cross_term.py), checks finite examples of code counts, the moment bound, and the exact probability and conditional formulas. Those examples are not substitutes for the uniform proof.
