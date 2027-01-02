from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import runpy,sys,json
here=Path(__file__).resolve().parent;args=sys.argv[:];arc=Path(args[1]).resolve()
prev=Path(args[2]).resolve() if len(args)>2 else here.parent/'2027-01-02-native042-one-sided'
hist=Path(args[3]).resolve() if len(args)>3 else here.parent/'2027-01-02-original137-signed-double-grid'
assert sha256((prev/'verify.py').read_bytes()).hexdigest()=='77cc3e47adc415c605486295ba713930f7420408cafaa921db890374ffe8f546'
sys.argv=[str(prev/'verify.py'),str(arc),str(hist)];a=runpy.run_path(sys.argv[0]);sys.argv=args
ar,o,T,E,H,I,Q,h,K,U,D=[a[k]for k in ('ar','o','T','E','H','I','Q','h','K','U','D')]
inc=dict(a['inc']);fix=dict(a['fix']);fix.update(absent024=ar['U024'],fixT=T,noH=H,fixE=E,satG3h=h-3*I-2*Q)
inc['strictNoG1sat']=inc['e042']-924*H-34*T-F(2,3)*E-4*o-7*I
vs=[a['Fano'],a['N'],U,D,I,Q,K,ar['G222'],ar['G020']/2]
ys=[0,752,303,96,28,4,424,0,5329]
q=json.loads((here/'price.json').read_text());aa=list(map(F,q['a']));bb=F(q['b'])
z=bb*o-sum((x*v for x,v in zip(aa,vs)),0*o)
seen=set()
for ty,k,v in q['W']:
 assert (ty,k)not in seen and ty in ('e','i')and F(v)and (ty=='e'or F(v)>0);seen.add((ty,k))
 d=inc if ty=='i'else fix
 z-=F(v)*(d[k]if k in d else a['row'](ty,k))
gap=sum(t*v for t,v in zip(aa,ys))-bb
assert len(seen)==81 and not any(z) and gap==F(59456,2595401)
assert 3*(28+4)==96 and 2*(28+4)+28==92 and 7*28==196
print('verified 81 signed rows in original 221 coordinates, gap',gap)

