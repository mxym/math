# Absence of 018 and 026 forces 127 at rank 38

Zhang, Yongxian

In a hypothetical graph of rank 38, write $N_j$ for each graph-wide oriented unit marking count. The exact station chart and the [rank-free bound $N_{121}\le6802$](../2026-12-21-all-rank-five-direction-cap/README.md) give
$$N_{018}+N_{026}+N_{127}\ \ge\ \frac{1203}{7}.$$
Thus if neither 018 nor 026 occurs, **there are at least 172 distinct 127 markings**, with no assumption on the number of other families present or on negative triangles. If 121 is also absent, a second exact certificate gives $N_{127}\ge6974$ in that branch. By the [rank-free two-per-positive-set bound](../2026-12-21-u127-positive-fiber-two.md), these markings use at least 86 distinct positive eight-sets, or at least 3,487 without 121. This is a necessary transfer from a branch of the [three-family cover](../2026-12-20-three-family-cover/README.md), not an exclusion of 127 or of the graph.

The first certificate has 46 positive multipliers: 45 ordinary chart rows and the $N_{121}$ cap with multiplier $38/35$. It uses no Fano upper bound. Three further optional inequalities are reproduced by the same checker, with added terms $N_{020}$, $N_{125}$, or $N_{230}$ on the left.

## Exactly-six supports

For rank 38 with 018 and 026 both absent, the cover forces 337. Now restrict to exactly six of the twelve selected marking types. The exact arithmetic sweep excludes **91/126** supports: **53/70** with 121 and **38/56** without 121. All 35 not excluded by the sweep contain 127 and 337. They are not known to be feasible graphs. This is a distinct census from the [120/126 exactly-five result](../2026-12-21-norm16-cap-2310-and-rank38-support.md).

The additional inequalities used here are the automatic rank-free caps $N_{016}\le2310$, $N_{121}\le6802$, and conditional Fano caps. At absolute angles 1, 2 and 4 the [original-site transfer bounds](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) either forbid or leave that angle according to the proposed support. No angles give at most four oriented 014; one angle at most 52 by the [single-angle argument](../2026-12-21-rank38-fano-upper-support/README.md) rescaled modulo seven. Two angles in $\{1,2\}$ allow at most 274 by the [existing projection bound](../2026-12-21-rank38-fano-119/README.md). The following extension covers both other two-angle palettes.

## Generic two-angle bound

If only two distinct absolute angles from $\{1,2,4\}$ are allowed at rank 38, then $N_{014}\le322$. The two allowed absolute native products can always be rescaled to $\{1,2\}$ in $\mathbb F_7$, leaving the six-dimensional discriminant unchanged up to a square and preserving orthogonality. The finite-plane and isotropic-polynomial steps in the two-angle proof are therefore unchanged: an independent orthogonal anchor pair permits at most 122 physical lines, and if all orthogonality is between repeated projective directions there are at most 126 projective directions. A zero native image leaves at most 126 other lines, as before.

For a native double choose oriented physical representatives $f,g$ with $\bar g=\lambda\bar f$. The available actual nonzero products with another direction are $\pm a,\pm b$ for the two distinct magnitudes. If $\lambda\ne\pm1$, exactly one of the four signed ratios $\pm a/b,\pm b/a$ can reduce to $\lambda$. They are distinct modulo seven: equality would require $a=\pm b$ or a square root of $-1$. They also differ from $\pm1$. Thus for each double one real multiplier $\mu$ satisfies $g\cdot h=\mu f\cdot h$ for every other direction, giving the same mutually orthogonal normals $g-\mu f$ as in the two-angle proof. If $\lambda=\pm1$, reduction is injective on the four allowed products and the same conclusion is immediate.

Choose one projected field of surviving squared norm at least seven from each of the $m$ double directions; each singleton retains squared norm 14. There are $n\le126$ representatives, and the unchanged cross-products have magnitude at most four. The real Gram trace bound is therefore
$$(14n-7m)^2\le(44-m)(196n+16n(n-1)).$$
Among $1\le n\le126$ and $0\le m\le\min(n,44)$ the maximum feasible $n+m$ in this inequality is 161, at $n=126,m=35$. This proves the claimed oriented cap 322, which suffices in the six-type sweep. The integer maximization is reproducible directly:
```python
assert max(n+m for n in range(1,127) for m in range(min(n,44)+1)
           if (14*n-7*m)**2 <= (44-m)*(196*n+16*n*(n-1))) == 161
```

## Replay

Use `python3 verify-force127.py` for the global forcing and `python3 verify.py` for the six-type sweep. Both use only exact rational arithmetic and the Python standard library. To check row provenance from the regenerated [station atlas](../2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart), run `python3 verify-chart.py /path/to/rank38-135040-transfer-reduced.json.gz /path/to/atom-index.json.gz`. The independent replay matched 148, 631, and 492 ordinary station rows respectively after the exact coordinate transform.

Archive SHA-256 hashes:

- `force127.json.gz`: `bf0daa803ee35a53915e90b81f8ff8704ec20b4817cd2dc517e6ff2948a49b65`
- `certificates-0.json.gz`: `52aabef836a7e2e0d00a674aa3b19ec6090fbd8112ed85fffbaef55311c4c06a`
- `certificates-1.json.gz`: `0158fe48bab47ee27ebf0850f90b64c89c52d7d03f92c44db002ee0c18edd6b3`
