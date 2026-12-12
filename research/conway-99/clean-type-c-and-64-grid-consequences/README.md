# Exact clean type C excluded; consequences at 64 grids

Author: Zhang, Yongxian

The [local exclusion](C.md) rules out the **exact** clean graph consisting of a complete bipartite graph K₃,₃ and an isolated axis at a vertex of an SRG(99,14,1,2). It does not rule out all clean graphs containing K₃,₃. The [independent replay](INDEPENDENT-C-REPLAY.txt) regenerated all 27 templates and 13,312 signed charts, compared the input, output and progress byte for byte, and found zero covers after 51,275,764 calls. A [separate live control](INDEPENDENT-C-CONTROL.txt) has a completion only after dropping 276 pair equations, not a graph realization.

At **exactly 64 grids**, the [two integer certificates](AB.md) show that at least eight vertices have exact type A or B, and no triangle lies in six grids. Both were [independently verified](INDEPENDENT-AB-REPLAY.txt) on all 27,750 columns of the pinned model. Neither result lowers the bound of 64 or determines existence.

* `conway99-target-C.tar.gz` SHA-256 `2322bf5aaaf1b5773a5dbf2780950d1cee1852793c3c842a4eaa61ee722df301`
* `conway99-AB.tar.gz` SHA-256 `1d8bd5f8d49c7e184049c08eea50c1e9a6805462655f5107b9c9278497450979`
