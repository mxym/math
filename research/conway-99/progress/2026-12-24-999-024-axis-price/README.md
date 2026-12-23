# Joint orientation price on a single unoriented 024 axis

In the preceding 999 model, let \(F(M)\) be the oriented score of the physical \(12\times12\) matrix \(M\) on \(S=U\setminus V,\ R=V\setminus U\). The opposite orientation of the *same* axis has score \(F(M^{\mathsf T})\). The unchanged 24-arm cover tests every matrix for which at least one of these is nonzero: choose such an orientation and normalize any of its physically admissible four-by-five holes. All other holes of that matrix and its transpose are included in the score. The genuine coclique difference Sidon theorem identifies just one old unordered pair of cocliques per unoriented axis.

The joint, not separately maximized, score is at most 48. The three rows of eight exact maxima in this 2,646,738-rooted-matrix cover are:

    24 26 24 26 24 24 26 26
    40 16 36 36 40 36 48 48
    36 32 44 44 44 32 32 36

The new checker is identical in the enumeration to the preceding one and additionally evaluates the identical scoring loop on the transpose of each completed matrix before combining the two scores. A genuine configuration is charged at **two different unoriented axes**: \(C_0-C_1\ne\pm(C_0-C_2)\), since plus would imply \(C_1=C_2\) and minus would give \(2{\bf1}_{C_0}={\bf1}_{C_1}+{\bf1}_{C_2}\), again impossible for distinct 0/1 sets. Thus
\[
 2Z\le48(N_{24}/2),\qquad
 \boxed{Z\le\min(27N_{22},12N_{24})}.
\]
Here both inventories count oriented true fields. The conclusion is a supply ceiling for the remaining 999 two-return case, not its exclusion.

Replay `node verify.js i n` and `node verify-bioriented.js i n` for each 0≤i<n, or run each without shard arguments. Both complete 24-arm checks, all 2,646,738 normalized matrices, their hole histograms and 24 exact oriented/combined price maxima were independently replayed in four fresh cloud shards per program; every shard passed.

