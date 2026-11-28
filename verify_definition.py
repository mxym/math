"""Mackall's literal all-base definition: independent small-range SymPy check."""
import math
import sympy as sp
from functools import lru_cache

def digits(n,b):
    ds=[]
    while n:
        n,r=divmod(n,b)
        ds.append(r)
    return tuple(ds)
x=sp.symbols("x")
@lru_cache(None)
def classify(ds):
    pol=sp.Poly.from_list(ds[::-1],gens=x,domain=sp.ZZ)
    content,factors=sp.factor_list(pol)
    return int(content!=1),int(sum(m for g,m in factors)>1)
cases=quad=0
summaries={}
nonprimitive=proper_only=0
for n in range(2,601):
    for b in range(2,math.isqrt(n)+1):
        ds=digits(n,b)
        a,r=classify(ds)
        assert a==(math.gcd(*ds)>1)
        nonprimitive+=a
        proper_only+=bool(r and not a)
        if len(ds)==3:
            c,y,A=ds
            delta=y*y-4*A*c
            assert r==int(delta>=0 and math.isqrt(delta)**2==delta)
            quad+=1
        cases+=1
    if n in (100,300,600):
        summaries[n]=(nonprimitive,proper_only)
assert summaries=={100:(45,191),300:(280,843),600:(842,2085)}
print("PASS: literal-definition pairs =",cases,"quadratics =",quad)
print("cumulative (nonprimitive, primitive reducible):",summaries)
