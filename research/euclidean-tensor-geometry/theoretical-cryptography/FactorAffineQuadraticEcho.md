# Two-bank echo seam and an affine quadratic-cell limit
**Scope.** One bounded proposal for the actual physical readout of the frozen 15-wire/16-bank and 18-wire/10-bank H/CCZ circuits. After exact two-bank seam elimination, partition the remaining Boolean sum into arbitrary affine regions on which the phase is quadratic. A region can then be evaluated by a quadratic Gauss sum. The affine directions may mix wires, times, and the two copies of the circuit. The predeclared budget was at most \(2^{n-2}\) regions, exact physical readout or refusal, and at least 10% end-to-end speedup on both if the budget test passed. This is not a statement about arbitrary nonlinear or quantum representations, implicit multi-cell cancellation, or P versus BQP.

## Exact measured seam

Write \(D_j\) for the cubic phase polynomial of bank \(j\) and \(t=\lfloor n/2\rfloor\). Immediately before the designated final single-wire Hadamard, the physical Z readout is equivalently the \(X_t\) bias. In the computational path sum for the bias, the two last labels satisfy \(y_{d-1}=x_{d-1}+e_t\), and the overall normalization is \(2^{-nd}\). This normalization accounts for both all-plus inputs and all \(2(d-1)\) full Hadamards. All additions in Boolean labels and phase exponents below are over \(\mathbb F_2\).

Let \(\{t,u,v\}\) be the final cube at \(t\). The final cubic difference becomes just \(x_{d-1,u}x_{d-1,v}\); every other final cube cancels. Sum all \(x_{d-1}\) exactly. It contributes \(2^{n-1}(-1)^{\alpha\beta+y_{d-2,t}}\) and enforces \(x_{d-2}+y_{d-2}=\alpha e_u+\beta e_v\). This follows from the exact two-bit transform of \((-1)^{ab}\), with the other bits enforcing equality by Walsh orthogonality.

Pair-linearity of the frozen neighboring matchings puts \(u,v\) in distinct preceding triples \(\{u,a,b\}\) and \(\{v,c,e\}\); all seven labels \(t,u,v,a,b,c,e\) are distinct. Thus the penultimate phase difference is exactly \(\alpha x_{d-2,a}x_{d-2,b}+\beta x_{d-2,c}x_{d-2,e}\). Sum the \(n-4\) unaffected penultimate coordinates to get a factor \(2^{n-4}\) and constrain
\[
 y_{d-3}=x_{d-3}+e_t+\zeta,\qquad
 \mathrm{supp}(\zeta)\subseteq\{a,b,c,e\}.
\]
In particular \(y_{d-3,u/v}=x_{d-3,u/v}\). Put \(b_u=x_{d-3,u}\), \(b_v=x_{d-3,v}\). The six summed penultimate bits that remain (four common bits and \(\alpha,\beta\)) give a table weight
\[
 K(\zeta,b_u,b_v)=\sum_{\alpha,\beta}
 (-1)^{\alpha\beta+\alpha b_u+\beta b_v}
 S_\alpha(\zeta_a,\zeta_b)S_\beta(\zeta_c,\zeta_e),\quad
 S_0(p,q)=4\,1_{\{p=q=0\}},\quad S_1(p,q)=2(-1)^{pq}.
\]
All 64 atoms are nonzero. The weights and counts are \((-12,6),(-4,25),(4,24),(12,6),(20,2),(28,1)\). The original normalized real physical bias is exactly the remaining signed path sum with these atom weights and normalization \(2^{-n(d-2)-5}\). This reduction does not use the final bias or a full state.

For a fixed atom, substitute \(y_{d-3}=x_{d-3}+e_t+\zeta\) and pin the two bits \(b_u,b_v\). The bank phase difference at \(d-3\) is quadratic at most; all bridges were already bilinear. In contrast, the two independent time copies of each earlier bank \(j=0,\ldots,d-4\) contain exactly \(n/3\) disjoint cubic monomials on fresh path coordinates. The cubic part is therefore a direct sum of
\[
 m=2(d-3)(n/3)
\]
disjoint volumes of dimension three. All unused coordinates are spectators for the cubic polar form.

## Arbitrary affine directions cannot make the bulk cheap

For a Boolean polynomial of degree at most three, its third finite difference is an alternating trilinear form. On a given affine subspace the phase becomes quadratic at most exactly when this form vanishes on its directions. For a product of three coordinates it is the three-by-three determinant of the corresponding projections; translating the affine cell has no effect.

Let \(\omega=\bigoplus_{i=1}^m\mathrm{vol}_i\) on \(W=\bigoplus_{i=1}^m W_i\), where every \(W_i\) has dimension three. All \(\omega\)-isotropic linear spaces \(U\) have dimension at most \(2m\). Moreover if the dimension equals \(2m\), then \(U=\bigoplus_{i=1}^m U_i\) with \(U_i\) a two-plane in \(W_i\).

To prove this, extend the scalars from \(\mathbb F_2\) to a finite field of characteristic two with more than \(m+1\) elements. Isotropy and dimension persist. Suppose \(h\) blocks are absent from the projections of \(U\). Each of the remaining zero-projection tests defines a proper subspace; their union is not all of \(U\), so choose \(u\) nonzero in every active block. The alternating bilinear form \(\omega(u,\cdot,\cdot)\) on the active ambient space has rank \(2(m-h)\), with radical the sum of the individual lines spanned by the block components of \(u\). A bilinear-isotropic subspace has dimension at most half the ambient dimension plus half the radical dimension. It follows that \(\dim U\le 2(m-h)\le 2m\).

At equality \(h=0\) and \(U\) contains the entire radical of each such full-support contraction: its image in the symplectic quotient can be at most \(m\) dimensional, while \(U\) is \(2m\) dimensional. Thus the block projection of every full-support \(u\in U\) lies in \(U\). For any block \(i\), if \(\{u\in U:\pi_i u\in U\}\) were proper, its union with all the zero-projection tests would still not cover \(U\), a contradiction. The projections split over the extension and hence over the base field. No block can be three dimensional by isotropy, so all are two dimensional. With extra spectator coordinates, projecting any isotropic direction to \(W\) shows the same codimension lower bound \(m\); equality contains the spectators and splits on \(W\). Coordinate fixing of one variable per triple attains \(m\).

Each affine region whose phase is at most quadratic occupies at most \(2^{-m}\) of the points in a fixed seam atom. This remains true for nonparallel affine partitions and adaptive affine queries with affine leaves. A shared affine partition can be restricted to one nonzero atom without weakening the bound. Covering it needs at least \(2^m\) regions, versus the prescribed \(2^{n-2}\). If only that many regions are kept and all other points are charged by their unsigned amplitudes, any such triangle-only omission allowance also fails: a single atom contributes at least
\[
  |K|\,2^{\,n(d-3)-7}(1-2^{n-2-m})
\]
to that unsigned remainder. This is a lower bound on the **triangle allowance**, not on the actual signed readout error. In particular it does not exclude an implicit method that evaluates many cells at once or uses exact cancellations of unevaluated points.

## Frozen fixtures and checks

| Schedule | Nonzero seam atoms | Disjoint cubic blocks | Regions needed | Budget |
| --- | ---: | ---: | ---: | ---: |
| 15/16 | 64 | 130 | \(\ge 2^{130}\) | \(2^{13}\) |
| 18/10 | 64 | 84 | \(\ge 2^{84}\) | \(2^{16}\) |

The one-atom unsigned omission allowances are at least \(2^{189}\) and \(2^{120}\) under the cap; these large values are vacuous as physical bias-error guarantees. The routine refuses before attempting any such enumeration: no approximate answer is reported. In nine cold, interleaved pinned trials (including matching generation), the fastest full alternating Fourier simulator took **25.04 / 73.31 ms**, the screen alone **17.12 / 38.51 ms**, and screen plus full fallback **25.42 / 72.49 ms**. Thus the quick refusal is not a computation of the bias and offers no speedup over direct evaluation. The two recognized cases are not used to fit or choose any cuts.

As arithmetic controls, the exact normalized seam polynomial agreed modulo 65521 with independent complete Walsh-matrix calculations on 30 relabelled pair-linear three-color schedules. The binary isotropic theorem's two-volume equality case was checked over all 715 four-, five-, and six-spaces of \(\mathbb F_2^6\): exactly 49 allowed, all blockwise two-planes. The default checker requires the real gate schedule only; the optional `--test` runs the small direct controls and `--benchmark` runs the matched cold-computation timings.
