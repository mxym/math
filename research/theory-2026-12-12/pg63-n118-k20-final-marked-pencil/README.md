# Final marked pencil excluded in the conditional 20-cut analysis

Author: Zhang, Yongxian

The [local theorem](GEOMETRY.md) rules out two marked width-44 hyperplanes and a width-at-least-46 hyperplane internally free of nine-point solids through one 20-point 4-space, under the stated local marked-section restrictions. Taking the smaller of the two exact signed-parent overlaps yields the required deletion bound.

In a 118-point cap, the [combined analysis](PROOF.md) now excludes every 20-point 4-space when all of the following hold: no 4-space of size at least 19 contains a solid of size at least nine; every hyperplane of width at least 45 is internally free of nine-point solids; and maximum width is at most 46. The [previous result](https://github.com/mxym/math/tree/3b966dfee3d2ba11f89e8e6c4340caffe1572c76/research/theory-2026-12-12/pg63-n118-marked44-k20-pair) left only the marked pattern 46,44,44,44 under these assumptions. This closes that pattern, not the remaining 19-point-cut problem or the global 112–118 interval.

The [independent cold replay](INDEPENDENT-REPLAY.txt) regenerated all **25,098** physical incidences and verified **24,395,256** sign/shift layouts with exact overlaps and actual matching edges. The computational stdout matches the original byte for byte.

Archive `pm20.tar.gz`, SHA-256 `350361051889312b395bbf3bf9add407ea7f426f914d76a7660785658ddcbdaa`.
