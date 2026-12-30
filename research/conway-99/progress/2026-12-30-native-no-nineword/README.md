# No binary nine-word of original-native Hoffman sets

Zhang, Yongxian

In any hypothetical rank-38 Conway 99 graph, the indicators of nine distinct original-native Hoffman 22-sets cannot sum to zero modulo two. This holds for the entire marker spectrum, with no bound on the span or total number of native sets.

The [full previous population certificate](https://github.com/mxym/math/commit/105f4646e4b2f9e15f5e52b761db3660bc453499) leaves two literally labelled singleton diagrams g=17111710956,17112227564. In both every station has precisely two labels. A pair i,j occurs once on a singleton edge and eight times otherwise. Edge (i,j), i<j, is bit j(j−1)/2+i of g. Put H=18I+4J−9A for the singleton adjacency A. The complete fixed-coclique covariance bound is the Schur complement from the [fourteen-set proof](../2026-12-30-native-fourteen-span-twelve/README.md). More explicitly, on the 22 independent stations with label a=0 the station Gram is 27I+J with inverse (I−J/49)/27, and each pair-labelled xy has cross row y=9(e_x+e_y)−2·1. Summing the 22 rows gives 7H[a,:] by true one/eight intersections (including a itself). Thus
```
G = 27 H + H[:,a] H[a,:] − Σ_{station in C_a} y yᵀ  ⪰  0.
```
No unassigned incidence or free multiplicity remains in this sum. For the first g take z=(0,−2,2,1,−1,0,0,0,0); the two terms before subtraction cost 4860 while the station sum costs 5346. For the second g take z=(0,−3,3,1,−1,0,0,0,0); they cost 11664 and 11826. Both quadratic forms are strictly negative, proving the exclusion. Execute `python3 -IBu verify.py` for the two integer checks. This cuts nine of the 43 three-dimensional binary profiles for fifteen labels, before imposing any real-rank bound; the remaining 34 profiles are not claimed realizable or impossible here.
