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
point=100198
# By the fixed-H mod-5 support gap, G335<26 would be a multiple of five.
# Its global congruence is G335=5B (mod 7).
for residue in range(7):
    assert min(n for n in range(35) if (n>=26 or n%5==0) and n%7==5*residue%7)==5*residue
floor335=5*(point%7)
assert floor335==0
allowed=("G014half","L20","Crel2","Crel1","PV","PI","i","parp","modG335")
hashes=("cfdc8d706a85d92d077cd9c5c197d8e9dcbb7d60f5c51f26440d7971fa82389b","e7c7f693c9b290d16247a110f967acd7631d455372bb8c64c4372cf5549e9e90")
for flag in (0,1):
    O,iq,wf,project=env["make_package"](1,flag,point,point)
    iq["G335.floor.mod5"]=wf["G335"]-floor335*O
    one=tuple(project(O))
    R=lambda x:type(one[0])(str(x))
    forms={name:tuple(project(wf[name])) for name in (*allowed,"B")}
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
    raw=(here/f"mod5-top-100198-{flag}.json.gz").read_bytes()
    assert sha256(raw).hexdigest()==hashes[flag]
    walk(json.loads(gzip.decompress(raw)),{"B":point})
    assert len(observed)==23 and sum(b<a for _,a,b in observed)==6
    print("G",flag,"verified exact:",observed,flush=True)
print("B=100198 excluded on the rank-38 terminal six-family face.")
