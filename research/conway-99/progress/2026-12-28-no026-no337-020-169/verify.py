from pathlib import Path
from fractions import Fraction as F
from math import comb
import base64,gzip,runpy,json,sys,contextlib,io
P=Path(__file__).resolve().parent
if len(sys.argv)==5:
 prev=Path(sys.argv[1]);sys.argv=sys.argv[:1]+sys.argv[2:]
else:
 assert len(sys.argv)==1;prev=P.parent/'2026-12-28-no026-no337-020-168'
with contextlib.redirect_stdout(io.StringIO()) as out: t=runpy.run_path(str(prev/'verify.py'))
assert '6364 integer stock pairs' in out.getvalue()
cs=json.loads(gzip.decompress(base64.b64decode(b''.join(x.read_bytes()for x in sorted(prev.glob('prices.b64.*'))))))
central=[x for x in cs if x['cap']==167];assert len(central)==1;v=central[0]
assert [v[i]for i in ('lo','hi','jmin','jmax')]==[2,2,0,2]
assert len(cs)==24 and all(x['cap']==168 and F(x['value'])>168 for x in cs if x is not v)
lam=F(next(w for ty,n,w in v['rows'] if (ty,n)==('i','orth20')))
assert lam==F(9094599800978195894926491514524,5131762820336808264169756341669043)
lo=F(5*167*168,12)-(168-F(v['value']))/lam
assert lo>11642
R=dict(t['R']);K=dict(t['K']);o=t['o'];D=t['D'];J=t['J'];Q=t['v'][(20,20,32),0];L=t['L'][20];a=t['a'];g=t['g'];W=t['W']
R['orth20']=70*L-Q;R['odd']=R['odd5/20,0,1,1,-1'];R['edgeUnion']=(2772-2*(32*2-5))*o-g
R['Jup']=2*o-J;R['Jlo']=J;R['trXtrue']=W;K['dEq']=D-2*o;K['bEq']=sum(t['b'].values())-o;K['Lfix']=L-168*o
cert=json.loads((P/'a8.json').read_text());acc=F(cert['value'])*o;seen=set()
for ty,n,w in cert['rows']:
 w=F(w);assert (ty,n)not in seen and w;seen.add((ty,n));assert ty=='e' or ty=='i' and w>0
 acc+=w*(K if ty=='e' else R)[n]
assert len(seen)==136 and len(o)==221 and acc==-a[8]
hi=-F(cert['value']);assert hi==F(857070583546781070317092090137,66892439224493436811829627)<12813
for s in range(1,29):
 assert sum(max(0,s-j)for j in range(12))>234-F(6,5)*(s-28)**2
assert F(2,5)*168**2<11643 and 11643-11*167==9806 and 3*9806>12812+11760
print('PASS 23 old strict cells; central Turan term unsuppressed gives Q >=',lo,'; new 136 original-221 rows give a8 <=',hi)
print('PASS six actual finite directions; 28 minima, <=11 off-basis axes; required Q_Y>=9806, allowed Q_Y<=8190. No026,B=0 => L>=169.')
