# A common blind triple on four axes forces two strong pairs

Zhang, Yongxian

At station rank 38, if four Fano axes with strong graph a matching have
three common blind points, their strong graph is exactly 2K2. This does
not assert the existence of the two-edge configuration or exclude it.

From the triple-blind incidence and triple-blind star lemmas, the four
have at least one strong pair, the three independent points X have no
common neighbour, and among the six points P seeing two of X there are
no edges when the four axes have exactly one strong pair. We exclude
the latter case. Label the pair 0,1. Every other pair is red because
two blue axes have only two common blind points. Of the 99 sites, the
three in X and 36 in its open neighbourhood have been identified:
the latter are bright to every axis. The remaining 60 contain all
14 support sites and 12 remaining blind sites of each axis.

Orient the axes. For every red pair i,j mark one sign on each axis, its
value at their only common support site. Any point on i that is blind
to j has that same sign: the three blind sites all belong to the
common-point shore in this orientation. For the strong pair the four
common support sites have a fixed relative sign and comprise two
of each sign in each axis; its two blind-in-the-other-support sites
lie one on each shore. These are the rank-free red-pair shore rule
(see [the two marked shores](../2027-01-01-red-fano-pair-125-one-edge/))
and the [heavy four-contact table](../2026-12-31-fano-four-no-cheap-edge/).
On these 60 sites a strong pair shares two blind flags (five less
the three in X), a red pair none.

The checker uses one signed role at each site for each of the four
axes: positive, negative, bright, or blind. It includes all choices
consistent with the preceding pair sign rules. Count the sites, total
supports, signed supports, blind flags, and pairwise support/support,
support/blind and blind/blind incidences, with the balances specified
above. For two sign diagrams use also q=number of physical neighbours
in P. The three pairs in X each have two common neighbours; the two in
the same class cannot have another common neighbour, so q is 0..3.
The triple-blind star lemma gives sum q=48 and sum binom(q,2)<=12.
Every member of P is bright to each axis, sees both of its shore signs
once, and sees exactly one outside blind point (besides its two roots).
Consequently weighted over the 60 sites the support, signed and blind
totals per axis are respectively 12,0,6. No assumption about which
four-axis roles carry a given q is made.

Normalize each axis's first red mark to +1, since all have a red
neighbour. There are 10 red marks, four gauges and one strong-pair
relative sign, hence 128 signed boards. Relabelling the two strong
endpoints and the other two points and renormalizing gives 44 orbits.
For 42, signed unweighted site totals suffice; the final two use q.
The stored integer linear combinations have nonnegative value at
every listed possible site, but strictly negative right hand side.
The coefficient of the sole upper-bound row is checked nonnegative.
This excludes all one-edge boards without requiring a solver.

    python3 -IB verify.py
    PASS 128 44 2069 1343 2
