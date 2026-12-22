# Native positive-edge supply forces 20 simultaneous minimum 020 fields at a nearly full square

Scope: the final exactly-seven selected-family palette 016,020,121,125,127,226,337 at rank 38, with no genuine 018,026,024,228,230. The G020 lower bound used by the certificate is specific to that palette. N=G020/2 counts actual unoriented norm20 fields; all of the inequalities on L, k and ell further assume every pair of equally oriented 020 fields on any one physical alternating square has real product at most six. The chart inequality itself does not require this low-angle hypothesis.

Let E count original-sector genuine charge-one norm23 fields with their (at most one) edge of +1's, and T=C123−99 all the original-sector true units after deleting the 99 site fields. By the proved absence of native norm14, other nonunit fields cannot occur. A site d_i has no +1 entries. Thus E=693*atom770, the native edge (+1,+1) coefficient [1,'C',[1,23,1,1]], and T−E≥0. The globally averaged (W vs C) edge count is not used. The existing proof research/conway-99/progress/2026-12-20-rank38-vsquare-shortfield/README.md injects every nongrid double-covered square into a different such field, so V≤E. It also gives 2V≤the actual native PNN triangle flags; this last inequality is not needed for the new certificate (one must distinguish (−,−,+) on an unordered triangle from a specific sign assignment to an ordered triangle).

The only newly named nonnegative rows of the 138-coordinate rational support are G020−11844≥0 (see 2026-12-22-020-at-least5922-and-active121-coordinates.md) and T−E≥0. Each of the atlas rows used with an i/ prefix is an original native marked count, a compatible-sector complement, or a W−C nonnegative three-point complement of the ambient rank38 source; none uses a fan or zero count from the already excluded terminal-six. The five zero rows are exactly the five genuinely absent selected types. The only normalization is _o=1. On the SHA-pinned atlas source the exact linear identity gives E−8(G020−11844)≤117496494/6437369<19. This is a tradeoff, NOT the assertion E≤18 for arbitrary G020.

Let c_Q=44+1[Q doubly prism-covered], k_Q=c_Q−m_Q≥0 with m_Q actual square occupancy, and ell_Q the number of minimum (b=0) fields among these occupants. The 2,079 host squares have sum c=44*2079+9G+V. A minimum field has exactly 15 squares, each other field has at least 16, so sum ell=15L and L−sum k≥16N−44*2079−9G−V. Using the prior all-rank G≤63, V≤E and the integer joint bound yields L−sum k≥2691. Thus sum(ell−15k)≥40365>39501=19*2079; one physical square satisfies ell−15k≥20. Necessarily either k=0 with ≥20 minimal occupants, or k=1 with ≥35 minimal occupants, since m≤45; neither this local requirement nor the low-angle branch is a completed exclusion.

Run python verify.py atlas.json.gz; the input is the same atlas as the 516/5922 packages. Full verifier:

```python
from fractions import Fraction as F
import json,gzip,sys,hashlib
p=sys.argv[1]
assert hashlib.sha256(open(p,'rb').read()).hexdigest()=='b2e4450fafadbd030fc5f12a4ad6581c8dce5477204debb9063411145fbe81fb'
a=json.load(gzip.open(p,'rt'));n=a['native'];ie=dict(a['ie']);w=json.loads(r'''{"228":"-16884036/6437369","230":"14563584/6437369","018":"61133616/6437369","026":"2721384/6437369","024":"5500044/6437369","unit":"117496494/6437369","i/('comp', 0, (-8, 100, 1, 1))":"-19497218409764343105/150307162641928003856","i/('comp', 0, (-8, 100, 2, 2))":"-12735029529640017027615/300614325283856007712","i/('comp', 0, (-7, 91, 2, 3))":"-6271659214189128900525/300614325283856007712","i/('comp', 0, (-4, 46, 2, 2))":"-914254605639342/216790844509277","i/('comp', 1, (-7, 77, 1, 2))":"-18071597472349738430333/601228650567712015424","i/('comp', 1, (-7, 91, 1, 3))":"-33238410957425866929/17683195604932706336","i/('triWminusC', 0, (-8, 100, 1, 1, 2))":"-4335444907490330469/124529546513610608","i/('triWminusC', 0, (-8, 100, 1, 2, 2))":"-4335444907490330469/62264773256805304","i/('triWminusC', 1, (-4, 46, 1, 2, 1))":"-678617147225952/216790844509277","i/('triWminusC', 1, (-3, 39, 1, 2, 2))":"-678617147225952/216790844509277","i/('triWminusC', 2, (-5, 71, 2, 2, 2))":"-4335444907490330469/2210399450616588292","i/('triWminusC', 3, (-5, 57, 1, 1, 2))":"-1445148302496776823/17683195604932706336","i/compat(-4, 46, 2)":"-11085973097899095/216790844509277","i/atom46":"-95629248/45061583","i/atom97":"-8779500576/199770872177","i/atom256":"-1063066751961588/216790844509277","i/atom328":"-914254605639342/216790844509277","i/atom398":"-47814624/45061583","i/atom681":"-212067858508110/216790844509277","i/atom799":"-4926768/199770872177","i/atom868":"-102835544679379097487/29638032070239324704","i/atom872":"-103270599827992557081/1852377004389957794","i/atom1021":"-4335444907490330469/124529546513610608","i/atom1053":"-207781513632/199770872177","i/atom1055":"-831126054528/199770872177","i/atom1057":"-831126054528/199770872177","i/atom1141":"-1352527848/418428985","i/atom1173":"-72660189008694672/12346838754899485","i/atom1175":"-145320378017389344/12346838754899485","i/atom1270":"-6931414508733/3053392176187","i/atom1313":"-40699027959678/3053392176187","i/atom1317":"-74466641410623/3053392176187","i/atom1393":"-42477946145118/3053392176187","i/atom1395":"-83176974104796/3053392176187","i/atom1418":"-676263924/418428985","i/atom2003":"-114298128/418428985","i/atom2047":"-30758783141194416/12346838754899485","i/atom2054":"-164332444461137568/12346838754899485","i/atom2621":"-859689555570797937381/263037534623374006748","i/atom2622":"-6833391863509705329/8841597802466353168","i/atom2623":"-141730161763090886469/25662198499841366512","i/atom2624":"-121943506386205687689/8841597802466353168","i/atom2827":"-13068594/6437369","i/atom3080":"-13862829017466/216790844509277","i/atom3090":"-1651316944214520/216790844509277","i/atom3124":"-19130276932888968/12346838754899485","i/atom3275":"-13418099471106/216790844509277","i/atom3282":"-226205715741984/216790844509277","i/atom3283":"-175873798118700/216790844509277","i/atom3660":"-3405402/6437369","i/atom3664":"-1702701/6437369","i/atom3715":"-5583501/12874738","i/atom3763":"-1702701/6437369","i/atom3803":"-43542029215377/433581689018554","i/atom3878":"-9425238155916/216790844509277","i/atom3879":"-83511242224905/216790844509277","i/atom3909":"-975500064/199770872177","i/atom3954":"-256641497441406/12346838754899485","G020floor":"-51397936/6437369","T-E":"-6429025/6437369"}''')
def v(r):return [F(x)for x in r]
def comb(*t):return [sum(F(a)*b for (a,_),b in zip(t,col))for col in zip(*(r for _,r in t))]
o=v(n['_o']);E=comb((693,v(ie['atom770'])));B=comb((1,v(n['G020'])),(-11844,o));T=comb((1,v(n['C123'])),(-99,o));Z={s:v(n['U'+s])for s in ('018','026','024','228','230')};target=comb((1,E),(-8,B))
q=[(F(w['unit']),o)];assert F(w['unit'])==F(117496494,6437369)<19
for k,h in w.items():
 if k=='unit':continue
 if k in Z:z=Z[k]
 else:
  assert F(h)<0
  if k=='T-E':z=comb((1,T),(-1,E))
  elif k=='G020floor':z=B
  else: assert k.startswith('i/');z=v(ie[k[2:]])
 q.append((F(h),z))
assert comb(*q)==target and len(target)==138
assert 8*11844-44*2079-9*63-18==2691 and 15*2691>19*2079
print('PASS native E - 8(G020-11844) <= 117496494/6437369 < 19; L >=2691; one active square needs 20 or 35 minimal fields.')

```


Independent replay on the SHA-pinned original atlas passed all 138 rational coordinates and exact inequality arithmetic. The input can be extracted from the same published [516 package](https://github.com/mxym/math/blob/af31e6d8409c93737e570b433ad6d458c104b6e8/research/conway-99/progress/2026-12-22-low-angle-square45-and-opposite-double-stock516.md) and its pinned 5848 dependencies; the atlas checksum is checked above. The cap on the combination, not separate extrema for E and G020, is essential.
