# Marked terminal rules and an adaptive finite code for the seven-cycle

We give the unconditional lower bound
$$
\Theta(C_7)>3.258839715107569.
$$
The number whose lower endpoint is displayed is the rate of a construction, not the value of the unknown capacity. We also construct the following individual independent sets. All root comparisons in this note are strict and use integers.

| Coordinates | Digits in the code size | Rate (strictly between these consecutive decimals) |
|---:|---:|---|
| 340 | 175 | 3.258839459486971 and 3.258839459486972 |
| 680 | 349 | 3.258839473667788 and 3.258839473667789 |
| 10,910 | 5,598 | 3.258839644410027 and 3.258839644410028 |

The last **finite** rate exceeds the [preceding asymptotic construction](https://github.com/mxym/math/blob/ddfb281670951fac418c3e82277d7c8e02f2c2c7/research/euclidean-tensor-geometry/ShannonC7ParitySidebooks.md), whose rate is below 3.258839643795991. The new 680-coordinate code also improves its fixed-dimensional predecessor. For context, [Leo Tang's pinned 680-coordinate construction](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81) gave rate 3.258838705444608832…. No claim about the optimality of any fixed-length code is made.

## A five-box terminal rule

We retain [the two separated physical five-coordinate words](ShannonC7TwoLevelSelector.md), 700 and 11554 in the pinned base-7 encoding. Let $Y$ be the induced subgraph of $C_7^{\boxtimes5}$ on words separated from both. The new outer rule uses the previously certified input classes in $Y^7,Y^{15},Y^{12}$. Here every power is strong. The input families use the [Buys–Polak–Zuiddam seven labels](https://github.com/spectra-research/shannon-capacity-lean/tree/aa21eeb12b75b0413d3fa9fb4208b5d0bf2c4d65/ShannonBounds). In each family different points are separated; the guaranteed separated pairs of distinct families are
$BO,BH,BV,NA,ND,NO,NH,NV,AD,AH,DV$.
A word such as `BVA` denotes the Cartesian product of three concrete input families, not a single five-coordinate point.

| Output family | Input-box words |
|---|---|
| $B$ | `ABH AHD AHN BBB BVA DBV DVD DVN HDD HDN HND NAH NDV NHD VAB VDA VNA` |
| $N$ | `AHD AHN DNV DVD DVN NHA NHD NNN` |
| $A$ | `AAH ABB AVA DDH NAN NBA` |
| $D$ | `ADV ANV DAV DBB DHA NBD NDN` |
| $O$ | empty |
| $H$ | `HNN HVV NHN NNH` |
| $V$ | `NNV NVN VNN VVV` |

For every pair of words whose output families must be separated, and every two different words in the same output family, the checker finds a separated pair in at least one input position. Five boxes occur in both $B$ and $N$: `AHD AHN DVD DVN NHD`. Their union $J$ is independent and is separated from **every remaining box in all six nonempty families**, checked directly on the words. The previous two-box rule is not simply enlarged: all four of the $B,N,A,D$ lists change.

Remove those five boxes from every lane. Write $j=|J|$, $b=|B|$, $x=|N|+|A|+|D|$, and $h=|H|=|V|$ for this residual template (the $N,A,D$ families are mutually separated). On two uses the seven box words
$$
BB,\ HN,\ HA,\ VD,\ DH,\ NV,\ AV
$$
are pairwise separated. Their total size is $q=b^2+2hx$. On many uses one may choose the marked positions freely and pair the other positions. Thus $\Theta(Y)^{34}\ge j+\sqrt q$. For example, on $m$ uses keep only even numbers of residual positions: the binomial count is $((j+\sqrt q)^m+(j-\sqrt q)^m)/2$, whose $m$th root tends to $j+\sqrt q$. Applying the independent two-word selector in $C_7^5$ gives
$$
\Theta(C_7)\ge \left(2+(j+\sqrt q)^{1/34}\right)^{1/5}
       \in (3.258839715107569,\ 3.258839715107570).
$$
Here the enclosure refers only to the explicit radical. The verifier compares $q$ with $((t^5-2)^{34}-j)^2$ at each rational endpoint after checking the intermediate sign.

## Finite codes with one residual block waiting for a partner

The finite result does not round that asymptotic expression. Use eight concrete marked types: the two-box and five-box rules at each width $d=31,32,33,34$ in units of $Y$. The two latter input gadgets retain widths 15 and 12. For the first, start at the ordinary `P15X` main gadget with its certified heterogeneous neutral book at width 3. Append the base five-coordinate gadget, one at a time, stopping at width $4,5,6$ or $7$. On intermediate steps advance the ordinary main gadget and take the neutral book of the heterogeneous product on the same ordered pair. On the final step take the heterogeneous product itself. Both of its sides, and both sides at each intermediate neutral-book step, are the parity sidebook for the current left width. These are exactly the [previously certified widths 3–6](ShannonC7ParitySidebooks.md); no new neighborhood count is assumed. For this finite bank the last right input is unswapped. At width 7 the verifier also reconstructs the previously frozen swapped input and checks that its five-box **aggregate profile** agrees; this does not assert that the physical sets are identical.

For type $i$ denote by $R_i$ the union of its residual families, by $p_i$ the size of a displayed one-use residual independent selection (the checker tests all subsets of the six family labels), and by
$$
Q_{it}=b_i b_t+h_i x_t+x_i h_t
$$
the two-use construction on $R_i\times R_t$. The same seven separated words prove this formula for different types and different widths.

Maintain lower bounds $F(k)$ on the size of a code in $Y^k$ and $U_i(k)$ on the size of a code in $R_i\times Y^k$. Start with $F(0)=1$, $U_i(0)=p_i$. For any $d_t\le k$ maximize over the following admissible choices:
$$
\begin{aligned}
 F(k)&\ \ge\ j_t F(k-d_t)+U_t(k-d_t),\\
 U_i(k)&\ \ge\ j_t U_i(k-d_t)+Q_{it}F(k-d_t).
\end{aligned}
$$
In the first line the next block is either marked or residual. In the second, if it is residual, it pairs with the waiting block; if marked, the waiting block remains. The two summands cannot conflict because of separation on the new $t$ block, regardless of how the remaining coordinates are filled. Reordering whole coordinate blocks is an isometry. The maximizing type may depend on the state and the remaining length, because these are separate constructions, not a requirement that the decoder guess an unannounced choice at a common prefix. The fallback products with the known 365-word single-unit code or the 133289-word two-unit code are legal for either state.

For $n$ elementary five-coordinate positions, choose which $k$ positions use $Y$, use $F(k)$ there and use either of the two separated physical words at every other position. Different position sets are separated. The exact code size is
$$
N_{5n}=\sum_{k=0}^{n}\binom nk2^{n-k} F(k).
$$
The table uses $n=68,136,2182$. This procedure specifies concrete codes by deterministic finite choices; materializing a 5,598-digit number of codewords is unnecessary.

**Reproduction.** Run `python3 verify_shannon_c7_marked_terminal.py` beside the two earlier JSON certificates. It checks their pinned SHA-256 values, both terminal rules, the inherited child profiles, all eight marked profiles and the exact recurrence. It verifies the full integer sizes against decimal-string hashes and brackets all three roots using integer powers. Only the Python standard library is needed for this new layer; [the preceding physical checker](ShannonC7ParitySidebooks.md) gives the separate reconstruction from Tang's pinned five-coordinate data. The search used to find the five-box lists is not a hardness or optimality certificate.
