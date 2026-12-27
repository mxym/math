# All-rank price of every type-three Fano translation, with a literal 339 inventory

Zhang, Yongxian

Assume no genuine signed-unit 026. Let e₃ count unoriented a=3 Fano edges in the translation graph of all genuine 123 fields. Let Gqn count all ordinary fields with positive charge q and squared norm n (signed orientations for G014). Then
```
e₃ ≤ G339 − 22G222 − 231 − 21G014.
```
More precisely the edges inject into the disjoint union of three-positive 339 fields and one-positive 446 fields, with the triangle and designated Fano–triangle 339s removed. This uses no native-coset restriction. Together with the [all-rank double-a2 bound](https://github.com/mxym/math/commit/62e417c379cddccde381aa482097f836b7bfea22), if e=e₂+e₃ and U is the whole 123 unit population,
```
3e ≤ U + G333 + 3(G339 − 22G222 − 231 − 21G014).
```
It can be combined with other genuine lower bounds on the *same* e. It is not such a lower bound and it does not count the internal positive edges within the 123 fields.

**Forward map and short-field types.** Write h₊=−1_(W_F∪F⁻), h₋=−1_(W_F∪F⁺) for the charge-two Hoffman fields of an oriented Fano F, so h₊−h₋=F. A type-three edge Y,Y−F, oriented to Y·F=7, has precisely three positives on F⁺ and four negatives on F⁻; all their remaining sites are zero since both endpoints are genuine. The equitable identity Y(W_F)=3+3Y(S_F) gives Y(W_F)=0, since Y(S_F)=−1. Let t denote both its number of positives and of negatives on W_F. Define
```
H=Y+h₋=(Y−F)+h₊.
```
This is independent of endpoint choice; it has charge three, H·F=0, H(S_F)=−8, H(W_F)=−15 and norm 23+22−6=39. On each Fano shore H has four negative singles and three zeros. On W_F it has t negative doubles, t zeros and 15−2t negative singles; elsewhere it has 3−t positives and 13−t negatives. Its full negative support thus has size 36−2t and its positive coordinates lie outside S_F∪W_F and are positive in Y. If t>0 choose a negative-double site z. With d_z=3e_z−Ae_z, the charge-four field T=H+d_z has squared norm 39+23+2·(7(−2)+6)=46 and T_z=1. Since ΣT_i(T_i+1)=46−44=2, every other entry is 0/−1. A second negative double of H could not be increased by d_z away from z, so t=1. Hence t is always 0 or 1. In the second case T has a unique positive apex z and recovers H=T−d_z; in the first H is already a genuine three-positive 339.

**Injectivity.** For any H in the image the associated F must put 23−t of its negative support on S_F∪W_F (eight on the shores, 15−t on its blind set). For two distinct physical Fanos, |(S_F∪W_F)∩(S_G∪W_G)|≤8. For the light pair the four contributions are respectively 2 from support/support, 2 each from support/blind and blind/support, and 2 from blind/blind; for heavy the only contribution is four support/support. These are the physical pair footprints of the [all-rank no-026 ledger](https://github.com/mxym/math/commit/532eda803a5f1e7526edad220af7e6ce32628c77). Two putative directions therefore need at least 2(23−t)−8=38−2t negative sites, whereas H has only 36−2t. Its intervening unoriented Fano line is unique and the endpoints are recovered as H−h₊ and H−h₋. In particular e₃ is a count of actual, distinct raw 339 fields; H with a negative double and the corresponding positive-apex 446 are alternate representations of the same receipt, not independent summands.

**Forced disjoint stocks.** Three known stocks of ordinary 339s cannot occur in the image.
1. Every choice of Hoffman 22-set C and z∈C gives H=−1_C+d_z with H_z=+2, which our H never has. The +2 uniquely identifies z, since d_z≤0 elsewhere, hence these account for 22G222 distinct fields.
2. For every triangle △, D_△=Σ(d_x:x∈△) has as its entire positive set that triangle (outside, vertices meet at most one triangle vertex because λ=1). All 231 such fields are distinct. Our H⁺ lies in Y⁺, which induces at most one edge, so these are impossible.
3. The 21G014 special one-edge fields H=K+D_△, K an oriented Fano, have △ containing one vertex in K⁻ and two K-zero sites. The local proof of their construction/inversion is in [the 339 physical inventory, section “The three positive vertices”](../2026-12-24-rank42-339-physical-mass/README.md). Only the single-Fano incidence and λ=1 are used for this count, not the selected-face theta identities from that note. For clarity: for each of the seven K⁻ sites z, the seven edges in N(z) include three wholly external pairs xy. Each such pair is on one triangle with z. Subtracting d_x+d_y from the associated H recovers a 123 with +2 at z; H's three positive sites consist of the edge xy and one isolated site on K⁺, so the one edge and its common neighbor recover K. Such H cannot be the field of an a=3 edge: for any physical line F different from K, H·F≡K·F≠0 modulo seven, since station fields have d_x·F=7F_x and no true 026 implies |K·F|∈{2,4}. For the same physical line, H·K=14−7=7. Both contradict H·F=0.

The three disallowed stocks are disjoint by their positive types. No independent-field subtraction from a second theorem has been assumed. The inequality, at any rank where the ordinary shells are evaluated on a common chart, uses four linear shell stocks and a constant. Run `python3 verify.py` for exact geometry/ledger arithmetic; this does not purport to rule out a whole rank.