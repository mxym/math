# Root-free minimum-length repacking: the high short bands and a smaller marked catalogue

Zhang, Yongxian

Let a collection of M* disjoint actual 337 pairs, all with half-distance at most 19, be given. Examples are either the first optimal matching M, or the extra matching L in 18dcf27d. Keep its 2M* endpoints, discard all slot or common-root requirements on how to pair them, retain the upper distance cutoff, and minimize the sum of the half-distances. This may change the edges and their grades, not their number. The two initial matchings still give alternative applications; they are not added. The argument also applies with any smaller upper cutoff, including to a submatching.

For a fixed actual unoriented difference line orient all occurrences consistently, delta=b_i-c_i, delta²=2r. If t=37-b_i.b_j=37-c_i.c_j<r, replacing these two pairs by their horizontal sides shortens the matching, a contradiction independent of all root identities. Conversely this switch is not asserted to be allowed in the original slot matching. Thus all mutual t>=r. Also delta.(b_i-b_j)=0 by equal endpoint norms and fixed difference; b_i.c_j=37-r-t>=-4 because each true 337 has two positives and only unit entries. Hence t<=41-r. Every receipt bound below is per *whole physical unoriented direction in the entire repacked matching*, without multiplying by a root count.

## Integer prices at r=18,19

Let a,c count the positive/negative doubles in delta, at most two each; swap shores to arrange a>=c. Put d=a+c, m=r-d. Delta has m-2a positive singletons and m-2c negative singletons. For source i put h_i=2 minus its number of common positive stations (0<=h_i<=2 and h_i>=max(a,c)). On the positive singletons the physical midpoint is -1/2 except at h_i-a positive exceptions, where it is +1/2. The corresponding count on the negative singletons is h_i-c. The d double sites have midpoint zero. All 99-2r+3d outside sites have integral midpoint and total r-d-33-2h_i. These identities allow the two sources to have no common positive.

For n sources, write H=sum h_i. Put bal(k,S,j)=min sum_(x=1)^k(v_x-j)^2 over integer v with sum S, by distributing S between floor(S/k) and ceil(S/k). The sum of the n midpoints has squared norm at least
    bal(m-2a,H-an,n/2)+bal(m-2c,H-cn,n/2)+bal(99-2r+3d,(r-d-33)n-2H,0).
On the other hand each midpoint has squared norm 37-r/2, with pairwise squared differences 2t>=2r. The upper bound is n²(37-3r/2)+rn. In double-split order (00,10,11,20,21,22), testing respectively one more than each listed cap gives the following positive excess at every integer H in range:
    r18: caps 14,11,10,10,9,7; excesses 18,2,8,20,6,6.
    r19: caps 5,4,4,4,4,4; excesses 4,2,6,6,10,14.
Any larger set contains a subset of the tested size. The computation below uses four times squared norms so that every operation is integral.
```python
def bal4(k,S,n):
    if not k:
        assert S==0
        return 0
    j,v=divmod(S,k)
    return (k-v)*(2*j-n)**2+v*(2*j+2-n)**2
def excess(r,a,c,n):
    m=r-a-c
    def test(H):
        return (bal4(m-2*a,H-a*n,n)+bal4(m-2*c,H-c*n,n)
              + bal4(99-2*r+3*(a+c),(r-a-c-33)*n-2*H,0)
              - (148-6*r)*n*n-4*r*n)
    return min(map(test,range(n*max(a,c),2*n+1)))
splits=[(0,0),(1,0),(1,1),(2,0),(2,1),(2,2)]
for r,caps,gaps in [(18,[14,11,10,10,9,7],[18,2,8,20,6,6]),
                    (19,[5,4,4,4,4,4],[4,2,6,6,10,14])]:
    assert [excess(r,a,c,v+1) for (a,c),v in zip(splits,caps)]==[4*x for x in gaps]
```

## A site projection for r=17

Put z_i=(b_i+c_i)/2+1/3. The constant denotes one third of the all-one vector. These neutral vectors belong to the -4 eigenspace and are orthogonal to delta, so have an ambient space of dimension 43, squared radius R=26-r/2, mutual inner products x=R-t. Let s=|delta|, D the set of double stations, and U=s-1_D the indicator of the full support. Write E for the undirected same-sign internal edge weight with weights s, and F=sum_(x in D) sum_(y~x, same sign) s_y. Then F<=E by inspecting each edge, including double-double edges counted four on both sides. Since A delta=-4delta, s^T A s=8r+4E and 1_D^T A s=8d+2F. Thus, for the full neutral eigenspace projector P=(3I-A+J/9)/7,
    ||PU||²=[(2r-3d)²/9-2r+7d-2e(D)-4(E-F)]/7 <= V_d,
where V_d=[(2r-3d)²/9-2r+7d]/7. The support coordinate pattern shows z_i.U=2h_i-r/3<=4-r/3. Accordingly at r=17 the sum of the linear kernel entries is at least n²(17/3-4)²/V_d, by Cauchy (using PU, not presuming it perpendicular to delta). The quadratric harmonic kernel x²-R²/43 is positive semidefinite in dimension at most 43. Since t is between 17 and 24, use f(x)=(x-R+17)(x-R+24), with f(R)=408, linear coefficient 41-2R=6 and nonpositive off the diagonal. This gives
    n <= 408 / [R²/43-(24-R)(R-17)+6*(17/3-4)²/V_d].
The five floors for d=0..4 are 79,76,72,68,64. The integer balance above improves d=4 further to 35 (n=36, gap 24). It also gives 72 for the split (2,1), which is superseded by 68. This bound refines the bare spherical 105 and holds even if the original common positive roots no longer occur in the repacked matching.

## Same-sign doubles must come from two smaller-charge positive roots

Suppose the oriented delta has two +2 sites P={x,y}. These are exactly the two positives of b and so are nonadjacent. Let F=D_P-delta, charge two. Since d_x²=23, d_x.d_y=2 for a nonedge, and d_z.delta=7 delta(z), F²=2r-6. At x,y the value of F is +1. Thus F²>=26 (absolute sum >=22+4), r>=16. Once an allowable F and the unordered marked pair of distinct positive roots P are specified the oriented delta is uniquely recovered. For an unoriented line with doubles on both shores choose one of its signs consistently; this is an upper count, not an extra factor two.

For r=16,17,18 the rooted field F is necessarily unit and has respectively 2,3,4 positives. Indeed for norm at most 32 a positive of height >=2 would on subtracting its station give charge one of cost at most 19. A negative <=-3, when shifted upward by its station, falls below charge-three floor 33. A -2 at cost <=30, shifted up, gives charge-three cost <=33 with a positive at that same station, impossible. Hence the numbers of distinct available unoriented lines of these same-sign-double types are at most G226, 3G228, 6G230 respectively (actual fields with fixed positive charge). For r=19 a nonunit F can have only one negative double: adding that station gives cost 35 charge three with a positive there, and norm35 plus that positive forces all other sites 0 or -1. Any other old -2 could not rise at another station. In this case F has four positives and is recovered uniquely from the resulting true 335 and its sole positive site. The unit F case has five positives. Hence at r=19 at most 10G232+6G335 such unoriented directions occur. Roots x,y must additionally be nonadjacent in all these prices. The prices count candidate directions, not 337 pairs themselves, and are alternatives to raw-shell counts. The remaining no-double and one-double supplies are not closed.

For d=4,r=16 both signs give such true 226 fields F,F' with their respective two positive pairs P,Q. F'=D_Q+delta is nonpositive on P, so each vertex of P sees both Q. These four roots therefore induce K2,2, with F'=0 on P and F=0 on Q. At the unique common neighbor of each adjacent P,Q pair both F,F' are -1: there are no other core neighbors there by the codegree-two condition for opposite roots, and F+F'=D_P+D_Q has value -2. This square condition is necessary, not an exclusion.
## Single double, and opposite adjacent doubles: a genuinely rooted correction

Consider either exactly one double, or exactly two opposite adjacent doubles, orienting one positive double at x. In the former case this orientation is unique; in the latter use both orientations when counting flags. Write f=d_x-delta. It has charge one, cost 2r-5, and f(x)=1. Off N[x] it is unit-valued. At a neighbor its value is -1-delta(v), so it has no positive double. Its negative doubles are precisely the sites v~x where delta(v)=+1. The degree of x in the positive shore of f is zero in the single-double case and exactly one in the adjacent-double case (the other double is its unique positive neighbor). Each datum (f,x) recovers delta and its orientation. In particular no demand is being claimed merely from existence of a marked field.

If v is a negative double of f, H=f+d_v has charge two, cost 2r-6 and is positive at v, with H(x)=0. For r<=15 this is impossible: charge two costs at least 22, cost 22 cannot have a positive, and the cost-24 positive case is excluded by the unconditional 224 proof in research/conway-99/unpublished-neighbor-sieve/affine-witness.md (also cited in 36d2017e). Thus at r=13,14,15, f is respectively a true 121,123,125; lower r cannot have any double by the charge-one floor. Single-double directions cost one isolated-positive flag. Opposite-adjacent-double directions cost *two* degree-one-positive flags, one in each orientation, with the same aggregate pool. At r=13 its actual 121 has exactly three isolated positives and two leaves, while opposite nonadjacent doubles would give the nonzero neutral norm 12 after the two station shifts. Thus there are at most 4G121 unoriented nonunit actual lines at r=13, independently of all shell absences.

For r=16 through 19, f has at most one negative double. If v,w were distinct such doubles, H=f+d_v would have H(w)=-3 if w~v, impossible at norm<=32. Otherwise H(w)=-2 and H(v)=1. For cost<=30 the negative double is already impossible by the previous argument; at cost 32, H+d_w is a charge-three cost-35 field with two positive sites w,v (they are nonadjacent), also impossible. Thus v is unique. In this case the actual marked pair (H; v positive, x an adjacent zero) recovers f=H-d_v and delta. For charge-two unit H each positive v has at most six zero neighbors, since its negative neighbors number eight plus its positive-neighbor count. Thus the total number of oriented corrections is at most 6(r-14)G_{2,2r-6} for r=16..18. At r=19 a unit H contributes at most 30G232. For nonunit H all four positive sites see its sole negative double (the shift to true 335 has only its pivot positive), and a positive site has at most seven zero neighbors from the same degree equation with one double. The unique true 335 pivot recovers H, so this part contributes at most 28G335. In addition to these corrections the true f flags are counted as before: if I and J count isolated and degree-one positive vertices over all actual unit f of cost 2r-5, then D_single+2 D_adjacent_opposite <= I+J+the correction. This is not a bound for nonadjacent opposite doubles, which instead give a lower neutral direction after the two station shifts, nor is it a bound for arbitrary raw charge-one fields without the displayed marks.

Independent arithmetic check: all twelve integer balance gap entries were reproduced by a separate integer implementation; the r=17 projection floors were independently recomputed as 79,76,72,68,64 and the d=4 integer gap at n=36 as 24. These are matching-size/direction bounds after repacking, not a new slot-matching lower bound or a graph exclusion.
