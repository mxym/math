# The actual triangles of the unique 123, and a 176 bound on high marks

Zhang, Yongxian

Use the selected rank-42 determinant-49 {026,228,230} face, its inherited raw absences, no Fano, G335=G444=0, and N=412 at (M,S)=(0,1). Definitions and raw native relations are in [the unique-123 package](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0). We do not assume any high mark exists. Symbols H,L are the numbers of actual 333 marks in the high/low rows about the extra unit 123 s, whose positive/negative/zero sets are P,Q,O of size 6,17,76. The graph induced on Q has one edge yz; let σ=1 if the unique triangle containing that edge has its third point in P, and 0 otherwise.

**Whole-stock result.** Independently of σ, H≤176. At quarter-center square 39, H≤121. These are upper bounds, not exclusion of the 412 endpoint or rank. The proof pays for *distinct physical fields*; no numerical LP optimum is used.

## Literal graph inventory

There are σ QQP triangles and 1−σ QQO triangles. Every one of the 36 actual PQ edges is in exactly one triangle, so PQO has size 36−2σ. Every one of the 48 PO edges is in exactly one triangle, so POO has size 6+σ. Summing the seven incident triangles at each of the 17 negative sites gives QOO count 81+2σ; the remaining 107−σ triangles are OOO. Thus the counts of triangles with s-sum −2,−1,0,+1 are:
```
1−σ,        81+3σ,        143−3σ,        6+σ.
```
For a triangle F let D_F=Σ_{p∈F}(3e_p−1_{N(p)}). This true charge-three square-39 field has +1 exactly on F, −1 at its immediate outer neighbors, and zero elsewhere. Its s-index is Σ_F s. Consequently these are simultaneous lower bounds on the four corresponding G339 bins.

The true field D_F−s of each POO triangle has charge two and square 39+23−2(6+7)=36. Its s-index is (13−23−4)/7=−2. All these fields are different since F is recognized by the positive set of D_F. They are also different from the previously counted edge field d_y+d_z: equality would give D_F=s+d_y+d_z, which equals +1 at **both** y,z and would force F to contain both QQ endpoints. There are therefore at least **7+σ** actual G236 fields of index −2. The index-zero bin retains the [444 distinct edge fields](https://github.com/mxym/math/commit/eac55fab72549c5cdd0cbc9a1fd7d71d6807a7b2).

## Exact native identity and bounds

With L(a,t,i) the full genuine shell marked by i=(s·g−2a)/7, the augmented exact checker proves the following identity:
```
281H+13L +27L(0,22,−1)+67L(0,28,−1)+7L(1,29,−2)+7L(2,28,−1)
          +111L(2,36,−2)+7L(2,36,0)+12L(3,43,−2)+L(4,50,−2)=53464.
```
It reduces the entire test row over the rationals against 128 independent equations in 137 original coordinates. Subtracting the actual inventories in this and the two published earlier identities gives
```
281H+13L ≤ 49579−111σ;
151H+ 5L ≤ 27470−42σ;
 39H+17L ≤  9044+16σ.
```
The first implies H≤176 in either case. At the minimum possible square 39 of the quarter-center the old arithmetic gives L−H in {132,136,140,144}. In that order the last price gives H≤121,120,119,117 if σ=0, and ≤121,120,119,118 if σ=1. Neither H=0 nor any entire sign-skeleton family is excluded by this inventory.

Run `python3 -I -B verify.py rank42-one-fano-rich.tar.gz` with NumPy and SymPy. The [pinned native archive](https://github.com/mxym/math/blob/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz) is checked against its SHA-256, just as in the previous package. The new identity is checked explicitly rather than certified by rounding a primal or dual.

