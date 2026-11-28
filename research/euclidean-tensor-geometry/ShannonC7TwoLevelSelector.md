# Two nested selection steps for the seven-cycle

We obtain the unconditional lower bound
$$
\boxed{\Theta(C_7)>3.258838874056022.}
$$
Here $\Theta$ is the unlogged Shannon capacity. This is an asymptotic bound, **not** the rate of an exhibited independent set in dimension 680, and not the exact capacity. It exceeds the rate of [Leo Tang's pinned construction](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81), $3.258838705444608832\ldots$, by about $1.69\cdot10^{-7}$. The [first isolated-box refinement](ShannonC7IsolatedTangBound.md) gave $3.258838783563003630\ldots$ and a separate same-dimension finite improvement. Here we modify the underlying five-coordinate sets, recount the entire construction, and change one word in its three-input rule.

## 1. Isolate two ordinary words before building the gadgets

Index five-coordinate words by $n=\sum_{i=0}^4 7^i x_i$. Use the main set $I$, auxiliary set $X$, private endpoints, and eight two-word exchanges from the [fixed five-coordinate data](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/blob/b5d6c2c2c981f89f5c62f3db9d26dab045464f81/vendor_tan/data/base_c7.json). Both $700$ and $11554$ are in $I\cap X$, are mutually nonconfusable, and are fixed by
$$
T(x_0,x_1,x_2,x_3,x_4)=(2-x_1,x_3,x_0,2-x_2,x_4)\pmod7.
$$
Write $E=\{700,11554\}$ and let $Y$ be the graph induced by the five-coordinate words separated from both words of $E$. Delete $E$ from $I$ and $X$, leaving everything else unchanged. Every retained element, every private endpoint, and every coordinate word appearing in any of the eight exchanged pairs belongs to $Y$. These assertions are checked directly with the coordinate metric. $T$ preserves $Y$, because it is a graph automorphism fixing $E$. Products, subsets, the prescribed exchanges and transformed codebooks therefore stay in powers of $Y$. In particular all confusability tests in the reduced construction agree with the induced graph, not just with a formal profile recursion.

Use [Tandon's heterogeneous gadget products](https://arxiv.org/html/2608.30273v1) and Tang's pinned expression tree. The reduced base passes the gadget axioms with profile $(365,8,365,320,26,19)$. Recounting the five base overlaps $(C_1,C_2,C_3,C_4,q_{15})$ gives
$$
(27308,\ 12675483,\ 13872465,\ 816054626145772,\ 12707883).
$$
Recount all further left-pattern overlaps on this same reduced base. The resulting seven-family inputs $P,Q,L$ are the new values of `Phi(g0), Phi(g4), Phi(g8)`: they live in $Y^7,Y^{15},Y^{12}$ respectively (35, 75, 60 original $C_7$ coordinates). Their 21 exact entries are given in the [certificate](shannon_c7_two_level_selector.json). None of the old numerical input profiles is reused.

## 2. Mutate one rule word and isolate two boxes

Use the seven lane labels $B,N,A,D,O,H,V$ with prescribed separated pairs $BO,BH,BV,NA,ND,NO,NH,NV,AD,AH,DV$. In the [Buys–Polak–Zuiddam](https://github.com/spectra-research/shannon-capacity-lean/tree/aa21eeb12b75b0413d3fa9fb4208b5d0bf2c4d65/ShannonBounds) ternary combining rule $S_{3b}$ replace **only** $DHN$ by $DVN$ in the output $N$-lane. The verifier checks pairwise separation within each new lane and across every prescribed pair of lanes: two label words separate if at some position they use prescribed separated labels. The mutation preserves lane sizes on these inputs because $|Q_H|=|Q_V|$.

Now both $AHN$ and $DVN$ occur in the $B$- and $N$-lanes. The corresponding two disjoint boxes are mutually separated; their union is also separated from every box left after deleting them from both lanes. These facts are directly checked on the word lists. Let $j$ be their combined cardinality:
$$
j=|P_A||Q_H||L_N|+|P_D||Q_V||L_N|.
$$
Write $v$ for the remaining lane sizes and $R=K_{4a}(v,v,v,v)$ for the integer obtained by expanding the fixed terminal word list as products of sizes. Its box code is an independent set in $Y^{136}$. Full decimal $j,R$ and all entries of $v$ are in the certificate.

## 3. The two independent choices and the exact strict bound

For a length-$t$ string of blocks in $Y^{34}$, choose the $s$ residual positions, use the $j$ isolated symbols anywhere else, and pack consecutive groups of four residual positions with the $R$-code (one fixed residual word per leftover position). Distinct patterns separate, as do distinct codewords in one pattern. The resulting cardinality is at least
$$
\sum_s {t\choose s}j^{t-s}R^{\lfloor s/4\rfloor}
\ \ge R^{-1}(j+R^{1/4})^t.
$$
Consequently $\Theta(Y)\ge(j+R^{1/4})^{1/34}$. At the outer level $C_7^{\boxtimes5}$ contains the disjoint union of the two isolated vertices $E$ and $Y$. For each $k$ the same selection proof with $\alpha(Y^{\boxtimes k})$ in place of $R$ gives
$\Theta(C_7)^5\ge 2+\alpha(Y^{\boxtimes k})^{1/k}$. Taking the supremum in $k$ proves
$$
\Theta(C_7)\ \ge\ \left[2+(j+R^{1/4})^{1/34}\right]^{1/5}
=3.258838874056022304086767\ldots.
$$
For a rational $a/b$ near this last value set $H=(a^5-2b^5)^{34}-jb^{170}$. After checking $a^5-2b^5>0$ and $H>0$, comparison of the constructed rate with $a/b$ is exactly the sign of $Rb^{680}-H^4$. The verifier obtains opposite strict signs at the consecutive decimals $3.258838874056022$ and $3.258838874056023$. The upper decimal bounds this construction's rate, not $\Theta(C_7)$.

## Replay and attribution

Run `python3 verify_shannon_c7_two_level.py` in this directory for the modified word lists and the exact two-level arithmetic. For the full live replay from the original data, run:

```sh
python3 verify_shannon_c7_two_level.py --upstream /path/to/pinned-tang-checkout
```

The full mode checks the same upstream byte hashes as the [first certificate](shannon_c7_isolated_tang_certificate.json) before using them, verifies the two deleted words against the physical supports, rebuilds the base and nested counts with the [compact exact block counter](shannon_c7_compact_count.py), and compares all new child profiles. Python 3.9+ and NumPy are needed for this mode; do not pass `-O`. The upstream checkout is not edited.

The prior repository [isolated-box argument](https://github.com/mxym/math/blob/14670d63b771e931ec911010cc4a2495a6ae32a4/research/odd-cycle-shannon-capacity/C7.md) already exploited $AHN$ in a different tree. The present changes are the reduced base, the second common box forced by a rule mutation, and the nested use of those two scales. We rely on the cited set-level gadget constructions, not on their unchanged numerical counts; this is neither a formalization nor a claim of exhaustive literature priority.
