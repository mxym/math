# A quadratic genuine 226–337 incidence bound

Zhang, Yongxian

Assume a rank-38 candidate on the terminal six-family face; no H0 or theta condition. All fields below are genuine; 226 and 337 mean positive-charge fields, not counting minus copies. Write g for their actual total number of 226s. For j in {1,3} let A_j count ordered pairs of actual fields (x,b) of types (226,337) with abs7((x/3,b))=j in the native residual bilinear form. The two shells differ, so the order just specifies their roles. Neither projection identifies fields. Scaling by 1/3 is in F7: x of residual length 4 gives a normalized anchor of length 2; either choice of sign agrees as to abs7. In unscaled residual pairing these bins are respectively |(x,b)|=3 and 2. Do not identify these finite labels with an ordinary physical integer inner product.

For each j separately,
  
  A_j >= 2950g + (75/43)g^2,
  A_j >= 4450g + (50/43)g^2.

For the exact integer version use the balanced minimum of the second moment in the double count below: with 400g=17200q+r and 0≤r<17200, the minimum is (17200−r)q²+r(q+1)². These are lower, not upper, pair bounds. Example g=7055: first inequality requires an average of at least 15255.23 actual 337 partners per genuine 226 in each of the two different bins (not a pointwise average bound for every individual x, and g=7055 is illustrative, not known exact). No contradiction asserted.

**Certificates in the real fixed-H system.** For each H let z_H=N226(H), count of its eligible concrete 226s. Fix a length-2 direction e in H-perp/H and let y_j(H,e) be the eligible genuine 337s in both length-5 sectors with abs7(angle to e)=j. All genuine 016 of H occupy a pair of perpendicular length-2 sectors, as in [the fixed-extension 125 theorem](../2026-12-22-terminal-six-62-norm25-directions/README.md). Call e aligned when it belongs to the chosen pair, mixed otherwise. If no 016, either pair may be used. Use the identical SHA-locked 120 station chart, all 640 harmonic rows, linked populations and genuine-to-raw subtractions of [the 125/337 sector theorem](../2026-12-22-terminal-six-125-337-sector/README.md) (especially note X for either positively charged shell is half the physical folded-sector mass). The standard-library verifier checks the stabilizer of the unordered perpendicular pair acts transitively on the *bins* (over j=1,3 and e in the group in question) and checks all 4 original rational duals. Physical y_j - lambda*z_H is an integer; ceil twice the following folded bounds:

|when|lambda|weighted rows|exact folded lower|physical difference lower|
|---|---:|---:|---:|---:|
|aligned|2|31|460318/5187|178|
|aligned|3|30|855560/14563|118|
|mixed|2|53|7867/45|350|
|mixed|3|70|9627931/94359|205|

Run python3 verify.py allrank-trip-joint-reduced.json.gz mode (modes 02,03,12,13). Input SHA256 f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686. No optimization or package dependencies used in replay.

**Double count.** For each actual 226 x and every H in which x is eligible, use e=x/3 in the local quotient. Each x qualifies for exactly 400 of the 17200 H. Each actual pair counted by A_j has exactly 16 common H, since the {x/3,b} Gram determinant is respectively 2 or 1 in F7; this span is anisotropic, whose perpendicular is split four-dimensional with 16 maximal singular planes. Conversely every one of the physical terms in y_j(H,x/3) enters A_j. Therefore for either lambda with its aligned baseline c,
  
  16 A_j >= 400 c g + lambda * sum_H z_H^2.

The *square* includes all ordered pairs of compatible 226s, including the diagonal x=x', originating from repeating z_H for each of the z_H original 226 anchors. No two distinct 226 fields are identified merely because of equal residues, and there is no separate multiplicity 16 assigned to these 226-226 pairs. This is why Cauchy uses sum_H z_H=400g to get sum_H z_H² >= (400/43)g². One may instead use the exact integer minimum for 17200 bins with total mass 400g.

**Concurrent real 016 term.** If Q counts pairs (x,f) with x an actual positive-charge 226, f an oriented genuine neutral 016, and abs7((x/3,f))=3, both orientations of f count. Each pair has 16 common H (det=4−9=2); in such H, the displayed e is necessarily mixed, because the 016 pair has projective scalar products ±3 to e. At most 70 oriented true 016s are eligible per H by [the fixed-extension 016 cap](../2026-12-22-terminal-six-62-norm25-directions/README.md). Hence the number of mixed labeled (x,H) is at least 16Q/70. The bounds above strengthen by adding (350−178)Q/70 and (205−118)Q/70 for lambda=2 and 3 respectively. This does not assume a positive Q. For a fixed arbitrary normalized e, the corresponding fieldwise mixed count proof with lambda=0 has folded bounds 826/3 and 972710/1781 in the supplementary checker: mixed alone implies y_j≥551; a 125 singleton aligned with the 016 pair implies y_j≥1093 for the mixed normal.

**Optional mixed-sector replay and pointwise form.** Run `python3 verify-mixed-sectors.py allrank-trip-joint-reduced.json.gz free` or `only` for the separate 26-term bounds 551 and 1093. If u(e) counts actual oriented 016s at native absolute angle 3 to a fixed norm-2 direction e, each lies with e in precisely sixteen H and forces that H to be mixed. Consequently, writing n_j(e) for actual 337 counts as in the linked sector theorem, we have

    n_j(e) >= 5200 + (343/70) u(e)   for j = 1,3.

For j=3 one may also add (1042/16)t_e when e is occupied by actual 125s. The singleton H counted by t_e are disjoint from the mixed H: their occupied perpendicular 016 pair contains e. Thus the two increments do not spend the same H. The integer count may of course be rounded upward. No global Hankel feasibility, actual graph, or palette exclusion is claimed.
