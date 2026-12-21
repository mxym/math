# Rank 38: 51 of 56 five-family choices excluded in the 121/337 branch

Zhang, Yongxian

Assume Seidel rank 38 and graph-wide absence of 018 and 026. Restrict to candidates with exactly five of the twelve selected families, including 121 and 337. The other three can be chosen among 016, 020, 024, 125, 127, 226, 228, 230. Exact certificates exclude **51 of the 56 choices**. The only triples not excluded by this chart are:

- 016, 127, 230
- 020, 024, 127
- 020, 125, 127
- 024, 127, 230
- 125, 127, 230

Thus **127 is forced** in this slice, and neither 226 nor 228 can occur there. Cases without 121 or with more than five families are outside the sweep. The five remaining choices are necessary possibilities, not realized graphs, and the result is not an exclusion of rank 38.

In the separate rank-38 branch with 016, 018, and 026 all absent, the strengthened chart gives the exact lower bound 706343/10, hence **at least 70,635** genuine 337 fields and at least seventeen on one positive pair. With only 018 and 026 absent, the 46,785 floor is unchanged. These are graph-wide counts, not counts in one maximal extension.

Extract `replay.tar.gz` and run `python3 word_hull.py && python3 verify.py` (Python standard library). The replay includes the 48-state angular hull and all 59 exact rational certificates, using the [7,220 cap](../2026-12-21-theta4-six-excluded/README.md) and the [previous native population chart](../2026-12-21-rank38-six-mono-chart/README.md) as inputs. SHA-256: `0a727aa0df3a5cc34a4c1530dd6d565fc5127765cc9516742928760962f2a5df`.
