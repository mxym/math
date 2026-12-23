# No four-axis extension in the two-double layer if ordinary 022 is absent

The setting is the four-axis D4 of 9dd6837d/c9765343: four orthogonal
integer axes of square 36 and every one of their twelve half-sum/difference
lines a physical true 018. No rank or root assumption is used. Assume the
absence of true 022 and here exactly d=2 doubles per axis. There are 28
odd sites, 8 doubled and 63 common-zero sites. By f725b4f8/da029a58 applied
to each triple, at most one axis has its two doubles of the same sign.
Put that mono axis first and orient over it positively; all remaining
axes are balanced with one positive and one negative double. Each balanced
double pair is a host edge. Different axes' double sets are anticomplete.

To verify completeness of the seven sign distributions, let P_i be the
set of positive odd stations on axis i. |P_i|=14−2[i is mono], and
|P_i∩P_j|=(|P_i|+|P_j|)/2−7 by orthogonality. A triple containing a
mono axis has intersection three, invariant under reversing either
balanced axis. For three balanced axes the triple intersection is 3 or 4;
flipping one of its axes exchanges 3 and 4 since the other two share seven
sites. With no mono axis independently normalize all four triple intersections
to 4: the flip-incidence matrix on axes/triples is J−I over F2, invertible
since its square is I. With one mono axis, flip a balanced axis if needed
to make the all-balanced triple intersection 4. No normalization of the
remaining fourfold number a is used. Recover each of the 16 odd-sign
populations by ordinary inclusion-exclusion from these intersections and
|all four|=a. Nonnegativity leaves a in {2,3,4} in the all-balanced case,
and {0,1,2,3} with one mono axis. This covers every actual sign orientation
up to genuine relabelings.

Use the 24-type original local-word counting from c9765343, with only the
above changes in sizes and the induced double graph. At odd s, each axis
i can contribute k_i neighbors from its opposite signed double group,
and none from its own. If t=(odd neighbor count−4)/2, the number of odd
neighbors agreeing only in coordinate i is k_i+t; the number agreeing in
no coordinate is 4−sum k_i−2t. The lower bound −2 on t covers an odd site
even if it has no odd neighbors. A doubled site with b opposite doubles
adjacent sees precisely 8−2b odd stations of the opposite sign. The
ordinary 018 support degree/height and at-most-one-face-ticket constraints
are exactly the same. There is no required ticket in any face.

For all three all-balanced cases and the one-mono cases a=0,1,3, the 36
nonzero-profile stations suffice, with all support first moments and the
nonnegative-contribution bound on A²+A as in c9765343. These six cases have
256,393,91 and 9,272,108 original words. All are rejected by integer
prices. For the one-mono a=2 case restore the 63 remaining vertices,
using exact group-to-group edge balance and second moments. A common zero
can see at most one member of each signed double group. For balanced
axes each signed group is singleton, and for the one positive mono pair
the true 230 D_P−v has value minus the number of its neighbors in P
at a common zero. Thus it cannot see both. Empty groups allow no contacts.
The verifier exhausts all zero contacts by the meet-in-the-middle of
c9765343; it tests every one of the 21,371 original words individually.
The extension price is compressed only in storage by six permutations
of the three balanced axes, preserving the distinguished mono axis; it
is explicitly expanded before checking. All column prices are nonnegative
and the combined right side is −9,999,283. The six others and all seven
population cases are covered by the same script.

Combining this result with c9765343 (d=3), 7ae5a5ac/50b0afd6 (joint roots
exclude d=4), and 7af90c97/7cbe6b54 (d>=2), gives the following inventory
for delta-zero *jointly root-bearing* intersections under no016/no020/no022
at any rank: for fixed oriented choices of the role-labelled physical lines
f,q (fix the signs arbitrarily), there is at most one completion r up to
sign. Indeed two different completions r,s would create the excluded
four-axis system exactly as in c9765343. Passing to unordered input lines
does not create four choices: f is distinguished as the common rooted line,
and sign changes on either f,q permute the two axes f±q up to signs, without
changing the set of r lines. If both possible roles on an unordered pair
{f,q} are counted, their two uses are different tickets. Consequently the
delta-zero contribution is bounded by the number of ordered orthogonal
line pairs (f,q) with either of the following actual support intersections:
four sites inducing 2K2 or K2+2 isolates (d=2), or six sites inducing
2P3 (d=3). This is an injection into an honest restricted supply, not a
numerical upper bound on that supply.

A fresh independent standard-library replay reproduced all seven original local-word totals and integer separators with exit zero.

