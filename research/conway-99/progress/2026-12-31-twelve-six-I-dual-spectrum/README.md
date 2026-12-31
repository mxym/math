# The complementary 22-site diagram for a six-positive twelve-odd square

Zhang, Yongxian

**Upstream convention.** Use the [Hoffman-safe verification](../2026-12-31-twelve-six-seven-222-safe/) for the twelve-odd six-positive source domain. It admits all charge-two norm-22 fields and gives the same 80 retained populations and pair masks.

**Scope.** Work in the rank-38 L+226 branch. Take a physical square with an actual one-negative-cap 226 mother in each of its four directions. Form the charge-four field W by summing those four mothers and subtracting the four corner station columns. Suppose its twelve odd entries comprise six +1 sites P and six −1 sites M. The verified pole and marked-frame reductions leave eleven possible original population indices [911704fb1d31cab788a790e38bb531693f6d9ba1]; three internal edges in the 22 double-negative sites I have also been excluded [a42a50e9]. Only k=e(I)=4,5,6 need be considered. No candidate table is presumed realizable.

This note works with six specified indices and need not assume any of the others impossible. It enumerates just 230 candidate diagrams on the *four corners plus the whole of I*, in contrast to fixing the twelve odd sites. Seventeen diagrams fail a single integer negative-square test, including all five k=6 diagrams at index 2953. Square reversal transfers this exclusion to index 2957, its partner under the verified eight-coordinate square symmetry. This excludes neither entire parent, the other edge counts nor the whole palette.

### Why this short diagram list covers every physical frame

Let A denote the graph adjacency, σ=1_P−1_M, and d_I=A1_I. The neighborhood relation AW=−4W−8·1 and W=σ−2·1_I give Aσ=2d_I−8−4W. Thus at x in I one has d_P(x)−d_M(x)=2d_I(x). A vertex of I-degree three would see all six positive sites and could not share an I edge with another positive-contact vertex: the neighbor would see at least two of those sites, contradicting the one common neighbor on an edge. This also rules out degree greater than three (already impossible by six positives). Two adjacent degree-two vertices would likewise each see at least four positives, with at least two shared. Each I-component is therefore an isolated vertex, an isolated edge or a three-vertex path.

The four actual triangle-leaf columns are included in the upstream source and at every member of P or M their values are zero: this is verified on the full class table, not inferred just from its W signs. Hence no leaf has an I neighbor. Ten of the other I vertices are in ordinary one-corner wings, of sizes 3,3,2,2; the others are far vertices negative in exactly two mothers. In any mother b the number of negative neighbors of a negative vertex equals the number of its positive neighbors (Ab=−4b−4). Its only two positive sites are opposing square corners. If two I sites are adjacent, each common negative mother therefore requires a positive neighbor at both endpoints. Evaluating this explicit four-bit test on all possible pairs shows that a wing edge can only go between opposite wings, and a far edge only between complementary negative bit masks. There are two opposite-wing pairs and three complementary pairs of far masks.

Each opposite-wing pair contributes at most one edge. Indeed, for an edge x~y in these wings the two shared negative mothers already use y as the only negative neighbor of x; x has just its corner as positive neighbor in each. In its third negative mother x has no positive neighbor, hence no negative neighbor. The triangle mate of x in the matching inducing the neighborhood of its wing corner is distinct from y (which is not in this wing), cannot be a second corner, and cannot be one of the two incident leaves since those leaves already have a corner as mate. It has a nonnegative coordinate in all three negative mothers of x. In the six original tables every ordinary site in the wing with this property is in P; this is explicitly checked. For each opposite-wing pair the smaller wing has only one such positive site, which cannot be mate to two sites. A wing vertex occurring twice as an endpoint also cannot occur: its first edge already exhausts its single negative neighbor in each shared negative mother. Consequently there is at most one edge, as claimed.

For each of these five sectors try all binary rectangular matrices on its two shores. Reject degrees above two, adjacent degree-two endpoints, and more than one edge in a wing sector. Keep the lexicographically least edge list under independent permutations on its two shores. At each fixed wing and each fixed far mask all repeated entries are the same *full* source role (same four corner, four mother and four leaf coordinates); the checker verifies this. These are disjoint sectors, so their independent relabeling identifies only indistinguishable named diagrams. No choice or number of ways to complete the odd sites is assumed. The four corner and corner–I adjacencies are supplied by the original fields.

### The integral spectral test

For the true charge-two field U=(W−Σ_x σ(x)d_x)/2 (station field d_x=3e_x−A e_x), the twelve-odd contact theorem gives ||U||²=130−14k. Its full coordinate is U(v)=d_I(v)−3·1_I(v)−3W(v)−4. In particular its coordinates on this 26-site diagram require no unspecified edge. For an original charge-q field f, d_x·f=7f(x)+2q, so 2U·f=W·f−7σ·f since Σσ=0. All W and σ nonzero coordinates have fixed original roles; the pooled far class contributes zero.

In order, take the 26 station columns of the corners and I, the four mothers, and U. If G is their ordinary dot-product Gram matrix and q their charge vector, 9G−11qqᵀ is positive semidefinite: subtract the common constant projection using Σf=−11q and 99 sites. Each saved integer vector instead has strictly negative square in that matrix, hence excludes its indicated diagram. The integer verification uses no numerical eigenvalue or tolerance.

| Original parent | Diagrams at k=4/5/6 | Strict negative-square exclusions |
|---|---|---|
|2555|23 / 13 / 3|0 / 0 / 0|
|2677|23 / 13 / 3|1 / 0 / 0|
|2687|23 / 13 / 3|1 / 0 / 0|
|2938|23 / 13 / 3|3 / 0 / 0|
|2951|23 / 13 / 3|0 / 0 / 0|
|2953|18 / 12 / 5|3 / 4 / 5|

The reported zeros mean that *no certificate is claimed here*, not that every remaining Gram matrix has an extension.

### Replay

Python 3 with NumPy. Run from this directory with the three published upstream source directories:
```sh
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py ../2026-12-31-twelve-six-poles ../2026-12-31-ten-four-rootcharts-v1 ../2026-12-31-twelve-six-opposite-frozen
```
A fourth argument may name the SHA-checked 503/80 source row file generated by the poles checker. Its original numbering is retained. No local LP packages, optimization binaries, generated geometry or seed are inputs. The saved vector coordinates are integer array indices, beginning at zero.
