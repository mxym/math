# The type-391 native 339 frame fails the thirty-site inventory

Zhang, Yongxian

Under the [seven-frame hypotheses](../2027-01-02-native339-seven-frames/), the B₆ cross-mask pattern

    1,6,6,6,8,6,6,6,6

is impossible. We require station rank 38, no ordinary 016, no genuine 026, 121 or 230, no original genuine 123, and no original Hoffman 22. This is a restriction on fully matched native 339 pairs under these hypotheses, not a general exclusion of native 339s. It removes entry 391 of the upstream certificate, independently of the [373](../2027-01-02-native339-first-thirty-site-obstruction/) and [380](../2027-01-02-native339-second-thirty-site-obstruction/) exclusions. Only types 378, 385, 387 and 389 can remain after the three tests. There is no claim that any extends.

Apply the [thirty-site column and interval tests](../2027-01-02-native339-first-thirty-site-obstruction/) to the full 391 domain. From the 18 core sites and the 12 unique nonopposite double contacts one obtains **4,862** distinct induced graphs. Group the first 18 neighborhood rows on the 30 sites together with the remaining role lists of those 18 vertices. There are 64 groups. In 44 groups the ten cell sizes, the first 18 residual degrees and their 153 pair targets already have an exact separating price against the exterior columns on those 18 sites (the small test in the [type-380 proof](../2027-01-02-native339-second-thirty-site-obstruction/)). This rejects 3,970 graphs. Of the remaining 892, another 825 fail the projected role test with individual optional incidences to the 12 further vertices. The last 67 each admit a single strict price in the full mask system, with bounded multiplicities and any listed triple inequalities. Thus the exclusion here needs no integral branching.

Run `python3 -IBu check.py` (Python 3.10+, standard library) with the upstream proof directories as siblings, or supply the paths to the type-373 proof and seven-frame proof respectively as arguments. The checker pins both source hashes, regenerates the actual labelled domain and checks the price attached to each graph using exact integers. The other types' prices are not inputs.
