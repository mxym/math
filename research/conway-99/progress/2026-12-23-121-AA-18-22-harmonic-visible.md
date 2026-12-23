# Nonconstant mod-7 harmonic colorings are visible from the far region of an 18-site wing component

Zhang, Yongxian

Take a triangle in the putative (99,14,1,2)-SRG. In the same-phase two-121 situation let a connected 18-site component S of its cubic wing graph have j_S=2: six stations on each wing, balanced in raw sign; the X–Y and X–Z matches preserve sign, all within-wing matches reverse it, and exactly two of the three positive Y stations are matched to a negative Z station. No hypothesis on another component or on the rank of the host is used for the local assertion.

**Theorem.** Put L=3I−A_S over F7 and W=ker(L)∩1⊥. For x∈W, its 60 exterior sums, each formed across the S-parents of that far site, determine x injectively.

Every far site has exactly 3 S-parents. Indeed S contributes 18·10=180 parent incidences, and its internal far common-neighbor total is 2·C(18,2)−27−18·3−3·C(6,2)=180. Thus for 60 sites the nonnegative sum Σ(d−3)^2 vanishes. For near stations i,j the exact parent-pair multiplicity is m_ij=2−[same wing]−[i~j]−|N_S(i)∩N_S(j)|. Two far sites cannot have the same S-triple, since they would have three common neighbors. For any proposed annihilated coloring x, retain only triples U for which the sum of the three colors is zero mod7, all three pairs have positive m, and, at each site b of S, [b∈U]+|N_S(b)∩U|≤2. Every actual far triple must survive. Therefore each pair ij must occur in at least m_ij of these distinct triples.

Normalize X–Y and X–Z to the identity. Label X's positive half by 0,1,2 and its three respective mates by 3,4,5. Y,Z mates independently give permutations on three indices. The Y–Z permutation has two positive-to-negative images. Test all choices, requiring connectedness and the nonnegative m_ij. Retain one representative modulo the simultaneous permutation of the three X pairs and global sign reversal. This is only a small group used to remove redundant labels, not a claim about automorphisms of a 99-graph. Counts: 5,046 labeled and 476 representatives. By modular elimination in all 476, dim(W) has counts 393,64,19 at dimensions 0,1,2. Enumerate one representative per nonzero ray (the first nonzero free coordinate equals 1), giving 64+19·8=216. Every ray misses a necessary pair: on 212 rays the minimum retained multiplicity minus m_ij equals −2; on the other four it is −1. This proves the theorem.

**Application.** If two such components exhaust the wings and both have dim(W)=2, the rank of the 39-site triangle hull is 31: the public triangle-hull formula gives 1+rank(L_total)=1+2(18−1−2). There is a 4-dimensional radical subspace W₁⊕W₂ on the old sites. In a symmetric rank extension to total F7-rank ≤38, the joint far pairing on that radical has rank ≤⌊(38−31)/2⌋=3, by the standard 2·rank(off-diagonal) bound. Hence some nonzero relation combines colors from both components; neither half can be zero by the theorem. This does not, on its own, exclude any complete pair of components.

Pure Python 3 verifier: no dependencies, optimizer, floating-point arithmetic or precomputed representatives.

Independent replay: `python 2026-12-23-121-AA-18-22-harmonic-visible.py` yields all 476 normalized near components, 216 nonzero projective colorings, all failing a required pair multiplicity.
