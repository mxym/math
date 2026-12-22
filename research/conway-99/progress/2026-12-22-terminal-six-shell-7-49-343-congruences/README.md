# Higher stable-shell congruences on the terminal six-family face

Zhang, Yongxian

On the terminal rank-38 six-family face, suppose the six unit-shell
absences 018, 024, 026, 121, 228 and 230 hold. In the original stable
coordinates let $B=G_{337}$ be the actual 337 population. The two
unconditional mod-seven consequences are
$
 G_{335}\equiv5B\pmod 7,\qquad
 G_{333}\equiv4+4B+3G_{123}\pmod 7.
$
They do not assume a value for $T,H,Q$, the shared-zero flag $G$,
or the global neutral population $G_{014}$.

Here and in the verifier, $G_{abc}$ is a global raw shell count and
$C_{abc}$ the corresponding native shell count when used. In the
notation of the preceding [integrality note](../2026-12-22-terminal-six-stable-congruences-and-014/README.md),
$T=C_{123}-99$ and $H=C_{222}$. A related unconditional identity is
$
 G_{123}-T+2H-2C_{137}-3-3B\equiv0\pmod 6.
$
This contains both earlier parity consequences in their stated regimes.

The attached checker gives all fourteen exact integral linear forms in
their explicit recursive notation. Eight use only the six absences
(including moduli 49, 98, 343 and 22,819,104); the last six also use
$T=H=0$. The coefficients are not treated as floating optima. For
each form the checker verifies its equality in the stable
21-coordinate quotient to an explicitly listed integer linear
combination of actual raw shell counts, where nonzero neutral counts
are divided by two using the sign involution. In particular the large
moduli do not require interpreting unrelated unknowns as integer.

## Independent replay

Run `python3 verify.py OLD STABLE`. OLD is the same public
[low-tail source](../2026-12-22-terminal-six-low-tail-envelope/verify.py)
used in the earlier congruence checker. STABLE is the `stable38.json`
member of the public
[station archive](../2026-12-22-rank38-whole-shell-congruence-corrections/station-atlas.tar.gz).
The script checks both full SHA-256 hashes and uses only Python's
standard-library rational arithmetic. The identities are necessary
conditions; none alone excludes the terminal-six face.
