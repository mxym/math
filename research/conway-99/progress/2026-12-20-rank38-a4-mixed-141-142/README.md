# Two more complete A4 mixed-loss directions

Research: Zhang, Yongxian.

The prior cumulative tally after B13/f575 and B27/f478 is 140/612 mixed normalized directions excluded, with 5,536 labelled directions still open. These two additional B27 directions are distinct, of orbit weights 2 (f1248) and 16 (f612). The new tally is 142/612 excluded; 470 normalized orbits, 5,518 labelled directions remain. The pure branch and the six other 24-component types have separate proofs. No existence or nonexistence statement for the whole graph follows.

The only inputs are the labelled W and the harmonic basis in weak4_27.in, plus the exhibited integral lifts in weighted-z.json. mixedGram.py enumerates candidate six-contact words, performs exact mod-7 elimination, and outputs the current and old Schur data. fields.py recreates the integral minus-four field from a zero-sum source supported on the 36 near sites, checks divisibility by seven on its old image and on every possible far contact word, and verifies the squared norm remaining on the 60 far vertices is 10 or 12. The restriction of the field to the three root vertices need NOT be zero; they do not touch a far vertex. Each case has |h|≤1 at every candidate far vertex and zero far sum, hence five or six vertices of each sign.

* f1248: 7,920 possible physical contact words; 658 individually admissible positive words after applying the degree bounds. Among 147,244 first-shore pairs admissible before the new two-word cut, 42,324 have both choices excluded, 103,564 retain only the nonedge, 0 only the edge, and 1,356 both. The exact test and 50,424 negative integer witnesses are included. The source stage uses the both-states-excluded pairs as bans; the join need not force the single remaining edge state, so this is a relaxation. It generated 7,160,648 unordered candidate positive sets, tested every one, and 7,158,248 passed preliminary opposite-load caps. There were 1,129,832 first-shore graphs entering the opposite-shore search, zero complete assignments satisfying its necessary current and degree checks and zero physical survivors. A separately coded exhaustive loop over all allowable first-shore edge subsets on the first 10,000 source sets gave exactly the same 1,413 first-shore graphs and zero full assignments. The independent edge-loop control is a sample, not a second full solve; the full 50,424 cut witnesses were individually checked by an independent verifier.
* f612: 8,017 physical words. No pair cut or prefiltered pattern bank: the unchanged six-per-sign code scans every retained positive support. Generated and consumed 42,001,780 supports, 41,998,846 passing initial load caps, 817,874 first-shore graphs entering the opposite shore, zero complete assignments and physical survivors. This does not depend on the new f1248 two-word cut.

By rank 30 of the old principal block and the full four-dimensional transmitted current in the single-loss branch, rank 38 requires that the residual Schur form vanish on the kernel of the selected currents. The five-site implementation computes the actual current rank of each first shore (not an assumed rank of four). It enumerates all edges on that basis, enumerates nonbasis-to-basis edge masks satisfying their self relations, then computes every remaining edge from the two current relations. Each approved labelled graph is rechecked by kernel elimination. The six-site route enumerates the actual edges directly. In either route, the other shore is expanded at a station still owed contact slots, choosing the least-slack station; ordering possibilities within this station avoids duplicates but does not omit the true choice. The terminal positions enforce integer signed-degree constraints and the known common-neighbor bounds. Extra conditions omitted from these necessary tests could only remove more assignments.

## Reproduction

Requires Python with NumPy, a C++17 compiler, and (for the pipe failure check) Bash. From this directory:

    set -eu -o pipefail
    export OPENBLAS_NUM_THREADS=1
    g++ -O3 -std=c++17 pair_floor.cpp -o pair_floor
    g++ -O3 -std=c++17 pair_sources.cpp -o pair_sources
    g++ -O3 -std=c++17 -DSIDE=5 join_five.cpp -o join5
    g++ -O3 -std=c++17 -DSIDE=5 brute_first.cpp -o brute5
    g++ -O3 -std=c++17 msparseShore.cpp -o shore6
    g++ -O3 -std=c++17 mixedBroad6.cpp -o join6
    for f in 1248 612; do p=27-$f; python3 mixedGram.py 27 "$f" "mixed$p.in"; python3 fields.py 27 "$f"; done
    p=27-1248
    ./pair_floor "msf$p.in" 5 1 cert > rebuilt.tsv
    gzip -cd cuts1248.tsv.gz | cmp - rebuilt.tsv
    python3 verify_cuts.py "msf$p.in" cuts1248.tsv.gz
    ./pair_sources "msf$p.in" 1 5 0 rebuilt.tsv | ./join5 "mixed$p.in" "msf$p.in" - 1
    p=27-612
    ./shore6 "msf$p.in" 1 6 0 | ./join6 "mixed$p.in" "msf$p.in" - 1

No index ranges or timeouts are passed to either join. The source program's generic “budget=10000” is an inert bound here: its running cost is at most all 54 internal wing edges plus 6 sites per selected word (≤90), so it cannot stop a case. The f612 join's default upper index 2,147,483,647 exceeds the complete source count; f1248 defaults to the signed 64-bit maximum. The printed read counts match the full generators. The first failed attempt to store both entire five-sets in memory did not complete and is not part of the proof.

For the check only (the truncated file is not a whole proof), take exactly the first 10,000 rows of the f1248 pair_sources output and run join5 and brute5 on that same file in place of stdin. See receipts.txt for exact counters.
