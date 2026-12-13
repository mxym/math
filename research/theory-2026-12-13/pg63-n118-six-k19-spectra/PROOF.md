# Six residual 19-cut spectra and a common moment test at 46

Author: Zhang, Yongxian.

Let a hypothetical 118-cap in PG(6,3) satisfy the following conditions:

* no four-space with at least 19 points contains a solid with at least nine;
* the maximum hyperplane width h is at most 46;
* every hyperplane of width at least 45 is internally free of nine-solids.

The inputs at mxym/math cda3c9acc690f7497e090f2ac5d1fc4cdfeef8d2 and 5066cf2628e2afea27e4f4df004278ee8605b3c6 give, respectively, no 20-cut and at most two widths ≥44 in any 19-cut pencil under these assumptions and their stated prerequisites. Four-spaces larger than twenty cannot occur: their solids would have size at most eight, and the commoncut local nineteen-point completion lemma excludes any second addition preserving that condition.

## Which local results are reused

For a given 19-cut the four widths sum to 118+3·19=175. Since at most two reach 44, there are eight spectra on first enumeration. Consider first those with two widths u,v≥45. Each of these **two** members is no-nine. Use the punctured classifier of commoncut at mxym/math add49445486c2b428dcb3683525174fd72d747e7 in the same coordinates of the common cut; its no-twenty premise is available. Absorb the two signs and shifts into the choices of transverse vectors e,f. Thus in one and the same affine 36-list A these members have labels A∖R and A∖S, with

    r=|R|=55−u,    s=|S|=55−v,    b=r+s.

Label the remaining banks C on e+f and D on e−f. Then |C|+|D|=118−19−72+b=27+b and each is at most 24. No additional hypothesis on the solids of the remaining members is made. The puncture is not an actual point. In particular the following uses only the **local** conclusions of the earlier components, never their ambient size-119 width totals.

1. The component puncture46 excludes |C|,|D| both ≥b+4 for 7≤r,s≤11, b in {18,19,20}, (r,s)≠(10,10). For **46,46,42,41** one has r=s=9 and the banks have sizes 23 and 22. Both meet 22. For **46,45,42,42** one has r,s=9,10 and both remaining banks have size 23. Both meet 23. Thus the two spectra are impossible, independently of the order of C and D. That proof includes its sum-ray completion check on the three exceptional difference prefixes; ignoring them would not suffice.
2. The components d19 and g19 separately prohibit a 24-point D in their respective charts when r and s are each at most ten. This also follows for smaller deletions by deleting further to ten in each copy: an actual D still avoids every surviving difference, and the directions of the common punctured cut are unchanged. No sum-bank bound is used for these two components. Consequently the three rows below with u,v≥45 force **the 24 on C**, not just a large un-oriented bank.

## What remains

| Sorted widths | r,s on the two no-nine banks when used | Forced ordered (C,D) or limit of the argument |
|:---|:---|:---|
| 46,46,43,40 | 9,9 | 24,21 |
| 46,45,43,41 | 9,10 | 24,22 |
| 45,45,43,42 | 10,10 | 24,23 |
| 46,44,43,42 | Not used | The 44 may be marked. |
| 45,44,43,43 | Not used | The 44 may be marked. |
| 46,43,43,43 | Not used | Only one large member. |

This is not an assertion that any of the six can be realized. The order (C,D) refers to the signs fixed by the two 36-parents, not an arbitrary relabeling of the residual widths.

## A simultaneous moment condition at width 46

Fix any actual width-46 hyperplane at infinity. Write X for the **72 outside points** scaled to last coordinate 1, identified with six affine coordinates. For every projective normal a of a true 19-cut of this hyperplane write n_t for the number of x∈X with a·x=t. Its three companions have widths 19+n_t. Therefore, from the four surviving spectra containing 46, the three values n_t are the multiset

    24−k, 24, 24+k,              k∈{0,1,2,3}.

They need not all equal 24. Define T=Σx and Q(a)=Σ(a·x)² over F₃. If k=0 or 3 then every count is divisible by three, so both a·T and Q(a) vanish. If k=1 or 2, a·T≠0 by subtracting the indices of the two distinct noncentral cells, multiplied by k. In all cases at any position t of a count 24,

    Q(a) + t(a·T)=0,

by summing (a·x−t)²: the two other counts add to 48, and |X|=0 mod 3. In particular a·T=0 corresponds exactly to k=0 or 3. Thus the single non-balanced pencil of type 46,46,43,40 cannot be rejected by the vanishing of these first two moments alone.

One potential global test inside this **fixed** hyperplane follows. Suppose T≠0 and the quadratic evaluation rows of the actual 19-cut normals in T⊥ have rank 15, the full dimension of homogeneous quadratics on that five-space. Then Q vanishes identically there. In coordinates with last coordinate a·T, the remaining polynomial must be Q(a)=(a·T)L(a) for a linear form L. Translate the origin by a vector y with a·y=−L(a). The new second moment is Q(a)+(a·y)(a·T) since the mass is 72, so it vanishes identically. At every k=1,2 position, the unique 24-cell now has index zero. This is a conditional test; the rank condition has not been asserted. If T=0 the analogous rank for global vanishing is 21. Even vanishing everywhere is not a proof that every 19-cut is exactly balanced.

## Evidence and replay

The no-argument check enumerates the spectra, confirms each quota used above and verifies the local moment arithmetic on all 19 possible ordered triples. For the optional receipt check use pg63-n119-requires-nine.tar.gz (SHA256 d25279b320fbc8a031d96946f4772d323205f92bece54b6c5850d0777ee639d5), also in pg63-cap-upper-118.tar.gz at mxym/math commit 78e084a9cf5afa8878540a48c31deb5bc2d5ba95.

    python3 -B -S -u verify.py
    python3 -B -S -u verify.py ../pg63-n119-requires-nine.tar.gz

The second command checks the exact hashes of the three earlier components and runs each original short verifier, including the mixed three-prefix tail. VERIFICATION.txt records these new short replay exits. It does **not** represent a fresh run of the earlier native enumerations. Use the original components' own full modes to repeat those long runs. No whole-problem upper bound follows from this note.
