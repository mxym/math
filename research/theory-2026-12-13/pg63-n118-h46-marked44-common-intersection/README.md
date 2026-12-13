# The width-44 companions have at most one common point

Author: Zhang, Yongxian.

## Scope

Use exactly the assumptions of the six-companion result in mxym/math cb468a8bd4347fab154fecd62c67af3d30d4e01a. Thus a putative 118-cap in PG(6,3) has hyperplane widths ≤46, four-space widths ≤19, no solid with ≥9 cap points inside any hyperplane of width ≥45, and **every** pencil through a 19-point four-space has widths 46,43,43,43. Its 46-point section at infinity H is one of the three models of bb4c686e98ef462296001ee55142e3e71d99908f, with nonzero vector sum T of the 72 outside labels (x,1). We make no eight-point-solid assumption inside width-44 hyperplanes.

Take **all** width-44 companions on true 18-point cuts of H. There are at least six, on different cuts, by the cited six-companion result. Their common intersection in PG(6,3) contains **at most one projective point** (not necessarily a cap point). In particular there is no solid common to all of them. Since each must contain a nine-point solid by cf732d2b2e56e1a2a91fdbcfdee26b98bb137152, any choice of one such solid per companion gives **at least two distinct solids**. We do not claim all choices are pairwise different. This does not eliminate a 118-cap or any of the three models.

## One correction determines the other

Use the centered-lift result bb4c686e98ef462296001ee55142e3e71d99908f, with its unchanged verifier and certificate included here as centers.py and certificate.json. All coordinates are over F₃, and projective normals p in H are represented by six-vectors with first nonzero entry 1. The three models are Δ mask 9196161154, Γ mask 10813063441 and Γ mask 17735882888; the labels l=0,1,2 stand for 0,R,−R in the explicit quadratic complement of **each** model. One sign normalization and one common affine translation put the sum and second moment in the displayed form T and lR simultaneously for all p.

Let n_j(p) count exterior points with p·x=j. The 20 normals W of true 19-cuts have fixed counts (24,24,24). At all 90 normals V of true 18-cuts we have p·T≠0. Thus the three values

    n_j(p) ≡ −lR(p) − j(p·T)    (mod 3)

are distinct residues. At each p let n*(p) be the unique permutation of (23,24,25) with these residues, and **j_p the index in {0,1,2} of the entry 23**. Write n=n*+3d with Σd_i=0 as integers. A raised entry gives a companion of width at least 18+23+3=44. By cb468a8b the only possible companion triples are (41,42,43), (39,43,44), (40,42,44) in some order. Hence there is no raising of 24 or 25 (that would give width at least 45 or 46), no raising by more than three, and no double raise. Either d=0 or it adds 1 at j_p and subtracts 1 at exactly one other entry. Call the latter case active. The unique high companion there is precisely

    p·x − j_p t = 0    in ambient homogeneous coordinates (x,t).

For the two mod-nine checks write o=d₁−d₂ and e=−d₀ modulo three. Since Σd_i=0, d_i=−e−i o for every i in F₃. In an active row o is ±1, and d_{j_p}=1 forces e=−1−j_p o. In an inactive row o=e=0. Thus on the entire list V,

    e_p = −o_p² − j_p o_p.

Projective signs matter: a change p↦−p sends j_p and o_p to their negatives and leaves e_p unchanged. We keep the same normalized representatives for the mod-nine tables, the incidence test and the ambient rank computation.

## Common point test

The earlier lift gives check matrices H_O, H_E with 54, 10 rows respectively and 110 columns in order W,V. With reference right sides b_O,b_E and W unaltered the necessary equations are

    H_O[:,V] o = −H_O b_O,    H_E[:,V] e = −H_E b_E.

Suppose the companions share a point (u,0) **in H**. Every active normal must then belong to I(u)={p in V : p·u=0}. Loop over all 364 projective u of H. For each, solve the odd equation with columns restricted to I(u), padding by zero elsewhere. Column elimination stores an expression for every pivot in the original columns. Each dependent column supplies a kernel vector whose last nonzero position is that column, so these form a full basis. Reduction of the target either detects inconsistency or gives a particular solution, to which all ternary combinations of the kernel vectors are added. No support bound is imposed. For every solution recover e by the formula above, test the even equation, then compute **both** ranks on the actual support of o.

The following counts are per label and include the common-point index. The final two columns give counts after both checks by support size. No other sizes survive.

| Model | l | Odd solutions | Size 20 | Size 32 |
|---|---|---:|---:|---:|
| Δ 9196161154 | 0 | 1864 | 0 | 0 |
| Δ 9196161154 | 1 or 2 | 54 | 36 | 18 |
| Γ 10813063441 | 0, 1 or 2 | 1810 | 0 | 0 |
| Γ 17735882888 | 0 | 1864 | 0 | 0 |
| Γ 17735882888 | 1 or 2 | 54 | 36 | 18 |

In particular the five B classes of the centered-lift result have no solution **with a common point in H**. This is not an unconditional exclusion of those classes. Surviving rows are solutions of a relaxation, not constructions.

If there is such a common point, all survivors have rank five for the six-entry rows p and **rank six** for the seven-entry rows (p,−j_p). The ambient kernel has dimension one, so the point is unique. If there is no common point in H, the projected rows already have rank six, and the ambient rank is at least six. Equivalently, even a projective line not contained in H must meet H, so no common line is possible in this case either. This proves the claim. For example, when l=0 the relation j_p(p·T)=1 gives j_p=p·T, so the affine point (T,1) is automatically common, with no implied membership in the cap.

## Replay

Use CPython 3.10+ with assertions enabled, from an otherwise empty unpacking directory.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

The command first recomputes the prior centered-lift certificate and then all nine common-point tests. In through.json each model and label lists [u index, 90-trit odd word], using zero-based lexicographic indices of projectively normalized vectors and the order V of certificate.json. The command checks these data byte for byte. The two preceding geometric implications (the allowed companion triples and the presence of a nine-point solid) are cited, not rerun.

[Original archive](through14.tar.gz), SHA-256 `ecfa78beff87c55e10228cc1640c731f436ccb7590623483d3f301dcd9497ba4`. [Separate full replay](root-replay.log) matched all nine common-point calculations and the centered lift controls.
