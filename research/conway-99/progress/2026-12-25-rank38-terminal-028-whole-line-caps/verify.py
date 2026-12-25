from fractions import Fraction as F
from itertools import combinations
def sq(n,x):
    if not n:
        assert x==0
        return 0
    q,t=divmod(x,n)
    return n*q*q+t*(2*q+1)
def radius(s,u):
    J=s+u;i=8+J;d=226-2*J-F(120**2,71);v=-18+F(19*120,71)
    vals=[]
    for a in range(s*(4+u)+1):
      for b in range(u*(4+s)+1):
        w2=12*i+2*i*i-sq(s,a)-sq(10-2*s,4*(4+u)-a)-sq(u,b)-sq(10-2*u,4*(4+s)-b)
        h=20*i-a-b-F(120*10*i,71)
        L=w2-F((10*i)**2,71)-h*h/d
        assert L>0
        vals.append(23-F(361,71)-v*v/d-(-2*i+F(19*10*i,71)-v*h/d)**2/L)
    return max(vals)
def caps(V):
    out=[]
    B=int(12*V/(64-6*V))
    for a in range(3):
      good=[]
      for b in range(B+1):
        if not b:L=F(7*a,2)
        elif not a:L=F(64*b*b,6*b*b+10*b+4*(b//2))
        else:
            C=6*b*b+10*b+4*(b//2);h=5*a*b
            assert h<=16*b and h<=F(7*a*C,8*b)
            L=F(7*a,2)+(8*b-F(h,2))**2/(C-F(h*h,14*a))
        if L<=V:good.append(b)
      out.append(max(good) if good else -1)
    return out
def parts(n,lo=1):
    if not n: yield [];return
    for k in range(lo,min(4,n)+1):
        for tail in parts(n-k,k): yield [k]+tail
def shortcost(n,ds):
    ans=10*n*(n-1)//2
    for p in parts(n):
        red=[0]*n;off=0
        def edge(u,v):
            red[u]|=1<<v;red[v]|=1<<u
        for k in p:
            for j in range(k-1):edge(off+j,off+j+1)
            if k==4:edge(off,off+3)
            off+=k
        d=[v.bit_count() for v in red];er=sum(d)//2
        if 4 not in p and er>2:continue
        dia=sum(bool(red[u]&red[v]) for u,v in combinations(range(n),2))
        cap=[ds[j] for j in d]
        if min(cap)<0:continue
        edges=[(u,v) for u,v in combinations(range(n),2) if not(red[u]>>v)&1 and not red[u]&red[v]]
        blue=[0]*n;best=[0]
        def grow(j,count):
            if count+len(edges)-j<=best[0]:return
            if j==len(edges):best[0]=count;return
            u,v=edges[j];both=blue[u]&blue[v]
            if (blue[u].bit_count()<cap[u] and blue[v].bit_count()<cap[v] and
                not(blue[u]&red[v] or blue[v]&red[u]) and both.bit_count()<=1 and
                all(not(blue[k]&blue[u] or blue[k]&blue[v]) for k in range(n) if (both>>k)&1)):
                blue[u]^=1<<v;blue[v]^=1<<u;grow(j+1,count+1);blue[u]^=1<<v;blue[v]^=1<<u
            grow(j+1,count)
        grow(0,0)
        ans=min(ans,10*n*(n-1)//2-3*er-2*best[0]+4*dia)
    return ans
r=[radius(0,0),radius(1,0),radius(1,1)]
assert r==[F(4402,587),F(22209,3320),F(97980,16411)]
c=list(map(caps,r));assert c==[[4,3,0],[3,2,-1],[2,1,-1]]
for i,(V,d,n) in enumerate(zip(r,c,(7,5,3))):
    assert int((10+max(3*a+2*b for a,b in enumerate(d) if b>=0))/(10-V))==n
    t=shortcost(n,d); B=int(n*n*V/2)
    print('J',i,'squared radius',V,'local radius-eight caps',d,'cost at',n,':',t,'versus upper',B)
    if i<2:assert t>B
print('PASS: seven-palette all-positive-pair counts on one genuine terminal 028 line <=6,4,3.')
