# A fixed two-axis 016 signature cannot be repeated without a genuine 020

Zhang, Yongxian

Use the full retained cross-root basis and notation of [the shared L27/016 theorem](https://github.com/mxym/math/commit/07239e19d110e41f7429460f92d6e9d6d16627fe). Let H2 count all actual pairs (directed genuine 016 f, H-root p) at which the two positive and two negative near neighbors occupy two complete signed axes (type two). Different roots count independently. With T6 the total *unoriented unordered physical* pairs of 016 lines with absolute product six,
```
H2 ≤ 8,316 + 2T6 .
```
In particular if there is no 020 then all 8,316 possible signed slots across the graph have capacity one. This is about actual source fields, not just the comparison choices.

Fix a near signature at p. Any two different f,h with this signature align at three positive and three negative points: those four neighbors and the unique remote vertices with the respective pairs of opposite near old parents. Their remote ribbons attaching to a signed near parent can never carry opposite signs in f and h, since a true 016 shore is independent and their near phases agree. Each has only one free-free remote station per shore. Consequently there are at most two opposite-sign collisions in all, one per sign, and f·h≥6−2=4. Its difference then has cost at most 24, so is unit by the station-shift lemma: there are no opposite-sign overlaps. Absolute product above eight and seven are impossible for distinct true 016s. If the product is eight the true common induced four-plus/four-minus cube (K4,4 minus matching) contains both common near positives, which have two common negatives in that cube. But by the deficiency property of an H-root near pair, they have only one old common negative in f. This rules out eight. Thus the product is six and the common vertices are exactly these three of each sign; f−h is a true 020.

For a fixed positive-product pair there is at most *one* such p. This last strengthening can be checked on the 8×8 published old C8 adjacency matrix alone. Take its 56×56 choices of triples A and B (positive/negative shared vertices). For p, choose two K in A and two Q in B. Each must be deficient in the true 016; between K and Q the old restriction is a perfect matching. The remaining v of B must be adjacent to both members of K (their common old negative) and the remaining u of A adjacent to both Q. Check all nine K,Q choices. Among 3,136 ordered pairs of triples, 3,104 have no possible root signature, and 32 have exactly one. For that signature the two K vertices already have their unique interior common negative, so their only other common neighbor recovers p. No other unknown off-support adjacency was postulated; the finite table is replayed by the elementary script. A simpler bound at most two per pair follows from triangle-freeness of the deficiency C8 on the three common positives.

There are 99·binom(7,2)·4=8,316 slots. At one containing n sources the excess n−1 is at most binom(n,2). One unordered pair of physical unoriented lines with product six permits just two matching choices of signs and just one p for either one. This pays the total excess by 2T6. At N020=0, T6 vanishes since the two fields can be signed so their difference costs 20.

**Joint overlap cap and actual rank-38 plane.** Let n_k be the applicable row in 07239e19 giving the maximum number of rooted incidences per oriented f with k type-one roots, and O its selected L27/split overlap. For every λ≥0, with b_λ=max_k(n_k−λ(8−k))/2,
```
O ≤ b_λ N016 + 4158λ + λ T6 .
```
Indeed 2O≤Σ_f n_k; the total number of type-two roots of all f is H2. Under no018/no020 the price at λ=1 is just O≤11N016+4158, simultaneously with 15N016. On the unrestricted rank-38 row λ=1 gives 13N016+4158+T6 in addition to 16N016.

In the weighted frame of 07239e19 add 24O after absorbing the H22 and H24 pair tolls, so replace 70T6 by (70+24λ)T6, the constant by +99792λ, and the N016/2 coefficient by 381+48b_λ. The supplied exact certificates may safely use the weaker 70+48λ: for λ=1 their sole use is the no020 branch where T6=0. For the original 140 coordinates put T*=2(8N016+9N018+N026+B)−110880−L28−L27. Fully rational recomputation gives:
* When N020=0 and N018=0, T*≥50492042/1459 (>34607.29).
* When N020>0, the directed palette has at least two 020s by sign symmetry. With **no absence assumptions**, T*+(44290/5579)N018 ≥192711265/5579 (>34542.25). The exact positive-020 price is 7719/11158 times G020−2; the full-domain version is equivalently T*+(44290/5579)N018 ≥27529078/797+(7719/11158)G020.
The first certificate has 67 named prices, the second has 52. The two archived hashes, positivity and all 140 coordinates are checked over the rationals. On the whole no018/no026 face this proves at least **34,543** genuine selected E≤26 or mixed receipts, and **34,608** if 020 is absent as well. The first bound uses an exhaustive split on the presence of 020 and must not be substituted for an unrestricted affine row. The E payoff uses E26+M+(33/2)N018+2N026+2A≥T*+2T_tree; A≤4N026. The unrestricted R−B price did not improve from adding these rows in the tested relaxation. The quoted numbers are demands, not contradictions or inventory upper bounds for all receipts.

## Exact standard-library verifiers

### core.py
```python
from itertools import combinations as C,permutations
from collections import Counter
M=[53,77,83,106,154,166,169,212]; X=[[v>>i&1 for v in M]for i in range(8)]
de=[[(i,j)for i,j in C(range(8),2) if (sum(X[i][t]*X[j][t]for t in range(8)) if s==0 else sum(X[t][i]*X[t][j]for t in range(8)))==1]for s in (0,1)]
ord={}; cnt=Counter()
for A in C(range(8),3):
 for B in C(range(8),3):
  slots=[]
  for K in C(A,2):
   if K not in de[0]:continue
   w=next(i for i in A if i not in K)
   for Q in C(B,2):
    if Q not in de[1]:continue
    z=next(i for i in B if i not in Q)
    if any(X[i][z]==0 for i in K)or any(X[w][j]==0 for j in Q):continue
    if any(sum(X[i][j]for j in Q)!=1 for i in K)or any(sum(X[i][j]for i in K)!=1 for j in Q):continue
    slots.append((de[0].index(K),de[1].index(Q)))
  if slots:ord[A,B]=slots
  cnt[len(slots)]+=1
print('physical old C8 core signed intersection triple t2 slot witness',cnt)
print('double orders',[(a,b,q)for (a,b),q in ord.items()if len(q)>1][:4])
assert cnt=={0:3104,1:32}
print('PASS: any actual physical source pair and either matched sign orientation gives at most one such root.')
```

### verify.py
```python
"""Exact rank-38 field capacity transfer, original atlas + unres JSON.gz; Python standard library."""
import json,gzip,hashlib,sys
from fractions import Fraction as F
from pathlib import Path
from functools import cache
from math import ceil
p=Path(sys.argv[1]);load=lambda n: gzip.decompress((p/n).read_bytes())
aa=load('atlas.json.gz');bb=load('unres.json.gz')
assert hashlib.sha256(aa).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
assert hashlib.sha256(bb).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'
a=json.loads(aa);b=json.loads(bb); A=dict(a['ie']); N=a['native']
assert len(A)==len(a['ie']) and all(x['name'].startswith('GLOBAL-') for x in b)
C=lambda m:m*(m-1)//2
def cap(v,w,m):return max(v*j+w*C(j)for j in range(m+1))
from itertools import combinations
for size,need in [(5,2),(6,4),(7,6)]:
 pairs=list(combinations(range(size),2)); tested=0
 masks=[sum(1<<x for x in S)for S in combinations(range(size),5)]
 for T in combinations(pairs,need-1):
  neighbors=[0]*size
  for x,y in T:neighbors[x]|=1<<y;neighbors[y]|=1<<x
  assert any(all((neighbors[x]&mask).bit_count()<=1 for x in range(size) if (mask>>x)&1)for mask in masks)
  tested+=1
 assert tested=={5:10,6:455,7:20349}[size]
print('PASS 20814 extremal low-edge labelled graphs; every five-vertex matching obstruction checked.')
certs=json.loads(r'''{"pure":{"bound":"50492042/1459","prices":[["compat(-2, 22, 1)","27358992/1459"],["compat(0, 14, -1)","1224118330828789174086469887/42879507361591509099050"],["mark((2, 36), -2)","60318309942334081808422/14088980990237210132545"],["mark((3, 39), 0)","276445674294057657959318/211334714853558151988175"],["nonneg('W', (-2, 28, -1))","49217256/1459"],["atom29","548096093208514573907220763795639/498186367814787750286791200"],["atom30","64361457176740232576996313/3062821954399393507075"],["atom277","1395646560/1285379"],["atom471","169516116/1459"],["atom546","1737365342108062525223904/3062821954399393507075"],["atom769","25707430272246158116276596/3062821954399393507075"],["atom869","57722130622961564646599481726427/3487304574703514252007538400"],["atom1002","170045568/62737"],["atom1019","252398758881366816120864/612564390879878701415"],["atom1021","18198250283875636063513389105883/1743652287351757126003769200"],["atom1147","1071828441008174549356272/3062821954399393507075"],["atom1196","27392241997717201298394197184/1197563384170162861266325"],["atom1200","504797517762733632241728/612564390879878701415"],["atom1273","283370023888837791233328/161201155494704921425"],["atom1391","1077765002434070264913984/3062821954399393507075"],["atom1610","3555895986720/86120393"],["atom2047","2093469840/1285379"],["atom2093","42658945163047912583808/612564390879878701415"],["atom2265","14370048/62737"],["atom2271","2093469840/1285379"],["atom2423","977796578674983203136/32240231098940984285"],["atom2621","21930838031055480459123114/3062821954399393507075"],["atom2623","18973818211045885422305994/3062821954399393507075"],["atom2671","1655879484706688168928/6448046219788196857"],["atom2674","12339041367236060018025792/3062821954399393507075"],["atom2825","5459230649355845503034481583997/1743652287351757126003769200"],["atom2835","7024657208378290236745156243243/871826143675878563001884600"],["atom2903","616026411000/86120393"],["atom3492","111541210101460101451104/3062821954399393507075"],["atom3879","12799833063197160208536/3062821954399393507075"],["atom3953","199584/62737"],["atom4006","71263500/1459"],["[2,\"i\",1]","91062938589590231441024463/3062821954399393507075"],["[2,\"i\",22]","9967435308648621666669807/12251287817597574028300"],["[3,\"i\",5]","261389242214396152075296/3062821954399393507075"],["W1","60955/376422"],["121cap","507308/62737"],["u26","62275/125474"],["cap:L28","45181/62737"],["cap:L27","61153/62737"],["RootOccup:1:1:670","66/62737"],["[0,\"e\",0]","-111664335012107593716/32240231098940984285"],["[0,\"e\",2]","142330032753049875474378/3062821954399393507075"],["[0,\"e\",3]","17658829653495352039872/3062821954399393507075"],["[0,\"e\",6]","-7948454383799432009485209/318533483257536924735800"],["[0,\"e\",10]","-1934997543074966382936/3062821954399393507075"],["[0,\"e\",17]","-131772187983441225528/3062821954399393507075"],["[0,\"e\",18]","-1598858487238391523144/32240231098940984285"],["[0,\"e\",22]","-14808879983364768172872/161201155494704921425"],["[0,\"e\",25]","-8800707777118232976/161201155494704921425"],["[0,\"e\",29]","71165016376524937737189/6125643908798787014150"],["[0,\"e\",30]","-201008655237601699488/32240231098940984285"],["[0,\"e\",31]","-592649331120/86120393"],["[0,\"e\",35]","-1270827099098085424896/161201155494704921425"],["[0,\"e\",42]","-54068047883832426444/32240231098940984285"],["[0,\"e\",43]","219830225005057210236/3062821954399393507075"],["[0,\"e\",46]","975997268461858891248/161201155494704921425"],["[0,\"e\",48]","-7970460982494655138992729/1274133933030147698943200"],["[0,\"e\",52]","-15952047858872513388/32240231098940984285"],["[3,\"e\",23]","-2031378341097519646848/612564390879878701415"],["no20","-5016685/62737"],["no18","-498134/62737"]]},"pos20":{"bound":"192711265/5579","prices":[["compat(-1, 23, -1)","138798724503493881061/8813715857019234"],["compat(0, 14, -1)","111037786371052236875/3917207047564104"],["mark((3, 39), -1)","38801/14346"],["nonneg('W', (-3, 35, 1))","776936556/799391"],["nonneg('W', (-1, 23, -1))","40298258968538107/79943000970696"],["atom27","21648234092689031/29978625364011"],["atom29","91108809674858041511/3357606040769232"],["atom468","854839656/5579"],["atom471","92547180/797"],["atom812","36422587898227564/209850377548077"],["atom1002","2208384/797"],["atom1084","728451757964551280/209850377548077"],["atom1508","78118441484839510/69950125849359"],["atom1512","1346869680773095/3330958373779"],["atom1610","2213776224/47023"],["atom2102","63493456/16737"],["atom2265","186624/797"],["atom2624","69923649207582239/419700755096154"],["atom2804","368962704/47023"],["atom2824","6182413435415027407/1678803020384616"],["atom2834","122647901537014325/69950125849359"],["atom2835","2473292988538517413/419700755096154"],["atom3199","564478200/5579"],["atom3492","30882129616183343/29978625364011"],["atom3503","98102204537947225/29978625364011"],["atom3657","106402704781074505/5036409061153848"],["atom3812","47039850/5579"],["atom3879","512994195749684/29978625364011"],["atom3953","2592/797"],["atom3961","27804164441685239/359743504368132"],["[2,\"i\",22]","14722812450068297/59957250728022"],["W1","5417/33474"],["121cap","45124/5579"],["HF","516077/50211"],["u26","791/1594"],["cap:L28","4127/5579"],["cap:L27","5435/5579"],["pos20","7719/11158"],["RootOccup:0:0:682","6/5579"],["[0,\"e\",8]","-2802920129655635/2877948034945056"],["[0,\"e\",11]","-19620440907589445/479658005824176"],["[0,\"e\",12]","1338826083774186005/3357606040769232"],["[0,\"e\",13]","70845345208664797/5036409061153848"],["[0,\"e\",16]","-256497097874842/1468952642836539"],["[0,\"e\",18]","333547495429020565/2877948034945056"],["[0,\"e\",29]","-141960064353484213/141019453712307744"],["[0,\"e\",31]","-368962704/47023"],["[0,\"e\",34]","275887189762651351/959316011648352"],["[0,\"e\",36]","21597902416695133/70509726856153872"],["[2,\"e\",53]","977678169966408469/3357606040769232"],["[4,\"e\",41]","2802920129655635/5755896069890112"],["no18","-44290/5579"]]}}''')
for name,d in certs.items():
 extra=2; n=140
 @cache
 def row(tag,k):
  v=(N if tag=='N'else A)[k];assert len(v)==138
  return tuple(map(F,v[:-1]))+(F(0),)*extra+(F(v[-1]),)
 def L(*terms):
  out=[F(0)]*n
  for c,v in terms:
   for i,z in enumerate(v):
    if z:out[i]+=F(c)*z
  return tuple(out)
 G=lambda k:row('N','G'+k); U=L((344,row('N','U026')))
 O=row('N','_o');assert O==(0,)*(n-1)+(1,)
 X=tuple(F(i==137 and extra>0)for i in range(n))
 Y=tuple(F(i==138 and extra>0)for i in range(n))
 e20=L((693*344,row('A','atom468')));e22=L((693*344,row('A','atom471')))
 n22=L((F(99*344,11),row('A',"nonneg('W', (0, 22, -1))"))); aD=L((F(1,2),G('016')))
 phys={'HF':L((1,G('222')),(-1,G('014'))),'W1':L((3,G('024')),(-693*344,row('A','atom474')),(-6,G('121')),(8316,O)),
       '121cap':L((2772,O),(-1,G('121'))),'u26':U,'no18':G('018'),'no20':G('020'),
       'non:L28':X,'max:L28':L((1782,O),(-1,X)),'cap:L28':L((1,G('020')),(-1,e20),(-1,X)),'cap:L27':L((1,n22),(F(-1,2),e22),(-1,Y))}
 def frame(key):
  _,uv,t=key.split(':'); k=int(t);u=F(24 if uv.startswith('(Fraction(24,')else 32);v=F(15,2)
  assert uv==f'(Fraction({u}, 1), Fraction(15, 2), 0)' and u>=v
  p0,p1,ph=[max(70*j+u*C(j)-(u-v)*max(0,2*(j-4))for j in range(m+1))for m in [7,5,6]]
  q0,q1,q2=[cap(48,-u/2,m)for m in [6,5,1]]; qedge=min(q0-q1,(q0-q2)/2)
  rr=cap(30,-2*v,5)
  assert q0>=q1 and p0>=ph and q0-qedge>=q1 and q0-2*qedge>=q2
  return L((3,G('028')),(8,G('026')),(rr/2,G('024')),(q0/2,n22),(p0/2,G('020')),
    (-(p0-p1)/2,e20),(-qedge/2,e22),(381-F(106*k,11),aD),(F(53*k*k,11),O),
    (-(p0-ph)/2,X),(-(q0-q1)/2,Y))
 def get(k):
  if k.startswith('['):
   j,s,i=json.loads(k);tag,v,m=b[j][s][i]
   assert s in ('e','i') and tag[0] in ('cone','color')
   if s=='e':assert tag[0]=='color'
   else:assert F(m)>0
   return L(*[(F(w),row('A','atom'+t))for t,w in v.items()]),s
  if k in phys:return phys[k],('m' if k in ('no18','no20')else 'i')
  if k=='pos20':return L((1,G('020')),(-2,O)),'i'
  if k.startswith('RootOccup:'):
   _,c,lam,t=k.split(':');c,lam,t=map(int,(c,lam,t));assert (name,c,lam,t) in [('pure',1,1,670),('pos20',0,0,682)]
   pk=[30,27,28,25,22,19,16,12,8] if c else [30,31,32,28,24,21,18,13,8]
   d=F(max(f-lam*(8-j)for j,f in enumerate(pk)),2)
   # A deliberately weaker charged bound uses four T6 rather than the certified two T6.
   p0,p1,p6=[max((70+48*lam)*j+96*C(j)-81*2*max(0,j-4)for j in range(m+1))for m in (7,5,6)]
   return L((3,G('028')),(8,G('026')),(15,G('024')),(24,n22),(-24,Y),(F(p0,2),G('020')),(-F(p0-p1,2),e20),(-F(p0-p6,2),X),(381+48*d-F(106*t,11),aD),(F(53*t*t,11)+99792*lam,O)),'i'
  if k.startswith('Frame:'):return frame(k),'i'
  assert k.startswith(('nonneg(','compat(','mark(','atom'));return row('A',k),'i'
 S=L((8,G('016')),(9,G('018')),(1,U),(1,G('337')))
 tar=L((2,S),(-110880,O),(-1,X),(-1,Y))
 terms=[];seen=set();ss=F(0)
 for k,w in d['prices']:
  assert k not in seen;seen.add(k);w=F(w);r,side=get(k)
  if side=='i':assert w>0
  if side=='m' and k=='no18':ss=w
  if k=='no20':assert name=='pure'
  terms.append((w,r))
 bound=F(d['bound'])
 assert L(*terms,(bound,O))==tar
 assert ceil(bound)=={'pure':34608,'pos20':34543}[name]
 assert ss=={'pure':F(-498134,62737),'pos20':F(-44290,5579)}[name]
 print(name,'PASS',n,'coordinates;',len(seen),'prices;',bound,'signed moved 018 multiplier',ss)

```
