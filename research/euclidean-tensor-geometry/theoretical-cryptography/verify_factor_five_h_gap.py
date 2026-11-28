"""Exact finite replay for the sharp five-H global gap construction."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without python -O")

def psd(Q):
    A = [list(map(Fraction, r)) for r in Q]
    m = len(A)
    for k in range(m):
        d = A[k][k]
        if d < 0:
            return False
        if not d:
            if any(A[k][j] for j in range(k+1,m)):
                return False
            continue
        for i in range(k+1,m):
            if A[i][k]:
                f = A[i][k] / d
                for j in range(i,m):
                    A[i][j] -= f*A[k][j]
                    A[j][i] = A[i][j]
    return True

def graph(a,b,length,transitions,initial_critical,terminal_critical):
    """Explicit graph edges with multiplicity: decoration type 0 means spine."""
    T = length-1
    colors = [dict() for _ in range(4)]
    def add(c,x,y):
        assert x not in colors[c] and y not in colors[c]
        colors[c][x] = y
        colors[c][y] = x
    def side(vertex):
        t,z,typ = vertex
        return (t + int(typ in (1,2))) % 2
    for t in range(length):
        for z in range(b):
            base = t,z,0
            critical = ((t==0 and z in initial_critical) or
                        (t==T and z in terminal_critical))
            if t<T:
                add(t%2,base,(t+1,transitions[t][z],0))
            if critical:
                for cc in (1,2):
                    add(cc,base,(t,z,1))
                add(3,base,(t,z,2))
                for cc in (0,1):
                    add(cc,(t,z,2),(t,z,3))
            else:
                add(2,base,(t,z,1))
                add(3,base,(t,z,2))
    verts = sorted(set().union(*(set(g) for g in colors)))
    left,right = [v for v in verts if not side(v)], [v for v in verts if side(v)]
    assert all(side(v)!=side(w) for g in colors for v,w in g.items())
    return colors,left,right

def exact_circuit_amplitudes(a,b,length,transitions,ini,ter,x):
    """Integer all-zero color/postcondition amplitude numerator via explicit H paths."""
    T=length-1
    def which_side(t,typ):
        return (t+int(typ in (1,2)))&1
    def action(c,y):
        t,z,n = y
        first = t==0
        last = t==T
        crit = (first and z in ini) or (last and z in ter)
        if n==0 and c<=1:
            if not last and (t%2)==c:
                return t+1,transitions[t][z],0
            if not first and ((t-1)%2)==c:
                return t-1,transitions[t-1].index(z),0
        if not crit:
            # A valid decoration is a disjoint leaf with color n+1.
            if n==0 and c in (2,3):
                return t,z,c-1
            if n in (1,2) and c==n+1:
                return t,z,0
        else:
            if n==0 and c in (1,2):
                return t,z,1
            if n==1 and c in (1,2):
                return t,z,0
            if c==3 and n in (0,2):
                return t,z,2-n
            if c in (0,1) and n in (2,3):
                return t,z,5-n
        return y
    out = Counter()
    for c0,c1 in product((0,1),repeat=2):
        c=2*c1+c0
        y=action(c,x)
        assert action(c,y)==x
        for d0,d1,b0 in product((0,1),repeat=3):
            sign=(-1)**(c0*d0+c1*d1)
            if (d0,d1,b0)==(0,0,0) and which_side(y[0],y[2]):
                out[y]+=sign
    return out

def compare(B,left):
    n=len(left)
    return psd([[8*(i==j)-sum(row[i]*row[j] for row in B) for j in range(n)] for i in range(n)])

def one(a,b,length,Tp,ini,ter,remove=False):
    colors,L,R=graph(a,b,length,Tp,ini,ter)
    B=[[sum(color.get(x)==y for color in colors) for x in L] for y in R]
    assert all(sum(row)<=4 for row in B)
    assert all(sum(B[i][j] for i in range(len(R)))<=4 for j in range(len(L)))
    for ix,x in enumerate(L):
        col=exact_circuit_amplitudes(a,b,length,Tp,ini,ter,x)
        assert all(col[y]==B[iy][ix] for iy,y in enumerate(R))
        assert sum(col.values())==sum(B[i][ix] for i in range(len(R)))
    # Only follow the tested starting histories here, not in compilation.
    doubly=[]
    for z in ini:
        hist=[z]
        for perm in Tp:
            hist.append(perm[hist[-1]])
        if hist[-1] in ter:
            doubly.append(hist)
    assert compare(B,L)==(not doubly)
    cnt=0
    if remove and len(doubly)==1:
        for j,x in enumerate(L):
            t,z,typ=x
            if typ==0 and z==doubly[0][t]:
                B2=[r[:j]+r[j+1:] for r in B]
                assert compare(B2,L[:j]+L[j+1:])
                cnt+=1
        assert cnt==length//2
    return cnt

fixed=deletions=mixed=0
# Both endpoints' last spine color is 0 for even lengths.
for n in range(2,24,2):
    for s,t in product((False,True),repeat=2):
        deletions+=one(n.bit_length(),1,n,[(0,)]*(n-1),{0} if s else set(),{0} if t else set(),True)
        fixed+=1

rng=Random(612342)
for trial in range(40):
    a=1+trial%4
    n=1<<a
    b=2+trial%3
    Tp=[tuple(rng.sample(range(b),b)) for _ in range(n-1)]
    ini={rng.randrange(b)}
    ter={j for j in range(b) if rng.randrange(2)}
    deletions+=one(a,b,n,Tp,ini,ter,True)
    mixed+=1

assert fixed==44 and mixed==40 and deletions>=100
print(f"PASS {fixed} fixed paths; {mixed} permutation clocks; {deletions} exact left-spine deletions")
