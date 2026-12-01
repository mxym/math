# All-plus BQP universality with mandatory adjacent pair-linear CCZ banks

**Theorem.** The following programmable family is computationally universal with polynomial overhead, including an all-plus start and a single genuine output bit. On $N$ wires each bank must be a complete matching of three-wire CCZs. Every full bank is followed by a global Hadamard, including the last one for purposes of the following equivalent evolution convention. Consecutive matchings may not share a physical pair of wires. Begin with $|+\rangle^{\otimes N}$, and measure a single physical $Z_s$ after an **even** number of banks. The global Hadamard after the last bank can be replaced physically by a Hadamard on $s$ before the same measurement. Any H/CCZ/X logical circuit (a computationally universal set) with output $Z$ bias $\beta$ compiles uniformly in polynomial time to this family with physical bias within $\eta$ of $\beta/4$, for inverse-polynomial $\eta>0$.

This is a theoretical universality boundary, not an efficient construction in practice. It does not establish universality for a schedule cycling only three fixed matchings, or when a pair cannot recur even in nonadjacent banks. It does not resolve P vs BQP or imply deterministic hardness for a particular fixed circuit. It removes the input pins from the earlier *programmable, mandatory complete, adjacent pair-linear* boundary, but the compilation is now approximate, not exact.

## 1. Recurrent complete paired banks

Write $K=H^{\otimes N}$, $D_A$ for the computational-basis CCZ phase of a complete matching $A$, and $U_A=K D_A$. In chronological order, the pair $(A,C)$ is the unitary $G_{A,C}=U_C U_A=(K D_C K)D_A$. The desired two matching differences are
\[
 G_{M,C}^{-1}G_{B,C}=D_M D_B,\qquad
 G_{C,M}G_{C,B}^{-1}=K D_M D_B K.
\]
They are respectively the same cubic phase difference in the physical Z and X bases.

Use pairs that factor into disjoint nine-wire cells. In every cell each pair consists of adjacent pair-linear complete matchings. With three triples in each matching, every two opposed triples intersect in exactly one vertex, so any such ordered pair is the standard row-column pair of a $3\times3$ grid up to relabeling. Thus every pair used below is a product of $c=N/9$ copies of one fixed 512-dimensional real orthogonal matrix $G$, up to independent local wire permutations.

For any rational $\delta\in(0,1)$ one can find a common $q\ge2$ with $\|G^q-I\|\le\delta$ deterministically in time polynomial in $1/\delta$. Here is a quantitative uniform construction. Both reflections making $G$ have negative eigenspace dimension $(8^3-6^3)/2=148$; the product is the identity on the perpendicular complement of the sum of their negative spaces. Its square consequently has at most 148 nonconstant conjugate eigenvalue-angle pairs. Pigeonhole $P^{148}+1$ multiples of this angle vector modulo one into $P^{148}$ equal grid cells with $P=\lceil184/\delta\rceil$. A positive difference power of $G^2$ is within $8/P$ of the identity in operator norm, so within $\sqrt{512}(8/P)<\delta$ in Frobenius norm. This proves that a suitable even $q$ exists below or at $2P^{148}$. To find one, it suffices to enumerate powers of the exact dyadic matrix $G$ and check $2\cdot512-2\operatorname{tr}(G^q)\le\delta^2$. The left side is the square of the Frobenius norm distance, and all arithmetic can be done with integers of $O(q)$ bits. No eigenvalue computation or advice is needed. The exponent bound is enormous and is not a performance claim.

A full pair $G_{A,C}$ then obeys $\|G_{A,C}^q-I\|\le c\delta$ by telescoping its tensor product. Approximate its inverse by $q-1$ repetitions of the pair; this incurs the same error. The Z difference is implemented by chronological sequence $(B,C)(M,C)^{q-1}$, and the X difference by $(C,B)^{q-1}(C,M)$. Repetition is legal because the two matchings in each pair are pair-linear; no bank is repeated immediately.

## 2. Wiring six-wire trades and legal transitions

A trade replaces the two triples $(a,b,c),(a',u,v)$ by $(a',b,c),(a,u,v)$ on six distinct wires. In the chosen basis, the XOR of these two cubic phases is
\[
 (x_a+x_{a'})(x_bx_c+x_ux_v).
\]
Take any three additional wires in its active nine-wire cell as the common third triple in $M$ and $B$. There is a bank $C$ pair-linear with both: use one additional wire in each triple and the respective old-wire pairs $(a,a'),(b,u),(c,v)$. The same construction works for any two different complete matchings on six wires: their intersection sizes are 1 and 2, so they are related by this kind of swap, up to relabeling. Fill the remaining nine-wire cells with identical row matchings in $M,B$, and column matchings in $C$. The product difference is therefore exactly the intended six-wire phase, with all other wires unchanged at the ideal level. The repetition wrapper remains legal throughout.

To connect any two gadget boundaries, take their last and first complete matchings. The union of forbidden pairs of these two banks is a graph of maximum degree four. For $N=9k$ and $k\ge9$, partition all wires into nine-wire cells each independent in this graph. Here is an elementary algorithm. Start with any equal partition. If an internal edge $(u,v)$ lies in cell A, select a vertex $w$ in a different cell B containing no neighbor of $u$, and such that $w$ has no neighbor in A except possibly $u$. Excluding A and the at most four cells of neighbors of $u$ leaves at least $9(k-5)>32$ vertices. At most $8\cdot4=32$ are neighbors of the other eight vertices in A. Swap $u,w$; no new internal edge is created and the chosen edge disappears. This terminates in polynomial time. Take row and column banks $P,Q$ in the resulting cells. The chronological bridge $(P,Q)^q$ is legal at both boundaries and approximates identity within $c\delta$. It uses the same recurrence exponent as every gadget.

## 3. All-plus encoding without external pins

Use four physical rails per logical qubit, with logical $0=|++++\rangle$ and $1=|----\rangle$. A permanently unused logical-zero block supplies three clean rails of X-basis label zero, which are not separately prepared: they are part of the same all-plus start. To implement logical Z, CZ, or CCZ in the logical computational basis, take three different physical target rails, from one, two, or three logical blocks respectively. An X-basis trade with $a',u,v$ three rails from the zero block leaves only $x_a x_b x_c$ on the code. Repeated logical labels are idempotent, giving exactly the intended logical phase and preserving the zero block. This is a statement about the ideal difference operators, not a physical pure wire between every actual bank.

For the complementary logical $\widehat{\mathrm{CCZ}}$ (CCZ in the logical X basis), let $p_A,p_B,p_C$ be Z-chart physical parity on each of three four-rail blocks. Physical all-rail $Z$ acts as logical X, so the diagonal sign $(-1)^{p_A p_B p_C}$ is precisely the desired logical operator. Pair the rails of A and B. For each pair $(a,a')$, each pair $(b,b')$, and each of the four rails $c$ of C, take two Z-basis trades with the same dummies $u,v$, first using $b$ and then $b'$. This produces
\[
 (x_a+x_{a'})(x_b+x_{b'})x_c
\]
and all terms on the dummies cancel as polynomials. No Z-basis pin is assumed. The $2\cdot2\cdot4$ rectangles give the desired parity phase in 32 trades.

Conjugate $\widehat{\mathrm{CCZ}}$ on its third logical block by logical Z to exchange the two complementary control projections on that block. Multiplying the two versions yields $\widehat{\mathrm{CZ}}$ on the first two blocks and identity on the third. The same argument with $\widehat{\mathrm{CZ}}$ yields logical X. In the logical computational basis,
\[
 \mathrm{CZ}\,\widehat{\mathrm{CZ}}\,\mathrm{CZ}=(H\otimes H)\,\mathrm{SWAP}.
\]
For a logical H, use a movable scratch initialized to logical zero, exchange the logical data and scratch locations after this identity, and update its known independent scratch state (alternating $|0\rangle$ and $|+\rangle$). Besides the data blocks, four logical blocks suffice: permanent zero, movable H scratch, and two helpers in the complementary-phase constructions. These gadgets have constant trade count. Arbitrary input $x$ can be initialized by logical X on the bits set in $x$, all compiled from the single physical all-plus start. Finally, H and CCZ are computationally universal by [Aharonov's H/Toffoli result](https://arxiv.org/abs/quant-ph/0301040) and conjugating the target of Toffoli by H.

## 4. Fixed physical one-bit decoding, at even depth

Let local wire 0 be one rail of the encoded logical output. Use five more physical wires, numbered locally 1 through 5, that are all plus at the ideal level (the dummy pairs could already have been used and restored). The reduced state of wire 0 is diagonal in the physical X basis with probabilities $(1+\beta)/2$ and $(1-\beta)/2$: the other three output rails are orthogonal between the two code words.

Apply the following two signed differences in chronological order, with notation showing the two local triples in each of the two matchings:

1. In the physical Z basis, $(035)(124)$ versus $(045)(123)$.
2. In the physical X basis, $(015)(234)$ versus $(025)(134)$.

Measure physical $Z_5$. On local input $|++++++\rangle$ or $|-+++++\rangle$ the exact biases are respectively $+1/4$ and $-1/4$. For an explicit check in the physical X chart, let $a(x)$ be the sign of the first difference as a computational phase polynomial, $b(x)$ the sign of the second, and $W a$ its unnormalized binary Walsh transform on six bits. On seed $e=0$ or $e=1$ (local wire 0), the state numerator at $x$ is $b(x)(Wa)(x\mathbin{\oplus}e)$ with denominator 64. Physical $Z_5$ flips bit 5 in this chart; summing the 64 products of these numerators at $x$ and $x\mathbin{\oplus}32$ gives $+1024$ or $-1024$, respectively. Therefore the decoder implements ideal physical bias $\beta/4$ with no conditioning, postselection, or joint readout. Both extra differences use paired banks, so total depth stays even. If the output coordinate is required to be $N/2$ rounded down, relabel all wires using the all-plus preparation's invariance.

## 5. Precision and scope

For $k$ logical data wires, take $N=9\max(9,\lceil(4(k+4)+5)/9\rceil)$. If the ideal compiled word has $L$ differences including output decoding, fewer than $2L$ gadgets or bridges each contribute at most $(N/9)\delta$ to operator norm. With $\delta=\eta/(4L(N/9))$, the difference of norm-one-observable expectations is at most $\eta$. The explicit schedule has $(4L-2)q$ complete banks. Its construction is polynomial in logical circuit size and $1/\eta$, with an intentionally loose exponent; this is a uniform reduction, not a claim that enumerating the recurrence is feasible for realistic sizes. The middle-of-bank input to an approximate gadget need not be a product, because all errors are bounded in operator norm on the entire physical Hilbert space.

For the usual logical decision bias with magnitude at least $1/3$, $\eta=1/64$ leaves physical bias of magnitude at least $1/12-1/64>0.05$, of the same sign. Thus a deterministic uniform polynomial estimator of these physical biases to $\pm0.05$ on the stated programmable family would give $\mathrm P=\mathrm{BQP}$. This implication is not a proof of a separation or equality. In particular the bridges and active trades choose new matchings, and their legal separated recurrences intentionally reuse many pairs. A fixed-three periodic all-plus schedule is not covered.

Run **python3 verify_factor_allplus_recurrent_banks.py** for independent exact local identities and explicit legal layout checks. It verifies the 64-term logical parity polynomial at all 16,384 labels, independent logical gadget numerators, 24 exact nine-wire physical trade and inverse identities, the two decoder responses, and a 99-wire 341-trade program's pair-linear layout at two symbolic recurrence values. The layout values exercise all bridge and parity branches but are **not** claimed to meet an approximation target; the rational search and its proved bound give that guarantee. No frozen fixture is simulated.
