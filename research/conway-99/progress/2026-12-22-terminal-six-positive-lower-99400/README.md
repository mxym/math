# Positive-native-123 lower bound B≥99,400 in the rank-38 terminal six-family face

Zhang, Yongxian.

Here B is the number of genuine 337 markings and T is the number of native unit 123 markings. This strengthens the [previous positive-T lower bound](https://github.com/mxym/math/commit/13ecf8c3398af74d6ee223bf869504fea8d29fc6) from 99,393 to **99,400**, still **only when T>0**. The complementary positive-T branch bounds force H=E=0 and Q=1 in this window. The original exact chart, replayed with its 61-term positive minimum certificate, forces T=1 as long as B<99,528 in this branch.

The simultaneous bounds for G335, G333, and G123 use their individual slopes in a common nonnegative slack budget, not three independent budgets. Intersecting the result with the original mod-seven population relations, the [fixed-extension 335 support gap](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c), and the [single-station phase](../2026-12-22-rank38-single-station-mod4/README.md) leaves only B=99,394 with (G335,G333,G123)=(5,0,100). In that case the all-T [49-lift](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md) must be integral. The exact shared-budget bounds enforce 24428.1265 < L20 < 24428.1582, which contains no integer. The verifier checks the actual rational bounds and each slack multiplier. No floating-point comparison is needed for the proof.

Replay: `python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT POS-Q1-E0`. The POS-Q1-E0 input is the previous pinned positive-T Q=1,E=0 archive; all nine SHA-256 pins appear in the verifier. Replayed independently against the pinned original inputs. This does not raise the T=0 lower bound or prove nonexistence.
