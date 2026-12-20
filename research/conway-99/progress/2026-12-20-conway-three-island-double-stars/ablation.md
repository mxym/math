# Which part removes rows?
The full test uses a true matching on all fourteen neighbors. In these inputs, switching off **only** the terminal matching check rejects exactly the same 729 prechart keys. The reported 39 additional rows beyond the hand bound and previous results are consequently explained by the single-neighbor contact enumeration/capacity test already; there is zero chart-level marginal improvement from the final matching test in this run. The first failing D site can differ. Do not compare the complete raw lines blindly.

    sed 's/if(dep==nS)return finish()/if(dep==nS)return true/' d_island_fullstar.cpp > nocap.cpp
    g++ -O3 -std=c++17 nocap.cpp -o nocap
    ./nocap < double14-A2uni28.tsv > nocap.log
    python3 -c "import sys; f=lambda n:{tuple(l.split()[1:-1]) for l in open(n) if l.startswith('NO ')}; a,b=map(f,sys.argv[1:]); print(len(a),len(b),len(a-b),len(b-a)); assert a==b and len(a)==729" dstar-all.log nocap.log

Measured output: 729 729 0 0. The ablation explores 449352 triple search nodes; no matching DFS calls.
