from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,sys
X=list(map(F,["9641839/3087", "154940/43659", "77470/114807", "0", "100/71", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "144698915/25388748", "35211200/2115729", "0", "399187/25388748", "459823/3626964", "53288875/50777496", "22280239/3626964", "95266/2115729", "12013369/25388748", "0", "557327/4291056", "13016681/8582112", "8307946529/50777496", "65772941/8582112", "0", "4400365/476784", "81749/34056", "6173029/476784", "6252353/130032", "235486871/7253928", "47633/2145528", "2258279/8582112", "0", "0", "14833/1226016", "394050295/101554992", "1005937/715176", "0", "17478151/101554992", "0", "207211061/25388748", "329089/19866", "214/16401", "478960/100749", "549464/38313", "13690/100749", "0", "272114/100749", "2", "0", "20170/9933", "431617/29799", "0", "180865/2820972", "125/4257", "0", "97037/9933", "1904/1419", "0", "1413835/59598", "0", "2926555/8462916", "34573139/25388748", "13/344", "6197/39732", "0", "17/27477", "0", "2/3311", "0", "0", "0", "7409/6622", "2785/774", "0", "0", "0", "7/302247", "0", "0", "593/3311", "2248/473", "0", "0", "0", "0", "0", "0", "0", "0", "1/29799", "0", "0", "4493431/119196", "7559/693", "24597907/59598", "485298535/357588", "1011877/59598", "0", "10124/1419", "40/473", "7409/17028", "1205749/715176", "553748/4257", "285442/12771", "99/172", "17/2322", "0", "0", "170/2709", "0", "120/43", "1/29799", "0", "232056340/301", "280/473", "231", "0", "99", "0", "0", "107/2", "593/43", "0", "6721/172", "7409/172", "693/86", "0", "1540/43", "0", "1623/86", "0", "1"]))
root=Path(sys.argv[1])
def get(name,sha):
 b=gzip.decompress((root/name).read_bytes());assert hashlib.sha256(b).hexdigest()==sha;return json.loads(b)
a=get("atlas.json.gz","a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459"); b=get("unres.json.gz","cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7")
@lru_cache(None)
def cv(t):return F(t) if t else F(0)
def dot(r):return sum(cv(t)*v for t,v in zip(r,X) if v and t and t!="0")
iv={k:dot(r) for k,r in a['ie']}; nt={k:dot(v) for k,v in a['native'].items() if isinstance(v,list) and len(v)==138}
K=list(iv);assert min(iv[k] for k in K)>=0; pos=len(K);eq=0
for pkg in b:
 assert pkg['name'].startswith('GLOBAL-')
 for ty in ('e','i'):
  for desc,d,w in pkg[ty]:
   if not d or ty=='i' and F(w)<=0:continue
   assert desc[0]=='color'
   v=sum(F(t)*iv['atom'+k]for k,t in d.items())
   if ty=='i':assert v>=0;pos+=1
   else:assert v==0;eq+=1
N16,N18,N20,N26,B,V=(nt['G016'],nt['G018'],nt['G020'],344*nt['U026'],nt['G337'],nt['G121'])
N22=99*344*nt["nonneg('W', (0, 22, -1))"]/11
E20=693*344*iv['atom468'];E22=693*344*iv['atom471']
assert (N16,N18,N20,N26,B,V,N22,E20,E22)==(0,6492,0,0,0,2772,272,0,0)
assert 16*(8*N16+9*N18+N26+B)>=934812+20*N16+10*N26+B+21*(2772-V)+12*N20
assert 47772+21*(2772-V)<=452*N16 + 2652*N20 - 1640*E20 + 176*N22 - 80*E22 + 6*N26 + 15*B
assert nt['G444']==0 and nt['G333']==0 and nt['G228']==4744
def beta(m,t):
 a,b=divmod(m,t);return t*a*(a-1)//2+a*b
m=[1]*(81*530+18*529)+[2]*(81*30+18*31)
assert len(m)==55440 and sum(m)==9*N18 and len(m)-m.count(1)==2988
assert all(sum(beta(s,k) for s in m)==0 for k in (2,5,6))
assert 132*22+4*21==2988 and (132+4)*2==N22
print('PASS 138 coordinates;',pos,'atlas/color nonnegative,',eq,'color equalities; plus three derived inequalities, ten boundary equations.')
print('G222:',nt['G222'], 'native C222:',nt['C222'])
print('PASS E20=E22=0; 0/6492/0/272/0/0, V121=2772, G333=0, G228=4744.')
print('PASS integer slots 52452 singles, 2988 doubles; no triples; 136 e0 lines with just four unused source tickets.')
if '--extra' in sys.argv:
 v=[(k,str(x))for k,x in iv.items() if x<0];print('other labels with negative values:',len(v),v[:50])