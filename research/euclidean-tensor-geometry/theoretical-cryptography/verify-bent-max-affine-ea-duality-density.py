#!/usr/bin/env python3
"""Independent exact polar, slice-Walsh and schedule tests."""
from itertools import product

pairs=((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
def dot(a,b): return (a&b).bit_count()&1
def q(a):
    return ((a&1)*((a>>5)&1))^(((a>>1)&1)*((a>>4)&1))^(((a>>2)&1)*((a>>3)&1))
def star(a): return sum(((a>>i)&1)<<(5-i) for i in range(6))
def qa(a,v): return sum(((a>>k)&1)*((v>>i)&1)*((v>>j)&1) for k,(i,j) in enumerate(pairs))&1
def pol(a,v,w): return qa(a,v)^qa(a,w)^qa(a,v^w)
def lin(col,x):
    q=0
    for i,v in enumerate(col):
        if x>>i&1: q^=v
    return q
def span(xs):
    S={0}
    for x in xs:
        if x not in S: S|={y^x for y in S}
    return S

As=[a for a in range(64) if q(a)]
pols={a:[[pol(a,u,v) for v in range(16)] for u in range(16)] for a in As}
astar={a:star(a) for a in As}
m0=(2,1,8,4)
def fixed_polars(col):
    x,y,z,w=col
    ans=[]
    for a in As:
        t=pols[a]
        B=t[x][y]|(t[x][z]<<1)|(t[x][w]<<2)|(t[y][z]<<3)|(t[y][w]<<4)|(t[z][w]<<5)
        if B==astar[a]: ans.append(a)
    return ans
def alt(col):
    return all(not (col[i]>>i&1) for i in range(4)) and all((col[i]>>j&1)==(col[j]>>i&1) for i,j in pairs)

n=nal=tfix=0
for a in range(1,16):
    for b in range(1,16):
        if b==a: continue
        U={0,a,b,a^b}
        for c in range(1,16):
            if c in U: continue
            V=U|{x^c for x in U}
            for d in range(1,16):
                if d in V: continue
                col=(a,b,c,d)
                fs=fixed_polars(col)
                aa=alt(col)
                assert len(fs)==16 if aa else len(fs)<=6
                n+=1
                nal+=aa
                tfix+=len(fs)
assert (n,nal,tfix)==(20160,28,20160)
print('all linear maps / alternating maps / incident polars:',n,nal,tfix)

AA=fixed_polars(m0)
assert AA==[12,14,18,22,26,28,33,35,37,39,41,43,49,53,57,63]
assert span(AA)==span(a^12 for a in AA)
assert len(span(AA))==32
assert len(span(a^12 for a in As))==64

def walsh(f):
    s=[(-1)**x for x in f]
    d=1
    while d<len(s):
        for w in range(0,len(s),2*d):
            for j in range(w,w+d):
                a,b=s[j],s[j+d]
                s[j],s[j+d]=a+b,a-b
        d*=2
    return s
def quad(a,b): return tuple(qa(a,x)^dot(b,x) for x in range(16))
local={}
table={}
hist=[[0,0] for _ in range(16)]
for a in AA:
    Bs=[]
    for b in range(16):
        f=quad(a,b)
        W=walsh(f)
        assert all(abs(w)==4 for w in W)
        D=tuple(int(w<0) for w in W)
        local[a,b]=(f,D)
        E=tuple(D[x]^f[lin(m0,x)] for x in range(16))
        beta=E[0]
        ll=sum((E[1<<i]^beta)<<i for i in range(4))
        assert all(E[x]==dot(ll,x)^beta for x in range(16))
        hist[ll][beta]+=1
        if (ll,beta)==(0,0): Bs.append(b)
    table[a]=tuple(Bs)
assert {a:len(b) for a,b in table.items()}=={a:(10 if a==33 else 4) for a in AA}
assert hist==[[70,6]]+[[6,6] for _ in range(15)]
print('direct Walsh slice colors incl. affine terms:',2*hist[0][0])

tt=[]
count=0
for t in range(16):
    st=set()
    for (a,b),(f,D) in local.items():
        if all(D[x]==(f[lin(m0,x)^t]^dot(t,x)) for x in range(16)): st.add((a,b))
        count+=1
    assert len(st)==70
    tt.append(frozenset(st))
assert len(set(tt))==16
print('distinct maximizing translate-color sets:',len(tt),count)

# Check minimum weights of nonzero quadratics in small label dimensions.
weights=[]
for r in range(2,5):
    n=1<<r
    mons=[0]+[1<<i for i in range(r)]+[(1<<i)|(1<<j) for i in range(r) for j in range(i+1,r)]
    masks=[sum(1<<v for v in range(n) if v&m==m) for m in mons]
    spanm=span(masks)
    assert len(spanm)==1<<len(mons)
    assert min(p.bit_count() for p in spanm if p)==n//4
    weights.append(len(spanm)-1)
print('quadratic label-polynomial weights:',weights)

# Lift a genuinely nonconstant t(v): construct a degree-five table.
r=3
N=1<<r
polars=(12,14,18,22,33,12,12,12)
assert len(span(polars))==32
from functools import reduce
assert reduce(int.__xor__,polars)!=0
tc=(1,3,8)
t0=4
G=[quad(a,table[a][0]) for a in polars]
def ff(u,v,z): return dot(u,v)^G[v][z^lin(tc,v)^t0]
def decode(x): return x%N,(x//N)%N,x//(N*N)
f=[ff(*decode(x)) for x in range(16*N*N)]
W=walsh(f)
assert all(abs(w)==4*N for w in W)
for x in range(len(f)):
    u,v,z=decode(x)
    us=u^sum(dot(c,z)<<i for i,c in enumerate(tc))
    zs=lin(m0,z)^lin(tc,v)^t0
    swapped=v+N*u+N*N*z
    assert (W[swapped]<0)==bool(ff(us,v,zs)^dot(t0,z))
directions=[]
bits=len(f).bit_length()-1
for a in range(len(f)):
    k=f[0]^f[a]
    b=sum((f[1<<i]^f[a^(1<<i)]^k)<<i for i in range(bits))
    if all(f[x]^f[x^a]==k^dot(b,x) for x in range(len(f))): directions.append(a)
assert directions==list(range(N))
print('lifted EA equation / affine derivative direction counts:',len(f),len(directions))
