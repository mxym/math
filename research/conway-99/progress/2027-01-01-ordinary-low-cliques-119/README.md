# The saturated thirteen-tip star has at least 119 full-pair coincidences

Zhang, Yongxian

In a hypothetical rank-38 SRG(99,14,1,2), take an ordinary 016 star with k=13 active tips, m=23 lines and s=38 different full pairs. Then its cost P, the sum of binomial(load,2) over the full pairs, satisfies **P≥119**. This is local and independent of palette. It rules out the previous equality at 118, not the entire signature.

Use the [full-partner bounds](../2027-01-01-ordinary-heavy-partners-60-641/). Each line selects four mutually nonmate tips, five pairs full and one private, and no triple repeats. Let H be the graph of full pairs on the thirteen tips. There are twelve paired tips and one tip whose mate is inactive, called the lone tip. Write a for block count at a tip, r for the number of those blocks on which it belongs to the private pair, and c for degree in H. Its r private partners are distinct and not in its H-neighbourhood.

## The only low-cost populations

The preceding result gives P≥118. Suppose P=118. The 38 positive loads n sum to 115. Hence

    Σ (n−3)(n−4)/2 = 118 − 3·115 + 6·38 = 1.

There must be one edge of load two, two edges of load four and 35 edges of load three. A load five would already bring the sum to at least 116 since all other loads would be at least three. Let h,l count incident load-four and load-two edges respectively. Put L(t)=binom(t,2)−max(0,t−6). At each tip

    3a−r = 3c+h−l,    3a ≤ L(c+r),    3a−2r ≤ L(c).

The last two inequalities count distinct pairs of other tips in the blocks, first on all partners, then on just full partners. For an incident full edge of load n, at least max(0,2n−c+1) of its blocks use the tip privately. Indeed the 2n other tips are all distinct; apart from the private uses they must be among the c−1 remaining full partners. Each demand is at most min(n,r), and the sum is at most 2r.

Let p=1 for paired tips and 0 for the lone tip. Use c+r≤12−p and 1≤a≤23, strengthening to a≥11 at the lone tip by the saturated transfer argument in the preceding proof. The short integer loop in verify.py compares 3a+r to

    24 + 9(1−p) + 2(h−l).

The only negative difference is −3, at the lone tip with (h,l)=(2,0) and (a,r,c)=(11,1,10). The baselines sum to 12·24+33+2(4−2)=325; the actual sum is 3·92+46=322. Consequently this exceptional row occurs, and all paired tips meet the baseline exactly. The two load-four edges now both meet the lone tip, so h≤1 elsewhere. The paired equality rows are

    (h,l)       possible (a,r,c)
    (1,0)       (8,2,7)
    (0,1)       (6,4,5), (7,1,7)
    (0,0)       (6,6,4), (7,3,6), (8,0,8)
    (1,1)       none.

Call the tips of degree four low and those of degree at least seven high. Let q count the degree-seven endpoints of the load-two edge, and w the degree-eight tips. Since the block counts sum to 92, there are

    3+q+w low tips,     5−q−2w degree-six tips,    3+q+w high tips.

In particular w≤2.

## Low tips force cliques

Every low tip u is private in all six of its blocks. The two nonprivate tips of each such block are two of its four full partners. No such pair repeats, by triple uniqueness. All six pairs are used, and each is full, so the four partners form a clique in H.

Each edge from u to one of these partners v occurs three times. In all three blocks v is nonprivate, so all six distinct further tips are full partners of v. This implies c_v≥7. If c_v=7 those six exhaust its other full neighbours, and none can be the physical mate of u, since it occurred in a block with u.

A high tip v with any low neighbour must have at least three high neighbours from the associated clique. If c_v=7, it has at most **three** low neighbours. Otherwise it has four lows and exactly three highs, and those three highs form a clique. No two of the seven full partners can be mates: a pair involving a low was just ruled out, and the three highs are mutually full. But the seven would have to occupy just six mate groups outside v's own.

A degree-eight tip has at most **four** low neighbours. With five it has exactly three high neighbours. Each of the five lows then has the same four high neighbours, namely v and those three. At least one of the four has degree seven, since outside degree seven there are just the lone tip and w≤2 degree-eight tips among the highs. This contradicts the preceding bound of three.

Write b=3+q+w. The b lows require 4b full incidences at high tips. The lone tip can absorb at most b, the 2+q degree-seven tips at most three each, and the w degree-eight tips at most four each. This gives

    4b ≤ b + 3(2+q) + 4w,     hence w≥3,

a contradiction. Thus P≥119.

**Reproduction.** Run `python3 -IB verify.py` using the standard library. In addition to the tip arithmetic the program tests the eight population splits by directly enumerating multisets of the four high neighbours of each low tip. At a high vertex it checks the required full neighbours and, in degree seven, whether a possible mate pair remains when all seven partners are specified. This second check does not use the final bound on degree-eight tips.
