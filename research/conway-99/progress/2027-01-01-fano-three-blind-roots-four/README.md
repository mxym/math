# The size of a triple-blind pencil when strong contacts form a matching

Zhang, Yongxian

Consider physical Fano axes in a rank-38 Conway-99 candidate, with arbitrary
palette. If the strong graph on the selected axes is a matching, **at most
four can share three blind points**. Four can do so only if they contain
a strong pair. In particular, the first
bound applies to every triple of points throughout the
[26-axis layer](../2027-01-01-fano-four-contact-independent-26/).
No restriction on the number of external strong neighbours is needed.

Take three common blind points. They are independent. Write c for their
number of common neighbours (zero or one: two such neighbours would
themselves share the three distinct points), so by inclusion-exclusion their
open neighbourhoods cover 3*14-3*2+c=36+c stations. All those stations
are bright to every selected axis. Outside the three points and these
neighbours remain 60-c sites. Each selected axis has its entire
fourteen-site support and exactly twelve more blind points there.

Select m=4 or m=5 axes and denote their number of strong pairs by h.
The [physical intersection table](../2026-12-31-fano-venn-cubic-native/)
with [all strong pairs heavy](../2026-12-31-fano-four-no-cheap-edge/)
gives common blind counts 3,2,5 for red, blue, strong. Here blue is
impossible. On the outside, there are exactly 2h double-blind sites
and no site blind to three axes: any two occupying the same site
must be a strong pair, and the strong pairs form a matching. Therefore
there are e=60-c-12m+2h sites blind to none of the selected axes.
For a site v let s_v and w_v count its selected supports and blind flags.
The sum of s_v over the outside is 14m; and the sum of s_v w_v there is
3m(m-1)-2h, since a red axis meets the other's blind set on three sites
and a heavy one on two. Hence the e sites with w_v=0 together must carry
at least l=14m-3m(m-1)+2h support occurrences (subtracting the
double-blind contribution could only lower this difference). The
total available support-support coincidences over all sites are
C(m,2)+3h: red pairs share one support site and heavy pairs share four.

For five, e<=2h and l=10+2h. For h=0 or 1 even packing five flags at
each of the e sites is insufficient. For h=2 at most four sites must
carry at least fourteen flags, and this costs at least 18 intersections
(3,3,4,4), exceeding the sixteen available. Any larger family
would contain five. For four, e=12+2h-c and l=20+2h, so the minimum
number of support coincidences on those e sites is at least l-e=8+c.
This exceeds the budget 6+3h if h=0.

    python3 -IB verify.py
