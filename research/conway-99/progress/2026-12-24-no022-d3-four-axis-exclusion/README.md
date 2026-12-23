# No four-axis extension of a three-double D3 when 022 is absent

Assume four orthogonal integer axes v_1,...,v_4, each of square 36, such that
every one of the twelve signed lines (v_i±v_j)/2 is a true 018 and each
axis has three doubled coordinates. No true 022 is allowed; no rank or roots
are assumed. We exclude the configuration.

Each triple of axes is a physical D3; its 24 common odd sites are the same
for every triple since all the half-sums are integral. On this set U orient
each axis with majority doubled sign positive. Each axis has eleven positive
odd coordinates, each pair shares five, and each triple exactly two by
7bdd418f/4034b2ca (the unrooted three-double signature theorem). Outside U,
these axes have disjoint pairwise anticomplete doubled sets, each a P3 with
two positive endpoints and one negative middle, and no other nonzeros.
Let a be their fourfold positive overlap. By inclusion-exclusion a=0,1,2,
and each signature with 0/1/2/3/4 positive signs has multiplicity
2+a,2−a,1+a,2−a,a, respectively. There are also 12 doubled stations and
63 all-zero stations. No actual realization of any value is assumed.

Use 16 odd signatures and 8 signed double groups. The rooted-word checker
does NOT presuppose any equitable partition. It enumerates the actual
possible neighbor multiplicity word at each support station. For a double
station with b opposite double neighbors, the only double neighbors are
those b and its 8−2b odd neighbors have the opposite sign in its coordinate.
For an odd station of signature s let k_i be its number of neighbors in the
opposite signed i-double group (the only possible sign). Every odd neighbor
is either completely opposite to s, or agrees in just one coordinate;
two matching coordinates would yield adjacent same-sign support points
in a suitable true 018 half-sum. Let L be the odd neighbor count and b_i
count those agreeing only in i. The coordinate equation for v_i gives
2b_i−L−2k_i=−4. Write t=(L−4)/2, so b_i=k_i+t, and the number completely
opposite is 4−sum k_i−2t. Since k_i<=2 and L>=0, −2<=t<=2; the verifier
safely allows t=3 as well and rejects negative or unavailable counts.

Check every actual 018 line's support degree, exterior height <=3, at most
one height-three site, and each of the 16 three-axis faces' universal
at-most-one ticket (5ac25b23). For a=1,2 it suffices to count words on the
24+12 support sites, preserving the exact inter-type directed edge balance.
In the second-moment equation sum_x c_i(x)c_j(x)+e_ij=12[i=j]n_i+2n_i n_j,
omitting the 63 zero sites only lowers the left side. The two sparse integer
certificates cover the 429 and 14 original support words. Their right sides
are −99923 and −100000; every retained column price is nonnegative and
all multipliers of upper bounds are nonnegative.

For a=0 restore all 63 zero sites. A common zero has at most one neighbor
of each signed double type, including the positive pair: if it saw both,
the true 230 D_P−v_i (ec94f9e6) would be −2 there. Enumerate independently
0 or 1 contact with each of the 8 double groups, and 0 through its size of
each of the 16 odd-sign groups. Enforce all four zero axis sums, degree at
most 14, and the same 12 true018 local row constraints as before. All
remaining neighbors are common zeros. Matching the sign sums of the first
and second group of eight odd signatures only speeds up complete enumeration.
Now use exact second moments and balance with the zero group as well. The
integer price is stored by simultaneous axis-permutation orbits; the checker
expands it to the original equalities/inequalities (including the sign
change on a reversed oriented edge equation), then evaluates all 17,745
ORIGINAL words, not a reduced list. Minimum combined price is zero and
the combined RHS is −9,999,090. No graph, rank or negative solution is
asserted merely from solver status. Run the accompanying standard-library
Python script.

Application to unrestricted-rank 018 intersections: also assume no true
016 or 020. For a fixed unordered-role statement retain the actual distinct
role-labelled lines f,q (q the orthogonal sum companion); choose signs once.
If two delta-zero D3 systems give distinct completing axes r,s for the same (f,q),
(v1,v2)=(f+q,f−q). Half-sums (r±s)/2 are nonzero differences or sums
of physical true018s from the two planes (compare (f+q+r)/2 and
(f+q±s)/2). They are neutral with sum of squared norms 36. By the physical
minimum difference of two 018s (9f9132db) each is >=16. Costs 16 and 20
are absent, so both must be 18, genuine 018, and r·s=0. The resulting
four axes would be exactly the excluded configuration. Therefore, in
the d=3 layer, each role-labelled pair (f,q) has **at most one** physical
completing r line, irrespective of whether one or both planes pay roots;
no residue-rank assumption is required. This does not bound the total
number of available choices of q for a given f.

Independent fresh standard-library replay checked the 429,14 and 17,745 original neighbor columns, all integer prices and three strict negative targets, with exit zero.

