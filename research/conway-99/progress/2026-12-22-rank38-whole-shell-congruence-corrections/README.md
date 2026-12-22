# Whole-shell corrections to the rank-38 mod-seven and mod-six congruences

Zhang, Yongxian

In the original rank-38 station chart, write $N_j=344\,U_j$ for
the actual directed **unit** population of the six named types
$j=018,024,026,121,228,230$. The three neutral counts in that
list are even, by the free sign involution. The factor 344 comes from
the [rank-38 extension normalization](../2026-12-20-rank38-global-trip-census/README.md). Raw global shells
are written G and native raw shells C. As in the source chart,
$T=C_{123}-99$, $H=C_{222}$, and $B=G_{337}$.

Without assuming that any of the six unit populations vanish, the
stable table gives
$
\begin{aligned}
G_{333}-4-4B-3G_{123}
 &\equiv-2N_{018}+3N_{024}+5N_{121}+4N_{228}-2N_{230}\pmod 7,\\
G_{335}-5B
 &\equiv 5(N_{024}/2)+2(N_{026}/2)+3N_{121}+5N_{228}\pmod 7,\\
G_{123}-T+2H-2C_{137}-3-3B
 &\equiv N_{121}+N_{228}+4N_{230}\pmod 6.
\end{aligned}
$
No values of H, T, Q, G or G014 are fixed for these three identities.

The code first checks the previously published
[terminal-shell arithmetic](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md),
then compares each corrected quotient against the same exact integer
raw-shell combination and checks that every leftover coefficient is an
integer multiple of one of the six normalized unit-count axes. This
uses the original 21 rational coordinates, not a numerical fit.

For replay use the [public original verifier](../2026-12-22-terminal-six-low-tail-envelope/verify.py)
as OLD and extract the stable member of the accompanying hash-pinned
station atlas:
```sh
tar -xOzf station-atlas.tar.gz stable38.json > stable38.json
python3 verify.py OLD stable38.json
```
The station archive has SHA-256
106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5; the
verifier also checks the member and OLD hashes. The included archive is a
byte-identical copy of the [original station atlas](../2026-12-21-rank38-five-support-54/station-atlas.tar.gz). These are arithmetic
constraints, not exclusions by themselves.
