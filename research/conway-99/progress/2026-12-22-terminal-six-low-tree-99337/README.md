# Exact lower endpoint 99337 on the rank-38 terminal six-family face

Zhang, Yongxian

The 16 integers 99,321–99,336 are excluded. Combining this with the
[preceding lower band proof](../2026-12-22-terminal-six-low-tree-99321/README.md)
gives **B = G337 ≥ 99,337** on the entire terminal-six face. It does not
exclude the face or any other rank.

## Coverage

The old exact positive-T envelope has minimum at least 99,385.
For T=E=0 the four alternatives Q=0,2,3,4 have respective lower
endpoints 99,508, 99,361, 99,479 and 99,654; see the exact
[other-Q certificates](../2026-12-22-terminal-six-low-band-569-demand/README.md).
The remaining Q=1,T=E=H=0 window has G014=0 by the
[separate 55-term bound](../2026-12-22-terminal-six-stable-congruences-and-014/README.md)
on positive G014. The shared-zero flag G of the unique Q0 is 0 or 1
as in the preceding integer-tree packages. These are precisely
the two roots verified here.

The integer forms `BparPhase` and `C137mod6` are integral by the
[stable-shell identities](../2026-12-22-terminal-six-stable-congruences-and-014/README.md).
The form `Whalf` is integral here because
W=7S+18J0+11−2R−2D and S is odd. Neutral `C042half` and `G022half`
are integral by the fixed-point-free sign involution in their native
and global shells respectively. The remaining forms are the same
physical counts, free-sign/parity normalizations and integer affine
combinations justified in the
[100248 proof](../2026-12-22-terminal-six-exact-tree-100248/README.md).
They need no identification of a raw neutral shell with actual
coclique pairs.

| Fixed G | Nodes | Binary splits | Interval nodes | SHA-256 of decoded gzip |
|---|---:|---:|---:|---|
| 0 | 706 | 29 | 677 | 3dc40dff784a9035bc6926b95642b61043cd7e218552adf8634db1fdc9151745 |
| 1 | 117 | 2 | 115 | 62648717a692a5786f07d8e3d4b1157027f6741fab285a2dd80dd8b47f35f717 |

Empty integer intervals are terminal. Every bound is checked
coordinate by coordinate after reconstructing the exact positive
dual from its saved support, and children are checked against the
entire remaining integer interval. No numerical search status
or new mod-seven result is used as a premise.

Run with the same six original inputs and source order as previous trees:
`python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.b64 G1.b64`.
FLINT is optional; the fallback uses exact standard-library Fractions.
