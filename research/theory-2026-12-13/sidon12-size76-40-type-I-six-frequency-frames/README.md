# Six coupled frequency frames for Type I, with one distinguished label

Assume the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): size 76 binary Sidon in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. Assume **Type I**. For either value of |pL| and with one label distinguished there are **at most six simultaneous frequency frames** needed. A frame specifies p,L and the four marked parities in one coordinate system, not just their separate ranks. This is a reduction, not an exclusion or a construction.

We may distinguish the size-sixteen cell when there is one. With additional physical marks (e.g. a second cell size) these too must be transported or tried in all compatible positions; they are not stabilized by the permutation freedom below.

## 1. Normalization on the six-space

Write a frequency as (x,l,w) with x in a binary four-space V and l,w bits. Choose coordinates so that

    Q(x)=x₁x₂+x₃x₄,         p(x,l,w)=1+Q(x)+lw,          L=l+c.

The subscript numbering here runs from one to four; the integer bit values are 1,2,4,8 and l,w are bits 16,32. Write B for the polarization of Q. To justify the simultaneous choice, begin by taking a symplectic basis for the nondegenerate polar of p, adapted to the nonzero linear part of L: take its symplectic dual z as the last vector, choose a partner and then a basis of their perpendicular complement. Thus the linear part of L is l. Adding a translation to the frequency eliminates the linear terms of p by nondegeneracy. The resulting constant is one, since the sign with positive locus p has sum eight, as does the sign (−1)^(Q+lw). The size |pL| is 16 for c=0 and 20 for c=1. In these coordinates z is the w direction.

This frequency equivalence is available for actual data. If t′=Rt+d, transform each K coordinate y by y′=R⁻ᵗ y. Add to the W coordinate a fixed vector of negative ξ character times d·y′. This linear shear cancels the extra character at t′ on the marked sheet. Applied to both sections, it transports the 36-side sign and affine parity as well as the 40-side marked data. The ordinary sheet is carried by the linear coordinate change, not a shift of its origin. The moment becomes R⁻ᵗ M R⁻¹. The four labels may be permuted by an affine bijection of their two-bit space. Every permutation of the four elements is affine; on distinguishing label 0, permutations fixing it are linear. All other coordinates and constraints must be transported together.

The partition theorem gives four flats on each of l=0 and l=1 after forgetting w. Write Fᵢ⁰,Fᵢ¹ for their indicators. More precisely Fᵢˡ is Aᵢ when l+c=0 and Dᵢ when l+c=1. The marked parity is

    gᵢ(x,l,w) = Fᵢˡ(x) + (l+c)p(x,l,w).                              (1)

With the identification of V and its dual by B, a normal plane E means that the flat is a coset of E⊥. For every label the two normal planes are nondegenerate and orthogonal complements. The normal planes on l=0 are either all the same or two distinct planes meeting in a line, each used twice. The normals on l=1 are thereby fixed.

## 2. Realizing the full linear action with the phase correction

Take S symplectic on V. There is a unique u in V such that Q(Sx+u)=Q(x) identically: the difference of the quadratic parts is linear and determines u by nondegeneracy, and the resulting constant difference must vanish by the nonzero quadratic sign sum. In contrast, the shift v on l=1 may be arbitrary. Use

    x′=Sx+u+l(u+v),     l′=l,     w′=w+B(Sx+u,u+v)+Q(u+v).             (2)

This is one invertible affine transformation. Indeed Q(x′)=Q(x)+l[B(Sx+u,u+v)+Q(u+v)] and the same correction appears in l′w′. Thus (2) preserves p and L on **all** frequencies, including the w bit. It realizes the affine maps Sx+u and Sx+v on the two quotient halves, with the same linear part. In particular each normal moves by S and its perpendicular moves by S as well. One cannot independently select two symplectic bases.

## 3. The six representatives

Use labels i=0,1,2,3 and integer bit vectors, with additions by XOR. A flat is specified by its two coordinate conditions. Nonzero vectors a,d in the descriptions of normal planes are vectors of V, using B for evaluation.

**One normal.** Send the l=0 normal to E=⟨1,2⟩. A coset assignment on this half is a specification of the first two bits of x. The symplectic group on E with its compensating shift permutes the three zeros of the two-bit quadratic arbitrarily and fixes the unique one, namely value 3. In fact its order is six and the action is faithful. Thus the distinguished flat can have first two bits a=0 or a=3. Permute the other labels so that the first two bits for label i are i+a. On l=1 the last two bits may be prescribed to equal i: on the complementary two-space an independent symplectic linear map and the free translation realize every affine permutation of the four values. This does not change the prescribed first two bits on l=0. These are frames 0 and 1, respectively.

**Two normals.** Call the plane on l=0 at the distinguished label E and the other F. An ordered pair of distinct nondegenerate planes meeting in a line can be carried to

    E=⟨1,2⟩,     F=⟨1,6⟩,     E⊥=⟨4,8⟩,     F⊥=⟨4,9⟩.

For example choose the shared nonzero vector and one partner from each plane. The partners can be made orthogonal by adding the shared vector to one if necessary. Their sum is then a nonzero vector perpendicular to the first plane. Extend this sum to a symplectic basis of that complement. This produces exactly the ordered form displayed.

Assign label 1 to the other occurrence of E. Distinct normals need opposite prescriptions on the common normal line: agreeing there would make the two systems of affine equations jointly solvable. Within each pair the remaining prescriptions differ. Thus on l=0 we have the following four possibilities, indexed in lexicographic order by the bits (i,j) for frames 2 through 5:

| label | l=0 restriction | l=1 restriction |
|---:|---|---|
|0| B(1,x)=i, B(2,x)=j | B(4,x)=0, B(8,x)=0 |
|1| B(1,x)=i, B(2,x)=j+1 | B(4,x)=0, B(8,x)=1 |
|2| B(1,x)=i+1, B(6,x)=0 | B(4,x)=1, B(9,x)=0 |
|3| B(1,x)=i+1, B(6,x)=1 | B(4,x)=1, B(9,x)=1 |

The last two labels are ordered by the B(6,x) bit on l=0. On l=1 the three freely adjustable assignment bits are the B(4,x) value at label 0 and the B(8,x), B(9,x) values at labels 0,2 respectively. Since 4,8,9 are independent, the free translation in (2) sets those bits to zero without disturbing l=0.

As a useful indexing check, when c=1 the sole rank-two cell in (1) is at labels 3,0,3,3,1,0 in frames 0 through 5. In particular with a distinguished sixteen-cell this exceptional position lands on that cell only in frames 1 and 5. No physical placement is inferred.

## 4. Complete coverage check

Run python3 -BS orbit.py in a copy of this directory with assertions enabled. It regenerates frequency-maps.txt and prints orbit.log. The two generation methods are:

* direct.py forms all twenty nondegenerate planes, all cosets and all disjoint labelled pairs of partitions, fixing the second normal tensor from the first via true symplectic perpendicularity. One normal gives 20·24²=11,520 rows. Two give 20·9·3·8²=34,560: nine choices of a second plane meeting the first in one line, three choices for the mate of label 0 and eight assignments on each half.
* orbit.py generates the six representatives, all 720 symplectic basis maps, all sixteen free shifts and the six permutations fixing label zero. It checks (2) on all 64 positions for each basis and shift, and checks the polar ranks, weights, derivative and quadraticity of the base parities (1) for both c values. The 414,720 generated labelled images with repetition form exactly the directly produced set of 46,080 distinct rows. For each row a particular witness is then applied again point by point.

Each line of frequency-maps.txt has four fields. The first is eight concatenated four-hex-digit masks in label order 0 to 3, first l=0 then l=1; bit x selects the point x. The second is the frame number. The third lists the hexadecimal images of 1,2,4,8 under S followed by u,v, one hex digit each. The last gives for each output label its source label. The log includes the hash of the whole ordered file. The checks concern frequency geometry, not physical point lists or simultaneous lifts.

## Archived verifier

```
cat sidon12-size76-40-type-I-six-frequency-frames.zip.part00 sidon12-size76-40-type-I-six-frequency-frames.zip.part01 > sidon12-size76-40-type-I-six-frequency-frames.zip
printf '%s  %s\n' a32140a8ab717ec690470daf21a46432a707cfdafe3b26908c8383f3017f292e sidon12-size76-40-type-I-six-frequency-frames.zip | sha256sum -c
unzip sidon12-size76-40-type-I-six-frequency-frames.zip -d sidon-type-I-frames-replay
cd sidon-type-I-frames-replay
sha256sum -c SHA256SUMS
python3 -BS orbit.py > actual.log
cmp orbit.log actual.log
sha256sum -c SHA256SUMS
```
