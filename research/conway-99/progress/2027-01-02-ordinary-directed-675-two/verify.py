"""Integral two-case extension of the directed-transfer certificate."""
import sys
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
srcp=Path(sys.argv[1]).resolve() if sys.argv[1:] else Path(__file__).resolve().parent.parent/'2027-01-02-ordinary-directed-675'
if sys.argv[1:]:del sys.argv[1]
s=(srcp/'verify.py').read_text();assert sha256(s.encode()).hexdigest()=='d72520157eabbeaacc26b5e8641dd92a75fd693464b19933f66302118b634e23'
assert sha256((srcp/'smalltips.inc').read_bytes()).hexdigest()=='e9ed4f1ec38cb37fa385e2f93f878093d71353f22ea829df20846b63344380ad'
tail='with TemporaryDirectory()as td:\n vals=ver(Path(td))';assert s.count(tail)==1;s=s.split(tail)[0]
N={'__file__':str(srcp/'verify.py')}
exec(compile(s,str(srcp/'verify.py'),'exec'),N)
R=[
(0,0,138,{'a0':10266,'zero':56461,'hot0':128422,'w0':804851},(-20806,0,0,8981),[(22,12,7,12,0,113434),(23,11,11,12,19,47393),(23,11,12,12,20,19392)]),
(0,0,139,{'a0':539344,'zero':65828,'hot0':394828},(-25960,0,0,-8976),[(22,12,7,12,0,37939),(23,11,11,12,19,54937),(23,11,12,12,20,45177)])]
N['rows']=R;N['rate']={i:v for i,v in N['rate'].items()if any(i in r[3]for r in R)}
with TemporaryDirectory()as td:vals=N['ver'](Path(td))
r=next(x for x in N['H'] if x[0]==12)
k8=N['BASE']+N['cen'](97*(-156901200)+7*r[3]+24*r[4]+3*r[6]-8*r[7],40000)
K=min(vals[:2]+[k8,1981169,1981130,1981133,1985188,2000545,1981744,2062417,1995272,1981261,2012461,1982837,1982154,1989412,1984092])
assert K>1981073 and K+292*(300+75-28)-18600*25+2*964>2399*675
print('PASS: e2 eight-single',k8,'K>=',K,'; at 675 the rank38 two-018 population is impossible.')
