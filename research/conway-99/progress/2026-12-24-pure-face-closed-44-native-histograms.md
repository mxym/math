# Native ordered-pair histogram moments exclude the whole pure-337 face at rank 38
Zhang, Yongxian (2026-12-24).

**Theorem.** For a hypothetical SRG(99,14,1,2) of native rank 38, with *no* missing-shell, triangle, symmetry or restricted-B hypothesis, the actual oriented neutral unit populations satisfy
```
 N016 + N018 + N026 >= 2515035/58796 > 42, hence at least 44.
```
Here N016=G016,N018=G018, and N026=344 U026 counts only genuine signed-unit fields, not the raw norm-26 shell. Each nonzero neutral unit field and its negative are different, so the sum is even. In particular **the entire pure face N016=N018=N026=0 is impossible, for every B**. This supersedes the finite window through B=89745 of 6b233ce1101b0bb986da39ba4a1f2a741a21f612 on that face. It does **not** exclude rank 38 or even all absence of 018/026 (some 016 may be present), and gives no construction.

**Two populations of field histograms, no pruning.** For each of the original-residue-zero native shells (a,t)=(1,37),(0,42), let M_h count all actual native fields of histogram h=(n_-3,...,n_3). Class zero is an actual set, not a mean over extensions. For zero charge, both field orientations are counted, as in the native two-site atlas; positive charge has only the indicated orientation. The 99-site identities are sum n_i=99, sum i n_i=-11a, sum i² n_i=t. These two shells have no omitted large coordinates. Write d_x=(3I-A)e_x, with norm squared 23 and f.d_x=7 f(x)+2a. On (0,42) a value at least four, after negation if needed, would give ||d_x-f||²<=9 below the absolute total 11. On (1,37) a value at most -4 gives ||f+d_x||²<=8 below the charge-two absolute total 22; a value at least four gives ||f-d_x||²<=0, and equality would make f=d_x of cost 23 rather than 37. The checker freely enumerates all nonnegative integer solutions to the three elementary moment identities in these seven colors: exactly 95 and 187. It does not discard nonunits; it applies no neighborhood fan, rank, survival, cap or orbit filter to this list.

**Why the two new chart rows are physically nonnegative.** For any coefficients d_ij on ordered colors of one such shell, put
```
P(h) = sum_ij d_ij n_i (n_j - [i=j]).
```
There are exactly n_i(n_j-[i=j]) ordered *distinct* station pairs of colors i,j in a field of histogram h, including when i=j. Write A_e(i,j) for the per-fixed-ordered-pair average number of these actual native fields, for the station adjacency bit e. The native ordered-cell convention gives the identity
```
 sum_ij d_ij [8316 A_0(i,j) + 1386 A_1(i,j)] = sum_h P(h) M_h.
```
Indeed there are 99*84 ordered nonedges and 99*14 ordered edges. There is no division by two, 344 or by orbit size in this formula. A named ordered unequal color pair is not secretly also counted in its opposite order. The source atlas canonically identifies the numerical pair rows under its graph station shifts, permutations and charge folding; the checker regenerates those physical row IDs exactly from the shipped 4,066 raw labels. As one independent normalization control, (charge,cost)=(0,28), colors (+1,-1) maps to the known nonedge and edge atoms 420,784, as in the published native-137/028 ordered-pair demand formula.

The seven absent source pair labels are eliminated by the same canonical station translation, which gives squared norm strictly below 11 times the absolute charge. The checker asserts this mass obstruction for every missing label; none is silently set to zero.

The code below supplies exactly 23 rational d_ij split between 137 and 042. Individual d_ij may be negative; the proof uses the *entire polynomial on a single actual field*, not these signed terms as separate inequalities. Direct exact arithmetic gives P(h)>=0 for **all 282** histograms (strict on 84/95 and 164/187). Thus each of the two weighted atlas rows is nonnegative, since every M_h is a nonnegative population. No computation asserts that a possible histogram actually occurs.

**Final chart price and scope.** The remaining rows are unconditional rank-38 native/unrestricted colored rows and the previously proved D=2772-G121>=0 and G222-G014>=0. The checker verifies the entire 138-coordinate rational equality from the delta costs and two physical rows, with precisely 41 nonnegative ordinary rows, 26 signed *universal identities*, a positive constant, and the 23 grouped ordered-pair terms. In fact the exact combination retains positive coefficients 9057/58796 on D, 36275/58796 on G222-G014 and 111419/117592 on N026. No signed absence transfer is needed or used. The native histogram input and graph-wide output are deliberately distinct. This is a statement about all hypothetical graphs of rank 38, excluding a formerly live full face, not a whole-graph nonexistence proof.

**Reproduction.** Run `python -I verify.py DIR FAN_ARCHIVE` with DIR containing the original atlas.json.gz and unres.json.gz used in the unrestricted four-family bound. FAN_ARCHIVE is `research/conway-99/progress/2026-12-21-rank38-colored-neighborhood-fan/replay.tar.gz` (only its raw physical label table is read). All source hashes checked; Python standard library only. This isolated cold test re-generated the two complete histogram sets, both pair moment polynomials and all 138 rational identities; no LP solver or floating arithmetic is involved.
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
# Reconstruct the source pair-orbit canonical index, without floating arithmetic.
@lru_cache(None)
def inv(e):
 A=[[1,1,-9],[3,-e,1],[-e,3,1]]
 S=[[F(x)for x in r]+[F(i==j)for j in range(3)]for i,r in enumerate(A)]
 for i in range(3):
  p=next(j for j in range(i,3)if S[j][i]);S[i],S[p]=S[p],S[i]
  d=S[i][i];S[i]=[x/d for x in S[i]]
  for j in range(3):
   if j!=i:
    d=S[j][i];S[j]=[x-d*y for x,y in zip(S[j],S[i])]
 return [r[3:]for r in S]
def sw(e,a,i,j):
 c,d,h=[-(z.numerator//z.denominator)for row in inv(e)for z in [sum(x*y for x,y in zip(row,(a,i,j)))]]
 A=a+c+d;delta=23*(c*c+d*d)+2*c*(7*i+2*a)+2*d*(7*j+2*a)+2*c*d*(2-7*e)
 return A-9*h,delta-22*A*h+99*h*h,i+3*c-e*d+h,j+3*d-e*c+h
def atom(e,at,i,j):
 a,t=at;z=min(sw(e,s*a,s*x,s*y)for s in (-1,1)for x,y in [(i,j),(j,i)])
 idx=ids.get((e,'C',(z[0],z[1]+t,z[2],z[3])),-1)
 if idx<0: assert z[1]+t < 11*abs(z[0]) # missing pair is physically impossible by shifted mass floor
 return idx
assert [atom(e,(0,28),1,-1)for e in (0,1)]==[420,784] # independent public normalization check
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
prices=json.loads(r'''[["compat(0, 28, -1)","7095/29398"],["nonneg('W', (-2, 28, -1))","42228021/14699"],["nonneg('W', (0, 18, -1))","22667579/14699"],["atom29","692788231110665834849554517257548607/5573051621332445677103570112000"],["atom85","28242785705762088389979585680397661783/3506413949874546518690002983240000"],["atom769","885707096085769232313707089706263/2481538534943061938209485480000"],["atom867","110481485282662089976849959941/464420968444370473091964176"],["atom1002","2131608214410450072269803266959959/120343130340410063901594261125"],["atom1020","1166752231872882427982104405807/1240769267471530969104742740"],["atom1025","110481485282662089976849959941/58052621055546309136495522"],["atom1147","18616143214964759489520451/24680138192137704760010"],["atom1148","8718558769167644164344152833744487473/118110785679984724840084311014400"],["atom1273","74789678723379486405477333889135741/8311499733035962118376303367680"],["atom1383","2589350049/5144650"],["atom1394","96524421978882453038620370399776093/10686213942474808437912390044160"],["atom1533","1165518612/6158881"],["atom1645","539604721786588948536868334997737/137863251941281218789415860000"],["atom1705","567287820/6158881"],["atom1811","29868262371711795438134145/157952884429681310464064"],["atom2245","1358696437657605610282641769362026467/46752185998327286915866706443200"],["atom2265","14816088/14699"],["atom2355","656454942/2572325"],["atom2431","590765634059450713580591013048245479/187008743993309147663466825772800"],["atom2432","15215035762996775853870261/39488221107420327616016"],["atom2623","9306353404201929942187706160209078051/2805131159899637214952002386592000"],["atom2624","157226136821176200312932539717949/36664813298239774191470856000"],["atom2823","9956087457237265146044715/315905768859362620928128"],["atom2834","36214004493771420315897835833118399/3592637243723920613411888302500"],["atom2835","9980005948361690040563553509426817/928841936888740946183928352000"],["atom3279","27899487/58796"],["atom3494","6805392102769478118017520491/11846466332226098284804800"],["atom3697","36469719/10289300"],["atom3797","6047472745793457491167950361/9477173065780878627843840"],["atom3879","167061073517429156050354052453/284315191973426358835315200"],["atom3953","205779/14699"],["atom3955","12156573/10289300"],[[2,"i",1],"253278256/73495"],[[3,"i",5],"25475141382888054906519933/157952884429681310464064"],["D","9057/58796"],["HF","36275/58796"],["trueU026","111419/117592"],[[0,"e",12],"-327869862894243013983866159673411583/128234567309697701254948680529920"],[[0,"e",13],"-796309339451366119439755542617/27009943237475504089354944000"],[[0,"e",14],"16433130026378625746226822617/1302807730845107517559979877000"],[[0,"e",18],"-27613706913582452988460552681/568630383946852717670630400"],[[0,"e",19],"4162585639772304092806539515429/481372521361640255606377044500"],[[0,"e",20],"-16433130026378625746226822617/521123092338043007023991950800"],[[0,"e",22],"4188210225942631680762458089543397357/6732314783759129315884805727820800"],[[0,"e",24],"3618771791540093135749857/91908834627520812526277240"],[[0,"e",25],"-237460926472287420584443415105749/942524069726278104223872801894912"],[[0,"e",29],"43225710105815178402553700716009/104224618467608601404798390160000"],[[0,"e",30],"-259197148921389078538855145482289753/249344991991078863551289101030400"],[[0,"e",35],"16968018531583279423145443/789764422148406552320320"],[[0,"e",37],"23265768274458407027248017/114886043284401015657846550"],[[0,"e",39],"-4162585639772304092806539515429/10108822948594445367733917934500"],[[0,"e",43],"-16968018531583279423145443/265360845841864601579627520"],[[0,"e",48],"654435093185735091108618353867/756278410649314114501938432000"],[[0,"e",49],"117652511412519443422805347/265360845841864601579627520"],[[0,"e",50],"-16433130026378625746226822617/325701932711276879389994969250"],[[0,"e",51],"-111156932055534093787741353/1838176692550416250525544800"],[[0,"e",52],"-461917130870915758813093557500125523/26929259135036517263539222911283200"],[[0,"e",55],"-16433130026378625746226822617/162850966355638439694997484625"],[[0,"e",56],"3318695819079088382014905/315905768859362620928128"],[[0,"e",59],"553076388167779642999367202239/115805131630676223783109322400"],[[1,"e",23],"-164779083138823102436280699917/18906960266232852862548460800"],[[2,"e",53],"-805379654455825180575704528035768543/128234567309697701254948680529920"],[[4,"e",41],"2270206243556309311031321420741716897/125669875963503747229849706919321600"],[[[1,37],-3,-3],"4773409364104485647057009/4254066059902391894073403680"],[[[1,37],-2,-2],"-368730915753981246268013/94534801331164264312742304"],[[[1,37],-1,-1],"528262147679562078818177/189069602662328528625484608"],[[[1,37],1,-1],"-3560891516652893740049903/567208807986985585876453824"],[[[1,37],1,0],"339290164401192319031/422030363085554751396171"],[[[1,37],2,-2],"491710030725989459931083441/21270330299511959470367018400"],[[[1,37],2,0],"-292613080309404307871461/759654653553998552513107800"],[[[1,37],2,1],"-7474604064020907789416401/159927295485052326844864800"],[[[1,37],3,-2],"368730915753981246268013/15755800221860710718790384"],[[[0,42],-2,-2],"915857215248087482359439/10550759077138868784904275"],[[[0,42],-1,-3],"-1379963829674561138034744161/28360440399349279293822691200"],[[[0,42],-1,-2],"95736597751639455599536861/2836044039934927929382269120"],[[[0,42],-1,-1],"-55321158178893407447273/15005524020819724494086080"],[[[0,42],0,-3],"78551893810284357850949057/9453480133116426431274230400"],[[[0,42],1,-2],"-7274459231432203946140087/196947502773258883984879800"],[[[0,42],1,-1],"18750895633275556039375/5251933407286903572930128"],[[[0,42],2,-2],"-1194094678983229714758815227/14180220199674639646911345600"],[[[0,42],2,1],"607391609813623016312309/94534801331164264312742304"],[[[0,42],2,2],"1138362980745581598697949/45016572062459173482258240"],[[[0,42],3,-3],"-252307244248941438275391529/945348013311642643127423040"],[[[0,42],3,1],"2048914879048652449682833453/113441761597397117175290764800"],[[[0,42],3,2],"20262325752730728687995819237756887/4213227025727328931890299004672000"],[[[0,42],3,3],"1461198775761047658783409273/18906960266232852862548460800"],["_o","2515035/58796"]]''');ct={};chart=[];nn=ne=nc=0
for k,w in prices:
 w=F(w)
 if isinstance(k,list)and isinstance(k[0],list):
  a,i,j=k;a=tuple(a);assert a in [(1,37),(0,42)];ct.setdefault(a,[]).append((i,j,w))
  for e,d in [(0,84),(1,14)]:
   idx=atom(e,a,i,j)
   if idx>=0:chart.append((99*d*w,ie['atom'+str(idx)]))
  continue
 if k=='_o':nr=one;assert w==F(2515035,58796);nc+=1
 elif k=='trueU026':nr=physical['e26'];assert w>0;nn+=1
 elif isinstance(k,str)and k in ('D','HF','W1'):nr=physical[k];assert w>0;nn+=1
 else:
  nr=read(k)
  if isinstance(k,list)and k[1]=='e':ne+=1
  else:assert w>0;nn+=1
 chart.append((w,nr))
cnt=[]
for at,n in [((1,37),95),((0,42),187)]:
 profiles=list(all_hist(at));assert len(profiles)==len(set(profiles))==n
 poly=[sum(w*h[i+3]*(h[j+3]-int(i==j))for i,j,w in ct[at])for h in profiles]
 assert min(poly)>=0;cnt.append((n,sum(x>0 for x in poly)))
assert sum(p for n,p in cnt)==248
assert lin(chart)==lin([(1,G('016')),(1,G('018')),(344,nt['U026'])])
assert 42<F(2515035,58796)<43 and (42+2)==44
print('PASS physical two-site moment signs on all 95+187 histograms without graph pruning:',cnt)
print('PASS unrestricted 138-chart rational identity:',nn,'nonnegative atlas/actual rows,',ne,'universal identities,',nc,'constant;',sum(map(len,ct.values())),'signed pair-moment terms; N016+N018+N026 >=44.')

```

Independent cloud Python -I replay on all three original digest-pinned archives verified every missing pair's mass obstruction, all 282 histogram signs (84 and 164 positive respectively), and the complete exact 138-coordinate identity; exit zero.
