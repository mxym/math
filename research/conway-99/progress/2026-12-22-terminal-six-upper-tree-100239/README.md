# Exact upper endpoint 100239 on the rank-38 terminal six-family face

Zhang, Yongxian

The nine integers 100,240–100,248 are excluded. With the
[already certified lower endpoint](../2026-12-22-terminal-six-low-tree-99337/README.md),
the whole terminal-six interval is **99,337 ≤ B ≤ 100,239** for
B=G337, a gap of **902**. This is not an exclusion of the remainder
of the face, the whole rank, or the Conway graph.

## Coverage and integer forms

The [prior whole-face upper bound](../2026-12-22-terminal-six-exact-tree-100248/README.md)
is 100,248. Its complementary branch cover already puts each T>0
or Q≠1 branch below 100,240; the largest positive-T upper is
100,172, and Q=0,2,3,4 with T=E=0 have upper limits
100,073,100,154,100,025,99,896. Thus the only remaining window
has Q=1,T=E=H=0. By the [independent high-band shell certificate](../2026-12-22-terminal-six-high-band-Hoffman-degree/README.md)
it has G014=0. The two integer trees cover the complete choices
G=0 and G=1 of the unique Q0 shared-zero flag, distinct from G014.

The added integer forms come from the
[14 stable-shell identities](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md):
`modG333=u`, `modG335=V7`, `modK=z`, `modS=s`, and
`modJ=jj`. The forms `L16,L127,L226` are as named there;
in the branch verifier `short33=u−1−B` equals `U7` algebraically.
The (T=E=0) specialization has `i=I/2=C028/2` for the
`modJ` formula, and `C236raw=S0+693` is the actual native
raw shell used in `modS` (not the true-field count (S)).
The other names are the already certified physical quantities
used in the preceding integer packages.

| Fixed G | Interval nodes | Bytes (decoded gzip) | SHA-256 |
|---|---:|---:|---|
| 0 | 56 | 6564 | 67118668c4ba07562359d9c0d000469e68e80131e5ac4a13fa35ae373ea97265 |
| 1 | 65 | 7550 | 9373281fec1819d92822bc1e00adde57b088757d46ea19306646bd27ff0c04a9 |

The verifier reconstructs positive exact rational weights from each
saved support, tests the full coefficient identity in the original
quotient, and checks that the complete integer interval is traversed.
The only terminal nodes have empty integer intervals. Neither any
individual coclique-degree cap nor any numerical stopping status is a
premise.

Replay with the [original six source inputs](../2026-12-22-terminal-six-exact-tree-100248/README.md)
in the same order:
`python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.b64 G1.b64`.
Optional FLINT accelerates exact rational RREF; the fallback is
standard-library Fraction. 
