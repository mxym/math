"""Exact upper endpoint: LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT."""
from fractions import Fraction
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
from math import ceil, floor
import gzip, json, sys

assert len(sys.argv)==9
here=Path(__file__).resolve().parent
low,old,*inputs=map(Path,sys.argv[1:])
source=low.read_bytes()
assert sha256(source).hexdigest()=="f1f45be4aeb0be75487246de0217ca0bb68d601866fea3d0ec2124f4bca08b05"
sys.argv=[str(low),str(old),*map(str,inputs)]+["unused"]*5
env={"__file__":str(low)}
exec(compile(source.decode().split("\nexpected={")[0],str(low),"exec"),env)
manifest=json.loads((here/'manifest.json').read_text())
points=sorted({int(t.split(':')[0]) for t in manifest})
assert points==list(range(points[0],100197)) and points[0]>=100173
assert set(manifest)=={f'{n}:{g}' for n in points for g in (0,1)}
# All forms are physical integral statistics or the parameterizations
# already checked in LOW99381; phase4 applies only in the present T=0 chart.
allowed=('G014half','L20','L125','L127','L226','L16','Crel2','Crel1','PV','PI','PP','PU','PL','i','parp','modG335','modc','modK','Spar','modJ','G333','G335','modS','modG333','G123','C137int','J0','P','D','NminS','X','Delta125half','G125raw',*[f'm{j}' for j in range(11)])
for residue in range(7):
    assert min(n for n in range(35) if (n>=26 or n%5==0) and n%7==5*residue%7)==5*residue
for flag in (0,1):
    O,iq,wf,project=env["make_package"](1,flag,points[0],100196)
    one=tuple(project(O))
    R=lambda x:type(one[0])(str(x))
    forms={name:tuple(project(wf[name])) for name in (*allowed,"B")}
    for point in points:
        floor335=5*(point%7)
        iq["B.floor"]=wf["B"]-point*O
        iq["B.ceil"]=point*O-wf["B"]
        iq["G335.floor.mod5"]=wf["G335"]-floor335*O
        @lru_cache(None)
        def r(name):return tuple(project(iq[name]))
        def add(x,y,c):return tuple(a+c*b for a,b in zip(x,y))
        def check(target,cert,equalities):
            constant,positive,signed=cert
            accum=tuple(R(constant)*a for a in one)
            for name,coef in positive:
                assert Fraction(coef)>0
                accum=add(accum,r(name),R(coef))
            for name,coef in signed:
                assert name in equalities
                row=add(forms[name],one,-equalities[name])
                accum=add(accum,row,R(coef))
            assert accum==target
            return Fraction(constant)
        observed=[]
        def walk(tree,ctx):
            k,l,u,children=tree
            assert k in allowed and k not in ctx
            a=ceil(check(forms[k],l,ctx))
            b=floor(-check(tuple(-x for x in forms[k]),u,ctx))
            assert len(children)==max(0,b-a+1)
            observed.append((k,a,b))
            for value,child in zip(range(a,b+1),children):
                walk(child,{**ctx,k:value})
        raw=(here/f"mod5-top-{point}-{flag}.json.gz").read_bytes()
        expected,nn,ne=manifest[f"{point}:{flag}"]
        assert sha256(raw).hexdigest()==expected
        walk(json.loads(gzip.decompress(raw)),{"B":point})
        assert len(observed)==nn and sum(b<a for _,a,b in observed)==ne
        print(point,"G",flag,"exact nodes",nn,"empty",ne,flush=True)
print(f"Every endpoint from {points[0]} through 100196 excluded; B <= {points[0]-1}.")
