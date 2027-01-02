"""Cross the two catalogs on a common ordinary axis, keeping all orthogonal pairs."""
from pathlib import Path
import hashlib
import sys
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
p=Path(__file__).resolve().parent.parent
B=p/'2027-01-02-mixed-two-disjoint-edges'
C=p/'2027-01-02-mixed-path-and-two-pin-disjoint'
G=p/'2027-01-02-mixed-path-four-unique-ordinary'

def pin(b,h):
    assert hashlib.sha256(b).hexdigest()==h
    return b

def load(d,h,stop=None):
    fn=d/'verify.py'
    code=pin(fn.read_bytes(),h)
    if stop:
        assert code.count(stop)==1
        code=code[:code.index(stop)]
    old=sys.argv
    sys.argv=[str(fn)]
    ns={'__file__':str(fn),'__name__':'__main__'}
    exec(compile(code,str(fn),'exec'),ns)
    sys.argv=old
    return ns

if len(sys.argv)==1:
    b=load(B,'d2074ea51960036a6b0bc7b98a5cfb302d548780bdbb5e3344b8fadb0f13bd44')['data']
    c=load(C,'e027b8cfe2494fcc3124b8a0313a140a215f88bad42c8b4ed40bc8ed740a039b',
           b'with TemporaryDirectory()as td:')['raw']
else:
    assert len(sys.argv)==3
    b,c=[Path(f).read_bytes() for f in sys.argv[1:]]
pin(b,'05365946a04eb784ac3e08f18a269964298563390f058ebf9a7fe130833eeabb')
pin(c,'27a1cfe5273e5415f66e82207c3315d9a13c0e437332abdb790277166cc18f87')
u=iter(b.decode().splitlines());v=iter(c.decode().splitlines())
assert next(u)==next(v)=='243'
lines=['243'];expected=[];total=0
for _ in range(243):
    h,x,*d=next(u).split()
    k,y,z,*m=next(v).split()
    assert h==k and d==m
    lines.append(' '.join([h,x,y,*d]))
    lines.extend(next(u) for j in range(int(x)))
    lines.extend(next(v) for j in range(int(y)))
    for j in range(int(z)):next(v)
    total+=int(x)*int(y)
    expected.append(f'HOST {h} {x} {y} 0 {total}')
assert next(u,None)==next(v,None)==None and total==575040
inp=pin(('\n'.join(lines)+'\n').encode(),'cdceaa1d197185f838c441feb3689a3f51ad1b9b3044d25554cadc0ed1132c66')
src=pin((C/'cross.cpp').read_bytes(),'aed6748a18088dc593cb1d30abb68153e25cdd17554f694ea3ceff43962a2ca3')
geo=G/'geometry.cpp'
pin(geo.read_bytes(),'2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8')
assert src.count(b't.go(511,')==1 and b'types[9][4]={{1,1,1,1},' in src
with TemporaryDirectory() as td:
    f=Path(td)/'orth.cpp';exe=Path(td)/'run'
    f.write_bytes(src.replace(b't.go(511,',b't.go(1,'))
    subprocess.run(['g++','-O3','-std=c++17',str(f),str(geo),'-o',str(exe)],check=True)
    out=subprocess.check_output([exe,'1'],input=inp).decode().splitlines()
    assert out==expected
print('PASS: 243 hosts, 575040 orthogonal comparisons, no ordinary has both kinds of partners.')
