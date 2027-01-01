"""Integer check for aligned pairs of total load at least nineteen."""
from itertools import product
from math import comb
def L(n):return comb(n,2)-max(0,n-6)
def profiles(k,a):
    for c in range(2,k-1):
        for r in range(min(a,k-2-c)+1):
            if 3*a>L(c+r):continue
            D=L(c)-3*a+2*r
            if D<0:continue
            yield c,r,D
def rows(k,s):
    for a in range(10,24):
        for b in range(max(1,19-a),min(23-a,a)+1):
            for (c,r,D),(d,t,E) in product(profiles(k,a),profiles(k,b)):
                h=s-c-d
                g=k-2-c-r
                f=k-2-d-t
                u=h-2*a-r
                v=h-2*b-t
                if g>2*u or f>2*v:continue
                yield a,b,c,d,r,t,D,E,g,f,u,v

def survivors(k):
    first=list(rows(k,38))
    kept=[]
    # h0 residual incidences at vertices having no contact on that side
    for p in first:
        a,b,c,d,r,t,D,E,g,f,u,v=p
        if g and d-2-E>=3 and u<max(2,g,2*g-comb(g,2)):continue
        if f and c-2-D>=3 and v<max(2,f,2*f-comb(f,2)):continue
        if g==2 and u==1 and E<2*(d-4)-1:continue
        if f==2 and v==1 and D<2*(c-4)-1:continue
        kept.append(p)
    print(k,len(first),len(kept))
    return kept
if not __debug__: raise RuntimeError('enable assertions')
for k in (12,13,14):
    # The initial bounds are monotone in s, before testing tight gaps.
    assert not list(rows(k,37))
    keep=survivors(k)
    assert len(keep)=={12:7,13:2,14:2}[k]
    for p in keep:
        a,b,c,d,r,t,D,E,g,f,u,v=p
        rx,ry=max(0,r-2*u),max(0,t-2*v)
        if k==12:
            assert rx or ry or (g and u==1) or (f and v==1)
            continue
        assert g==f==0
        if rx*(d-6)>2*E or ry*(c-6)>2*D:continue
        assert k==13 and p==(10,9,9,7,2,4,7,1,0,0,0,0)
        h=38-c-d
        pool=k-2-r-t
        assert h-2*(r+t)==comb(pool,2) and b-t>2*r
# If two large mate pairs occur on <=13 tips and m<=22,
# all four cross edges occur four times, so both side degrees c,d are >=9.
for k in [12,13]:
    for s in (38,39):
        for a,b,c,d,r,t,*_ in rows(k,s):
            assert 2*c+r<20 or 2*d+t<20
assert 4*19<=4*22<5*19
print('PASS 19: s>=38; s>=39 for k>=13 or m>=22; m<=22')
