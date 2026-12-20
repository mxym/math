# The six-prism centre: fixing only five exterior words can already exclude all completions

Zhang, Yongxian · 2026-12-20

Assume global mod-7 Seidel rank 38 and root triangle with six physical prism components. This is a **specific** marked five-word condition, not every five-word choice, every six-prism root, or an existence resolution. Number root 0,1,2, wing letters at prism i by u(i,c)=3+12⌊c/2⌋+2i+(c mod 2), 0≤i,c<6; the physical root triangle, within-wing mates and three cross-wing identity matchings are as in the [preceding 49-site example](2026-12-20-rank38-six-prism-positive-star.md). Each exterior word meets one station of each prism and has two letters in each physical wing [six-prism far word identities](../unpublished-neighbor-sieve/six-prism-far-five-rank.md).

**Only fixed data.** The centre station is s=u(0,0)=3. Fix the five exterior neighbours of s
```
002244  013425  054122  022550  034531
```
with pair edges 0–1 and 2–3, all other pairs in this marked five-set nonedges. The resulting 44-site induced graph is specified. Do not fix the missing five neighbours, their letters, their internal edges or the mate of the fifth given neighbour.

The closed triangle neighbourhood fully determines each old degree and its common-neighbour deficits. The remaining ten neighbours of s each have first letter 0. Their unique other station in s's own physical wing is one of the ten labels (i,±), i=1…5, with each label used once. In each of those five columns the six signed letters have counts 1,1,2,2,2,2. In the ten neighbours the edges are a perfect matching: the four old s-neighbours are already paired within N(s). Consequently enumerate all matchings on the ten ports extending the fixed induced edges (no two already specified non-neighbours may newly be paired). There are 15. At each missing port enumerate the entire 96-word menu (the four other columns take two Q and two R, each with an independent sign).

**Tests.** Two nonmates in N(s) share at most two old stations, two mates at most one; an assigned mate can also use up an old–new common-neighbour capacity. Never exceed any of the 30 signed-column quotas. These intermediate checks are necessary and do not require a claim of complete SRG compatibility. For row words x,y with wing colours c_i,d_i and signs s_i,t_i put E=#(c_i=d_i), D=Σs_it_i, T=Σ_{c_i=d_i}s_it_i. Let B be the actual far adjacency of the proposed row set. After eliminating the 39 old marks the two real PSD Schur forms multiplied by positive constants 60 and 40 and the first mod-7 form are respectively
```
180I-60B+25J-3D-10E-6T,
160I+40B+2J+2D-5E-10T,
3I-B+J+D+E+2T (mod 7).
```
Here D,E,T denote pair matrices. The first real expression reduces to the last after division by 60 mod 7. The 39-site real −4 span has rank 31 and the mod-7 old span is nondegenerate of rank31 modulo its known real relations, square determinant class; the entire ambient mod-7 rank is 38 and square, hence the residual is a fixed square 7-space. A residual Gram of rank >7, or of rank 7 but nonsquare, is impossible. Rank<7 is not rejected on determinant grounds. Both real tests use exact fraction-free integer calculations. See also the exact whole-39 physical-pivot check in the companion rank38 triangle star bank. The formula can be derived from the sign/colour eigenblock decomposition of the prism adjacency, or substituted directly in the two Schur complements on any rational principal basis of the 39 marks; it is not guessed from samples.

**Remaining fifty sites.** Each completed ten-word star leaves 50 exterior sites not adjacent to s. An outside word with h old neighbours in N(s) chooses precisely 2−h of the ten given star rows as further neighbours; here h=0 or 1. Enumerate all six-letter words *not* contacting s and every such subset. Reject old/new common-neighbour violations and exhausted old–old pair quotas. For a full-rank seven-dimensional residual star a candidate's inner products against any seven pivot words determine its vector. Check its inner products with all dependent star rows, and its zero norm. Two exterior sites cannot use the same full word (six common near neighbours), so ≥50 distinct surviving words are necessary. If the terminal star had smaller rank the checker would leave it open rather than imposing this unique-coordinate rule.

**Results for the fixed input.** Partial-node totals at 5,…,10 assigned rows: 15,174,1440,2451,469,4. The four full stars all have rank-seven square residual and pass both exact real Schur forms. Their counts (available distinct words, available word/edge profiles) are exactly (16,16), (17,18), (22,22), (35,35). Each is below 50; no terminal star survives. As an extra redundant check, there are respectively 384,389,347,269 missing distinct old cross-component pair requirements when comparing surviving word multiplicities with all old deficits (not only same-wing requirements). All five unspecified neighbours and their matching were free throughout. The earlier nine/ten-star capacity witness is one of these, not four automatically assumed copies.

**Replay:** Python 3.10+ and NumPy, `OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-six-prism-free-center-star.py`; the companion JSON repeats all five fixed words and induced edges, and the default call asserts the full histogram. The larger geometric search remains open.
