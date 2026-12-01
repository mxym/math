# Five-bank physical readout by a product sandwich

This is an exact scalar contraction for the **first five banks** of each frozen
alternating-matching word. It is not a calculation of the long 15/16 or 18/10
readout. Unlike the preceding explicit Pauli pullback and row-query scheme,
it puts local rank-one matrices in the product expansion and then sums the true
two-bank source jointly against each product.

## Terminal operator in the source chart

Write $D_T$ for the CCZ sign layer on matching $T$, $K=H^{\otimes n}$
and $R_T=KD_TK$. The first five cyclic matchings are $A,B,C,A,B$.
The conventional circuit starts in the uniform plus state, changes by $K$
between the banks, and reads $X_t$ after the final sign bank (equivalently
put a final $H_t$ before a physical $Z_t$ detector). In the globally
Fourier-transformed alternating frame, the state on the cut after two banks is
`psi = D_B prod_{g in A} phi_g` and the remaining word is
`R_B D_A R_C` with detector $Z_t$. On each first-bank triple, the real
normalized source vector is
`phi = [3,1,1,-1,1,-1,-1,1]/4` in local little-endian order.

Let $u,v$ be the two partners of $t$ in $B$; pair-linearity means
$t,u,v$ are in distinct $A$ triples. A reflected triple is
$I-2P_X^{\otimes3}$ with $P_X=|{-}\rangle\langle{-}|$.
The projectors of this triple before and after conjugation by $Z_t$ are
orthogonal, so the true terminal $B$ bank pulls $Z_t$ to
`Z_t (I - 2 P_X(u) P_X(v))`. All other gates of that bank commute with the
detector. In the preceding $A$ bank, $Z_t$ commutes with each gate,
and $X_u$ changes into $L_u=X_u CZ(a,b)$, where $a,b$ are its
$A$-partners. Define $L_v$ the same way. Hence the single operator needed
at the entrance of $C$ is the conjugation by $R_C$ of

```
(Z_t/2) (I + L_u + L_v - L_u L_v).
```

Expand $CZ(a,b)=I-2P_Z(a)P_Z(b)$, $P_Z=|1\rangle\langle1|$,
into products of one-site matrices. On each $C$ triple conjugate a product
$F$ by its rank-one $P=P_X^{\otimes3}$:
$F-2PF-2FP+4PFP$. Each term remains a product of one-site matrices.
If all sites commute with $P_X$, keep the single original product. If only
one site fails to commute, and is $Z_i$ or $P_Z(i)$, use the two-term
identity
`R Z_i R = Z_i - 2 Z_i P_X(j) P_X(k)`,
or `R P_Z(i) R = P_Z(i) + Z_i P_X(j) P_X(k)`, multiplying by
the commuting matrices on the other two sites. Merge proportional primitive
integer products, and then use reality of the source to merge **global**
transpose pairs $M$ and $M^T$; separate one-site transpositions are not
asserted to preserve the scalar.

## Contracting one product against the actual input

Let $M=\bigotimes_i M_i$ be one such product. A $B$ triple all of whose
$M_i$ are diagonal commutes with $M$, and cancels between the two arms
before any expansion. Let $r(M)$ be the number of remaining $B$ triples.
On each, expand the diagonal gate as $I-2P_Z^{\otimes3}$ on each side.
A single four-valued selector now pins all three wires to one on the left,
on the right, on both, or neither, with weights $1,-2,-2,4$, respectively.
For a fixed selector assignment, the entire contraction becomes a product
of weighted three-site source scalars on the disjoint $A$ triples, then
sum the assignments with their signed weights. The exact denominator for the
source tables is $16^{|A|}$.

Each source table has 64 integers: its position is the six-bit mask of the
local left/right pins. Compute all of them by a six-bit superset zeta
transform of `q[x] q[y] prod_i M_i[x_i,y_i]`, where $q=4\phi$.
Share a table between terms whenever the ordered tuple of matrices agrees.
With $p$ normalized products, $c$ distinct source tables, and
$L=\sum_M 4^{r(M)}$, the contraction costs $O(64\cdot6c + np+nL)$
exact operations after constructing the product sum. The selector weights can
be streamed with no large array; the measured implementation uses a small
$4^{|B|}$-entry weight lookup. Space is $O(np+64c+4^{|B|})$ table
entries for this implementation (not a resident-memory byte measurement).
For this fixed-depth construction and integer site entries of bounded size,
exact intermediate bit lengths are $O(n+\log(p+1))$; the local stencil has
at most five noncommuting sites before the $C$ bank and the formula has
constant structural product count. On the two checked fixtures the
accumulator uses exact binary64 dyadics: clear the maximum coefficient
denominator and sum per-product absolute bounds
$9^{r(M)}\prod_A \max|\text{table entry}|$ over admissible pin masks.
This stays below $2^{34}$ and $2^{44}$, respectively. A product with a
zero factor table contributes zero and is skipped. No approximation or
truncation is used.

## Reproduction and scope

```sh
node verify_factor_five_bank_product_sandwich.js
node verify_factor_five_bank_product_sandwich.js --benchmark
```

| Original fixture | Banks evaluated | Exact physical bias | Product terms | B selector assignments | Distinct 64-entry source tables |
|---|---:|---:|---:|---:|---:|
| 15/16 | 5 | 75/512 | 30 | 3,345 | 18 |
| 18/10 | 5 | 22265/131072 | 48 | 34,161 | 23 |

The source-selector counts are below the predeclared $2^{n-2}$ counts
for both fixtures. Unlike the earlier fifth-bank Pauli procedure, this
actually evaluates the fifth-bank scalar and gives zero readout error. Its
selector assignment and the earlier source-pin query leaf are different
work units, so their counts alone are not a runtime comparison.

The verifier checks 50 smaller cases against independent original-frame
BigInt Walsh evolution. The two exact five-bank values above also agree
with independent original-frame integer Walsh evolution of the actual
five-bank prefixes (Python), and the three same-depth dense JavaScript
controls. No such check runs an original long endpoint. For timing, all
four JavaScript methods take the same 5-bank input and include planning,
matrix/table setup, contraction, and readout; comparison checks occur after
the timed computation. On one Xeon Platinum 8573C core (Node 24.22.3),
three processes with 20 warmups and 41 rotated timed calls per method gave
median ranges **0.415–0.455 ms vs 0.483–0.527 ms** (15 wires) and
**1.115–1.191 ms vs 4.106–4.454 ms** (18 wires) against the fastest of
the three dense controls on each process. Only the larger fixture showed a
large consistent margin.

The trade is as stated: rank-one absorption works here because this
particular terminal readout fits a fixed four-product operator before one
additional reflected bank, and the actual input has the two-bank factor
form. Iterating product expansion through the rest of the original
words was not measured, is not justified by this budget, and may explode.
This is not a general compressed representation, an all-input or a
long-word guarantee, or a result on equality of complexity classes.
