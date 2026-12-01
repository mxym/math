"""Exact replay: programmable H, simple expander lift, and raw/Chebyshev gap."""
from math import comb
from fractions import Fraction

def bit(x,j):
    return (x>>j)&1

def had(v,j):
    f=1<<j
    return [v[x&~f]+(1-2*bit(x,j))*v[x|f] for x in range(len(v))]

def phase(v,controls):
    return [(-a if all(bit(x,k) for k in controls) else a)
            for x,a in enumerate(v)]

def optional_cn(v,c,t,enabled):
    v=had(v,t)
    if enabled:
        v=phase(v,(c,t))
    return had(v,t)

def optional_h_pair(v,enabled):
    for i in range(3):
        if enabled:
            v=phase(v,(0,1))
        if i<2:
            v=had(had(v,0),1)
    for c,t in ((0,1),(1,0),(0,1)):
        v=optional_cn(v,c,t,enabled)
    return v

def test_macro():
    for x in range(4):
        e=[int(x==y) for y in range(4)]
        assert optional_h_pair(e,False)==[32*v for v in e]
        assert optional_h_pair(e,True)==[16*v for v in had(had(e,0),1)]

M=5
ACTIVE=4*M
L=8
L2=L*L
LAY=11
NTOT=2*LAY*L2

def clock(accept):
    # C=H0 Z^accept H0. For forward/reflection collect phases on the
    # inputs to their adjacent Hadamards. The last H1 is independent.
    hs=[0,0,0,0,1]
    ds=[False,accept,True,accept,False]
    rows=[{} for _ in range(L2)]
    for t,(h,d) in enumerate(zip(hs,ds)):
        for x in range(4):
            for k in (0,1):
                y=(x&~(1<<h)) | (k<<h)
                s=1-2*((bit(x,h)*k)^(int(d)*bit(x,0)))
                u=4*t+x
                v=4*((t+1)%M)+y
                rows[u][v]=s
                rows[v][u]=s
    R=L2-ACTIVE
    for v in range(ACTIVE,L2):
        for offset in (1,-1,2,-2):
            rows[v][ACTIVE+(v-ACTIVE+offset)%R]=1
    assert all(len(r)==4 for r in rows)
    return rows

def base(v,i,direction):
    x,y=divmod(v,L)
    if i in (1,2):
        x=(x+direction*(2*y+i-1))%L
    else:
        y=(y+direction*(2*x+i-3))%L
    return L*x+y

def shell(v,a):
    for i in range(1,5):
        for sign in (-1,1):
            yield base(v,i,sign),(a+sign*i)%LAY
    yield v,(a+5)%LAY
    yield v,(a-5)%LAY

def label(v,a,s):
    return 2*(v*LAY+a)+s

def lift(A):
    G=[[] for _ in range(NTOT)]
    for v in range(L2):
        for a in range(LAY):
            for s in range(2):
                row=G[label(v,a,s)]
                row.extend(label(w,a,s^(val<0)) for w,val in A[v].items())
                row.extend(label(w,b,t) for w,b in shell(v,a) for t in (0,1))
    for i,row in enumerate(G):
        assert i not in row and len(set(row))==24
        assert all(i in G[j] for j in row)
        assert {j^1 for j in row}==set(G[i^1])
    return G

def multiply(G,v):
    return [sum(v[j] for j in row) for row in G]

def scaled_cheb(G,m):
    v0=[int(i==0) for i in range(len(G))]
    v1=multiply(G,v0)
    for _ in range(1,m):
        v0,v1=v1,[2*a-8*b for a,b in zip(multiply(G,v1),v0)]
    return v1[0]-v1[1]

def true_signed(A,m):
    v=[int(i==0) for i in range(ACTIVE)]
    for _ in range(m):
        v=[sum(s*v[j] for j,s in A[i].items()) for i in range(ACTIVE)]
    return v[0]

def test_expander():
    A0,A1=clock(False),clock(True)
    assert all(r.keys()==s.keys() for r,s in zip(A0,A1))
    plus,minus=lift(A0),lift(A1)
    for a,b in zip(plus,minus):
        assert sorted(w//2 for w in a)==sorted(w//2 for w in b)
    assert scaled_cheb(plus,M)==2**(M+(M-1)//2)
    assert scaled_cheb(minus,M)==-2**(M+(M-1)//2)
    m=16*M*M+1
    factor=sum(comb(m,k) for k in range(m+1) if (2*k-m)%M==0)
    assert Fraction(factor,1<<m)>Fraction(1,32*M)
    assert true_signed(A0,m)==2**((m-1)//2)*factor
    assert true_signed(A1,m)==-2**((m-1)//2)*factor
    # Finite replay of ordinary endpoint-law coupling with the full G.
    x=[int(i==0) for i in range(NTOT)]
    y=x.copy()
    for t in range(8):
        assert sum(abs(a-b) for a,b in zip(x,y))<=2*4**t
        assert all(x[i]+x[i^1]==y[i]+y[i^1] for i in range(0,NTOT,2))
        x,y=multiply(plus,x),multiply(minus,y)

if __name__=="__main__":
    test_macro()
    test_expander()
    print("Exact optional-H/dummy gadget, unsigned-sector equality, and simple 24-degree lifts")
    print("Exact opposite Chebyshev biases, length-401 raw contrast, and endpoint-law bounds")
