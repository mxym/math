# A new complete A2 exclusion: marked class 1

Research: Zhang, Yongxian.

Use the complete marked 21-site atlas and shared-double-cover construction from the earlier A2 notes. Generate the pool and the ordered list of covers exactly as before. Class 1 has 225 retained shared-double covers; the wide-domain Farkas certificate file covers 223, leaving exactly identifiers 10 and 95. Run, in the directory containing the previous wide verifier and generators, the following (the previous commands for double14_A2cover and double14_A2Dwide are unchanged):

    python3 double14_A2wide_verify.py 1
    python3 double14_A2joint_tree_verify.py

The initial line is 1 (225, 223, 1). The joint verifier checks both exact residual cases against the identical generated binary pool:
    1 10 edge (1, 2, 6, 36)
    1 95 word (4, 15, 1, 383)

The four numbers are internal branching nodes, integer-dual leaves, minimum integer violating gap, sum of those gaps. The binary input is rebuilt, not trusted as an existence certificate.

For cover 10 choose the one unresolved edge (25,27), sites numbered from zero. Its presence and absence exhaust the graph alternatives. Treat the other D–D edges as unknown 0–1 with the same relaxed product constraints as in the earlier proof. In either branch, allow moment inequalities saying a fixed triple of sites has at most one common neighbor (else two sites already have three common neighbors). The two signed integer duals refute both expanded outer-incidence moment systems.

For cover 95, at each internal node choose a pair a,b whose mutual adjacency and incidences with every site currently present are completely fixed (original 21 sites or previously specified outer anchors). Its unfilled common-neighbor quota 2−A_ab−|N_old(a)∩N_old(b)| is positive. Therefore at least one as-yet-unselected site sees both. Branch on **every** admissible old contact word containing a,b: its entire old adjacency becomes specified, including the contacts to the D sites. Overlapping branches are allowed. To update the remaining words, keep a copy not meeting the new site if its intersection with the chosen word has at most two entries, and one meeting it if the intersection has at most one; afterward apply only exact necessary old physical quota ceilings. Unknown D–D edges remain unknown. The verifier regenerates every child word without solver choices or node limits and asserts equality with the provided certificate-path set. Four such full branch nodes yield 15 terminal integer duals of positive gap. Thus neither this cover nor 10 extends, and the two completions plus the disjoint 223 initial receipts close the whole marked class. This excludes that A2 support type in the fixed rank hypothesis, not the existence of all A2 pairs.

Files added beside the earlier receipt/verifiers: double14-A2Dwide-1.jsonl, double14-A2triple-1-10.json, double14-A2anchor-wide-1-95.json, double14_A2joint_tree_verify.py.
