# Nonlinear reversible quadratic charts with selector labels

The old [21/27 depth calculation](FactorGaussLeafWalshParity.md)
concerns exact affine quadratic leaves. Nonlinear changes of
coordinates are not covered by it. This note gives a sharp
intermediate model: allow arbitrary reversible private-data
changes, and even arbitrary permutation of the exposed selector
labels, but only branch on exposed selectors and never mix
data into them. The two fixed physical echo phases have sharp
worst balanced depths **19 and 25** in that model. The upper
bounds require an arbitrary selector relabeling, not an
efficient synthesis of such a relabeling.

## 1. The invariant and one nonlinear private shear

Let \(F(t,x)\) be Boolean with \(p\) exposed bits \(t\) and \(n\)
data bits \(x\), and let
\[
         \mu_F(t)=\mathbb E_x(-1)^{F(t,x)}.
\]
A reversible map on \(x\) controlled by \(t\) preserves this
conditional mean pointwise. A permutation of \(t\) merely
permutes its values. For a **jointly quadratic** \(G(t,x)\),
there is a fixed rank \(2r\) of the data polar matrix. Its
conditional mean is either identically zero, or has the form
\[
       \mu_G(t)=2^{-r}1_{t\in S}(-1)^{h(t)},
\]
where \(S\) is affine of codimension at most \(n-2r\) in the
selector cube, and \(h\) on \(S\) is quadratic. To see this,
put the constant data polar into \(r\) symplectic pairs and
\(n-2r\) radical coordinates; their linear characters are
affine in the selectors. Summing the radical imposes one
affine equation per radical coordinate. The paired Gauss
sum completes the square with affine shifts in the selector
bits, leaving a quadratic sign. Conversely every displayed
profile with these dimension conditions is realized by such
a \(G\): use the \(r\) pairs, put one defining affine equation
on each needed radical coordinate, and extend \(h\) as a
quadratic to the whole selector chart. The identically zero
profile is possible if \(n\ge1\), using a balanced linear sign.

There is also an efficient private-data construction once
a matching target profile has been supplied. Suppose \(F\)
is quadratic in \(x\) for each \(t\), with Boolean coefficients evaluable in polynomial time, and \(G\) has the same conditional mean.
Then a uniform polynomial-size reversible data permutation
controlled by \(t\) maps \(F\) to \(G\) on every fibre, without
a truth table of the selector assignments. The equal-mean
condition itself may be hard to verify on all selectors.

For the construction, do ordinary symplectic elimination
of the polar matrix at the supplied \(t\). A nonzero mean
\(s2^{-r}\) implies rank \(2r\), and all radical characters
zero. Complete the square in the pairs and retain the
constant bit for sign \(s\), giving the same canonical
phase for \(F_t\) and \(G_t\). If the mean is zero, take
a radical direction with linear character one. In its
coordinate the phase has the form \(z_1+q(z_2,\ldots,z_n)\),
with \(q\) quadratic. The one reversible shear
\(z_1\mapsto z_1+q(z_2,\ldots,z_n)\) makes it the single
balanced coordinate. This works even when the original
and target data polar ranks differ on the zero fibres.
Compose each canonicalization for \(F\) with the inverse
one for \(G\). Each is affine, or affine followed by one
quadratic shear in the pointwise balanced case. A fixed
pivot convention computes the maps and their inverses in
polynomial bit complexity. Reversible controlled evaluation
can compute the required coefficients and pivot information
from \(t\), use them on \(x\), and uncompute the workspace.
A polynomial circuit implementing a supplied routing of
public labels is a separate requirement. See [Carlet's
quadratic Boolean background](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf)
for the ordinary linear/radical Gauss calculation.

## 2. Population constraints for public-only balanced leaves

In the model here any changes of public coordinates depend
only on \(t\); they are bijections of the current public
chart. Private data may undergo arbitrary bijections
conditional on those public coordinates. Every branch
tests a balanced public bit, and no data bits are fixed.
A leaf at depth \(c\) therefore contains exactly
\(2^{p-c}\) original selector labels and has all \(n\)
uniform private data bits. Demand a **jointly quadratic**
terminal phase. Arbitrary branch-dependent public and
private bijections are allowed.

Let \(N_r\) be the number of original selector labels with
\(|\mu_F(t)|=2^{-r}\) and let \(D_r\) count positives minus
negatives at that nonzero magnitude. A terminal chart with
that nonzero rank contributes exactly \(2^{p-c-s}\) labels
to \(N_r\) for some \(s\le n-2r\). A pure zero chart
contributes none, as do leaves of different nonzero rank.
A nonzero \(N_r\) consequently forces maximum depth \(d\)
to satisfy
\[
                  d\ge p-v_2(N_r)-(n-2r).
\]
All summands have the indicated power-of-two divisibility,
even with varying depths and arbitrary choices of label
bijection. Also, on the valid public affine support its
quadratic sign has nonzero normalized mean with denominator
exponent at most \(\lfloor(p-c-s)/2\rfloor\), if nonzero.
After dividing by the original \(2^p\), a signed tally on
this leaf has exponent at most
\[
   c+s+\lfloor(p-c-s)/2\rfloor
       \le\lfloor(p+d+n-2r)/2\rfloor .
\]
Thus \(D_r\ne0\) gives the second bound
\[
                  d\ge 2(p-v_2(D_r))-p-(n-2r).
\]
These arguments impose no requirement that an original
probe has a low-degree pullback.

For the [fixed nine- and twelve-wire phases](FactorSignedGaussCensus.md),
the exact Gaussian censuses give:
 
| Echo | \((p,n)\) | Useful \(r\) | \(N_r\) | \(n-2r\) | Forced depth |
|---|---:|---:|---:|---:|---:|
| 9 | (21,26) | 12 | 3007 | 2 | 19 |
| 12 | (27,33) | 16 | 37322 | 1 | 25 |

The top nine-wire rank additionally has \(N_{13}=152\),
\(D_{13}=6\) and defect zero, giving 19 from the signed bound.

**Sharpness with arbitrary public routing.** Use all leaves
at depth \(p-2\), leaving a two-bit public chart. In the
nine-wire phase, put all 152 selectors of rank 13 on groups
of four; their signs, arbitrary on two bits, are quadratic.
Every lower nonzero magnitude has defect at least two, so
put each remaining nonzero selector alone on a two-equation
support, filling three zero labels. Continue with pure-zero
leaves. This uses 27,714 nonzero-profile leaves, less than
\(2^{19}\); all unmatched labels are zero and can fill
the empty slots. In the twelve-wire phase, put the 37,322
top-rank selectors in pairs, each on a one-equation affine
line with arbitrary signs, and use the corresponding singleton
allocation for all lower ranks. There are 893,825 nonzero-profile
leaves, less than \(2^{25}\), again leaving sufficient zero
labels. The existence lemma and explicit per-fibre
normalization above give quadratic phases on every leaf.

Only the **private** mapping is uniformly efficient once
the public assignments are routed. A sufficient route
for efficiently implementing the public permutation would
be polynomial-time ranking and unranking within each
conditional rank/sign class, plus the simple target layout.
This follows by sending a label to the same ordinal in its
class in the target layout, and reversing the process.
Computing the profile at one input is easy; ranking its
level sets is a different problem. No efficient public
relabeling of these two echoes is established. The exact
census counts come from the earlier fixed proof; the
checker here recomputes their consequences for this model.

## 3. All-bit permutations and low-degree probe pullbacks

For comparison, allow arbitrary public–private mixing but
demand a balanced *exact* disjoint tree of leaves. A depth
\(c\) leaf on \(N\) total bits has \(N-c\) free bits, so a
joint quadratic sign has leaf DC contribution of exponent
at most \(c+\lfloor(N-c)/2\rfloor\). Thus a raw DC exponent
\(g\) forces \(d\ge2g-N\). If an original probe survives
with degree at most two on every leaf, the phase plus
that probe is also quadratic and the same argument applies
to its raw moment. With affine probes one can additionally
restrict the [Walsh-residue argument](FactorGaussLeafWalshParity.md)
to their span: for \(e_7+e_8\) alone it gives 20 on the
nine-wire example, for \(e_7,e_8\) individually it gives 21,
and the single affine \(e_9\) gives 27 on the twelve-wire example.
For classical parity tree granularity, see
[Chistopolskaya–Podolskii](https://arxiv.org/abs/1810.08668).
No affine condition on the entire change of coordinates
is necessary for this restricted-probe application.

All the following arbitrary-permutation sharp bounds can
be realized with just \(d+1\) terminal leaves, not exponentially
many leaves. This is the smallest possible number because
a depth-\(d\) path has \(d\) siblings in a full binary tree.

| Pullbacks required on every leaf | 9 wire depth | 12 wire depth |
|---|---:|---:|
| none | 17 | 22 |
| degree at most two for the named sum/single probe | 19 | 26 |
| affine for that same sum/single probe | 20 | 27 |
| affine for both named nine-wire coordinates | 21 | n/a |

For the upper bounds, use a chain tree with leaf depths
\(1,2,\dots,d-1,d,d\). Write the desired raw moments as
signed sums of powers of two, and place each summand
\(\pm2^{-e}\) in a distinct leaf of depth \(c\), giving
it a free-cube moment of magnitude \(2^{-(e-c)}\).
The exact moment values and allocations are checked in
the attached replay. For \(m\) affine probes, keep them
as \(m\) independent free coordinates on every leaf;
spare bits carry a nondegenerate \(2(e-c)\)-bit
quadratic. Add the linear character of the target probe
index to the phase so its moment is zero at all the other
indices. This needs \(2(e-c)+m\le N-c\). Empty leaves
use a balanced extra coordinate. With no probe this is
just the ordinary DC construction.

For one quadratic probe and \(r=e-c\ge2\), split a
nondegenerate \(2r\)-bit form \(Q\) into nondegenerate
parts \(Q_1,Q_2\), each using at least two variables,
and let \(\ell_i\) be a nonzero linear form on part \(i\).
Both \(U=Q_1+\ell_1+\ell_2\) and
\(V=Q_2+\ell_1+\ell_2\) are balanced, and \(U+V=Q\).
The pair (phase, probe) \((Q,U)\) is a pure DC contribution
while \((U,V)\) is a pure probe contribution. The probe
is balanced in both cases. Flip the phase constant for
negative summands. Empty leaves can take independent
linear phase and probe. Here \(2(e-c)\le N-c\) suffices.

The target probes everywhere have the same joint uniform
distribution as the old probes, and the constructed
signed moments on their span are the prescribed ones.
These two facts fix the joint populations of the sign
and probe labels by finite Walsh inversion. Match
the equal populations by an arbitrary bijection. This
last step is a truth-table permutation, **not** an
effective quantum path compiler. The unrestricted balanced
tree and the selector-only balanced tree are distinct
models; neither lower bound rules out overlapping signed
decomposition, unbalanced or weighted branches, or a
physical additive estimate obtained in a different way.

## Replay

Run `python3 verify_factor_nonlinear_selector_charts.py`
in the research directory. It checks the population
bounds and both packings from the pinned rank census,
seven exact chain allocation sets, six direct local probe
tables, and 312 private reversible normalization fixtures
including 125 with zero means. To recompute the original
rank census instead of using its already verified fixed
counts, add `--replay-census`, which is substantially slower.
Scope remains exact representability and physical path
preprocessing, not a resolution of \(P\) versus \(\mathrm{BQP}\).
