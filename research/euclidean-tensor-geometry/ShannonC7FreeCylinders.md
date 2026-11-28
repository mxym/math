# Recycling an unrestricted coordinate in a seven-cycle zero-error code

We obtain an unconditional lower bound
$$
\Theta(C_7)>3.258840558337903
$$
and an independent set of 349-digit cardinality $N$ in $C_7^{\boxtimes680}$ with
$$
3.258839473706769<N^{1/680}<3.258839473706770.
$$
These are two different claims: the first uses a capacity inequality, while the second counts a single finite code. Neither asserts the exact capacity or an optimal code in 680 dimensions. The [previous marked construction](https://github.com/mxym/math/blob/1d782288a3c395a24e38cf704b542b4b99cb054e/research/euclidean-tensor-geometry/ShannonC7MarkedTerminal.md) gave respectively $3.258839715107569\ldots$ and $3.258839473667788\ldots$.

## A free coordinate is a channel, not a single codeword

For graphs we use the ordinary, unlogged Shannon capacity, $\Theta(G)=\sup_n\alpha(G^{\boxtimes n})^{1/n}$. It is monotone on subgraphs obtained by deleting vertices, supermultiplicative on strong products, and superadditive on disjoint unions. The last assertion follows, for example, by choosing component positions and tensoring codes inside them; for either component take a common long block length approaching its capacity, then group the positions of each type, losing at most a bounded remainder. If several subgraphs of an ambient graph have no confusability across them, their capacities can therefore be added. We never use an equality for the capacity of a disjoint union.

Let $Y$ be the induced graph in $C_7^{\boxtimes5}$ on the vertices separated from both independent selectors $700,11554$, with the [fixed base-seven encoding and parity input data](https://github.com/mxym/math/blob/ddfb281670951fac418c3e82277d7c8e02f2c2c7/research/euclidean-tensor-geometry/ShannonC7ParitySidebooks.md). Thus $\Theta(C_7)^5\ge 2+\lambda$ for $\lambda=\Theta(Y)$. Our three inherited child gadgets have widths $7,15,12$ in **units of $Y$**. In each child its seven certified independent families have labels $B,N,A,D,O,H,V$. The guaranteed separated pairs are
$$BO,BH,BV,NA,ND,NO,NH,NV,AD,AH,DV.$$
A three-letter word specifies a Cartesian product of the indicated child families. A letter `*` instead allows the **entire** corresponding strong power of $Y$ (not an independent subset). It supplies no separation from any letter, including another star. Words in different boxes are declared separated only when there is a guaranteed separated pair of fixed letters in the same coordinate. If those tests pass, a star box of width $d$ with $c$ choices in its other independent coordinates contributes at least $c\lambda^d$ to capacity: the $c$ fibers are mutually separated copies of $Y^{\boxtimes d}$. The child gadgets and earlier recursive lower bounds are due to the preceding constructions; see [Tandon, §§2–4](https://arxiv.org/html/2608.30273v1) for the Gao and BPZ families and [Tang's pinned certificate](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81) for the upstream calculation.

## The new self-referential inequality

| Output class | Child-box words |
|---|---|
| $J$ | `AHD AHN DVD DVN` |
| $B$ | `ABH BBB BVA DBV HDD HDN HND NAH NDV NHD VAB VDA VNA` |
| $A$ | `AAH ABB AVA DDH DNV N*A NAN` |
| $D$ | `ADV ANV DAV DBB DHA N*D NDN NNN` |
| $H$ | `HNN HVV NHN NNH` |
| $V$ | `NNV NVN VNN VVV` |

Within any row distinct boxes are separated; $J$ is separated from every other row. The other required cross-row separations are $BH,BV,AD,AH,DV$. These assertions, including the stars, are finite literal tests, not assumptions about an optimizer. Let $Z$ be the graph induced by the union of the five nonmarked rows. Let $j,b,h,v$ denote the cardinalities of the corresponding star-free $J,B,H,V$ rows. The combined $A,D$ capacity contribution is bounded below by $x+c\lambda^{15}$, where $x$ sums the ordinary boxes and $c$ sums the fixed-coordinate multiplicities in the two star boxes. They contain **75 free seven-cycle coordinates**, restricted only to the channel $Y^{\boxtimes15}$. Thus
$$
\lambda^{34}\ge j+\Theta(Z),\qquad
\Theta(Z)^2\ge b^2+(h+v)(x+c\lambda^{15}).
$$
Indeed in $Z^{\boxtimes2}$ the five output-box words $BB,HA,VD,DH,AV$ are pairwise separated, and product and disjoint-union lower bounds give the displayed sum. This argument permits pooling unrestricted coordinates across arbitrarily many uses; it does not replace a finite fiber by the generally noninteger number $\lambda^{15}$.

Put $P(t)=(t^{34}-j)^2-b^2-(h+v)(x+ct^{15})$. In the range $t\ge t_0=(3.258839715107569)^5-2$, exact arithmetic checks $t_0^{34}>j$ and $68t_0^{19}(t_0^{34}-j)>15(h+v)c$. Thus $P$ is strictly increasing there, and $P(\lambda)\ge0$. The [earlier direct bound for $\Theta(Y)$](ShannonC7MarkedTerminal.md) puts $\lambda$ in this range. Evaluating $P(a^5-2)$ at consecutive decimal rationals $a=3.258840558337903,3.258840558337904$ gives negative and positive signs. This brackets the **construction threshold**, not the unknown capacity from above.

## An actual improvement at length 680

Here we use the older **two**-marked rule in bank type 6 (numbering from zero), not the four-marked rule above. Let $F(k),U_i(k)$, $j_6,Q_{66}$ be the [certified adaptive free/pending counts](ShannonC7MarkedTerminal.md), at width $d_6=34$. The exact integer maximum in that recurrence permits the following route inside $F(136)$: select type 6 at $F(136),U_6(102),F(68),U_6(34)$, each time following the unmarked outcome. Hence a disjoint component of the resulting code consists of **two** regular residual pairs, of cardinality $Q_{66}^2$. All other routes first diverge at a marked block. All rewritten points remain separated from both marks in every 34-unit block, even when the replacement ignores a child coordinate.

The regular pair has 369 literal six-letter cells. The following eight cylinders each cover exactly two of them:
* `*VD` followed by any of `NNV NVN VNN VVV`;
* any of `HNN HVV NHN NNH` followed by `*VD`.

The old filling of each star is the union of the $B,H$ letters of the width-7 child, an independent set of size $m_7$. Fixed letters alone separate each cylinder from every uncovered cell, every other cylinder, and the marks. Let $u$ sum the fixed-coordinate multiplicities of these eight cylinders. When **both** regular pairs land in cylinders, their two width-7 stars have a joint width of 14. Fill them instead with the product of the width-12 main child (size $m_{12}$) and the width-2 main child (size $133289$), reordering elementary coordinates inside the two stars. Direct integer comparison gives $133289m_{12}>m_7^2$. The exact gain is
$$
u^2(133289m_{12}-m_7^2).
$$
Take all other branches unchanged. The elementary two-selector outer sum contains $F(136)$ with coefficient one; the replaced points still belong to $Y^{\boxtimes136}$, so all other elementary branches also stay separated. The script adds the displayed gain to the original finite 680-coordinate count, **not** to a rounded rate. The resulting positive integer has decimal SHA-256 `70dd8b67dd6b8f163dbfbbad5e684c32fdff0ae3f34a0e2f2f6c79e60f29c9bd`.

Run `python3 verify_shannon_c7_free_cylinders.py` in this directory with the two pinned JSON tables and the preceding marked-terminal verifier. It checks literal separation, the polynomial signs and derivative, the exact adaptive choices, the full finite gain and the integer-power inequalities. No numerical solver or network is required for replay.
