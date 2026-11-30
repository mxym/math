# Symbolic contraction and mixed guards on the two actual echoes

On the four guarded sectors of the two fixed H/CCZ echoes, exact symbolic Gaussian elimination followed by radical and mixed-guard contraction reduces the terminal Gaussian sums from **54,240 to 13,133** and from **2,456,784 to 395,057**, respectively. Every surviving chart pays its previous physical prefactor completely: with its affine volume included, the largest remaining dyadic exponent is **−3** and **−2**, instead of 6 and 9. The exact signed totals remain \(3309/8192\) and \(34425/131072\). This is a calculation on the same fixed physical circuits, not new synthetic stress fixtures.

The calculation preserves **signed** averages throughout, including genuine zero charts and nonlinear flag constraints. The figures count terminal terms under two different verifiable partitions, not a general runtime bound, an optimal partition, or a claim of speedup over a direct small-width quantum simulation.

## 1. Use a pivot only when its coefficient is one on the whole chart

A guarded chart consists of a Boolean phase \(F(y,x)\), quadratic in the data \(x\) at each exposed public word \(y\), and a known physical coefficient multiplying its uniform signed average. Its polynomials in \(y\) are explicit square-free ANFs, not samples.

If two coordinate data bits \(u,v\) have a joint coefficient exactly the constant one in the Boolean ring, write
\[
       F=uv+uL(y,x')+vR(y,x')+F_0(y,x').
\]
There are no other terms using both \(u,v\), because they would change the written coefficient. Averaging the pair gives
\[
       \mathbb E_{u,v}(-1)^F=\tfrac12(-1)^{F_0+LR}.
\]
Both \(L,R\) are linear or affine in the remaining data, so the new phase is still at most quadratic in that data. This is an exact identity for **every** public word in the chart. The implemented deterministic heuristic chooses among current coordinate pairs with a constant-one coefficient by the product of their two term counts. It does not guess that a low-weight polynomial coefficient is always one. New constant pivots may appear only after the previous symbolic substitutions, allowing more than a search for an initial matched coordinate block. Every pair pays one power of two of the physical coefficient.

## 2. Interleave common-radical conditions, including nonlinear flag solves

When the coordinate-pair sweep stalls, compute the common data radical of all the coefficient matrices of the current polar pencil:
\[
        R_{\rm com}=\{a:\ B_I a=0\text{ for every written coefficient mask }I\}.
\]
For \(a\in R_{\rm com}\), the effect of translating along \(a\) is the linear character \(\ell_a(y)=F(y,a)+F(y,0)\), independent of the other data. The map \(a\mapsto\ell_a\) is linear on \(R_{\rm com}\), since all those pairwise polar terms vanish. This lets one find the following cases by binary elimination **on the character coefficient lists**, not by sampling values of flags.

* If the span contains the constant one, the entire chart is a signed zero.
* A nonzero data direction of identically zero character may be removed with no cost.
* If a linear combination of the characters is \(y_i+h(y_{\ne i})\), integrate its data direction and impose the character-zero equation. The coefficient of \(y_i\) must be exactly the constant one; \(h\) itself need not be affine. For every setting of the other flags it fixes precisely one \(y_i\), paying a factor \(1/2\) in the public average. Substitute \(h\) into **all** remaining phase terms.

In the last two cases the remaining data representatives may be chosen by setting one original data coordinate on which \(a\) is one to zero. That coordinate hyperplane is a complement of \(\langle a\rangle\); its uniform average implements the quotient after the eliminated one-bit character. There is no division by a flag-dependent event probability. After either successful step, run the constant-pair sweep again. For example the radical equation \(y_0+y_1y_2=0\) can expose a true pair whose previous coefficient was \(1+y_0+y_1y_2\). The replay includes exactly that example, and one where two individually nonconstant radical characters sum to the contradictory constant one.

All transformations leave the remainder at most quadratic in the currently unguarded data. They may increase degrees in public flags; this is tracked rather than silently assuming a fixed symbolic degree over growing instances. The polynomial algebra here is in the sizes of the explicit intermediate ANFs.

## 3. Allow the final guard set to include old data

At the end of those substitutions, rechoose which bits are selected before the last quadratic Gauss sum. The old public bits always give a valid guard set, but need not be used unchanged. A sufficient, readily checkable condition on a proposed set \(H\) is that every written monomial contain at most two unselected variables. The implemented deterministic heuristic deletes redundant bits, tries a greedy coordinate cover of residual high-degree monomials, and can exchange two old selected coordinates for one new coordinate when all newly violating monomials share it. After reordering \(H\) as the new public set, the checker verifies the sufficient condition from the full remaining ANF before summing the terminal Gaussian means. This does not claim a minimum affine guard set or exhaustive search.

In particular the old and new terminal counts refer to their **respective** conditionings. One should not identify an old flag word with a new mixed-coordinate word. Nor is the sum of absolute conditional Gauss contributions invariant under that reconditioning.

## 4. End-to-end fixed physical results

The input is exactly the branch hierarchy of [the earlier guarded signed fold](FactorSignedShearGuards.md): the same two physical circuits, data readouts, one signed public translation on the applicable side, and the same affine support subdivisions from degree-one and degree-two radical constraints. No changelog adjustment changes either circuit. Apply the above compiler to every resulting affine chart. The following quantities include its actual affine-volume and signed-fold probabilities.

| Wires, primary data value | Old terminal words | New terminal words | Entire zero charts removed | Newly solved flag equations | Max. exponent | Exact signed contribution |
|---|---:|---:|---:|---:|---:|---:|
| 9, 0 | 10,016 | 2,660 | 266 | 258 | −3 | \(2733/16384\) |
| 9, 1 | 44,224 | 10,473 | 79 | 331 | −3 | \(3885/16384\) |
| 12, 0 | 2,042,640 | 333,842 | 292 | 1,648 | −2 | \(10223/65536\) |
| 12, 1 | 414,144 | 61,215 | 40 | 214 | −2 | \(13979/131072\) |

The total absolute conditional mass under the new terminal charts is \(39961/16384\) and \(996567/262144\), compared with \(82455/16384\) and \(195003/16384\) in the preceding folds. Thus cancellation still matters, despite the sizeable real decrease. These are sums of magnitudes of the representation-specific terminal contributions, not error bounds for ignoring all remaining terms.

Before the terminal sums, write the new chart expression as \(\sum_j W_j\mathbb E(-1)^{F_j}\) with positive dyadic weights including all affine volumes and paid factors. The exact envelopes \(\sum_j W_j\) are \(1955/128\) and \(1282171/16384\), and the largest **joint** ANF degrees are 9 and 8. In particular a fixed-degree signed generator can target physical additive precision by using raw tolerance \(\epsilon/\sum_j W_j\) on each of these already generated charts, rather than dividing by the original circuit's exponential scale. The [fixed-degree generator bound](https://eccc.weizmann.ac.il/report/2007/132/download/) is relevant only with those actual degree and total-envelope checks. Its constants do not give a numerical speed claim on these 9- and 12-wire fixtures; the verifier below uses exact sums. There is no generic proof of polynomially many charts, a bounded final degree, or an affordable envelope for arbitrary BQP.

Run `python3 verify_factor_symbolic_echo_repartition.py` in normal mode for the full replay; `--quick` skips the twelve-wire totals. It compares the transformations with exact direct normalized means on 84 small conditional forms, checks the two explicit nonlinear and contradictory radical examples, and reconstructs the complete signed and absolute totals in the four physical sectors. The coordinate Gaussian identity itself is classical; the empirical conclusion is the reduction on these actual signed examples and the normalization certificate after interleaving radical and mixed-guard steps.
