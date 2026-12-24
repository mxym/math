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
certs=json.loads(r'''{"both":{"bound":"2117734876/60383","prices":[["compat(-1, 23, -1)","8507795086731928021255977/849508953453641877406"],["compat(0, 14, -1)","351485531359289682902660187/5946562674175493141842"],["mark((3, 39), -1)","12522520937707485598579/4672299243995030325733"],["atom29","784466341283107423804212293/1699017906907283754812"],["atom434","3775689527692116432965105/2548526860360925632218"],["atom468","5470951288803/99933865"],["atom471","6946256163/60383"],["atom769","2846640005211814887841367/1274263430180462816109"],["atom775","5462961273/301915"],["atom870","10503490074193406911142308549/1247928652623399917909414"],["atom879","4553903562516/99933865"],["atom1001","203109984/1147277"],["atom1006","47509450715496/9137215943"],["atom1017","2173967745633292412894370/424754476726820938703"],["atom1147","402850480697656883240209/849508953453641877406"],["atom1173","22900238834088/9137215943"],["atom1201","10503490074193406911142308549/623964326311699958954707"],["atom1313","721988851121723240241613/424754476726820938703"],["atom1336","3417946094640/9137215943"],["atom1391","670184886419144634987085/424754476726820938703"],["atom1610","1593030877090884/45686079715"],["atom1813","425117732740260952068432/424754476726820938703"],["atom1875","3125838506795928/45686079715"],["atom1907","10195979733965285980275024/424754476726820938703"],["atom2035","34328448/1147277"],["atom2336","1026231788736/99933865"],["atom2424","324008965676942245679532/424754476726820938703"],["atom2621","13402908002089934853489275521/2495857305246799835818828"],["atom2623","13994653921762802848483208397/2495857305246799835818828"],["atom2624","2463195106167468892747486/424754476726820938703"],["atom2634","42759657864/99933865"],["atom2835","1240480040574525387679812/424754476726820938703"],["atom2837","70852955456710158678072/424754476726820938703"],["atom3108","5721408/1147277"],["atom3367","147379861345781681908823/424754476726820938703"],["atom3650","44170624220569/91372159430"],["atom3820","53756429188/9137215943"],["atom3965","46542682034916564150605/1699017906907283754812"],["[2,\"i\",1]","5693280010423629775682734/424754476726820938703"],["[3,\"i\",5]","30943996305821047464099/424754476726820938703"],["W1","58601/362298"],["121cap","488476/60383"],["HF","731724/60383"],["u26","59921/120766"],["cap:L27","699311/724596"],["Frame:(Fraction(96, 5), Fraction(15, 1), 0):593","6277/34780608"],["Frame:(Fraction(96, 1), Fraction(15, 1), 0):593","31739/34780608"],["[0,\"e\",2]","451554426937753972983178/16565424592346016609417"],["[0,\"e\",10]","-44462794572753655568911/2548526860360925632218"],["[0,\"e\",13]","-231674798127782715594875/1699017906907283754812"],["[0,\"e\",16]","729030095785812345035/2548526860360925632218"],["[0,\"e\",17]","-64201500142881128741/5097053720721851264436"],["[0,\"e\",29]","515458118181940762189837/265046793477536265750672"],["[0,\"e\",38]","729030095785812345035/1274263430180462816109"],["[0,\"e\",43]","-898992776790920753557/5097053720721851264436"],["[0,\"e\",47]","9765950150068697430643/424754476726820938703"],["[0,\"e\",48]","-17801901907769669173645/20388214882887405057744"],["[0,\"e\",49]","1581096865721825115111/3398035813814567509624"],["[2,\"e\",23]","-843487564960835222358/424754476726820938703"],["no18","-479302/60383"]]}}''')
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
  _,uv,t=key.split(':');k=int(t);u={'(Fraction(96, 5), Fraction(15, 1), 0)':F(96,5),'(Fraction(96, 1), Fraction(15, 1), 0)':F(96)}[uv];v=F(15)
  assert k==593 and u>=v
  p0,p1,ph=[max(70*j+u*C(j)-(u-v)*max(0,2*(j-4))for j in range(m+1))for m in [7,5,0]]
  q0,q1,q2=[cap(48,-u/2,m)for m in [6,5,1]]; qedge=min(q0-q1,(q0-q2)/2)
  rr=cap(30,-2*v,5)
  assert q0>=q1 and p0>=ph and q0-qedge>=q1 and q0-2*qedge>=q2
  return L((3,G('028')),(8,G('026')),(rr/2,G('024')),(q0/2,n22),(p0/2,G('020')),
    (-(p0-p1)/2,e20),(-qedge/2,e22),(381-F(106*k,11),aD),(F(53*k*k,11),O),
    (-(p0-ph)/2,X),(-q0/2,Y))
 def get(k):
  if k.startswith('['):
   j,s,i=json.loads(k);tag,v,m=b[j][s][i]
   assert s in ('e','i') and tag[0] in ('cone','color')
   if s=='e':assert tag[0]=='color'
   else:assert F(m)>0
   return L(*[(F(w),row('A','atom'+t))for t,w in v.items()]),s
  if k in phys:return phys[k],('m' if k in ('no18','no20')else 'i')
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
 assert ceil(bound)==35072
 assert ss==-F(479302,60383)
 print(name,'PASS',n,'coordinates;',len(seen),'prices;',bound,'signed moved 018 multiplier',ss)
