# A four-parameter physical shell ledger for every no-Fano terminal rank-42 candidate

Zhang, Yongxian.

Scope: the same no-Fano rank42 selected palette {026,125,230}, with any permitted M=48,49,50,51 (formulas even valid in the already excluded parts). Write Y for the genuine 335 population divided by eight, not its unnormalized count; W for the raw native 123 stock, t for the ordinary phase-averaged 444 stock. Do not assume a nonnative averaged count belongs to every signed grade. The prior theorem 330f5059 gives n232+Y=313−6M.

1. Use the previously published charge-zero ordinary companion rows, replace the fixed 232/335 and fixed M by n232+Y+6M=313, and impose n00=1. Exact rational rank 46 on 50 shell coordinates; W,t,Y,M are the four independent parameters. All 50 resulting linear forms are printed by the stock script. For example
   n339=16M+3W−6Y−6t−264; n028=28M+12W−2Y+6t−1298;
   n125=(W+Y+t−1)/2; n230=(−6M+3W+Y+5t+275)/4;
   n333=M−(Y+t+95)/2; n450=30M−9W−3Y−7t+4107.
2. The 143 physical pointed rows, including every field at one actual station, are regenerated with these symbolic forms and the *same* unscaled raw charge convention. Exactly 129 independent rows give each pointed coordinate as a linear expression in 19 coordinates: [1,W,t,a_y,P_y,N_y,11 further genuine slots,Y,M]. A zero 335 inventory may retain all 335 slots, with their nonnegative total forced zero. No new station case assumptions. All three vector dependencies from the M51/Y24 theorem continue to hold componentwise, with no residual M or Y term, in particular
   18V=84S−17G444−6G335+42G333+3G232+4G450.
   The quadratic tensor identity does not require fixed shell stocks; substituting the new 50 linear masses in its trace gives the exact frame coefficient 14(W+t+M−51). The charged nine-shell Cauchy and individual-centroid techniques therefore extend to the whole terminal no-Fano palette. Nothing here presumes a contradiction in another inventory.
3. Fixed-host charge pair z≡4c mod7 still holds from native residue orthogonality. For each actual host define the nonnegative price p_C, and h,l,q, exactly as in 404b4ca3 (q counts its 8-overlap others). Taking the scalar product with that host in the vector identity gives
   p_C=80M+14338−36W−24Y−37t+84q−18(h−l).
   In particular the exact sum and nonnegativity give a universal reserve. The 339 baseline of distinct 22M station/coclique outputs, 231 triangle fields and F+E negative edges leaves R=2W−6M−6Y−6t−396−E≥0. The positive-123 incidence arguments proving L−H_marked≤3R and the individual high caps 4/6 are independent of M or these stocks, so apply here. Consequently a necessary condition is
   M(80M+14338−36W−24Y−37t)+168T+54R≥M r,
   r=(80M+14338−36W−24Y−37t) mod 6 taken in [0,6). This remains true with fractional Y,t; the residue is measured on the real progression c+6ℤ. Native028 positivity yields T≤14M−Y+3t−55+E. No assumption about nonnative signed-stock uniformity enters.
4. With D=||S||², every M yields Σa=22M, Σa²=M(M+21)+14T and D=21M−35M²/9+14T. Each raw native123 field projects onto S with value 14M/9+7δ_f. Thus all key inputs of the sharp per-site/two-field primal pricing are available in unified form.

Reproduce with the pinned rank42-one-fano-rich.tar.gz from 2b6a274d. Run the stock script (exact 50 original rows) and point script (exact 143 rows and vector dependencies). Both use SymPy only, no optimization. The nine-shell second-order *row* proof is the symbolic-weight row identity already public in [3040df54](https://github.com/mxym/math/commit/3040df545778d80852d8c776b5b5c9584549996d), unchanged; the final line independently checks its new trace polynomial. This is a new cross-inventory system, not exclusion of any other M or Y.

Independent full replay using the pinned archive returned ordinary stock rank46 on 50 shells, and `aux complete 437`, `universal RREF 129 129` and `VERIFIED all M,Y, seven-centroid relations, actual-host price and nine-shell energy` for the new 19-coordinate point chart. This is a structural ledger, not a contradiction of further M/Y classes.