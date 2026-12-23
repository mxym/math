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
 assert k.startswith(('atom','nonneg(','compat(')) or k in ("('comp', 0, (-7, 77, 1, 1))","('mark2', 0, 'tri', -1, 0)","mark((3, 39), -1)","mark((3, 39), 0)")
 return vec(ie[k])
prices=json.loads(r'''[["('comp', 0, (-7, 77, 1, 1))","552027/352"],["compat(-1, 23, -1)","829565/96"],["mark((3, 39), -1)","6115/10752"],["mark((3, 39), 0)","37711/53760"],["nonneg('W', (-2, 28, -1))","78045/4"],["nonneg('C', (-2, 22, 0))","624265553/2311680"],["nonneg('C', (-2, 36, -1))","693/16"],["atom26","39655/16"],["atom29","5332283051/31680"],["atom113","39655/8"],["atom619","297/8"],["atom713","297/10"],["atom870","138406051/19888"],["atom1004","921752601/4887040"],["atom1005","921752601/2443520"],["atom1017","22747193/15840"],["atom1196","22747193/7920"],["atom1201","138406051/9944"],["atom1266","64113/424"],["atom1299","64113/848"],["atom1610","59598/23"],["atom1875","59598/23"],["atom2047","428420223/610880"],["atom2237","2709/212"],["atom2271","38947293/53120"],["atom2622","320383/7920"],["atom2623","1949381/9944"],["atom2804","670447701/1221760"],["atom2825","320383/7920"],["atom2834","5848143/9944"],[[2,"i",1],"39655/8"],["121cap","443/96"],["double121","1/96"],["fanH","455831/66048"],["pure16","-15"],["pure26","-7/8"],["pure18","-65/4"]]''');nn=ne=0
for k,w in prices:
 if (isinstance(k,list)and k[1]=='e') or (isinstance(k,str)and k.startswith('pure')):ne+=1
 else:assert F(w)>0;nn+=1
bound=F(1433717,16)
assert lin([(F(w),read(k))for k,w in prices]+[(bound,one)])==G('337')
assert F(89607)<bound<F(89608)
print('PASS',nn,'positive',ne,'signed (3 explicit shell transfers), independent whole 138 chart, real G222 >= G014, pure B >= 89608')
