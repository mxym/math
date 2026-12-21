# Rank 42 without Fano: an exact 232/335 inventory

Zhang, Yongxian

Assume Seidel rank 42, selected marking support contained in \(\{026,125,230\}\), and no eligible neutral 014 line in the sole maximal extension. Let \(M\) be the number of eligible Hoffman 22-cocliques. For the two shells here, \(W_{a,t}\) is one eighth of the actual raw shell count; the norms \(9t-11a^2\) are nonzero modulo 7. Then
\[
6M+W_{232}+W_{335}=313.
\]
In particular, \(48\le M\le52\), improving the previous upper bound 54 in this branch. At \(M=52\) the combined physical inventory is exactly eight. No value from 48 to 52 is excluded here.

## Anchor and exact identity

The preceding terminal-palette bound gives \(M\ge48\). Distinct eligible cocliques may meet in 1, 8, or 15 sites; 15 is precisely a Fano exchange. If all surviving pairs met in eight sites, the centered negative indicators would have Gram matrix \(14I+(28/9)J\), with rank \(M>44\) in the 44-dimensional minus-four eigenspace. Thus there is an actual overlap-one pair \(A,B\).

The two-axis reconstruction changes the anchor overlap in the published one-Fano source from 15 to 1. A third coclique meets each axis in 1 or 8 and can include or omit the common site. We keep all eight formal membership triples and the two literal endpoint triples, and impose zero 014. We do not require any restriction on rooted triangles. The physical edge and triangle rows are changed only by replacing the anchor overlap; the fold and modular-form equations are unchanged.

The reconstructed chart has 187 orbits, rank 159, and 28 free coordinates. The exact affine expression for \(313-6M\) is the following sum, checked in all 29 coordinates including the constant:

| Row | Canonical orbit | Coefficient |
|---|---|---:|
| 191 | \((-2,32,-8,-8)\) | 1 |
| 192 | \((-2,32,-8,-1)\) | 2 |
| 193 | \((-2,32,-1,-1)\) | 1 |
| 201 | \((-3,35,-12,-12)\) | 1 |
| 221 | \((-3,35,-12,-5)\) | 2 |
| 222 | \((-3,35,-5,-5)\) | 1 |

The chart averages the axis orders; coefficient two restores both orders at mixed angles. To see that these are the whole physical shells, write \(c=-\mathbf1_C\) for the negative indicator of any eligible coclique. For a charge-2 norm-32 raw \(u\), \(d=\langle u,c\rangle\) is \(1\bmod7\). The charge-4 minimum 44 for \(u+c\) and the neutral nonzero minimum 14 for \(u-c\) give \(-5\le d\le20\), leaving \(1,8,15\). At 15 the difference is a neutral norm-24 field. Such a field is signed-unit: orient a double positively and subtract its station to obtain a forbidden charge-1 norm at most 19. The palette lacks 024, so the remaining angles are 1 and 8. For a charge-3 norm-35 raw \(h\), its angle is \(5\bmod7\); the charge-5 minimum 55 and charge-1 minimum 21 give \(-1\le d\le18\), leaving 5 and 12. This accounts for all six rows.

Every raw 335 is signed-unit: shifting at a positive double would give charge 2 and norm at most 18; shifting at a negative double would give charge 4 and norm at most 42. Hence a 335 has a unique positive station. A raw 232 cannot have a positive double, and shifting a negative double gives a true 335. A second double could not disappear in the same shift, so it is unique. The inverse uses the sole positive station of the 335. If \(U\) denotes the signed-unit count, \(8W_{232}=U_{232}+U_{335}\) and \(8W_{335}=U_{335}\). Thus \(M=52\) gives \(U_{232}+2U_{335}=8\), not an individual divisibility claim.

## Replay

Run `python verify.py` for the exact standard-library check on the filed chart. For an independent reconstruction using the original [one-Fano source](https://github.com/mxym/math/commit/2b6a274df0a988b4701d0367b72dd661968ee9f5) and its SymPy/python-flint dependencies:

```sh
python regenerate.py /path/to/rank42-one-fano-rich/regenerate.py rebuilt.json
python verify.py rebuilt.json
cmp chart.json rebuilt.json
```

The filed chart and the independent reconstruction agreed byte for byte. The different [single-Fano exclusion](https://github.com/mxym/math/commit/547a1b8dd24ffea88ab8ef8d6a424a93e0185bd1) is not a premise for the six-row calculation.
