# Rank 38: a third physical color moment forces at least 98 genuine neutral markings

**Author: Zhang, Yongxian.** Assume only a Conway graph, SRG(99,14,1,2), with native 7-rank 38. Write N016, N018, N026 for all oriented *genuine unit* neutral fields in those three shells. Then
$
N016+N018+N026\ge 1576321/16228>97,
$
hence the even sum is at least **98**. The unconditional bound was 44 at d5c28bdceab3a0925c2a2fb536ce7af8b7db3f33. No neutral shell is assumed absent; individual one-family faces have not been closed, and the entire rank and graph remain open. This is not an assertion that 98 is attainable or a bound on the number of nonzero signed orientations modulo reversal.

## Ordered first, second and third moments of a whole physical field

The native lattice is the original integral residue-zero field family, not its average over expanded lattices. At charge/cost (a,t), a native field has 99 integer entries with sum −11a and sum of squares t. If f is rooted at a station x, translating by n times the station field d_x=3e_x−A_x plus h times the constant field gives a legal translated field. The verifier proves every additional excluded single color by this translation: for all |i|≤floor(sqrt(t)) and i outside [−3,3] in our three shells, some translation violates the necessary remainder inequality below. Independent enumeration therefore includes ALL profiles on colors −3,…,3. Counts: 187 in C042, 95 in C137, 59 in C353. No neighbor tests, Hoffman assumptions, or local feasibility pruning.

For an ordered list I of 0–3 colors, set (p_I(n)=\prod_{s}\,(n_s)_{m_s(I)}), a product of falling factorials (the empty product is 1). This counts ordered choices of distinct colored stations. Let P_e(i,j) be the atlas's physical native counts per ordered pair with adjacency e, and T_{ebc}(i,j,k) those per ordered triple with xy=e, xz=b, yz=c. An empty moment is Σ_{i,j}P1(i,j); a unary moment is (99\sum_j P_1(i,j)). A pair uses 99(84P0+14P1). A triple uses
$
99\sum_{e,b,c} d_e m_{ebc} T_{ebc}(i,j,k),
$
where d0=84,d1=14, and the possible third-station numbers for (b,c)=(1,1),(1,0),(0,1),(0,0) are 2−e,12,12,71+e. These are ordinary intersection parameters of the SRG; no assumption of arrow- or triangle-transitivity is being made (the atlas takes orbit-*averaged* counts across all actual incidence placements). Thus summing p_I over all fields gives exactly that combination of input rows. A list of 39 signed coefficients selects moments in the three independent shells. For each shell, **add all signed monomials first**, then require the resulting polynomial to be nonnegative on every enumerated histogram. This is verified exactly: strict counts 148/187, 74/95, 19/59 respectively; 241/341 strict. A negative individual coefficient is not used as an inequality.

## Missing raw pair/triple atoms are proved impossible

Use the same canonicalization as the public physical fan: shift the 2 or 3 specified stations by integer multiples of d_x and the constant vector, then normalize simultaneous sign and station automorphisms. For each raw canonical label outside the source dictionary, do *not* assume zero. Instead, for graph-pattern adjacency E, charges/value data (a,t;z), try integer n at its m≤3 specified stations and a constant h. Put Q=a+Σn_i, a′=Q−9h, y_i=z_i+3n_i−Σ_j E_ij n_j+h, and
$
t'=t+23\sum_i n_i^2+2\sum_i n_i(7z_i+2a)+2\sum_{i<j}n_i n_j(2-7E_{ij})-22Qh+99h^2 .
$
The remaining 99−m entries have square sum D=t′−Σy_i², sum s=−11a′−Σy_i. Necessarily D≥|s| by integrality and (99−m)D≥s² by Cauchy. The finite verifier exhibits (by enumerating a small integral box with early exit) a violation for each missing atom, proving it is physically zero. Checked for **all 584 missing pair/triple labels across all 12 native shells** in the atlas, a superset of those used for the inequality, plus the single-color exclusions. Reversing sign or applying a graph-type coordinate permutation preserves existence; the canonical index uses exactly the source raw data, and the original two-site sanity indices are 420 and 784.

## Source rows and exact certificate

The certificate combines the three positive whole-field moment polynomials with 40 nonnegative atlas/actual rows and 46 universal signed equalities and a constant. The only external physical prices beyond the input's nonnegative named source rows are D=2772−G121≥0 (the two-direction coedge cap), HF=G222−G014≥0 (the known actual graph-wide Fano-to-Hoffman relation), and 344 U026=N026≥0. In particular N026 is not the coarse G026; G016 and G018 already are the genuine oriented populations. The input unres rows bear GLOBAL labels. Clearing the signed equations gives precisely the claimed count minus the stated constant in all 138 coordinates. Orientation reversal of a nonzero neutral field has no fixed point, so the total is even.

## Reproduce

Run `python3 -I verify.py RAW_DIR FAN_REPLAY_TAR_GZ`. RAW_DIR contains the two raw files from the published rank38-four-families zip (the original uncompressed SHA-256 hashes start a19e8033 and cb563fb0); FAN_REPLAY_TAR_GZ is the archived sampler of SHA-256 12e01839 from the previously published global colored-neighborhood moments. For the exact input URLs, see d5c28bdceab3a0925c2a2fb536ce7af8b7db3f33; these are the same three original inputs. Python standard library only.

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

import tarfile,io,itertools
arc=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(arc).hexdigest()=='12e018399f4071a61aaa7509efc87fe4c43d2ba47352a7811413fc03ec34e89f'
with tarfile.open(fileobj=io.BytesIO(arc)) as ar:meta=json.loads(gzip.decompress(ar.extractfile('./shells.json.gz').read()))
labels=meta['raw'];assert len(labels)==4066;V={tuple(k):v for k,v in meta['V']}
ids={(q,s,tuple(z)):i for i,d in enumerate(labels)if isinstance(d,list)for q,s,z in (d,)}

from functools import cache
from collections import Counter
import math
pr=list(itertools.permutations(range(3)))
@cache
def invG(key):
 n=len(key);U=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(key)]
 for j in range(n):
  h=next(i for i in range(j,n)if U[i][j]);U[j],U[h]=U[h],U[j];d=U[j][j];U[j]=[x/d for x in U[j]]
  for i in range(n):
   if i!=j:
    d=U[i][j];U[i]=[a-d*b for a,b in zip(U[i],U[j])]
 out=[row[n:] for row in U];den=math.lcm(*(x.denominator for row in out for x in row));return den,[[int(den*x) for x in row]for row in out]
def floorinv(matrix,pt):
 d,rows=invG(tuple(tuple(z)for z in matrix));return tuple(-(sum(x*y for x,y in zip(row,pt))//d)for row in rows)
@cache
def sw2(e,a,i,j):
 c,d,h=floorinv([[1,1,-9],[3,-e,1],[-e,3,1]],(a,i,j));A=a+c+d
 dt=23*(c*c+d*d)+2*c*(7*i+2*a)+2*d*(7*j+2*a)+2*c*d*(2-7*e)
 return A-9*h,dt-22*A*h+99*h*h,i+3*c-e*d+h,j+3*d-e*c+h
@cache
def can2(e,a,tt,i,j):
 z=min(sw2(e,s*a,*ij)for s in (1,-1)for ij in ((s*i,s*j),(s*j,s*i)));return (z[0],z[1]+tt,*z[2:])
E0=[((0,0,0),(0,0,0),(0,0,0)),((0,1,0),(1,0,0),(0,0,0)),((0,1,0),(1,0,1),(0,1,0)),((0,1,1),(1,0,1),(1,1,0))]
class Chart:
 def __init__(self,type):
  E=self.E=E0[type];self.aut=[p for p in pr if all(E[i][j]==E[p[i]][p[j]]for i in range(3)for j in range(3))]
  self.G=[[1,1,1,-9]]+[[3 if i==j else -E[i][j]for j in range(3)]+[1]for i in range(3)]
 @cache
 def norm(self,a,k):
  E=self.E;*n,h=floorinv(self.G,(a,*k));A=a+sum(n)
  dt=23*sum(x*x for x in n)+2*sum(n[i]*(7*k[i]+2*a)for i in range(3))+2*sum(n[i]*n[j]*(2-7*E[i][j])for i,j in itertools.combinations(range(3),2))
  return A-9*h,dt-22*A*h+99*h*h,*(k[i]+3*n[i]-sum(E[i][j]*n[j]for j in range(3))+h for i in range(3))
 @cache
 def canon(self,a,tt,k):
  z=min(self.norm(s*a,tuple(s*k[i]for i in p))for s in(-1,1)for p in self.aut);return (z[0],z[1]+tt,*z[2:])
cs=[Chart(q)for q in range(4)]
t={'can2':can2}

FULL={k for k in V if (9*k[1]-11*k[0]**2)%7==0};assert len(FULL)==12
def missing_witness(tp,z):
 a,t,*col=z;E=E0[int(tp[1])]if isinstance(tp,str)else ((0,tp),(tp,0)) if len(col)==2 else ((0,),)
 r=len(col)
 for bound in (1,3,6):
  for n in itertools.product(range(-bound,bound+1),repeat=r):
   Q=a+sum(n);tt=t+23*sum(v*v for v in n)+2*sum(n[j]*(7*col[j]+2*a)for j in range(r))+2*sum(n[i]*n[j]*(2-7*E[i][j])for i,j in itertools.combinations(range(r),2))
   base=(Q+4)//9
   for h in (base,base-1,base+1):
    A=Q-9*h;T=tt-22*Q*h+99*h*h
    y=[col[i]+3*n[i]-sum(n[j]*E[i][j]for j in range(r))+h for i in range(r)]
    d=T-sum(k*k for k in y);ss=-11*A-sum(y)
    if d<abs(ss)or (99-r)*d<ss*ss:return (n,h)
 return None
@cache
def pid(at,e,x,y):
 z=can2(e,*at,x,y);return e,z,ids.get((e,'C',z),-1)
@cache
def tid(at,e,b,c,x,y,z):
 typ=e+b+c;E=cs[typ].E;p=next(p for p in pr if (E[p[0]][p[1]],E[p[0]][p[2]],E[p[1]][p[2]])==(e,b,c));v=[None]*3;v[p[0]],v[p[1]],v[p[2]]=x,y,z
 tag='T'+str(typ);q=cs[typ].canon(*at,tuple(v));return tag,q,ids.get((tag,'C',q),-1)
assert [pid((0,28),e,1,-1)[2]for e in (0,1)]==[420,784]
# All native raw labels outside the input dictionary, not just those used with a nonzero price.
missing=set()
for at in sorted(FULL):
 for x,y in itertools.combinations_with_replacement(V[at],2):
  for e in (0,1):
   tp,z,j=pid(at,e,x,y)
   if j<0:missing.add((tp,z))
 for x,y,z in itertools.product(V[at],repeat=3):
  for e,b0,c0 in itertools.product((0,1),repeat=3):
   tp,k,j=tid(at,e,b0,c0,x,y,z)
   if j<0:missing.add((tp,k))
assert len(missing)==584 and all(missing_witness(tp,k) is not None for tp,k in missing)
print('PASS station translation / remaining-coordinate mass or Cauchy for all',len(missing),'missing native pair and triple orbit labels (12 shells).')
for at in [(1,37),(0,42),(3,53)]:
 r=math.isqrt(at[1])
 assert all(missing_witness(None,(*at,j)) is not None for j in set(range(-r,r+1))-set(range(-3,4)))
def all_hist(at):
 a,t=at;assert V[at]==list(range(-3,4))
 for n3,n2,p2,p3 in itertools.product(range(t//9+1),range(t//4+1),range(t//4+1),range(t//9+1)):
  r=t-9*(n3+p3)-4*(n2+p2);s=-11*a-3*(p3-n3)-2*(p2-n2)
  if (r+s)%2:continue
  p1=(r+s)//2;n1=r-p1;n0=99-(n3+n2+n1+p1+p2+p3)
  h=n3,n2,n1,n0,p1,p2,p3
  if min(h)>=0:
   assert sum(h)==99 and sum(i*x for i,x in zip(range(-3,4),h))==-11*a and sum(i*i*x for i,x in zip(range(-3,4),h))==t
   yield h

prices=json.loads(r'''[["nonneg('W', (-2, 28, -1))","12138126/4057"],["nonneg('W', (0, 18, -1))","12451725/8114"],["atom29","7881731787997663779342680634728747350622871656321694585693/25152797000022527248830074371317151999640634124288000"],["atom174","161582777446009212431882266556150354777899020849/6532091883931097560481762446345975494534905"],["atom277","34060257/4057"],["atom770","1742839743657980339883133874035232799778976932056399/1170550865600452682838331830385198808620654976000"],["atom870","84753699525864249695131409506882817596537491794439/8361077611431804877416655931322848633004678400"],["atom1002","450038212686413627007214713038491043158245648629931733953/6242244154616449040162212459125759085432967004623600"],["atom1141","29081026232446185355380037714575775112250960/1306418376786219512096352489269195098906981"],["atom1147","54193865684517107919069989093053611202689297079653/83610776114318048774166559313228486330046784000"],["atom1148","21387903603187142356987598282148077774981612448/6532091883931097560481762446345975494534905"],["atom1151","1395568139554286693286094192605349292494152344883081/167221552228636097548333118626456972660093568000"],["atom1155","328329444452272286742274668366530799196393104/1306418376786219512096352489269195098906981"],["atom1166","442764378/2551853"],["atom1196","96086591079725121211429849202566394332190515208127/28427663878868136583216630166497685352215906560"],["atom1280","328329444452272286742274668366530799196393104/1306418376786219512096352489269195098906981"],["atom1352","2266510187601121074378946089882130605113297118279/4180538805715902438708327965661424316502339200"],["atom1457","369867897/11006641"],["atom1822","227008596745002664173477535646297833683854978463/52256735071448780483854099570767803956279240"],["atom2247","1706048631649689334312100546216253169158232194783/418053880571590243870832796566142431650233920"],["atom2252","1389799163101146302112583140469841374619695287/13064183767862195120963524892691950989069810"],["atom2548","1243462744522775770706247630630942519812158560387/2090269402857951219354163982830712158251169600"],["atom2623","64671168881029736756419063009934445174450277849851/8361077611431804877416655931322848633004678400"],["atom2624","4396543390954316014177885586284518077584676051623932573/157204981250140795305187964820732199997753963276800"],["atom2676","11948013/16228"],["atom2823","106452423/162280"],["atom2834","169153302592417974777392230712809789261989038969169/8361077611431804877416655931322848633004678400"],["atom2835","274264322246550850761691431443823809283693836218262149317/6288199250005631812207518592829287999910158531072000"],["atom3082","23655666928105688468889945001399443473777254810791/83610776114318048774166559313228486330046784000"],["atom3295","463266387700382100704194380156613791539898429/52256735071448780483854099570767803956279240"],["atom3707","44169279/649120"],["atom3711","63879503795038416053577040282172360958256308533841/334443104457272195096666237252913945320187136000"],["atom3802","25223177416111407130386392849588648187094997607/418053880571590243870832796566142431650233920"],["atom3875","928620/4057"],["atom3953","1039353/2551853"],["atom4007","206639811/22013282"],[[2,"i",1],"3694248313302406495505789574426343108972181125137/1045134701428975609677081991415356079125584800"],["D","4923/32456"],["HF","1935959441785309901147757667604937453630724053/3344431044572721950966662372529139453201871360"],["trueU026","61417/64912"],[[0,"e",2],"1356168213584393801551814147135738077097603490209/58527543280022634141916591519259940431032748800"],[[0,"e",3],"-7046285140752342804000338698823552729786170151413/83610776114318048774166559313228486330046784000"],[[0,"e",4],"456881655485616689121144533998906959901009857/5852754328002263414191659151925994043103274880"],[[0,"e",5],"-162536475701130032167337568268364493138/1306418376786219512096352489269195098906981"],[[0,"e",6],"-11180967504699596739351867764939152285398477670378039619/352139158000315381483621041198440127994968877740032000"],[[0,"e",7],"-25047/1038592"],[[0,"e",9],"-39582281045916842753575283044063812560028/6532091883931097560481762446345975494534905"],[[0,"e",11],"38935554095130976234065252500538192984430099197/3344431044572721950966662372529139453201871360"],[[0,"e",14],"-3374613556854906482852239072615487980599880963/29263771640011317070958295759629970215516374400"],[[0,"e",16],"2102565888217980678805405566482606311066541847978524137/1408556632001261525934484164793760511979875510960128000"],[[0,"e",17],"953347032728466735056561665737259791920906993133/668886208914544390193332474505827890640374272000"],[[0,"e",18],"2054060735739083548946431548608454937897983891531/6688862089145443901933324745058278906403742720"],[[0,"e",19],"203314748315738218107922955600197529737525080763557/2481019139354709475422183012371128412334247617100"],[[0,"e",20],"1592905414654351768522224922632655969260749251/11705508656004526828383318303851988086206549760"],[[0,"e",21],"-89309330153586939951956551999577912837643/104513470142897560967708199141535607912558480"],[[0,"e",22],"195446771343827580659493674612467561552578324471/418053880571590243870832796566142431650233920"],[[0,"e",23],"-698581852261811135714594290621127616071270109/10451347014289756096770819914153560791255848"],[[0,"e",25],"-362093888192076605105366277329350940524827/13064183767862195120963524892691950989069810"],[[0,"e",27],"-2139879053803218024686864752729676658323554269/2341101731200905365676663660770397617241309952"],[[0,"e",29],"38512427280108579633649762159857694165165357177/6988363376719120494557204957523574976839731200"],[[0,"e",35],"-19387012301211872911308582700761992693757944883/209026940285795121935416398283071215825116960"],[[0,"e",37],"59262900670737156719622631031216633313832137/45724643187517682923372337124421828461744335"],[[0,"e",38],"2102565888217980678805405566482606311066541847978524137/704278316000630762967242082396880255989937755480064000"],[[0,"e",39],"-72503125049807679225805138430878933124215095625159/17367133975482966327955281086597898886339733319700"],[[0,"e",40],"214578460792241395544687965427316352237791/5225673507144878048385409957076780395627924"],[[0,"e",42],"40873933804792810598017712790660212348676320397/5852754328002263414191659151925994043103274880"],[[0,"e",43],"-6069187714017974423023958514164574994902880826989/4682203462401810731353327321540795234482619904000"],[[0,"e",44],"-6938867255451414295624541173654181615178881271/5852754328002263414191659151925994043103274880"],[[0,"e",47],"-68239005391283464695178610628168961754839205363703/167221552228636097548333118626456972660093568000"],[[0,"e",48],"-2412648638022503466237499705960327722646756377861896139/352139158000315381483621041198440127994968877740032000"],[[0,"e",49],"-6878970124036615813234492351384540753307281464493/4682203462401810731353327321540795234482619904000"],[[0,"e",50],"3341386909491432685660616221271515778276071783/7315942910002829267739573939907492553879093600"],[[0,"e",51],"-126724755057883121678511975391831052063366331/365797145500141463386978696995374627693954680"],[[0,"e",52],"47624943343184978098231460834550162271888927839/23411017312009053656766636607703976172413099520"],[[0,"e",54],"-3413265989723730675514088933635654355898/6532091883931097560481762446345975494534905"],[[0,"e",55],"48462158627394673180425848764250025435549263503/58527543280022634141916591519259940431032748800"],[[0,"e",56],"7897085108658034925281919955409094587602679262207/16722155222863609754833311862645697266009356800"],[[0,"e",57],"9827173474939369019911583857952437880543497041/11705508656004526828383318303851988086206549760"],[[0,"e",58],"-102845392289940885556955928065915462392754349/2926377164001131707095829575962997021551637440"],[[0,"e",59],"59802412928047711778409348776933076540839517699/11705508656004526828383318303851988086206549760"],[[0,"e",60],"-789704295666798987330321636996661311905517/104513470142897560967708199141535607912558480"],[[0,"e",61],"-31410354719570509595954633694771332633394381/2926377164001131707095829575962997021551637440"],[[0,"e",63],"-5809791704037510665968149643478681410032459/5852754328002263414191659151925994043103274880"],[[0,"e",64],"-3116460251486884529817211635058640933646/1306418376786219512096352489269195098906981"],[[0,"e",67],"34081518557628827626026452458468900268805/18289857275007073169348934849768731384697734"],[[0,"e",68],"-40059351604719981196000561998537712700241645/334443104457272195096666237252913945320187136"],[["low",[0,42],"C",[2,2,2]],"-253/129824"],[["low",[0,42],"C",[-2,-2,3]],"353614338072136262318167059189607846862508120761/42139831161616296582179945893867157110343579136000"],[["low",[0,42],"C",[-3,2,2]],"-759/129824"],[["low",[0,42],"C",[-2,2,3]],"33525843166846079126056495908396641865789507439/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[-2,3,3]],"189999017551122486263717920688495999238422624717/19665254542087605071683974750471339984827003596800"],[["low",[0,42],"C",[2,2]],"1771/129824"],[["low",[0,42],"C",[3,3]],"78265446600630260392927378201422221684739682483/19665254542087605071683974750471339984827003596800"],[["low",[0,42],"C",[-3,-3]],"1771/129824"],[["low",[0,42],"C",[-3,-2,3]],"33525843166846079126056495908396641865789507439/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[-3,2,3]],"-55895644883738169759491937054909431775264594961/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[-3,2]],"1771/64912"],[["low",[0,42],"C",[-2,3]],"-33525843166846079126056495908396641865789507439/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[]],"1771/64912"],[["low",[0,42],"C",[2,3]],"55895644883738169759491937054909431775264594961/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[-3,3]],"55895644883738169759491937054909431775264594961/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[2]],"-1771/64912"],[["low",[0,42],"C",[3]],"-55895644883738169759491937054909431775264594961/3277542423681267511947329125078556664137833932800"],[["low",[0,42],"C",[-3]],"-1771/64912"],[["low",[1,37],"C",[-2,-2,-2]],"153623/19473600"],[["low",[1,37],"C",[-2,-2,2]],"-191209/1947360"],[["low",[1,37],"C",[2,2,2]],"9824154907664274713546736685692292236927627436197618811/34861776642031222766878483078645572671501918896263168000"],[["low",[1,37],"C",[-2,2,2]],"1093/1298240"],[["low",[1,37],"C",[-2,-2]],"15253/129824"],[["low",[1,37],"C",[-2,2]],"15253/64912"],[["low",[1,37],"C",[-3]],"-15253/64912"],[["low",[1,37],"C",[2,2]],"15253/129824"],[["low",[1,37],"C",[-2]],"-15253/64912"],[["low",[1,37],"C",[-3,-3]],"15253/129824"],[["low",[1,37],"C",[-3,-2]],"15253/64912"],[["low",[1,37],"C",[2]],"-15253/64912"],[["low",[1,37],"C",[]],"15253/64912"],[["low",[1,37],"C",[-3,2]],"15253/64912"],[["low",[3,53],"C",[-2,-2,2]],"5747/129824"],[["low",[3,53],"C",[2,2,2]],"-5747/129824"],[["low",[3,53],"C",[-3,-2,2]],"22824551004311768153331979923400025125162987831/2633739447601018536386246618366697319396473696000"],[["low",[3,53],"C",[2]],"17241/64912"],[["low",[3,53],"C",[-2,2]],"-5747/32456"],[["low",[3,53],"C",[-3,2,2]],"-256003325427577936636998471723890065403871613831/2633739447601018536386246618366697319396473696000"],[["low",[3,53],"C",[2,3]],"-5747/64912"],["_o","1576321/16228"]]''')
def moment(at,tag):
 vs=V[at];A=[]
 def put(tp,w):
  t,z,j=tp
  if j<0:assert (t,z)in missing
  else:A.append((w,ie['atom'+str(j)]))
 if len(tag)<=1:
  for x in (vs if not tag else tag):
   for y in vs:put(pid(at,1,x,y),99 if tag else 1)
 elif len(tag)==2:
  for e,d in [(0,84),(1,14)]:put(pid(at,e,*tag),99*d)
 else:
  assert len(tag)==3
  for e,b0,c0 in itertools.product(range(2),repeat=3):put(tid(at,e,b0,c0,*tag),99*(14 if e else 84)*(2-e if b0 and c0 else 12 if b0 or c0 else 71+e))
 return lin(A)
def factorial_hist(h,tag):
 p=1;u=Counter()
 for z in tag:p*=h[z+3]-u[z];u[z]+=1
 return p
ct={};cur=[];nn=ne=nc=0
for k,w in prices:
 w=F(w)
 if isinstance(k,list) and k[0]=='low':
  _,a,sec,tag=k;at=tuple(a);tag=tuple(tag);assert at in [(1,37),(0,42),(3,53)]and sec=='C'and all(abs(z)>1 for z in tag);ct.setdefault(at,[]).append((tag,w));cur.append((w,moment(at,tag)));continue
 if k=='_o':nr=one;assert w==F(1576321,16228);nc+=1
 elif k=='trueU026':nr=physical['e26'];assert w>0;nn+=1
 elif isinstance(k,str)and k in ('D','HF','W1'):nr=physical[k];assert w>0;nn+=1
 else:
  nr=read(k)
  if isinstance(k,list)and k[1]=='e':ne+=1
  else:assert w>0;nn+=1
 cur.append((w,nr))
cnt=[]
for at,n in [((0,42),187),((1,37),95),((3,53),59)]:
 h=list(all_hist(at));assert len(h)==len(set(h))==n
 vals=[sum(w*factorial_hist(u,tag)for tag,w in ct[at])for u in h]
 assert min(vals)>=0;cnt.append((n,sum(q>0 for q in vals)))
assert sum(x for n,x in cnt)==241 and (nn,ne,nc,sum(map(len,ct.values())))==(40,46,1,39)
assert lin(cur)==lin([(1,G('016')),(1,G('018')),(344,nt['U026'])])
assert 97<F(1576321,16228)<98
print('PASS global rank38 three-shell cubic moment on all 341 native field histograms:',cnt)
print('PASS 40 positive atlas/physical rows, 46 universal identities, 39 signed moments, and 138 exact coordinates: N016+N018+N026>=98.')

```

Independent cloud Python -I replay on all three original hash-pinned input archives reproduced all 584 physical impossibility witnesses, all 341 whole-field histograms (241 strict), and the complete 138-coordinate exact identity; exit zero.
