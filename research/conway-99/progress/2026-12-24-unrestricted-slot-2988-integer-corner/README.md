# Full rank 38: 2,988 plus B repeats after short-difference deletions

Zhang, Yongxian

Let S=8N016+9N018+N026+B, in the notation of the [unrestricted four-family certificate](https://github.com/mxym/math/commit/0f9fdf6f4ddb890cf268fb022819b11d6ba90f6b). There is no missing-field or native-palette hypothesis. The [preceding global price](https://github.com/mxym/math/commit/cbe37c955e9ddc618338093b13042fa17f078f5e), retaining its positive multiplier 7 on 2772−G121, gives

    16 S ≥ 934812 + 20 N016 + 10 N026 + B + 21(2772−G121).

If S≤58427, then S is 58426 or 58427, the three neutral populations are even, and the other terms are nonnegative integers. The only possible tuple is S=58427, N016=N026=0, N018=6490, B=17, G121=2772. Indeed the total excess at S=58427 is just 20: N016=0, G121=2772, B≤20 and N026 is 0 or 2. For N026=2 we have B=0, violating S−N026−B≡0 (mod 18); for N026=0 this congruence gives B=17. For S=58426 the excess is 4 and the same congruence cannot hold.

Three additional exact prices in the original 138 coordinates eliminate the tuple. The first gives G333≤1/2, hence G333=0. The next two, with that equality, give

    4737 < 4083639/862 ≤ G228 ≤ 18951/4 < 4738.

These are **ordinary graph-wide shell counts**, not normalized C-sector populations: in the source coordinates G333=344 W333 and G228=344 U228, verified byte-source to coordinate. It is the global G quantity, not W or U, which is integral. The new prices use only global colored rows, existing nonnegative atlas rows and the previous unconditional G121 cap; no new edge/higher-moment correction is needed. In particular there is no reliance on rounding the numbers of native fields.

Thus S≥58428. In the previously pruned records (only the eligible 026 records of 016/018 difference 014 or 016 difference 016 were dropped), R′−B≥max(2988,ceil(2985.75+5N016/4+5N026/8+B/16)); the previously proved unspent line rebates, if used, are added once as before. This is an improved lower bound on repeats, not a nonexistence proof.

**Replay:** obtain the original four-family atlas/unrestricted color ZIP from the first reference and run `python -I verify.py DIR` where DIR contains `atlas.json.gz` and `unres.json.gz`. Standard library only, no optimization. The checker verifies both decompressed SHA-256 digests, replays the old 56-term price and its coefficient 7, checks the finite arithmetic reduction, then replays the three new certificates (28 positive +13 equality rows, 52+48, 38+16). All are identities on all 138 coordinates.

**Independent replay:** the complete checker was staged in a separate fresh cloud directory and run against the original user archive. The earlier price and all three new prices passed exact arithmetic (28+13, 52+48, 38+16 rows), and the integer interval exclusion passed; process exit 0.
