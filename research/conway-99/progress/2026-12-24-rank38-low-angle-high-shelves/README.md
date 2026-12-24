# Actual rank-38 neutral shelves of costs 30–38 and both ends of low-angle 018 pairs

Zhang, Yongxian. These are necessary inventory constraints on any Conway graph of modular rank 38. They use the full averaged-atlas coordinates, not only graph-scale (zero-residue) fields. The combinatorial split bounds below work at any rank. They do not exclude rank 38.

## Recover the complete raw inventories

Let w_k=W(0,s,k) be the site-averaged **one signed value** k of the extension-averaged neutral cost-s raw shell, and W its full mass. The two signs have equal frequency, so w_1=w_{−1}. For 30≤s≤38 any coordinate has magnitude at most two: if q_i≥3 then d_i−q is charge 1 and has cost 23+s−14q_i≤19 (d_i=(3I−A)e_i and d_i·q=7q_i); charge 1 has minimum 21. Reverse the whole field for the negative case. The original W site catalogue obeys this bound directly, equivalently by the same signed site translation. Thus
```
W=w_0+2w_{−1}+2w_2,       (s/99)W=2w_{−1}+8w_2.
```
No site-transitivity is assumed. For each s=30,32,34,36,38, the class is anisotropic (9s nonzero modulo seven); the [original site-count theorem](https://github.com/mxym/math/blob/7be566da126de6f3432f16899debbcd02a598a21/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/original-site-populations.md) gives global oriented raw mass 344W. Hence the full number of physical *unoriented* axes and their total number of double sites are, respectively,
```
L_s = 172·99 (4w_0+6w_{−1})/(396−s);
J_s = 172·99 (W−w_0−2w_{−1}) = 344·99·w_2 .
```
J_s=Σ_{unoriented q} #{i:|q_i|=2}; its sign normalization differs from the mass at one sign. Input coordinates are exactly the two `nonneg('W',(0,s,0))` and `nonneg('W',(0,s,-1))` rows in the original 138-coordinate atlas (use the literal names including spaces in the program). The adjoining verifier reproduces the formula on every lower shell carrying a named W, and checks the oriented anisotropic calibration against all matching named G's.

## Price the same real 018 pairs, not independent fake source counts

Write a_t for actual unordered pairs of unoriented 018 lines of absolute product t. Let W_{abc} count actual unoriented four-source boxes with axis costs a,b,c, summed over native labels; it is the same inventory as in the thirteen-box theorem. At fixed oriented q of cost s admitting 018 splits, two different splits give a physical box with other two costs u+v=72−s. All axes have cost at least 16 and not 18: cost 18 would require actual angle 9, forbidden, and cost <16 requires angle >10, forbidden. These are already published all-rank theorems. The only partner-cost possibilities for s=30,32,34,36,38 are, in increasing order:
```
30: (16,26),(20,22);  32: (16,24),(20,20);
34: (16,22);          36: (16,20);         38: none.
```
On the actual splits join a pair by a red edge when one of its other axes costs 16. The [signed-lift theorem](https://github.com/mxym/math/commit/1cceda647aed1dbb0447c0a629213c10eafa3418) gives red clique size ≤3. Deleting one vertex from each nonred edge leaves such a red clique, so n_q≤3+number of nonred edges. For s=38 use n_q≤1 directly. A pair with t>0 has a unique unoriented compatible sum at each of the two costs 36±2t; for t=0 it gives two **different** unoriented 036 axes. Conversely any split on a given shelf has that absolute product. Counting gives
```
2a_0 ≤ 3L36;   a_1 ≤ min(L38,3L34,J38);
a_2 ≤ 3L32 + W_(20,20,32);    a_3 ≤ 3L30 + W_(20,22,30).
```
The J38 refinement uses actual q=x+y with x·y=1: at least one same-sign site exists, producing a double site of q, and each q has at most one split. If there are no true 020s then n_36≤1, hence 2a_0≤L36; with no true 022s similarly a_1≤L34. No extra assumption on 016,026,337 is used. Each box on the right is counted once at its unique 030 or 032 axis. These rows can be used simultaneously; we do not add a second copy of any a or W. A large raw L_s alone is not evidence of a real split or a contradiction.
