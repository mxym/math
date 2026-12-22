# Two integral shell congruences and a lower bound with positive global 014

Zhang, Yongxian

The shell variable B is the whole-graph true 337 population on the
rank-38 terminal-six face. G denotes whole-graph shell counts and
C denotes native shell counts in the original lattice. As in the
original chart, T is the native raw charge-one norm-23 count minus
the 99 station fields; H is the native charge-two norm-22 count.
The following are separate exact statements. None improves either
endpoint of the whole terminal-six interval by itself.

## Stable 21-coordinate congruences

Assume the six terminal-shell absences on unit types
018, 024, 026, 121, 228, and 230, and T=0. Then

$$
B+G_{123}\equiv 1\pmod 2.
$$

If H=0 as well, then

$$
G_{123}\equiv 3+3B+2C_{137}\pmod 6.
$$

Neither assertion assumes Q, the shared-zero flag G, or G014. The
code expands the divided left sides in the fixed stable table and
matches them, modulo the named homogeneous equalities, to explicit
integer combinations of respectively 39 and 43 shell terms.
Every undivided shell is a count; each nonzero neutral shell is
divided by two before appearing as an integer term, because sign
negation is fixed-point-free and preserves the native and global
sets. In particular these computations do not require that every
raw shell word be a unit marking. T=0 is used as the equality
C123=99 in the raw chart definition.

Run `python3 arithmetic.py OLD STABLE`. Here OLD is the public
[low-tail source verifier](../2026-12-22-terminal-six-low-tail-envelope/verify.py)
with hash 59274fae…, and STABLE is the member `stable38.json` of the
[public station archive](../2026-12-22-rank38-whole-shell-congruence-corrections/station-atlas.tar.gz).
The verifier checks the full hashes. This part uses only exact
Fraction arithmetic and does not load the three-station chart.

## Positive global 014: B at least 99,337 in Q1,T=E=H=0

On this branch, imposing G014≥2 gives the exact lower bound

$$
B\ge \frac{122945402810632342059140558348}{1237669465114699493207605}
  > 99336.
$$

The neutral global 014 population is even, so G014=0 whenever
B≤99336 in this branch. The certificate uses 55 positive terms
in the original six-source chart with the already published
full-deck row. It uses neither congruence above, a B band
restriction, nor the separate two-Fano geometry.

Replay with `python3 fano.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT fano.json`,
using the same original input order as the [lower-endpoint proof](../2026-12-22-terminal-six-low-tree-99321/README.md).
FLINT is optional for rational RREF. No optimizer is used.
