# An edge-defect alternative for the 022 splitting ledger

Zhang, Yongxian

In the 020 five-marker case L, choose a genuine oriented 022 field q, with m unordered genuine 018 splittings. Use the [seven-site theorem](../2026-12-29-root22-private/README.md): its 44 physical edges have change multiplicities n_e≤6, and a splitting with h private edges changes 28−2h physical edges, with h≤9. The [real box price](../2026-12-29-028-binary-neighborhood/README.md) gives some q with m≥19. The following is a *necessary alternative*, not exclusion of that q or of L.

Call an incidence of an h=8 split at an edge of change type 8, and similarly type 9. Give these incidences weights 1/6 and 2/5 respectively, all others zero. If no physical edge has six changers including type 8 or at least five changers including type 9, each physical edge pays all its weights from 6−n_e. Indeed if n_e=6 every weight is zero. At n_e=5 only type 8 can pay, at most 5/6<1. At n_e≤4 its total weight is at most (2/5)n_e≤8/5<2. If H_8,H_9 count actual splittings in these classes, total weight is exactly 12H_8/6+10(2/5)H_9=2H_8+4H_9. Since all remaining splittings change at least 14 edges, summing gives 14m≤264. In particular m≤18.

Quantitatively, call X the number of edges with exactly 5 changers including a nine, or 6 changers including an eight or nine. At these exceptional edges per-edge overweight (positive part of total weight minus 6−n_e) is at most 1 for multiplicity 5, or 12/5 for multiplicity 6. Write X_5,X_6 for the two numbers. Then

    14m ≤ 264 + X_5 + (12/5)X_6.

The count is on the actual q and its own edges. A global consequence is that L requires at least one actual exceptional incidence, without any assumption about local completion, and more sharply
10(a7−18L22) ≤ Σ_q (5 X_5 +12 X_6),
and a7−18L22 ≤ Σ_q (X_5+X_6).
Here a7 counts actual splittings, L22 counts unoriented q. For m≥19, 14m−264≥2(m−18), and for m≤18 the right side is nonnegative. Thus the [exact original-221 bound](../2026-12-29-028-binary-neighborhood/README.md) a7−18L22≥2885 forces the right side to be at least 28850. For the unweighted inequality use integrality: at m=19 at least one exception is forced; for m≥20 one has 14m−264≥(12/5)(m−18), while each exception pays at most 12/5. Thus at least 2885 q-marked edges are exceptional. This counts q-marked physical edges, not necessarily distinct edges of the 99-vertex graph. No appeal to independence of different q's or of different witnesses is needed.

Run `python3 -IB verify.py`.
