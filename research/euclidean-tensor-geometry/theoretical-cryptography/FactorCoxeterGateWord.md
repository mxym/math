# A gate-table Coxeter reduction and its limit on the frozen H/CCZ circuits

After the [common oblique basis](FactorObliqueProjectorAggregation.md), this is a different kind of simplification: shorten an exact gate word before any physical state is allocated. The presentation includes a noncommuting four-letter braid, not just circuit-cone deletion. The result on the two fixed deep inputs is negative within this presentation.

## Relations from the actual gate supports

Write all banks in the [alternating Fourier frame](FactorAlternatingFourierFrame.md), including the last one. Even banks are triple reflections about $|111\rangle$; odd banks are triple reflections about $|---\rangle$. The complete physical observable for the written even depths is $Z_t$, where $t=\lfloor n/2\rfloor$, on this final frame. The input is $|+\rangle^{\otimes n}$.

Use one involutive generator per distinct pair (axis, support), plus the single-site reflection $P=Z_t$ for a separate echo computation. Same-axis or disjoint generators commute. Consider opposed axis triple reflections $A,B$ sharing exactly one wire $w$. Their two sets of spectator controls are disjoint. Conditional on whether all controls are active, $A$ is either $I$ or $Z_w$ and $B$ is either $I$ or $X_w$. If both are active, their product has square $-I$; otherwise its square is $I$. Consequently
$$ (AB)^2=I-2\Pi_{A\setminus\{w\}}\Pi_{B\setminus\{w\}},\qquad (AB)^4=I. $$
The same order-four statement holds for $Z_t$ and an opposed triple meeting it. The four-letter braid $ABAB=BABA$ is therefore an exact operator identity, including its sign. Distinct matchings on both frozen examples are pair-linear, so all opposed, distinct-support overlaps have size zero or one. A same-support opposed pair has no finite order: its local two-ray plane has overlap magnitude $2^{-3/2}$, and the product's trace restricted to that plane is $-3/2$, which cannot be a rational sum of roots of unity (a rational algebraic integer would be integral). Our presentation uses $m_{AB}=2,4,\infty$ for these cases. The verifier conservatively uses $\infty$ for size-two overlaps in its additional controls; no such pairs occur on the frozen gates.

The quantum matrices therefore realize this **presentation**, but are not claimed to faithfully realize its abstract Coxeter group. Additional quantum relations, including multi-gate and state-specific ones, are allowed to exist.

## Exact words and both physical endpoints

For the abstract length test we use the usual geometric Coxeter representation and the sign criterion (see [Davis, Chs. 3–4 and Appendix D](https://people.math.osu.edu/davis.12/second_edition.pdf)). For simple roots $e_i$, the effect of generator $i$ on a root vector changes only coordinate $i$:
$$v_i\longmapsto -v_i+\sum_{j\ne i}2\cos(\pi/m_{ij})v_j,$$
with cosine 1 for $m_{ij}=\infty$. Here all arithmetic is in $\mathbb Z[\sqrt2]$; compare signs of $a+b\sqrt2$ exactly with integer squaring if the terms have opposite signs. Every root reached has a definite sign. For a reduced word $w$, $ws$ shortens iff $w(e_s)$ is negative. Replay $e_s$ through the reversed list of letters of $w$. A flip of sign through letter $i$ occurs only by taking $+e_i$ to $-e_i$ (checked), and this identifies an exchange slot: if the suffix sends $e_s$ to $e_i$, the suffix conjugates $s$ to $i$. Appending $s$ is then equivalent to deleting that occurrence of $i$. This maintains an exact reduced subsequence without enumerating braid paths. The finite integer coordinates have polynomial bit length in the word length (each reflection uses a bounded-integer linear recurrence with degree at most the number of generators).

All odd generators fix the all-plus input, and all generators commuting with $P$ may be removed against the final observable. In chronological abstract order the word denotes the transpose of the physical forward operator. Thus input subgroup generators can shorten on the left, and output subgroup generators on the right. Repeatedly delete any left or right descent from the appropriate subset; the result is the unique length-minimal representative of that standard parabolic double coset (Davis, Sect. 4.3). This is more permissive than greedy deletion of gates that can pass all the way to a boundary by pairwise commuting. It preserves the physical bias exactly within the defined group relations and input/output subgroups. A separate echo compiles $w P w^{-1}$ and uses the input subgroup on both ends; its abstract length is an independent permitted route for signed amplitude contraction.

## Actual word and cost checks

| Wires / banks | Raw forward length | Reduced before endpoints | Minimal with endpoints | Commute-only result | Raw echo → minimum |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 80 | 80 | 74 | 74, identical surviving list | 161 → 149 |
| 18 / 10 | 60 | 60 | 51 | 51, identical surviving list | 121 → 103 |

All forward drops are at the output side. The exact Cayley word check finds **no reduction beyond simple boundary deletion**, even allowing arbitrarily many braid steps covered by the stated double coset. The echo reduction already reaches its minimum before adding the input subgroups. These statements are only for the admitted presentation and exact words, not lower bounds on the true quantum circuit or all readout-dependent algorithms.

To compare cost, the commute-only and full rewrite variants both execute their surviving gates in the same orthogonal-array solver, then evaluate $Z_t$ and construct a physical binary64 error bound. The loops count at most $32u$ vector roundoff per local reflected update, $u=2^{-53}$; diagonal signs and permutations are exact. Unit norm propagation and a bounded norm-squared reduction give the replayed bias enclosure. All answers are checked against independent exact reference rationals **after** timing. On a single pinned CPU, nine interleaved cold rounds including matching construction and all planning gave median wall milliseconds:

| Wires / banks | Complete original alternating frame | Commute-only complete | Coxeter complete | Commute-only / Coxeter planning including matching construction |
|---|---:|---:|---:|---:|
| 15 / 16 | 23.381 | 25.245 | 37.274 | 19.246 / 29.253 |
| 18 / 10 | 81.739 | 80.789 | 90.387 | 43.528 / 50.050 |

The original full frame absorbs the last local readout gate analytically; the equal-word controls isolate the extra rewrite cost without crediting that optimization to either. The goal was a reduction in visited gates beyond ordinary boundary deletion or at least 10% complete median gain on both inputs over the original frame; neither was attained.

## A stronger macro move and its first-use obstruction

A further operator relation does not need the opposite-axis gates to be disjoint. Let $A$ be one triple reflection and let $B$ be a same-opposite-axis **product** of any triple reflections, each intersecting $A$ in at most one site. In the product eigenbasis of the opposite-axis external controls, $B$ acts on the three $A$ sites by a product of single-site Pauli translations and a scalar sign. Thus $BAB$ is diagonal in the axis of $A$ on every such sector and commutes with $A$, yielding $(AB)^4=I$. This uses a whole classical control condition, beyond testing pairs of letters. The verifier includes a full-matrix control where the external controls overlap and the corresponding 16-letter macro relation is itself a reduced nonempty word in the pairwise presentation, proving that the macro identity is genuinely extra there.

The repeated three-color schedule blocks using this as a **first** isolated-$A$ macro braid after commuting the trimmed word: every interval between consecutive copies of any one generator $A$ still contains an opposed generator with exactly the same triple support. That opposed generator does not commute across either copy of $A$, and cannot be part of a macro whose members each intersect $A$ in at most one site. This obstruction is checked at all 44 and 15 such intervals, respectively. It is not a claim about other macro identities or interleaving different braid moves before applying this macro.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_coxeter_gate_word.py --test`. The optional checks compare 40 small physical operator words and boundary-reduced biases using independently constructed modular matrices; they also check the two- and multi-gate relations. Production compilation uses the written gates and input/output definitions only. No general complexity or P versus BQP consequence is claimed.
