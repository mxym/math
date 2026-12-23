# One physical triangle test for all long component pairs; numerical control

Zhang, Yongxian

At each genuine 337 slot select a representative of each ≤19-component, as in eec4d172. For a pair at r∈[20,28], use the oriented neutral X=D_Q+2d_p−b−b′, cost 76−2r. At p it is 0 and in N(p) it is positive on Q, negative on its four mates M, with all other sites zero. Given (X,p), Q is determined, hence F=X−D_Q−d_p−1 and the component pair are recovered. Each such root yields exactly four actual triangles with values 0,+1,−1 and center p. Even across multiple roots of X a given such physical triangle can pay only once, because it has a unique zero. This argument is combinatorial, all ranks.

In the unrestricted rank-38 138-coordinate chart, the nine raw T3 W atoms in order r=20,…,28 are 4061,4058,4055,4052,4046,4043,4040,4037,4034. Write S_r=344 atom(W_r) except S_24=344 atom4046−343 atom4047. All nine labels canonicalize to T3(1,85−2r;−1,0,2); the verifier uses tri.py translations and label permutations on the original station-atlas tarball containing atom-index.json.gz (original replay input4, immutable blob 3b2432e64f686c2ae2eec5dca939754159afd6d7). There are 231 host triangles and six labelings of their three different values, yielding the exact price
```
  4 Σ_s binom(c_s,2) ≤ 1386 Σ_r S_r .
```
This is a fallback, not a sharp price. A numerical control on the supplied unrestricted chart (all 5156 base IE rows, physical color rows of the five GLOBAL inputs, G121≤2772, normalization, no new geometric constraints) has total RHS/4 about 1,019,973,371.73 at a feasible relaxation point with B=100000 and N016=N018=N026=0. The objective-minimizing solver output on that face was about 985,866,395.71, with normalized inequality/equality residuals below 8×10^−12, and about 937,140,599.54 without those four constraints. These floating optima are **not certified lower bounds**, graphs, or exclusions. They show numerically why an unconditioned single-triangle supply should be replaced by a genuinely special physical inverse. Files: canonical verifier and supplemental optional SciPy diagnostic. For the latter supply the original 2986 verifier's atlas.json.gz and unres.json.gz as a directory.

The independent standard-library root replay on the original frozen RAW-TABLE verified all nine exact signed triangle atoms and only the r=24 native correction. The diagnostic remains explicitly numerical and not a lower bound or exclusion.
