# Positive native 123: full lower bound 99,393 on the terminal rank-38 six-family face

Zhang, Yongxian

If T>0, the number B of whole-graph genuine 337 markings is at least **99,393**. The existing [positive-T branch table](../2026-12-22-terminal-six-positive-T-envelope/README.md) already puts Q=0,E=0 at 99,468, Q=2,E=0 at 99,438, Q=3,E=0 at 99,523, Q=1,E=2 at 99,540 and Q=2,E=2 at 99,662. Thus before 99,393 only Q=1,E=0 remained; T=1 or 2 is allowed, and neither the shared-zero flag nor global 014 is fixed. On this same Q=1,E=0 branch, T=2 additionally forces B≥99,528. No lower bound for T=0 follows from this argument.

Take the published Q=1,E=0 positive-T minimum-B dual. Let L=99384.78892655… be the exact rational bound in its pinned receipt. After quotienting the exact equalities, B−L is the sum of 61 *nonnegative weighted* terms s_i. These are the original dual weights times their corresponding inequalities, not unit-normalized integer events. The four sparse simultaneous identities in caps.json express each whole-graph count exactly as X=X0+sum_i c_Xi s_i. Therefore X0+min_i(c_Xi)(B−L) ≤ X ≤ X0+max_i(c_Xi)(B−L). Coefficients absent from a row are zero.

Writing D=B−L, the resulting bounds, with rounded decimals shown only for explanation, have G335≤0.545650 D, G333≤0.671711 D, 100−0.060650 D≤G123≤100+1.030613 D and 1≤T≤1+0.007025 D. The checker does each arithmetic comparison with the exact original rationals. At B=99,386 the 335 stock may be zero, but then the 333 stock is necessarily zero and G123 is 100 or 101, inconsistent with G333 ≡4+4B+3G123 mod7. The [two whole-shell mod-seven relations](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md) and [sparse shell-335 mod-five theorem](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) leave no integer triple (G333,G335,G123) at any B=99,385,…,99,392. No exclusion is claimed merely from a numerical LP extremum or from testing a candidate ledger.

Run verify.py with the original eight endpoint inputs and the previously published positive-T Q1,E0 receipt (SHA e33fda9215db609d38308f98eb5bb8db77b21c69528dd01e8c3fd4566d929c07):

    python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT POS-Q1-E0

It replays the old 162-coordinate positive-T dual and each new linear identity in the original equality quotient, over exact rationals. The two original full-deck inequalities are reconstructed as in the published positive-T proof. No T=0 integer forms, native-only counts substituted for global counts, speculative fifth-edge inequalities or negative-triangle assumptions are used.

Extract the attached `positive-99393.tar.gz` (SHA-256 `fdd6ec539c78f06dee09591d678863a6e629d5d533c6b6bf29eff9bf81ebf03b`). A separate exact replay of the package against the pinned chart sources passed.
