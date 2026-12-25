from tempfile import TemporaryDirectory
from pathlib import Path
import sys,subprocess,shutil
from itertools import product
from math import comb
src=Path(__file__).resolve().parent
# True 022 unit vectors reduce to norm 1 lines in the anisotropic binary plane over F7.
# More directly for two vectors of equal nonzero norm 1, choose the first as (1,0)
# in an orthogonal coordinate system normalized to the same unit coefficient.
inprod={p for p,q in product(range(7),repeat=2)if (p*p+q*q)%7==1}
assert inprod=={0,1,2,5,6}
assert [(r0,r1,r2,r3)for r0,r1,r2,r3 in product(range(12),repeat=4)if r0+r1+r2+r3==11 and r1+2*r2+3*r3==20 and r2+3*r3<=10] in [sorted([(0,2,9,0),(1,0,10,0),(0,3,7,1)])]
assert 4*5==20 # numerical identity only; four endpoints each see five negatives
with TemporaryDirectory() as td:
    root=Path(td)
    for s in ('cores.py','canon.py','fill.cpp'):shutil.copyfile(src/s,root/s)
    run=lambda args,**kw:subprocess.run(args,cwd=root,check=True,**kw)
    run([sys.executable,'-B',str(root/'cores.py')]);run(['c++','-std=c++17','-O2','fill.cpp','-o','fill']);
    with (root/'out.txt').open('w') as o,(root/'counts.txt').open('w')as c:run([str(root/'fill'),'block22.in'],stdout=c,stderr=o)
    raw=[list(map(int,l.split()))for l in(root/'counts.txt').read_text().splitlines()];assert len(raw)==147 and [sum(z[i]for z in raw)for i in (2,3,4)]==[13274,7406,7406]
    run([sys.executable,'-B',str(root/'canon.py')]);
    if len(sys.argv)==2:
        out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
        for s in ['block22.in','boards.txt','counts.txt']:shutil.copyfile(root/s,out/s)
