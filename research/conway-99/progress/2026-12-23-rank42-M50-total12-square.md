# Rank42 terminal no-Fano M50 compartment: actual335 inventory 12

Zhang, Yongxian.

On the same specified {026−,125+,230+} no-Fano terminal palette, the signed census d1fa26cc leaves t=1/2,3/2,5/2,7/2 for M50 with 12 actual 335s (respectively odd, even, odd, even W). The shared six-shell square price construction and pinned input graphs are exactly those of `2026-12-23-rank42-joint-square-M50-10-20.md`. The four full domains have 1969,1881,1776,1682 W/E groups, totaling 7308. Every allowed integer T is strictly excluded. The independent fresh cloud replay passed all four phases with zero failures. This is not an exclusion of the whole rank42 or M50.

Reproduce by concatenating the three price chunks with no inserted linebreaks to verify.prices, beside verify.py, and using the usual four prior script paths:

`python verify.py <Y8>/verify.py <Y16-t0>/verify.py <Y16-t2>/verify.py <M50-Y36-32>/verify.py 50 12`

Optional phase indices0..3 provide disjoint exact replays. Python standard library; no numerical solver or rounded certificate. The code is identical to the joint checker, only the fixed domain prices are re-specialized.
