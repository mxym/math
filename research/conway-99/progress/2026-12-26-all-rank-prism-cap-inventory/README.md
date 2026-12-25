# Three caps of a six-point prism never induce a path; true prism stock from grids and four-cycles

Zhang, Yongxian

The three vertical-edge caps of an induced six-site triangular prism in an SRG(99,14,1,2) have **zero, one or three edges, never two**. For the total number P of six-site prisms (whether or not extendible to a grid), the number G of actual nine-site rook grids and the counts P₀ of prisms with no cap edges and S₀ of four-cycles having neither of the two prism extensions,
```
5P + P₀ + 2S₀ = 4158 + 12G .
```
In particular the independently published universal G≤134 gives **P≤1153**, refined to **P≤1143 whenever G≤130**. On the specified N412 endpoint below the one-edge cap case is also completely absent and P≤693+3G. No ranking or automorphism assumption is used in the universal claims; no endpoint or graph is excluded.

## The cap path is impossible

Name the two disjoint triangles a₁a₂a₃ and b₁b₂b₃ with aᵢbᵢ the three cross edges. Let cᵢ be the unique common neighbour of the endpoints of aᵢbᵢ. These three different exterior sites meet the six originals precisely in their two defining endpoints: each exterior site meets each triangle at most once by λ=1. Let B consist of the nine sites. The integral neutral field
```
q=(3I−A)1_B + 1 = 7P₋₄1_B
```
has q²=7Σ_B q, since P₋₄=(3I−A+J/9)/7 is the orthogonal projector. The original six sites have value zero and the caps have values 2−d(cᵢ) where d is degree inside the three caps. Thus q²=14(3−e) when they induce e edges. For e=2 the path ends are +1 and their common middle vertex is zero, but this is impossible for a neutral −4 field of squared length fourteen. In detail: at amplitude at least two the opposite-neighbour mass must be at least eight; the positive and negative total amplitudes are equal and each at most six if an amplitude is not unit (by the square and integrality). Thus there are seven sites of either sign, each of a sign has at least four neighbours on the other shore, and the pair count 7·binomial(4,2)=2·binomial(7,2) exhausts the *entire* common-neighbour budget of the seven same-sign sites. All their common neighbours have opposite sign. Contradiction.

At e=3 the nine sites are an actual grid. Their completion is unique because each matching edge has a unique cap. Each grid contains six such prisms (choose two of three parallel lines in either direction). At e=0,1 there is no grid completion.

## Four-cycles, including the two directions

There are 2079 induced four-cycles: the 4158 nonedges each have exactly two common neighbours, which cannot be adjacent (their two common vertices would violate λ=1); each four-cycle is counted twice. A four-cycle has two choices of which opposite edges to use as edges of the two disjoint triangles in a prism. The two caps of those edges already determine the completion; it works if they are adjacent. They are distinct, exterior to the induced four-cycle, and no additional cross edge can meet either triangle twice. Let Sⱼ count squares admitting j of these two directional completions.

A prism gives three squares, from three pairs of matching columns. Its chosen prism extends a square in one direction; a second extension exists exactly when the caps of the two matching edges of that square are adjacent. Thus 3P=S₁+2S₂. Also S₁=3P₀+2P₁, because the two-cap-edge prism was just ruled out. Substituting P₁=P−P₀−6G and 2079=S₀+S₁+S₂ gives the identity. The number of one-edge prisms is even.

## The actual eight-site object paid by a one-edge prism

Suppose the cap has its single edge xy=c₁c₂, with z=c₃ isolated in the cap triple. Write k for the unique cap of xy. Completing the corresponding central four-cycle in the other direction gives a second prism with rows (a₁,b₁,x),(a₂,b₂,y) and caps a₃,b₃,k. The first two of these are adjacent. They cannot both be adjacent to k: their unique cap is z, whereas k is adjacent to x,y and z is not. The universal path exclusion forbids exactly one such adjacency; so neither occurs. In particular k sees none of the six original sites: adjacency to a₁ or b₁ would exceed λ on its edge to x, and similarly for y. This interchange is a fixed-point-free involution, the two prisms sharing the same eight-site set T consisting of the six originals and x,y.

It determines a single *unit* integral charge-one field of cost 23:
```
s=d_z−q=−1−(3I−A)1_T,      d_z=(3I−A)e_z .
```
Indeed Σs=−11, s²=23+28−2·7·2=23. Both paired prisms give the same field (the other formula is d_k−q' from T∪{k}). On T its four −1 sites are the two anticomplete edges xy and a₃b₃; the other four values are zero. Off T one has s_v=−1+d_T(v), with d_T(v)≤2: a site outside the original prism sees at most one original, unless it is a cap cᵢ. A nonmatched opposite pair already has both its common neighbours in the prism, and the matched pairs have their unique caps. For an ordinary external site seeing both x and y we have already shown it is k and sees no original; the remaining exterior cap z sees two originals and neither x nor y. Thus s is unit, hence it has six + and seventeen − sites, and it is not a station field. Equivalently a difference of two different stations has squared length 42 or 56, not 28.

A general reverse price follows without classifying the rest of the sign graph: fix this s and fix the unordered pair of negative edges just found. For each interchange pair choose consistently one negative edge xy as first and a₃b₃ as second, and fix one named endpoint of each. A common neighbour of these two endpoints recovers a₁; there are at most two choices. Its edge to x then determines b₁ by its unique cap, and its edge to a₃ determines a₂. Now y and a₂ determine b₂. All eight sites are fixed, so the two negative edges support at most two interchange pairs, or four one-edge prisms. Thus P₁ ≤ 4 Σ_s binomial(e(Q_s),2), over all genuine unit-123 fields with Q_s their negative subgraphs. Counting even intersecting or adjacent negative edge pairs here is only a relaxation.

## Selected rank-42, N412 consequence

On the [determinant-49 no-Fano, G333=412, (M,S)=(0,1) face](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0), the only nonstation 123 is the actual unit s whose 17 negatives have exactly one edge. A one-edge prism would produce the **two** different edges above in a single such field. Hence P₁=0 throughout this selected face. Every doubly extendible square belongs to a grid and S₂=9G. The inventory yields P≤693+3G, at most 1095 with G≤134 and at most 1083 with G≤130. Equivalently a non-grid six-prism can only have three independent caps there. This last exclusion must not be extended to arbitrary rank 42 or arbitrary graphs.

As a small independent arithmetic replay, run `python3 -I -B verify.py`. The proof is the physical cap argument and double count, not an inference from finite synthetic examples.
