# Unrestricted rank-38 slope for physical slot surplus and distinct short/mixed receipts

Zhang, Yongxian

Use the **original, untrimmed** four-family positive-root/four-neighbor slots. Assume only a Conway SRG at native rank 38. R is the excess of physical records, B the actual 337 fields, N016,N018,N026 both signs of the actual signed-unit families. Set S=8N016+9N018+N026+B. For the 020/022/024 raw/true axis counts, E20,E22, and L28,L27 retain exactly the conventions of https://github.com/mxym/math/commit/d54706bfb0cd45702601e314b65de8b9c94f185b ; only real distinct rooted long keys can be used as L. Put D=2772−G121, H−F=G222−G014 and W1=3G024−E24−6G121+8316 (E24=693·344·atom474), the three previously certified nonnegative physical rows. Then
```
438635 S + 2254317 N018 ≥ 34980239728 + P,
438635 (R−B) + 2254317 N018 ≥ 10662315328 + P,
P = 36520L28 + 1760L27 + 89091N026 + 1722429D
    + 4180W1 +1129996(H−F) +58282N020 +(3793752/65)E20.
```
The second line uses the original unrestricted occupancy inequality R−B≥S−55440. In particular **no 018** implies R−B≥24,308, even allowing any 016/026 population. This is a slope on all faces: it is not asserted that every graph unconditionally needs a constant 24,308 more than B.

The construction also gives a necessary *actual incidence* bound independent of R_N, B and J. Use from https://github.com/mxym/math/commit/0a22abc2 the fixed cross-root basis on the full ledger, cutoff 27. Write E≤27 for the number of distinct short baseline pairs actually used (at unanchored slots), M for the number of distinct physical mixed complementary keys actually used (at anchored slots), and A for all physical 337 triangles with one positive and two zeros. Then, with no marking absence:
```
877270(E≤27+M) + 23492223 N018 + 1398176 N026 + 1754540 A ≥ 41761714828.
```
The established bound A≤4N026 yields the coarser left coefficient 8416336 on N026 with the A term removed. When N018=N026=0, retaining parity gives **at least 47,606 distinct short-or-mixed receipts on the genuine 016+337 face**. These are necessary inequalities, not a global exclusion or an upper bound on the available receipts.

## Origin of the new chart plane

Let a=N016/2 and Tj count unordered 016 line pairs of absolute product j. Write m for decompositions per true output line and use the three-axis collision identity and exact capacities from d54706bf. The real frame bound is tr(Σ ffᵀ)²≥256a²/44, where the square is inside the trace and f ranges over one orientation per line. Use baseline weight 1 for inner products of size ≤1, compare coefficients 2(j²−1) for j≥2, and bound T8≤a. Uniqueness of sums of norm >24 gives T2≤G028/2, T3≤G026/2 for the raw populations, with no unit assumption. T7=0. In the remaining weighted total 70T6+48T5+30T4 add the exact zero
```
16 [ Σ20 C(m,2) − (1/2)Σ22 C(m,2) − 2Σ24 C(m,2) ].
```
For 020 maximize 70m+16C(m,2) over m≤7 on e=0, m≤5 on e=1, m≤6 on an L28 line: the respective maxima are 826,510,660. The e=1 stock and the high-paying e=0 lines are disjoint and at most two keys can use a paying line. For 022 maximize 48m−8C(m,2) with caps 6/5/1 and cap 5 on an e=0 L27 line: the maxima are 168,160,48,160. In particular the e=2 saving pays at least twice the e=1 decrement. For 024 maximize 30m−32C(m,2) over 0≤m≤5: the maximum is 30 (not 150). With both directed orientations in E20,E22 this proves the same-physical-inventory quadratic price
```
(53/11)a²−381a +158E20+4E22+83L28+4L27
 ≤ 3G028+8G026+15N024+84N022+413N020.
```
Replace a² by 2ka−k² with k=775 and retain the L terms as nonnegative required stock; this is the only new shape row in the rational chart certificate. No sample graph, choice of shell absence, or numerical optimality is assumed.

## Exact 48-term certificate

On the two original inputs with SHA-256 a19e8033…6459 and cb563fb0…68c7, the verifier exactly recovers 8G016+24G018+344U026+G337 in every one of the 138 coordinates using 38 positive raw/actual rows, nine signed equalities of the unconditional global colored chart, and one constant 34980239728/438635. The multiplier on the k=775 shape row is 88/87727. The true N018 nonnegativity price is rolled back using W(0,18,−1)=9N018/(99·344); doing so leaves the slope 2254317/438635 on S, not 15. The 020 analog and the price on atom468 are kept in P; the rest of the unused positive prices are simply dropped. The normalization is N022=(99·344/11)W(0,22,−1) and the written G026/G028 refer to raw directed populations including nonunit fields. N024 itself is genuine unit. The verifier prints all hash and exact vector checks; the original three-variable cover encodings and transfer coefficients are the same as the public 0f9fdf6f source. Reading the input rows is not a separate proof of their published source lemmas.

## From total surplus to two different physical receipts

Let O_N be the number of **distinct actual slots occupied by some neutral record**, b_i the number of 337 fields with i eligible ends, and U the number of slots occupied by 337 but unanchored by a neutral. Then U≤55,440−O_N, and b_0+b_1≤A, since every bad 337 has some bad positive slot and therefore a 1,0,0 triangle. The universal 016×018 exclusion and cap 12 on 018 occupancy (https://github.com/mxym/math/commit/5a2730121d022222ec26fb07c5ef24ee497b7b47) yield O_N≥8N016+9N018/12: 016 records occupy distinct slots which cannot host 018; nothing about 026 overlaps is needed. The exact cross-root basis gives 2(b2−U+T) receipts with T≥0. Distinguish actual J of its long r28 receipts: these and only these can contribute to J at cutoff 27. Each distinct rooted 020 key uses one of the two orientations at the unique eligible root from d54706bf, so we may take L28=J with N020≥2 ceil(J/2), and 0≤J≤1782. This applies the same physical inventory on both sides, not the cap from an unrelated matching. Thus
```
E≤27+M ≥ 2[B−A−55440+8N016+(9/12)N018]−J
       = 2[S−55440−(9−9/12)N018−N026−A]−J.
```
Use the first plane, take L27=0 and retain the N026, L28 and N020 terms. As 2(36520+58282)−438635<0, the conservative use of J≤1782 gives the asserted whole-domain inequality. A≤4N026 is the charge-preserving bijection between positive-root zero mate pairs and edges on a shore of genuine 026 fields; every such shore has at most four edges. Under no018 and no026 we have R_N=0, all 337s doubly eligible, and E≤27+M≥2(R−B)−J. Using the original second plane and the even N020 before rounding gives
```
min_{0≤j≤1782, j integer} 2 ceil[(10662315328+36520j+58282·2ceil(j/2))/438635]−j =47606.
```
For larger neutral populations the displayed incidence demand may become vacuous; there is currently no claimed all-rank-38 contradiction. No immature higher-cost or numerical-infeasibility claim is used.

Run `python3 -I verify.py /path/to/rank38-four-families-raw`; the required directory contains atlas.json.gz and unres.json.gz. Standard library only.

```python
"""Exact universal rank-38 joint shell surplus; run with original atlas/unres directory. Standard library."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import gzip,json,hashlib,sys
assert __debug__
p=Path(sys.argv[1])
def fetch(s,sha):
 d=gzip.decompress((p/s).read_bytes());assert hashlib.sha256(d).hexdigest()==sha;return json.loads(d)
a=fetch("atlas.json.gz","a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459")
b=fetch("unres.json.gz","cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7")
nt=a["native"];ie=dict(a["ie"]); assert len(ie)==len(a["ie"]) and all(v['name'].startswith('GLOBAL-')for v in b)
@lru_cache(None)
def c(x):return F(x) if x else F(0)
def vec(r):return tuple(c(t)for t in r)
zero=(F(0),)*138
def lin(terms):
 out=list(zero)
 for v,r in terms:
  assert len(r)==138
  if v:
   for i,t in enumerate(r):
    if t:out[i]+=F(v)*c(t)
 return tuple(out)
one=vec(nt['_o']);assert one==(0,)*137+(1,)
def G(k):return vec(nt["G"+k])
assert G('121')==lin([(344,nt['U121'])])
assert G('020')==lin([(F(99*344,10),ie["nonneg('W', (0, 20, -1))"])])
assert G('226')==lin([(F(99*344,2),ie["nonneg('W', (-2, 26, -1))"])])
assert G('444')==lin([(F(99*344,55),ie["nonneg('W', (-4, 44, 0))"])])
E=lin([(693*344,ie['atom474'])]);D=lin([(2772,one),(-1,G('121'))]);Dnew=lin([(3,G('024')),(-1,E),(-1,G('121')),(1386,one)])
def read(k):
 if isinstance(k,list):
  j,t,i=k;lab,d,w=b[j][t][i];assert lab[0]=='color' and(t=='e' or (t=='i' and F(w)>0))
  return lin([(F(v),ie['atom'+u])for u,v in d.items()])
 if k=='fanH':return lin([(1,G('222')),(-1,G('014'))])
 if k=='pure26':return lin([(344,nt['U026'])])
 if k in ('pure16','pure18'):return G('0'+k[-2:])
 if k=='double121':return Dnew
 if k=='121cap':return D
 assert k.startswith(('atom','nonneg(','compat(','mark(('))
 return vec(ie[k])

W1=lin([(3,G('024')),(-1,E),(-6,G('121')),(8316,one)])
physical={'D':D,'W1':W1,'HF':lin([(1,G('222')),(-1,G('014'))]),'e16':G('016'),'e18':G('018'),'e26':lin([(344,nt['U026'])])}


q18=vec(ie["nonneg('W', (0, 18, -1))"]);assert G('018')==lin([(F(99*344,9),q18)])
N22=lin([(F(99*344,11),ie["nonneg('W', (0, 22, -1))"])]);E20=lin([(693*344,ie['atom468'])]);E22=lin([(693*344,ie['atom471'])])
Z=775
frame=lin([(3,G('028')),(8,G('026')),(15,G('024')),(84,N22),(413,G('020')),(-158,E20),(-4,E22),((381-F(106,11)*Z)/2,G('016')),(F(53,11)*Z*Z,one)])
prices=json.loads(r'''[["compat(-2, 22, 0)","4870299024/3070445"],["compat(-1, 23, -1)","43486025615603779163637/3978364670509204010"],["mark((3, 39), -1)","16338716497220665533/87524022751202488220"],["mark((3, 39), 0)","73217017572922828691/87524022751202488220"],["nonneg('W', (-1, 23, -1))","1603570953228553360623/795672934101840802"],["nonneg('W', (0, 18, -1))","16366587072/438635"],["nonneg('W', (0, 20, -1))","992425896/2193175"],["atom29","28645288042675942359333/2841689050363717150"],["atom91","518536928448/28511275"],["atom254","40253795259317276814/1420844525181858575"],["atom256","30391414147780962804/1420844525181858575"],["atom468","904400126784/28511275"],["atom1004","34231517945541/77034833240"],["atom1140","27754902378/103079225"],["atom1141","55509804756/103079225"],["atom1309","52458182698936483404/1420844525181858575"],["atom1336","34231517945541/9629354155"],["atom1431","547123425723348265953/1420844525181858575"],["atom1610","10348432676505/3851741662"],["atom1636","32951334862882144332/284168905036371715"],["atom1875","19462454323389/38517416620"],["atom2003","4690969416/103079225"],["atom2055","90137094186573/19258708310"],["atom2103","90519393912604731612/56833781007274343"],["atom2286","8866171723763912688/1420844525181858575"],["atom2622","33183091883584350963/56833781007274343"],["atom2680","16475667431441072166/56833781007274343"],["atom2825","526913620598544344199/1420844525181858575"],["atom2889","125870976/87727"],["atom3482","15208980545871/38517416620"],["atom3483","7845557300721/19258708310"],["atom3492","5860776527867696076/1420844525181858575"],["atom3498","21598669191200757534/1420844525181858575"],["D","1722429/438635"],["W1","836/87727"],["HF","1129996/438635"],["framek:775","88/87727"],["trueU026","89091/438635"],[[0,"e",3],"772184057852489868/1420844525181858575"],[[0,"e",6],"-70408835177098599/3978364670509204010"],[[0,"e",10],"2547975178593141669/2841689050363717150"],[[0,"e",17],"-23517040981383186/1989182335254602005"],[[0,"e",43],"-1991840694394709379/39783646705092040100"],[[0,"e",48],"211226505531295797/3978364670509204010"],[[0,"e",49],"105826684416224337/3978364670509204010"],[[1,"e",53],"755783841135009371427/5683378100727434300"],[[4,"e",40],"541925752271971551/159134586820368160400"],["_o","34980239728/438635"]]''')
cur=[];nn=ne=nc=0;Dct={};st=lambda k:str(k)
for k,w in prices:
 w=F(w);assert st(k)not in Dct;Dct[st(k)]=w
 if k=='_o':nr=one;assert w==F(34980239728,438635);nc+=1
 elif k=='framek:775':nr=frame;assert w>0;nn+=1
 elif k=='trueU026':nr=physical['e26'];assert w>0;nn+=1
 elif isinstance(k,str)and k in ('D','HF','W1'):nr=physical[k];assert w>0;nn+=1
 else:
  nr=read(k)
  if isinstance(k,list)and k[1]=='e':ne+=1
  else:assert w>0;nn+=1
 cur.append((w,nr))
g=lin([(8,G('016')),(24,G('018')),(344,nt['U026']),(1,G('337'))])
assert lin(cur)==g and (nn,ne,nc)==(38,9,1)
scale=438635
alpha=F(15)-Dct["nonneg('W', (0, 18, -1))"]*9/(99*344)
assert alpha*scale==2254317
assert scale*Dct['_o']==34980239728 and scale*(Dct['_o']-55440)==10662315328
assert all(scale*Dct['framek:775']*v==s for v,s in [(83,36520),(4,1760)])
assert [scale*Dct[k]for k in ['trueU026','D','W1','HF']]==[89091,1722429,4180,1129996]
assert scale*Dct["nonneg('W', (0, 20, -1))"]*10/(99*344)==58282
assert scale*Dct['atom468']/(693*344)==F(3793752,65)
rhs=F(10662315328,438635)
assert 24307<rhs<24308 and 46833<2*rhs-1782<46834
print('PASS 38 positive prices, 9 signed identities, one constant, 138 exact coordinates.')
print('PASS unrestricted 018 slope 2254317/438635, physical L28/L27 and six further nonnegative source payments.')
print('PASS no018 R-B>=24308; with no026 too, actual short-or-mixed needs >=46834. Not a graph exclusion.')

from math import ceil
assert (4*2254317+33*scale,4*(scale-89091),4*scale)==(23492223,1398176,1754540)
rhs=2*10662315328+(2*36520+2*58282-scale)*1782
assert rhs==20880857414 and 2*rhs==41761714828
assert (2*rhs,1398176+4*1754540)==(41761714828,8416336)
mn=min(2*ceil(F(10662315328+36520*j+58282*(2*((j+1)//2)),scale))-j for j in range(1783))
assert mn==47606
print('PASS all-face actual short/mixed receipt inequality (cap 12), no unknown R_N or J, and 1783 integral high-stock cases => 47606 if N018=N026=0.')

```
