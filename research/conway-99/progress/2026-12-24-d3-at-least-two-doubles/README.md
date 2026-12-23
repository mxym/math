# Every physical three-axis D3 has at least two doubled sites on every axis

No rank condition, missing field type, or root is assumed. Let v_1,v_2,v_3
be mutually orthogonal neutral integral fields of square 36 whose six
pairwise half-sum/difference lines are all actual signed-unit norm-18
fields. Let U be their common odd support. Their coordinates on U are ±1;
off U the only nonzeros are ±2 with at most one active axis (otherwise one
half-sum exceeds magnitude one). Hence every axis has the same number d of
doubles and |U|=36−4d. Different axes' double sets are anticomplete,
since otherwise a half-sum with appropriate signs has adjacent same-sign
support points. Similarly an odd site cannot meet a same-sign double in
one of its coordinates, and adjacent odd sites cannot agree in two signs.
These statements hold for the actual 018 fields at every rank.

For d=0 let t be the number of +++ odd sites. Zero sums and orthogonality
give nine ++ contacts for each pair of axes and eighteen + on each axis.
Each individual signature with 0,1,2,3 positive signs has population
9−t,t,9−t,t respectively. Reversing one axis exchanges t and 9−t, so
t=0,...,4 exhaust the cases. The other 63 sites are common zeros.
For d=1 orient the three doubles positive, one per axis: there are 32 odd
sites, 3 pairwise nonadjacent single doubled stations, and 64 common zeros.
There are 15 odd plus signs per axis and seven ++ per pair. The counts
per odd signature at the four levels are 8−t,1+t,7−t,t, with t=0,...,7.

Use eight odd-sign groups, six signed double groups (including empty groups)
and the common-zero class. The checker generates the entire possible vector
of neighbor counts at each station. On any double (only in d=1) there are
no double neighbors; the eigenspace equation forces exactly eight odd
neighbors, all of opposite sign on that axis. Other rows allow every double
contact compatible with its class size and, for an odd site, its sign.
For odd contacts use all nonnegative integer counts through the group sizes,
then impose the exact three axis sums −4v_i and the above same-sign edge
restrictions. All remaining neighbors are in the common-zero class; total
degree must be 14 and no site can see itself. For each of six ordinary
018s its support vertices have four opposite and no equal-sign neighbors.
Off its support the two sign counts agree and are at most three by the
ordinary 018 height bound. No additional presence or absence of a marked
family is used. In particular the general code's conditional 230 filter
runs only for a group of two positive doubles, which never occurs here.

For a vertex word c let c_j be its neighbor count in group j. Sum vertex
counts to the stated group sizes n_i, balance the two directions of every
group-to-group edge, and impose sum_x c_i(x)c_j(x)+sum_{x in i}c_j(x)
=12[i=j]n_i+2n_i n_j, the projection of A²+A=12I+2J on these indicators
(the verifier only needs i,j<14). The standard-library script shows a
nonnegative combined price on every original word and negative combined
right side. It asserts zero multipliers on ALL triangle/root/high-count
rows: only type counts and the genuine first and second neighbor moments
are used in the price, besides admissibility of local words.
For d=0 the five numbers of words are 4,51,111,132,136; for d=1 they are
134,372,462,476,474,435,268,40. Thus d>=2, strengthening the earlier
root-dependent d>=1. Combined with ec94f9e6 gives 2<=d<=4 at all ranks
and without any missing-field assumptions; for a joint-root intersection
without 022 the d=4 branch was separately closed (7ae5a5ac/50b0afd6).


Independent fresh Python replay reproduced all thirteen column counts and strict integer prices; all root-existence and height-total multipliers are zero.

