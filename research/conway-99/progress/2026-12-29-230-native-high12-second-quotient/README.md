# Nine more strict charts from the actual exterior edges and an even adjacency moment

Zhang, Yongxian. Continue the [ten exterior-quotient charts](../2026-12-29-230-native-high12-first-quotient/README.md), in exactly the same one-high twelve-odd native-anchor case of the rank-38 four-marker support {026,337,125,230}. Nine further representative charts of population 2 (indices 4,5,6,7,8,9,10,17,19) are impossible. These are disjoint from all previously certified charts. Of the original 187 charts, the 99 base charts, three reflected-fiber charts, ten first-quotient charts and these nine leave 66 (38/22/6 by population). Nothing here excludes the entire anchor channel.

Eight of the prices use only the previously proved full-graph projection and physical edge-count rows. Chart 4 also uses an even-valued adjacency moment. Let a be any integer coefficient constant on each role. When its parity is in the binary span of the native coclique indicator, z, and the five integral fields (z+δ_i)/2, every entry h_v=(Adj a)_v is even. This follows from Adj 1_C=4(1−1_C) and the field equation Adj f=−4f−2q·1. For any chosen even integer k_v, constant on each role, (h_v−k_v)(h_v−k_v−2)≥0. Sum and use Adj²=12I−Adj+2J:
~~~
 aᵀ Adj a + Σ_v (2k_v+2)(Adj a)_v
 ≤ 12||a||² + 2(Σ a)² + Σ_v k_v(k_v+2).
~~~
Each left term is linear in the actual role-edge counts. Doubled internal edges are counted twice in ordered linear adjacency sums. The independently rebuilt checker verifies all used parity codes; these are exact necessary inequalities, not rounded SDP tests.

Standard-library replay from a full checkout: `python3 -IBu replay.py`. For local paths add `--base /path/to/230-native-high12-clusters --quotient /path/to/230-native-high12-first-quotient`. It regenerates the original blocks and signed role incidences: 99,964 rooted exterior columns, 3,891 edge types and 19,488 auxiliary variables; minimum integer contradiction 443,437,668. No solver is used by the checker.
