"""Integer consequences. Does not replace the physical graph verifier."""
from math import comb
def rows():
    for f in range(27):
        first=3 if f==26 else 0
        last={26:13,25:28}.get(f,3*f//2)
        degree=1 if f==26 else 3
        for h in range(first,last+1):
            for t in range(f+1):
                if degree*t<2*h:continue
                b=1976524+292*(comb(f,2)+2*f-h+t)-18600*f
                yield (f,h,t,b)
R=list(rows())
for cap,minimum,k in [(26,1603884,669),(25,1611096,672),(24,1621228,676)]:
    base=min(b for f,h,t,b in R if f<=cap)
    assert base==minimum and (base+2398)//2399==k
    assert base+1928>2399*k
    possible=[(f,h,t)for f,h,t,b in R if f<=cap and b<=2399*k]
    with_one=[(f,h,t)for f,h,t,b in R if f<=cap and b+964<=2399*k]
    assert {f for f,h,t in possible}=={cap}
    if cap==26:
        assert max(h for f,h,t in possible)==6
        assert with_one==[(26,3,6)]
    if cap==25:
        assert min(h for f,h,t in possible)==18
        assert min(h for f,h,t in with_one)==27
    if cap==24:
        assert not with_one
    print(cap,k,base,2399*k-base)
print("PASS isolation prices")
