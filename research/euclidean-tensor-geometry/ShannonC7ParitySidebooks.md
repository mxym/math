# Zero-error codes for the seven-cycle from parity-counted side codebooks

We give an independent set of **349-digit cardinality** $N$ in the fixed strong power $C_7^{\boxtimes 680}$ with
$$
3.258839468645013 < N^{1/680} < 3.258839468645014.
$$
A second, asymptotic construction gives the unconditional unlogged capacity bound
$$
\boxed{\Theta(C_7)>3.258839643795990.}
$$
The fixed-dimensional rate alone exceeds our [previous asymptotic lower bound](ShannonC7TwoLevelSelector.md). The comparison point [Leo Tang's 680-dimensional certificate](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81) has rate $3.258838705444608832\ldots$. The fixed and asymptotic improvements over that construction are respectively about $7.63\cdot10^{-7}$ and $9.38\cdot10^{-7}$. Neither new upper endpoint is an upper bound on the capacity; the exact capacity remains open.

## One count for a whole family of side codebooks

[Tandon's heterogeneous Gao product, Theorem 1](https://arxiv.org/html/2608.30273v1), allows independent left side codebooks $J_H,J_V$, not necessarily the left gadget's own auxiliary code. Each is used through just two numbers: its cardinality $j$, and $q$, the number of codewords outside the closed confusability neighborhood of the left neutral set. The neutral book $J_0$ has the additional separation condition in that theorem. Tang's tree uses this freedom with automorphic images of recursively constructed main codes. Our change is in the actual sets used as side books.

For an ordinary Gao product, the neutral auxiliary class is the **even-parity union**: in each factor choose either its neutral class $E_i=X_i^0$ or its nonneutral class $D_i=X_i^H\cup X_i^V$, and keep the Cartesian products with an even number of $D_i$'s. This follows inductively from
$E_{12}=E_1E_2\cup D_1D_2$ and $D_{12}=E_1D_2\cup D_1E_2$, where juxtaposition denotes Cartesian product. A factor itself may be heterogeneous; we then use its actual $E_i,D_i$ as the reference classes. We never assume that the two closed neighborhoods $N(E_i),N(D_i)$ are disjoint.

For a source set $A_i$, classify each point by which of these two neighborhoods contain it: neither, even only, odd only, or both. Its response is $(j_i,z_i,s_i,t_i)$, where $j_i=|A_i|$, $z_i$ counts points with a nonempty response, $s_i$ counts points with exactly one response and $t_i$ is the even-only count minus the odd-only count. The response of a Cartesian box is obtained by multiplying each of the four entries coordinatewise. Specifically, for that box the number outside the neighborhood of the even-parity union is
$$
q=\prod_i j_i-\prod_i z_i+\tfrac12\left(\prod_i s_i-\prod_i t_i\right).
$$
Indeed, no parity can be realized if a coordinate has no response. If all coordinates respond and at least one responds both ways, an even choice is possible. The remaining uncovered words are exactly the forced-odd words; the last term counts them. For a disjoint union of boxes the four products are summed before evaluating this formula. The count works even when some $t_i$ are negative.

## The six independent sidebooks

Use the [Buys–Polak–Zuiddam](https://github.com/spectra-research/shannon-capacity-lean/tree/aa21eeb12b75b0413d3fa9fb4208b5d0bf2c4d65/ShannonBounds) seven-family representation with labels $B,N,A,D,O,H,V$. In **every** new sidebook we use the same 21 terminal words: the 17 words of the $B$-lane and the four words of the $H$-lane of $S_{3b}$. This is an independent code since the lanes are separated and each is independent. We do not claim the 21-word terminal is new or optimal. On each elementary five-coordinate source block first apply
$$
F(x_0,x_1,x_2,x_3,x_4)=(x_0,\,2-x_2,\,x_4,\,x_1,\,2-x_3)\pmod7 .
$$
It is an automorphism and fixes the two words used by the outer selector. The local response therefore uses the *actual transformed physical sets*, not just their sizes.

Write $G$ for the base five-coordinate gadget, $C=\mathrm{Gao}(G,G)$, $D=\mathrm{Gao}(G,\sigma G)$, $H$ for Tandon's 15-dimensional $G_{15}^{\mathrm{het}}$, and $K=\sigma G_{15}^{A,\mathrm{het}}$. Here $\sigma$ swaps the two transversal roles. The table gives the source triple and reduced-base counts; each unit of width is five original coordinates. A pure reference uses even/odd parity across ordinary base factors. In the mixed row its three references are respectively ordinary $G_{15}^{X}$ and two copies of $G_{15}^{A,\mathrm{het}}$ (swapping transversal names does not change the neutral/nonneutral split).

| Width | Source triple | Reference | Side size $j$ | Outside count $q$ |
|---:|---|---|---:|---:|
| 3 | $G,G,G$ | pure | 48691893 | 12678723 |
| 4 | $G,D,G$ | pure | 17792107921 | 5315384880 |
| 5 | $G,D,D$ | pure | 6502531300797 | 2114919958959 |
| 6 | $\sigma C,D,D$ | pure | 2376851889012409 | 815692818512412 |
| 9 | $H,K,K$ | pure | 116132575884288406207437 | 42356823679216812544551 |
| 9 | $H,K,K$ | mixed | 116132575884288406207437 | 42346753024863694122607 |

Each row is also constructed on the **unmodified** base for the finite theorem; the [certificate](shannon_c7_parity_sidebooks.json) records those different counts. The two width-nine rows illustrate why the reference must be specified: the same independent set has different outside counts. The larger mixed sidebook need not improve $q$ in isolation; both $j$ and $q$ enter the product.

## Feeding the books into the existing tree

Start from the [pinned expression tree](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/blob/b5d6c2c2c981f89f5c62f3db9d26dab045464f81/certificate.json). We retain the two latter top branches and reassociate the first branch as described below. For a sibling or nested left pattern, form its neutral book from the auxiliary set of the heterogeneous product on the **same ordered child pair**, using the selected inner sidebooks. This is legal because changing sidebooks does not change the main code, selected private pairs or transversals of the ordinary product. At the original 10- and 15-dimensional patterns use their original neutral books. Thus changes to an inner side are propagated, not treated as though the old neutral profile were unchanged. Tandon's profile formulas give the new six profile entries by integer arithmetic. The four unreassociated branches are specified by `ASSIGN` in the verifier; the mixed 45-dimensional left branch, for example, keeps its original sides at width 6. All unmarked choices retain their original meaning.

For the first 35-dimensional input, start with the ordinary $G_{15}^{X}$ and the admissible neutral book whose profile is the original `P15X` entry. Append three copies of $G$ one at a time. At each stage advance the ordinary left gadget by Gao’s product and take its new neutral book to be the heterogeneous auxiliary on the same pair, with both sides supplied by the current width-3, width-4 or width-5 book. Finally combine the resulting ordinary 30-dimensional left gadget with $\sigma G$ and the width-6 book on both sides. Every intermediate ordinary neutral/nonneutral reference thus has the parity form used above. The other two input dimensions and the final dimension do not change.

The resulting three seven-family inputs still have dimensions $(35,75,60)$. The [earlier two-box rule](ShannonC7TwoLevelSelector.md) replaces $DHN$ with $DVN$ in the $N$-lane only and isolates $AHN,DVN$, of combined size $b$. For the **full, unpeeled base**, first expanding the ordinary $K_{4a}$ on the new four macroblocks already gives a 680-coordinate rate $3.258839463460474457\ldots$. Next condition on the exact positions occupied by the isolated boxes, and choose the [previously verified residual terminals](ShannonC7IsolatedTangBound.md) of lengths $0$ through $4$. If $r_s$ is their expanded size in the new residual profile, this yields the larger explicit integer
$$
N=\sum_{s=0}^4 {4\choose s}b^{4-s}r_s .
$$
The certificate gives the full integer and all data needed to generate its codewords; the verifier checks the strict 680th-root enclosure directly with integer powers.

For the asymptotic theorem, remove the two original five-coordinate words $700,11554$ from both base sets first. As [proved and checked previously](ShannonC7TwoLevelSelector.md), every retained support lies in the induced graph $Y$ separated from them. Both the original transform $T$ and the new transform $F$ preserve $Y$. All response counts, inherited left-pattern counts and child profiles are recomputed on this reduced base. Now $R$ is the full four-position residual code size at this level. The two selection arguments give
$$
\Theta(C_7)\ge\left(2+(b+R^{1/4})^{1/34}\right)^{1/5}
=3.2588396437959909557867339\ldots.
$$
The calculation tests opposite strict signs at the consecutive decimals $3.258839643795990$ and $3.258839643795991$ by comparing $R d^{680}$ with $((a^5-2d^5)^{34}-bd^{170})^4$ for the respective rationals $a/d$, with positive intermediate quantities. The stronger asymptotic number is not advertised as the 680-coordinate rate.

## Reproduction

In this directory, run `python3 verify_shannon_c7_parity_sidebooks.py` for both arithmetic certificates. To reconstruct the physical response vectors and inherited data, use Python 3.9+, NumPy and [Tang's checkout at the specified commit](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81):

```sh
python3 verify_shannon_c7_parity_sidebooks.py --upstream /path/to/tang-checkout
python3 verify_shannon_c7_parity_sidebooks.py --upstream /path/to/tang-checkout --unpeeled
```

Each full run checks the pinned input hashes, reconstructs its own base and expressions, then measures membership against the even set, the odd set and their union for every transformed source lane. Those three neighborhood counts recover all four response entries without using the parity formula as a counting oracle. The parity formula is used only when combining the three segments. The programs rely on the cited gadget theorems; they are not a formal proof of those prior theorems. Run without Python's `-O`.
