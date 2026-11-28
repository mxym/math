# An isolated-box refinement of Tang's seven-cycle construction

For the unlogged Shannon capacity of the seven-cycle, we obtain the unconditional numerical bound
$$
\boxed{\ \Theta(C_7)>3.258838783563003.\ }
$$
There is also an explicit, strictly larger independent-set construction in **the same 680th strong power** as Tang's, with rate greater than **3.258838706899590**. The stronger boxed rate is an asymptotic construction, not a claimed rate in dimension 680.

**Comparison.** [Leo Tang's fixed October 2026 certificate](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81) gives $M_{\rm Tang}^{1/680}=3.258838705444608832\ldots$. Our stronger rate exceeds that instance by about $7.81\times10^{-8}$. The [comparison table](https://teorth.github.io/optimizationproblems/constants/9a.html) identifies Tang's submission as a computational certificate, not an independently formalized theorem. Our comparison is to the pinned certificate, not a claim that a literature search can establish global priority. The exact capacity remains unknown.

## Input and attribution

A seven-family representation consists of independent sets indexed in the order $B,N,A,D,O,H,V$. Two families are **separated** when no point of either is equal or confusable with any point of the other. We require separation for the eleven unordered pairs
$$BO,\ BH,\ BV,\ NA,\ ND,\ NO,\ NH,\ NV,\ AD,\ AH,\ DV.$$
[Ravi Tandon, Definitions 4–6 and Proposition 1](https://arxiv.org/html/2608.30273v1) gives the set-level meaning of these families and the heterogeneous product construction. The combining rule $S_{3b}$ and terminal $K_{4a}$ are due to [Buys, Polak and Zuiddam](https://github.com/spectra-research/shannon-capacity-lean/tree/aa21eeb12b75b0413d3fa9fb4208b5d0bf2c4d65/ShannonBounds). We use Tang's already constructed ordered triple $P,Q,L$ (his fields `Phi(g0)`, `Phi(g4)`, `Phi(g8)` in dimensions 35, 75 and 60). They are actual families in strong powers of $C_7$; a seven-entry size vector alone is not a realization.

Set $W=S_{3b}(P,Q,L)$, in dimension $d=170$. A word such as $AHN$ stands for a Cartesian box $P_A\times Q_H\times L_N$. By the rule's separation conditions, distinct boxes in any single output lane are disjoint and separated. The accompanying [exact certificate](shannon_c7_isolated_tang_certificate.json) gives the input vectors, all word lists, and the resulting integers in decimal.

The [repository's earlier isolated-box argument](https://github.com/mxym/math/blob/14670d63b771e931ec911010cc4a2495a6ae32a4/research/odd-cycle-shannon-capacity/C7.md) observed the identical $AHN$ overlap in a different dimension-140 construction. We reuse that observation; neither the extraction principle nor Tang's gadgets are new here. The present contributions are the stronger numerical bound on Tang's specific realization and a finite slice-by-slice replacement in that same dimension.

## Removing one isolated box

The word $AHN$ occurs in both output lists $S_{3b,B}$ and $S_{3b,N}$. Consequently the same physical box
$$U=P_A\times Q_H\times L_N\subseteq W_B\cap W_N$$
has size
$$c=15629895598715059836775020103036682147843528406813269403354379995052128967457248320720.$$
Every point of $U$ is separated from every **other** point of $W_B\cup W_N$, since it belongs to both independent sets. It is separated from all other five lanes by the cross-separations of $W_N$. Delete $U$ from $W_B,W_N$ and retain the other lanes, obtaining residual families with weight vector $X$. Exactly $c$ is deducted from each of the first two weights and nothing from the others: we need no assertion about the rest of $W_B\cap W_N$.

Write $R=K_{4a}(X,X,X,X)$ for the cardinality of the residual four-coordinate construction. In this notation a terminal word is expanded into the product of its indicated lane sizes and the products are summed. Different terminal words differ in some separated coordinate, so these are disjoint boxes forming an independent set. The program checks this condition directly rather than treating it as a numerical identity.

For any $t$, choose $j$ residual positions among $t$ macro-coordinates; in the other positions put arbitrary elements of $U$. In the residual subsequence use disjoint blocks of four with the $R$-word residual code and a fixed residual symbol at any leftover positions. Different patterns of chosen positions separate because $U$ is separated from every residual symbol. Within each pattern the Cartesian code choices separate, with cardinalities multiplying. Hence
$$
\alpha(C_7^{\boxtimes dt})\ge
 \sum_{j=0}^t {t\choose j}c^{\,t-j}R^{\lfloor j/4\rfloor}
 \ge R^{-1}(c+R^{1/4})^t .
$$
Taking $(dt)$-th roots and the limit proves
$$
\Theta(C_7)\ge(c+R^{1/4})^{1/170}
 =3.2588387835630036304320495\ldots .
$$
For the displayed strict decimal lower bound $a/b=3.258838783563003$, the checker verifies $a^{170}-cb^{170}>0$ and the exact integer inequality
$R b^{680}>(a^{170}-cb^{170})^4$. No floating-point comparison is used.

## A separate finite improvement in dimension 680

We need not reuse the same four-word terminal across every pattern of isolated coordinates. For each $j=0,1,2,3,4$ choose the explicit residual terminal listed in the certificate, respectively of sizes **1, 2, 7, 14, 49** as lists of *label words*. Let $r_j$ be its expanded cardinality on $j$ copies of $X$; in particular $r_0=1$, $r_4=R$. For each set of $j$ residual positions in a length-four macroblock, use this $j$-terminal on those positions and arbitrary $U$ in the others. Separation within and between these slices gives the independent-set size
$$
N_{680}=\sum_{j=0}^4 {4\choose j}c^{4-j}r_j .
$$
The exact 349-digit integers $N_{680}$ and $M_{\rm Tang}$ are included in the certificate. The checker verifies $N_{680}>M_{\rm Tang}$ and
$$N_{680}^{1/680}=3.2588387068995909453725100\ldots .$$
There is an additional consistency check not needed for existence: in each isolated-position pattern, keep the original $K_{4a}$ words having $B$ or $N$ on all isolated positions and project away those positions. Distinct surviving words still separate in a remaining position, since neither $B$ nor $N$ separates from the other or itself. These residual projections exactly recover Tang's old cardinality after multiplication by powers of $c$. The new chosen residual terminal is at least as large as each original projected list at the corresponding length, and the total gain is strict.

## Reproduction and limits of verification

`python3 verify_shannon_c7_isolated_tang.py` uses the standard library. It verifies every required intra- and cross-lane separation, both displayed lower decimals, the 349-digit counts, and the exact comparison to the old finite code. Its inputs are the three realized profiles named above.

For an end-to-end reconstruction from the 367-word five-dimensional base, obtain [Tang's fixed checkout](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81). From this directory run:

```sh
python3 verify_shannon_c7_isolated_tang.py --upstream /path/to/tang-checkout --compact
```

The bridge checks the bytes of Tang's checker, certificate and every Python/data dependency against their pinned SHA-256 digests. It obtains the profiles from the running upstream construction and compares them with all 21 input entries, dimensions, and the exact $M_{\rm Tang}$. The optional [compact counter](shannon_c7_compact_count.py) uses NumPy only for integer storage of base offsets; its cardinalities are Python integers. It independently computes membership counts in unions of neighborhood boxes by intersecting integer bitmasks across coordinates. Specifically, for each coordinate value it marks the reference boxes with which that value is confusable. AND across coordinates leaves a zero mask exactly for words outside every reference neighborhood. Dynamic programming multiplies the coordinate histogram counts and adds the disjoint source blocks. This recomputes Tandon's five base ledger counts and Tang's nested counts using the upstream set descriptions. It does not independently re-derive all of Tandon's gadget theorems or formally verify the upstream programs. Omitting `--compact` selects Tang's original neighborhood counter and can require substantially more memory. Do not run with Python's `-O` option.
