# Rank 40 has at most forty actual Fano lines

Zhang, Yongxian.

Write F for the total number of physical unoriented Fano lines and d_x for line incidence at x. Use the [preceding rank-40 results](../2026-12-24-rank40-fortyone/README.md): F≤41, d_x≤7, and the 40 exact seven-line terminal sheets. We exclude F=41. No prohibition of a bare six-pencil is needed.

Let H count vertices of degree seven. At each such p, the terminals incident with at least three of the seven lines have total multiplicity at least seven (the seven-row terminal certificate). Every such terminal q has d_q≤6: if it also had d_q=7, three common residues would force both plane conics equal, hence ≥6 common lines, although at p every terminal has multiplicity ≤4. Conversely, for each q the sum of common-line multiplicities over its fourteen neighbors is exactly 4d_q, since a Fano through q has four support neighbors of q. Counting the actual high-to-low incidences gives

    7H ≤ 4 Σ_{d_q≤6} d_q = 4(14F−7H).

For F=41 this implies H≤65. Also Σd_q=574. Convexity bounds Σd_q(d_q−1) by assigning 65 slots capacity seven and all others capacity six, filling larger ones first: this gives 65 sevens, 19 sixes, one five, others zero. Thus the upper bound is 65·42+19·30+5·4=3,320. This is valid even when fewer than 65 vertices actually have degree seven.

For each physical line f its other forty partners divide into counts (a,b,c) at support overlaps 1,2,4. As in the 41-bound, w=a+2b+4c=Σ_{p∈supp f}(d_p−1)≤84. The squared modulus of its phase row against the occupied zero/unit vector is P=a²+b²+c²−ab−bc−ca. For all nonnegative integers with a+b+c=40 and w≤84 one has
    
    P ≥ 49+7(81−w).
    
Eight hundred sixty-one triples before the w test suffice; the two equality triples are (16,14,10) and (17,14,9). Across all physical rows Σw=Σd_q(d_q−1)≤3,320<41·81. Consequently ΣP≥49·41+7, contradicting ||Cz||²=49·41 even before counting absent rows. Hence F≤40.

Standard-library verification of the only new finite line: `python -I check.py`.
