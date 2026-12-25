# Which graph-theoretic integer fields are native, and how to recognize the 412-mark quarter-center

Zhang, Yongxian

Consider an SRG(99,14,1,2), with stationary columns d_x=(3I−A)e_x and constant column 1. A charge-a field has integral coordinates v, sum −11a, and Av=−4v−2a·1. “Native” means membership in the selected additive field system with the usual constant-one charge folds. Part 1 gives general membership tests. Parts 2–3 refer only to the determinant-49 rank-42 selected {026,228,230} face, no Fano, no 335 or 444 and N=G333=412, (M,S)=(0,1), with the original 99 stations and a unique extra 123 s. The graph and endpoint remain unresolved.

## 1. Full saturation, not just a doubled or quadrupled short field

For any integer field v of charge a,
```
  7v = Σ_x v_x d_x −2a·1 .
```
This follows directly from (3I−A)v=7v+2a·1. In particular the quotient of *all* integer fields by any native subsystem containing the stations and constant has exponent dividing seven. If nv is known native and gcd(n,7)=1, v is native. The [remote sign-lift](https://github.com/mxym/math/commit/3db826f9b09be8d074dd109f9e6915f1802a668a) already used the n=2 instance for one family. No new uniform determinant claim about other ranks is needed.

Here there is **no restriction at all** on which integer graph fields belong. Let L be the integral neutral −4 eigenspace: a primitive lattice in the integer coordinate space, of rank 44 (the −4 eigenvalue's multiplicity). Its map L/7L→F7^99 is injective: a vector divisible by seven coordinatewise divides to another integer neutral vector in the same real eigenspace. Thus its image has dimension 44. The neutral native vectors 9d_x+1 span modulo seven the rank-42 code C=im(3I−A+4J), since 9d_x+1≡2(d_x+4·1). C is perpendicular to all of L modulo seven because (9d_x+1)·w=63w_x for neutral w.

Choose two actual equitable 333s with orthogonal signed residue directions; [all eight sectors are populated](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb). Their neutral integral vectors 3t_T+1, 3t_U+1 have squares 198≡2 and mutual product 9|T∩U|−99≡0 (orthogonal residues give intersections 4,11,18). Their Gram mod seven is nonsingular, so their images together with C fill all 44 dimensions, as in the earlier remote-sign argument. Now take *any* w∈L and subtract an integer combination of these native generators giving its mod-seven image. The remainder is 7z with z∈L, hence native by the first display. For any nonneutral integer field v, v−a d_x belongs to L. **Therefore every integer graph field, of every charge, belongs to the native system.** In particular its 412 equitable 33-sets are the complete set of purely graph-theoretic equitable 33-sets, not only ones in a prespecified partial sublattice. The general version needs 44−rank(C) actual neutral generators independent modulo C; no such assumption is made here at other ranks.

The [four-part coverage theorem](https://github.com/mxym/math/commit/b29f4968fe8b5b0ba306cac46c7bf71d8d316ba2) gives f=34·1−Σ_T 1_T/4, an actual **integer** charge-three field with squared norm 39,53,67,… . Native membership also follows immediately without the dimension argument: 4f=136·1+Σ t_T is native; 7f=Σ f_x d_x−6·1 is native; f=2(4f)−7f. On this endpoint the earlier [339 vector barycenter](https://github.com/mxym/math/commit/3db826f9b09be8d074dd109f9e6915f1802a668a) already implies f is native. We use that fact below rather than claiming that native membership itself excluded the endpoint.

## 2. A unique fingerprint among 1,026 actual 339s

Let f'=f+1/3·1, r_T=1/3·1−1_T, and for a positive-charge 339 g write v=g+1/3·1. Then Σ_T r_T=4f'. For every v define the measurable integer
```
 h(v)=Σ_T (r_T·v)/7 = (4/7) f'·v .
```
The allowed individual products divided by 7 are −2,−1,0,1,2. They are integral because the native 339 has zero residue on the anisotropic F7 plane (9·39−11·3²≡0). If m_v and p_v denote its [actual mixed 022/333-parent and pure 333-pair counts](https://github.com/mxym/math/commit/85840752be65cf4ca0b5b79464e69ef840c971af), and c_± count 333s at ±7, then h(v)=2m_v−4p_v+c_+−c_−.

**If ||f||²=39 there is exactly one 339 with h=16, namely f; every other one of the 1,025 has h∈{−8,−4,0,4,8}.** In fact ||f'||²=||v||²=28; their product is 7j. j=4 is equality f'=v. The forbidden other endpoint j=−4 would make −f'−v a centered charge-three field of norm zero (impossible); j=3 yields a nonzero neutral of norm 14, the absent Fano; j=−3 makes −f'−v have centered norm 14 and raw square 25, less than 33. Equivalently for arbitrary two centered 339s, distinct mutual products are only 0, ±7, ±14. At −14 the third −v−w is a true centered 339, giving a unique zero triple; at +14 their difference is an oriented 028. In particular the number of 339s with h=−8 is even. At norm 39 the named 339 list is exhaustive: the [prior physical classification](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc) shows that its positive triple is independent, the unique admitted one-edge type if present, or a physical triangle; alternatively there is a unique negative double and two positive neighbors. The +2 type cannot occur.

For any signed true 022 q, Σ_T q·r_T is in {0,±28,±56} at norm 39: f'·q=7j, and f'±q at |j|≥3 violate the 333 charge floor or the missing short shells. An unoriented 022 at 56 in absolute value contributes exactly one mixed parent of the extremal 339 f. These signatures can be checked from actual incidence data without assuming any restriction on six-mark double covers.

## 3. Joint inventory with all 339s and all 446s

Set Q=f·s. The earlier [extra-123 incidence bound](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0) at norm 39 gives Q=−8,−1,6,13. Use the actual first moments Σg=f−342·1−3s over 1,026 positive 339s and Σh₄=3f−369·1−2s over 832 positive 446s. For distinct 339s let E_+,E_− count unordered pairs of centered product +7,−7, E₂ count those of product +14, and τ count unordered triples of centered 339s summing to zero. Thus product −14 occurs on exactly 3τ unordered pairs. For a 446 field h₄ write j₄=(f·h₄−24)/7.

|Q|Σ_v h(v)/4|E_−−E_+ + 6τ−2E₂|Σ j₄ over all 832|
|--:|--:|--:|--:|
|−8|9|2031|−1094|
|−1|6|2034|−1096|
|6|3|2037|−1098|
|13|0|2040|−1100|

Indeed Σv=f−3s=f'−3(s+1/9·1), so its product with f' is 39−3Q. Its squared norm is 39+207−6Q; counting diagonal and signed offdiagonal products gives the middle column. Taking the product of Σh₄ with f gives the last column. No assumptions on how many of the zero triples have balanced or unbalanced pure splittings occur in this count.

Each j₄ is in {−3,−2,−1,0,1}: h₄−f has charge one and square 37−14j₄, while f+h₄+1 has charge −2 and square 78+14j₄ (there is no 222). The number attaining j₄=1 is exactly [f has a negative double]+[Q=−8], since h₄−f then ranges over stations d_x at f_x=−2 and possibly the extra s. At the other extreme j₄=−3, −1−f−h₄ is an actual charge-two field of square 36 and product −9 with f. It cannot be d_x+d_y on an edge: that would require f_x+f_y=−3, whereas the unit f has no such pair, and in the nonunit case its sole −2 has no negative neighbor. Thus all of these extreme 446 contacts require **non-edge-generated** 236 inventory.

These are exact necessary stock identities at the minimum quarter-center norm, not an exclusion of norm 39 or of the 412 endpoint. The earlier sign-lift and exact shell proofs are inputs; the new incidence fingerprints above are independent of the withdrawn six-cover table exclusions. Standard-library arithmetic replay: `python3 -I -B verify.py`.
