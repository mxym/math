# Thirteen active tips cannot have two mate pairs of combined load nineteen

Zhang, Yongxian

At station rank 38 in a putative SRG(99,14,1,2), take a vertex and all ordinary 016 lines through it. A tip is active when one of these lines uses the edge to it; its load is the number of such lines. **If at most thirteen tips are active, at most one pair of active mates can have total load at least nineteen.** This includes asymmetric pairs and uses no palette restrictions. It does not concern fourteen active tips.

## Four distinguished tips

By the [total-load bound](../2027-01-01-ordinary-mate-nineteen/) the only case left for two such pairs has k=13 active tips, m=22 lines and s=40 distinct full pairs. Indeed at k=12 the five or more mate pairs and 22 private pairs would leave at most 66−5−22=39 full edges, and k≤11 cannot support 22 lines. The two mate pairs XY, UV each have total load exactly nineteen; there are sixteen blocks meeting both, four on each crossing XU, XV, YU, YV. Every block meets at least one pair. Indeed the overlap is at least 38−22 and each crossing has capacity four. Write X,U for the higher-load members. Call these four distinguished tips the principals and the other nine the pool.

Write t for the active tip mated to the unique inactive one. Since s+2m=84 all remote positive labels are occupied. By [height flow](../2027-01-01-ordinary-height-flow/), twelve transfers go to the inactive tip. Thus t has load at least 22+12−24=10 by the [triangle inequality](../2027-01-01-ordinary-triangle-price-59-630/). It can occur in at most one block per crossing, by triple uniqueness, and in at most the six remaining blocks. Thus t occurs exactly once on each crossing and in all six single-principal blocks.

Each of the twelve paired active tips has at least one private partner. Indeed its label together with the inactive tip must be a positive extra. The active supplier of such an extra must be an endpoint of its block's private pair, as in the [private-slot count](../2027-01-01-ordinary-eleven-four-cap-eighteen/). Equivalently, a tip not on the private pair already sees the root and the three full positives of its block, leaving no room for an extra positive in that block.

For a principal of load a, full degree c and private degree r, the crossing argument in the total-load bound gives 2c+r≥20. Since c+r≤11 and r≥1 we have c=9,r=2 or c=10,r=1. If a≥11 then even allowing its mate full degree nine one needs at least c+9+2a+r≥42 full pairs. Thus X,U have load ten and Y,V load nine. Moreover c+r=11 and the full degree of the mate of a load-ten tip is at most 40−11−20=9. Hence Y,V each have two private partners. Every full edge avoiding X,Y occurs in an X-block: the number used there is 20+r=40−c−9, exactly the number available. Likewise every full edge avoiding U,V occurs in a U-block.

All four principals are full to t since each occurs with it on both crossings involving that principal. The pool full graph has exactly the sum of the four private degrees as its edge count: the sum of the full degrees of the principals is 44 minus this sum, and counts four crossing edges twice.

## Two reconstructions of the same pool graph

Identify t with 8 and the other pool tips with 0,…,7. Ignore their remaining mate restrictions. This enlarges the domain. For each crossing, its four blocks are a matching of eight of the nine pool tips, because no triple repeats. List the omitted tips for the four crossings in order of first appearance, a valid quotient since all eight tips other than t have been left interchangeable. A private partner of a principal must be omitted on at least one of its two crossings, else their pair occurs twice. Choose all permitted private sets from these omissions. All other pool tips are full to that principal.

On a crossing each block now has either one private principal incidence, making the pool edge full, or none, making it private. Two private incidences are impossible. For the first crossing XU only, matchings differing by permutations of pool tips absent from the omission list are identified. Sorting the pair types, keeping t and every named omission separate, is a complete key since the matching uses any tip at most once.

For X and U independently append the other crossing and both single-principal blocks. Each single block uses t and an unordered pair from 0,…,7. Avoid repeating any triple containing the principal. In particular the two new pairs are disjoint and avoid both earlier partners of t. A private partner omitted twice has to occur exactly once here; one already used cannot recur. Assign exactly one private edge per block. Independently on the two sides this determines the **entire** pool full graph by the equality above. Index both tables by this graph and join only equal keys of the required size. Reject private-edge repetitions outside the shared XU crossing and repeated triples involving t. The compressed records retain the private pool edges, the pairs used with t, and the other crossing data needed for completion.

Finally try every YV matching and the remaining single blocks at Y,V, enforcing the same constraints. Full pool edges must belong to the determined graph; private ones must be outside and unrepeated. There are no completions, even with the eight-tip mate restrictions dropped.

    omissions with private sets      43
    first crossing choices           170
    joined records                 2,048
    completed records                 0

Run `python3 -IB verify.py` (standard library only). The two tables and their join are rebuilt from scratch. As an independent check, a nested C++ search constructing the first side before the second, allowing repeated names of some omission choices, also gave 2,048 compatible records and no completions before testing the remaining mates.
