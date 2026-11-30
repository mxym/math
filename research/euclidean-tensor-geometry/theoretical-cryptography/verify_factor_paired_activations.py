"""Exact replay of paired rank-one activation certificates; Python stdlib only."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode, not -O.")
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from fractions import Fraction
from random import Random

def ix(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x^=b

def parity(x):return x.bit_count()&1

def rank(rows):
    basis={}
    for v in rows:
        while v and v.bit_length() in basis:v^=basis[v.bit_length()]
        if v:basis[v.bit_length()]=v
    return len(basis)

def pair(A,x,y):return sum(parity(A[i]&y) for i in ix(x))&1

def gram(A,U):
    return [[pair(A,u,v) for v in U] for u in U]

def subrank(C,I):
    return rank(sum(C[i][j]<<j for j in I) for i in I)

def legal(C,V,I):
    return rank(V[i] for i in I)==len(I)==subrank(C,I)

def greedy(C,V):
    I=()
    while True:
        for i,j in combinations([k for k in range(len(V)) if k not in I],2):
            if legal(C,V,I+(i,j)):
                I+=(i,j)
                break
        else:return I

def optimum(C,V):
    for k in range((rank(V)//2)*2,-1,-2):
        for I in combinations(range(len(V)),k):
            if legal(C,V,I):return I
    raise AssertionError("empty set is legal")

def mkalt(d,rng):
    A=[0]*d
    for i,j in combinations(range(d),2):
        if rng.getrandbits(1):A[i]^=1<<j;A[j]^=1<<i
    return A

def mul(P,Q):
    out=set()
    for a in P:
        for b in Q:
            out.symmetric_difference_update({tuple(sorted(a+b))})
    return out

def symbolic_generic(C,V,d):
    entry={}
    for a,b in combinations(range(d),2):
        entry[a,b]={(i,j) for i,j in combinations(range(len(V)),2)
                    if C[i][j] and ((V[i]>>a)*(V[j]>>b)^(V[i]>>b)*(V[j]>>a))&1}
    @lru_cache(None)
    def pf(J):
        if not J:return {()}
        out=set()
        for j in range(1,len(J)):
            out^=mul(entry[J[0],J[j]],pf(J[1:j]+J[j+1:]))
        return out
    for k in range((d//2)*2,-1,-2):
        for J in combinations(range(d),k):
            P=pf(J)
            assert all(len(set(word))==len(word) for word in P)
            if P:return k
    raise AssertionError

def matrix_products():
    rng=Random(380)
    hist=Counter()
    for _ in range(1200):
        a,d,l=(rng.randrange(1,9) for _ in range(3))
        A=mkalt(a,rng)
        U=[rng.getrandbits(a) for _ in range(l)]
        V=[rng.getrandbits(d) for _ in range(l)]
        C=gram(A,U)
        s=len(optimum(C,V));m=len(greedy(C,V))
        assert 3*m>=s>=m
        if d<=5:assert symbolic_generic(C,V,d)==s
        hist[m,s]+=1
    A=[2,1,8,4,32,16]
    U=[1,2,4,8,16,32,1,2]
    V=[1,2,4,5,8,10,16,32]
    C=gram(A,U)
    assert greedy(C,V)==(0,1)
    assert legal(C,V,tuple(range(2,8)))
    assert symbolic_generic(C,V,6)==len(optimum(C,V))==6
    return hist

def qform(A,z):
    return sum(parity(A[i]&z&((1<<i)-1)) for i in ix(z))&1

def apply(col,z):
    out=0
    for j in ix(z):out^=col[j]
    return out

def exact_trials():
    rng=Random(20261130)
    count=0;nonempty=0
    for trial in range(120):
        a,d,l=(rng.randrange(2,6) for _ in range(3))
        # Ensures at least one genuine admissible pair, with freely overlapping extras.
        A=mkalt(a,rng);A[0]|=2;A[1]|=1
        U=[1,2]+[rng.getrandbits(a) for _ in range(l-2)]
        V=[1,2]+[rng.getrandbits(d) for _ in range(l-2)]
        C=gram(A,U)
        I=greedy(C,V); k=len(I)//2
        nonempty+=bool(k)
        widths=[rng.randrange(1,3) for _ in range(l)]
        starts=[sum(widths[:i]) for i in range(l)]
        flags=[((1<<sz)-1)<<j for j,sz in zip(starts,widths)]
        lo=min(Fraction(1,1<<widths[i]) for i in I)
        b=sum(widths); M=[rng.getrandbits(a) for _ in range(d)]
        linear=[rng.getrandbits(a) for _ in range(b+1)]; c=rng.getrandbits(a)
        Zbase=mkalt(d,rng)
        Zparts=[mkalt(d,rng) for _ in range(b+1)]
        cross=[rng.getrandbits(d) for _ in range(b+1)]
        constant,zb=rng.getrandbits(1),rng.getrandbits(d)
        J=[i for i in range(l) if i not in I]
        groups={}
        total=0
        for yz in range(1<<(b+1)):
            C1=M.copy()
            for i in range(l):
                if (yz&flags[i])==flags[i]:
                    for j in ix(V[i]):C1[j]^=U[i]
            offset=c^apply(linear,yz); zz=zb^apply(cross,yz)
            A2=Zbase.copy()
            for bit in ix(yz):A2=[t^u for t,u in zip(A2,Zparts[bit])]
            T=[[pair(A,u,v)^((A2[i]>>j)&1) for j,v in enumerate(C1)]
               for i,u in enumerate(C1)]
            R=rank(sum(v<<j for j,v in enumerate(row)) for row in T)
            inline=sum(1-2*(qform(A,offset^apply(C1,z))^
                             qform(A2,z)^parity(zz&z)^constant)
                       for z in range(1<<d))
            assert inline==0 or abs(inline)==1<<(d-R//2)
            total+=inline
            h=tuple((yz>>starts[j])&((1<<widths[j])-1) for j in J)+((yz>>b)&1,)
            S=[i for i in I if (yz&flags[i])==flags[i]]
            if h not in groups:groups[h]=(Counter(),Counter())
            hist,ref=groups[h];hist[R//2]+=1;ref[subrank(C,S)//2]+=1
        for hist,ref in groups.values():
            for t in range(k+1):
                assert sum(v for r,v in hist.items() if r>=t)>=sum(v for r,v in ref.items() if r>=t)
        assert abs(Fraction(total,1<<(b+d+1)))<=(1-lo*lo/2)**k
        count+=1
    assert count==nonempty==120
    return count

def ab(x):return (x&1)&(x>>1&1)

def H2(v):
    return [sum((1-2*parity(a&b))*v[a] for a in range(4)) for b in range(4)]

def coherent_fixture():
    sums=[0,0]
    for y,z in product(range(8),range(4)):
        h=(z^(z>>1))&1
        a=((y&1)&(z&1))^((y>>2&1)&h)
        b=((y>>1&1)&(z>>1&1))^((y>>2&1)&h)
        t=a+2*b
        sums[y>>2]+=1-2*ab(t)
        for c in range(2):
            u=t if c else 0
            # Entry vectors omit preparation /2 and both H2 denominators /2.
            v=H2([1-2*(ab(x)^parity(x&u)) for x in range(4)])
            v=H2([v[x]*(1-2*(ab(x)^pair([2,1],x,u))) for x in range(4)])
            assert v==[8*(1-2*ab(u)),0,0,0]
        raw=sum(1-2*(ab(x)^parity(x&t)) for x in range(4))
        assert raw==2*(1-2*ab(t))
    assert sums==[14,6] and Fraction(sum(sums),32)==Fraction(5,8)
    for r in [1,5,16,64]:
        assert Fraction(5,8)**r<=Fraction(7,8)**r
    return tuple(sums)

if __name__=="__main__":
    print("1200 exact witness cases; generic rank when dim <= 5:",sorted(matrix_products().items()))
    print("conditioned weighted rank and signed sums:",exact_trials())
    print("coherent overlapping-flag signed totals:",coherent_fixture())
    print("paired rank-one activation: exact PASS")
