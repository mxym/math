# Bell-pair checks: cheap sampling does not give cheap exact syndrome evaluation

The commuting site-block separation used in [FactorMagicSyndromeFloor.md](FactorMagicSyndromeFloor.md) controls the exact mass of each attainable syndrome, but says nothing about whether one can find its mass in polynomial time when the number of check bits grows. Here even two-site commuting blocks and weight-six check generators can encode exact graph-colouring counts. This is a barrier to exact universal readout of *arbitrary* factorable checks, not to constant-gap BQP decision simulation.

## Statement

There is a uniform polynomial-time reduction from a finite loopless simple graph G to an instance consisting of:

* identical one-qubit magic product inputs μ on 6(|V|+|E|) sites;
* a supplied partition into two-qubit Bell pairs;
* 4(|V|+|E|)+2|E| independent signed commuting Pauli checks, each of weight at most six and commuting even on each supplied pair;
* the single all-positive joint syndrome.

Let M=|V|+|E|. Its exact probability is

    Pr(all positive) = 32^(-M) · number of proper labelled 3-colourings of G.

The entire syndrome distribution is exactly classically samplable in polynomial time using independent fair coins. Nevertheless, exact specified-syndrome probability in this restricted family is #P-hard, and positivity is NP-complete for the general supplied-pairs format with checks that are signed products of the Bell generators. Exact probability is a #P function after multiplying by the known power-of-two common denominator. In particular these statements do not imply any hardness of estimating the probability to a fixed additive accuracy.

## The two-site source and weight equalization

Take μ with <X>=0 and <Y>=<Z>=1/√2. On a pair use generator XX with outcome bit a and ZZ with outcome bit b (bit one means the negative eigenvalue). They commute, and their product is −YY. The four probabilities in order (a,b)=00,01,10,11 are

    (1/4, 1/4, 1/2, 0).

They are obtained by expanding the two signed Pauli projectors, keeping the product's minus sign. Thus the support is the triangle S={00,01,10} in F₂². With independently measured pairs all local outcomes are independent.

View a ternary variable as three separate pair outcomes c,c',c''. Impose the four bit equations c'=g(c), c''=g²(c), where g is the affine map cycling 00→01→10→00 and fixing 11. For example g(c)=R c+01 with columns of R equal to 01 and 11. Every admissible value c∈S then has exactly one associated triple of pair outcomes, with product probability (1/4)(1/4)(1/2)=1/32. The missing fourth value never appears. This three-copy step equalizes the weights without changing the local input type or requiring a distribution with probabilities 1/3.

## Linear equations expressing inequality and their Pauli realization

Use one ternary variable of this type for every graph vertex and an additional one for every edge. With c_v the primary variable at vertex v and u_e that at e=vw, impose the two bit equations

    u_e = c_v + c_w + 11.

All operations are over F₂. Exactly when c_v≠c_w this equation forces a unique value u_e in S: the three nonzero differences translate by 11 into the three elements of S, while the zero difference would give the missing 11. It follows that any proper labelled 3-colouring is in bijection with one admissible full set of primary/secondary/tertiary Bell outcomes meeting all equations, each with mass 32^(-M). This proves the formula.

A parity bit check on raw pair outcomes is the product of its indicated XX and ZZ generators, with an overall sign for the required constant. If both generators occur on one pair the local factor is −YY, so its weight is still two. An equalization row involves at most two pairs (weight ≤4); a graph row involves three (weight ≤6). All checks commute even when restricted to a single pair. Their binary rows are independent: nonzero coefficients of equalization rows would leave some of the unique secondary or tertiary bits, and then nonzero coefficients of graph rows leave some of the unique primary edge bits. The map from all bit rows to Pauli labels is injective because the two Bell generators have independent labels independently on each disjoint pair. The joint + filter is exactly the stipulated affine equations, not an extra intermediate postselection.

For positivity, a certificate is one list of raw outcomes in S satisfying all bit checks. For exact arithmetic, sample each raw pair by mapping two fair bits with multiplicities 1,1,2,0, then output the prescribed bit-linear checks, so the numerator after scaling by 4^(number of pairs) counts fair-bit seeds. Hardness uses [Linial's counting result](https://epubs.siam.org/doi/10.1137/0607036) for the chromatic polynomial at 3 and [Garey, Johnson and Stockmeyer](https://doi.org/10.1016/0304-3975%2876%2990059-1) for graph 3-colourability. Bell-measurement probabilities and the distinction between exact sampling and strong simulation are established; see [Montanaro](https://arxiv.org/abs/1707.04012) for Bell sampling and [Ni and Van den Nest](https://arxiv.org/abs/1204.4570) for this distinction in commuting circuit simulation. The particular equality above is for independent weight-six checks on a given Bell-pair partition.

## Limit of the obstruction

Even when a graph has a colouring, the event may have exponentially small probability, and the check group does not have uniformly unbiased syndromes. Standard BQP decision has a constant normalized gap and cannot postselect an arbitrary rare event for free. This example therefore shows why “partition into cheap independent blocks, then read any exact syndrome” is not a general deterministic polynomial-cost step. It does not establish a separation of P from BQP, does not rule out carefully selected coarse characters, and does not show any advantage for weak classical sampling.

Finite replay: normal `python3 verify_factor_bell_colour_syndrome.py` checks the signed local Bell probabilities, all 75 labelled graphs through four vertices, and exact signed Pauli Fourier probabilities on the smallest gadgets independently of the Boolean equation evaluator. This includes zero on K₄ and a nonzero rational probability on a single edge.
