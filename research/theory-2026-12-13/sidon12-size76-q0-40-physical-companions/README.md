# Physical companions and a mark test for the opposite 24 points

**Author:** Zhang, Yongxian

Keep [the signed-coset hypotheses](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset) and [the anti-radical cuts](https://github.com/mxym/math/tree/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts). Specifically, size 76, affine hyperplane width at most 45, nonzero total g, polar rank ten, q(a)=0 at the nonzero radical vector, split 36+40. Assume the projection of the 40-side along g has binary second moment of rank two with image W, the signed mean λ is zero, and the four cell sizes are (12,12,12,4). These are necessary conditions, **not** an exclusion of this profile or any of its three lift types.

Use the actual projected ten-space X, its eight-space E, and coordinates on X splitting off the two cell label bits. The four cells are P=L at 00, A at 01, B at 10, C at 11, written by their E-coordinates; L is a linear two-space, and A and B are the two companions. We normalize **one** companion, say A. Any change of E coordinates acts on all cells, and on W and its character ξ, at once. Adding a linear map of the label bits into E realizes translations of the two companions, shifting C by their sum. No independent second normalization is used.

## 1. All lifts with the right span and sum

Let v_i(t) denote the Walsh sum of cell i at t in E*. At nonzero t, both v_P(t) ± v_A(t) are bounded in magnitude by eight by the nine-dimensional cut. Hence |v_A(t)|≤8, so A affinely spans E. Its point sum in E is zero. Each nonzero element of L already occurs twice as a pair sum of P, so no other pair in this cell arrangement can use it: each nonzero X direction has only two lifts along g. The projection of A to Z=E/L is therefore injective. By the cut result it is affinely equivalent to

    Q = {(0,t,0), (1,0,t), (2,t,t) : t a binary pair}.

Use binary pair values 0,1,2,3. Label the three displayed blocks by i=0,1,2. Lift the affine change of Z into E, extending the translation by cell labels as above. With a splitting E=Z⊕L, write the lifted coordinates as f_j in L, one per point of Q.

Let N be the nullspace of the matrix with augmented columns (1,z_j) of Q. Its basis is the three block indicators e_i and the two rows a,b reading the low and high bits of t across all three blocks. In particular N has dimension five. Put 1=e_0+e_1+e_2, U=span(e_i)/⟨1⟩, H=N/⟨1⟩; then U has dimension two in the four-space H. The lift defines

    D: H → L,     c ↦ ∑ c_j f_j,

since the sum of the f_j is zero. The augmented rank of A equals 7+rank D: its affine dependencies before quotienting by 1 are precisely the kernel of the joint matrix of (1,z_j,f_j). Thus D is onto. Two lifts with identical D differ by an affine function Z→L, since each coordinate of the difference is orthogonal to N and hence in the augmented row space. This is an invertible shear of E and a label translation.

## 2. The normalizing group and the matrices

The block permutations, common changes t↦Mt with M invertible, and independent changes t↦t+τ_i on each block preserve N. They are induced by affine transformations of Z: equality of the permuted augmented row space gives a change of basis preserving the leading all-ones row. The block permutations act by all of GL(U) (they permute its three nonzero vectors), and the common changes give all of GL(H/U). For the last transformations write τ_i=(α_i,β_i). In H with ordered basis e_0,e_1,a,b their action fixes U and takes

    a ↦ a + (α_0+α_2)e_0 + (α_1+α_2)e_1,
    b ↦ b + (β_0+β_2)e_0 + (β_1+β_2)e_1.

These are all four shear parameters, with kernel the common translations. Thus on H this subgroup induces every invertible block triangular matrix preserving U.

With changes of basis in L also allowed, the only invariant of an onto D under these actions is d=rank(D|U). Indeed reduce the first two columns to d unit vectors and zeros, kill the components of the last two columns in D(U) by the four shears, then reduce the remaining onto map to a basis of L/D(U) and zeros. Representatives, with columns e_0,e_1,a,b, are

    d=0:  0 0 1 0       d=1:  1 0 0 0       d=2:  1 0 0 0
          0 0 0 1             0 0 1 0             0 1 0 0.

Encode (h,x,y,l) as h+4x+16y+64l with all entries binary pairs, so L={0,64,128,192}. Representatives of A, in block order and then t order, are

    0:  192  68 136  12     1 17 33 49     2 22 42 62
    1:  192 132   8  12     1 17 33 49    66 22 42 62
    2:   64   4   8  12   129 17 33 49   194 22 42 62.

Only the three block planes can survive as planes in A because they are the only planes downstairs. They survive exactly when their D(e_i) vanishes. Hence the physical plane counts p of A are respectively 3,1,0, making the types distinct. In each projected double direction of a block, the two lifts differ by D(e_i); thus there are 9,3,0 actual double directions, not nine in every type. Cross-block directions remain single. Pair sums between P and A have label 01 and are all distinct because of injectivity modulo L. The required pair capacity of P together with A is therefore genuinely respected in X. This does not certify a complete four-cell configuration.

## 3. Opposite plane count

For each t put g_i(t)=v_i(t)/4 modulo two. All four sums are divisible by four because of the cell sizes and zero cell sums. In particular g_P=1 on L^⊥ and 0 elsewhere. Let δ(t)=1 when t restricts to the negative-sheet character ξ on W and 0 otherwise. All extensions into X have the same parity of their Walsh sum divided by four. Thus

    g_P + g_A + g_B + g_C = δ

as Boolean functions. This includes zero. The nine-dimensional set consisting of B and C, translated into its linear nine-space, has size 24 and zero point sum. Its Walsh sum F at the two extensions of t has values v_B(t) ± v_C(t) up to signs, so its sign γ=(−1)^(F/4) is (−1)^(δ+g_P+g_A) at both. Off zero, |F| is 0,4 or 8 by the cut bound. Consequently

    F^4 = 64 F² − 384(1−γ) + (24^4−64·24²) 1_{frequency 0}.

Here the principal sign is positive. The principal correction in the average over 512 frequencies is 576. Parseval gives mean F²=24. For n distinct binary points forming D planes, the mean of the fourth power is 3n²−2n+24D: the constant counts all quadruples with a repetition. Thus the exact number of planes in B∪C must equal

    D_A = 2 + (1/16) ∑_{t in E*} (−1)^(δ(t)+g_P(t)+g_A(t)).        (1)

In particular D_A includes planes in B and C and planes with two points from each. It must be nonnegative.

For a second way to evaluate (1), let h count the t with δ=1 and |v_A|=8, and b count the t with δ=1, g_A=1 and t killing L. Then

    D_A = 11 + p − h − b/2.                                     (2)

Indeed v_A is 0,±4 or ±8 off zero, and the second and fourth moments of A give 12+2p nonprincipal values of magnitude eight and support size 136−8p for g_A, counting the principal entry 12/4 as odd. On L^⊥ the model Q gives 40 odd entries by Parseval (including zero). On the affine ξ-sheet, v_A has mean square 12 since A is injective modulo W: in the square expansion only identical points differ by an element of W. The support of g_A there has size 48−4h. The support of δ has size 64, meeting L^⊥ in 16 since W∩L=0. Counting the support of the three-bit XOR in (1) by inclusion-exclusion gives (2).

## 4. Mark check in E

For the normalized A enumerate actual W≤E and its three choices of nontrivial ξ. Require W disjoint from L except at zero and from the physical A pair directions, exactly the injectivity tests for P and A modulo W (different cell labels cannot collide since W≤E). Enumerate x<y<x XOR y for the three nonzero W elements, and choose each unordered pair u,v among them to be where ξ equals −1. Then δ(t)=1 exactly if t·u=t·v=1, using these same physical coordinates. This is a list of actual marks, not their equivalence classes. No lifting choices or independent quotients for B or C enter this calculation.

The histograms of D_A are:

    d  marks   −2    0     1     2      3      4     6    10
    0  14199    9    0     0  1392      0  11124  1656    18
    1  12840    0   82     0  3712   4608   4302   136     0
    2  12174    0    0  1308  4440   4698   1728     0     0

Run `python3 -BS check_lifts.py` with assertions enabled. It reconstructs the representatives, checks sums, spans, nine-dimensional pair capacities and spectra, lists the nine negative marks, and compares (1) and (2) at every mark. Positive controls here are only for these local tests: u=1,v=4 in type 0 and u=1,v=2 in types 1,2 give opposite counts 6,4,3 respectively. The nine negative marks are excluded, **not** the entire d=0 case. No surviving mark is claimed realizable.


The quotient-to-lift classification and the two formulas for the opposite plane count were independently checked. The exact standard-library script reproduced its supplied output byte for byte, and an independent implementation verified all three mark histograms. See `independent-replay.log`.
