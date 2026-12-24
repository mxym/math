# Eight distinguished fully remote vertices at two eligible Fanos

Zhang, Yongxian

## The eight path witnesses are eight distinct vertices

This strengthens the [corner-orientation lemma](https://github.com/mxym/math/commit/b0f7c190a4dfd24f8d3f1cc3a9e84ad7de2eeaf8), which only needed distinctness separately at each corner. In fact in every two-Fano configuration **eight of the nineteen completely remote vertices** are distinguished by the eight off-diagonal pairs. No occupancy assumption is needed.

In the same canonical core numbering the eight pairs are
$
(10,22),(12,20);\quad(10,16),(11,15);\quad(5,21),(6,20);\quad(5,17),(7,15).
$
Every pair has its uniquely forced additional remote common neighbor. If two such witnesses coincided, that vertex would be a common neighbor for every pair of different signed labels in the union of the two lists. But in **each of the 28 unordered choices of two lists** at least one such label pair $u,v$ has zero remaining capacity: $2-A_{uv}-|N_{24}(u)\cap N_{24}(v)|=0$. This proves distinctness directly, without counting possible global graphs.

For reproducibility the four signed shore choices of a fully remote vertex start with $5^4=625$ exclusive traces. The 24-site common-neighbor upper bounds reduce these to 298 necessary traces. Each of the eight pairs belongs to exactly eight such traces, and the eight classes are disjoint. The other 11 fully remote vertices must take traces outside the 64 selected possibilities. The check is on the small signed core only and uses no graph isomorphism software.
