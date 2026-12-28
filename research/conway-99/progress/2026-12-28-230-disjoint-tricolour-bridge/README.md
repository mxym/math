# Disjoint roots of a genuine 230: one forbidden cross table and a paired 020/022 receipt

Zhang, Yongxian

Use physical positive-pair roots (not just eligible pairs), as defined in [the global root theorem](../2026-12-26-230-roots-global/README.md). This argument applies to every rank. The elimination of the cross table {-4,1} does not require any palette absence. If genuine 026 is absent, a disjoint double root necessarily produces two **orthogonal genuine lines**, of costs 20 and 22, with specific joint tickets. It does not exclude these latter doubles or either remaining rank-38 support.

Let d_s=(3I-A)e_s. Label the disjoint roots (a,b) and (c,d), with parents f,g and h,k respectively, such that the signs on (a,b,c,d) are

    f = (+,+,-,0)   g = (+,+,0,-)
    h = (-,0,+,+)   k = (0,-,+,+).

The cited global theorem gives the physical independence of the four stations, these signs up to permutation, and cross products of the symmetric form [[t,-3-t],[-3-t,t]], with entries in [-4,4]. The same theorem gives f·g=h·k=2 and the equality (d_a+d_b)-(d_c+d_d)=f+g-h-k. Each d_s has square 23, nonedge station products are 2, and u·d_s=7u(s) for neutral fields. Thus for the cross entry t=f·h set

    W = d_a-d_c-f+h.

Its coordinate sum is zero, it is integral in the real −4 eigenspace, and its square is 42+(32-2t)-56=18-2t. Its entries on the four stations are (+,-,-,+). The complementary entry g·k gives d_b-d_d-g+k=-W. A neutral integral vector of square s<=22 here must be signed-unit: at a coordinate of magnitude >=2 translate by the station with the matching sign, giving up to negation a charge-one integral field of norm <=s+23-28<21, below the charge-one norm floor. In particular this assertion concerns true ordinary fields, not raw shell multiplicities.

**The {-4,1} table is impossible.** Choose the orientation above so that f·h=1 (relabel rows or columns if needed). Then W is a genuine 016, and f,-h,W sum to d_a-d_c. They are three distinct physical lines: the pairwise products are all −1, since f·(-h)=-1, f·W=14-16+1=-1 and (-h)·W=14-16+1=-1. The actual stations a,c are nonadjacent. This contradicts the [all-rank, all-support pure 016 tricolour prohibition](../2026-12-27-no-pure016-root-tricolour/README.md). There is no assumption about 125,228, nor about shared alternating squares.

**The remaining table without 026.** Absolute product three would yield a true 026, so choose t=-1 in the only remaining cross table {-2,-1}. The other entry f·k=-2 gives Q=d_b-d_c-f+k, of square 22 and entries (-,+,-,+), and the complementary expression is d_a-d_d-g+h=-Q. Thus W,Q are both signed-unit. Also W-Q=d_a-d_b+h-k has norm 42+28+2(-14)=42, so W·Q=(20+22-42)/2=0. On the independent four-set the two axes attain one station in *each* of their four sign cells. For W its marked opposite nonedges are ac,db, for Q they are bc,da; for each axis these are distinct tickets on the **same** underlying line, not independent lines. No injectivity or numerical stock bound follows merely from the display.

Replay the finite Gram calculation with `python3 -IB verify.py`. It uses only the Python standard library. The previously published nonedge tricolour theorem, not enumeration of the small Gram array, supplies the graph-theoretic contradiction.
