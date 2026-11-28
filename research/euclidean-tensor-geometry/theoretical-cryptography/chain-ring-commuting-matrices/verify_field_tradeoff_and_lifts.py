"""Exhaust direct field subspaces, and reconstruct length-two lifts."""
from collections import Counter, deque
from itertools import product
from fractions import Fraction as F


def field3():
    n, q, N = 3, 2, 512
    I = 1 | (1<<4) | (1<<8)
    S = frozenset((0,I))
    def multiply(a,b):
        ar = [a >> (3*i) & 7 for i in range(3)]
        br = [b >> (3*i) & 7 for i in range(3)]
        R = [0]*8
        for i in range(1,8):
            j = (i & -i).bit_length()-1
            R[i] = R[i^(1<<j)]^br[j]
        return R[ar[0]] | (R[ar[1]]<<3) | (R[ar[2]]<<6)

    # Matrix multiplication from row actions; no wedge or estimated rank.
    coords = [[multiply(a,b) for b in range(N)] for a in range(N)]
    comm = [frozenset(b for b in range(N) if coords[a][b]==coords[b][a])
            for a in range(N)]
    CC = {S:frozenset(range(N))}
    queue = deque([S])
    while queue:
        U = queue.popleft()
        for x in CC[U]-U:
            V = U | frozenset(y^x for y in U)
            if V not in CC:
                CC[V] = CC[U] & comm[x]
                queue.append(V)
    largest = [U for U in CC if len(U)==max(map(len,CC))]
    assert len(largest)==183 and len(largest[0])==8
    assert all(len(U)*len(C) <= 128 for U,C in CC.items() if U!=S)
    special = [U for U,C in CC.items() if U!=S and len(U)*len(C)==128]
    assert all(len(U)==4 and len(CC[U])==32 for U in special)

    kind = Counter()
    for U in special:
        kind["nil" if any(x not in S and coords[x][x]==0 for x in U) else "split"] += 1
    assert dict(kind)=={"nil":21,"split":28}
    # Identify finite field units directly via row action on F_2^3.
    GL = {a for a in range(N) if
          len({(int(((a>>0 & 7)&v).bit_count()%2)<<0) |
               (int(((a>>3 & 7)&v).bit_count()%2)<<1) |
               (int(((a>>6 & 7)&v).bit_count()%2)<<2)
               for v in range(8)})==8}
    assert len(GL)==168
    raw_types = Counter()
    for U in largest:
        # Count (units, square-zero elements); distinguish semisimple
        # products and both local 3-dimensional Artin algebras.
        raw_types[len(U & GL),sum(coords[a][a]==0 for a in U)] += 1
    assert raw_types == {(1,1):28,(2,2):84,(3,1):28,(4,2):21,(4,4):14,(7,1):8}
    return I,S,CC,special,GL,len(largest),kind,raw_types


def ring3(I,S,CC,special,GL,dual):
    # Each scalar entry is a base-4 digit. The two arithmetic operations
    # are independent of the F_2 matrix implementation above.
    def add(x,y):
        return tuple((a^b if dual else (a+b)%4) for a,b in zip(x,y))
    def times(a,b):
        return ((a&1)*(b&1)) ^ ((((a>>1)*(b&1))^((a&1)*(b>>1)))<<1) if dual else a*b%4
    def mul(x,y):
        out = []
        for i,j in product(range(3),repeat=2):
            v = [times(x[3*i+k],y[3*k+j]) for k in range(3)]
            out.append(v[0]^v[1]^v[2] if dual else sum(v)%4)
        return tuple(out)
    def mt(lo,hi=0):
        return tuple((lo>>j & 1)+2*(hi>>j & 1) for j in range(9))
    def low(x):
        return sum((a&1)<<j for j,a in enumerate(x))

    Aseen=set()
    csum=0
    for U in special:
        g=min(U-S)
        C=CC[U]
        upper=[mt(0,x) for x in C]
        todo=set(range(512))
        counts=0
        while todo:
            x=min(todo)
            todo.difference_update(x^y for y in C)
            G=mt(g,x)
            rep=[mt(0),mt(I),G,add(mt(I),G)]
            A=frozenset(add(a,v) for a in rep for v in upper)
            assert len(A)==128 and A not in Aseen
            Aseen.add(A)
            assert all(mul(G,v)==mul(v,G) for v in upper)
            assert mul(G,G) in A and all(mul(G,v) in A for v in upper)
            assert all(add(G,v) in A and add(mt(I),v) in A for v in A)
            csum+=sum(low(v) in GL for v in A)
            counts+=1
        assert counts==16
    assert len(Aseen)==784
    # Sum of stabilizer orders among all 784 distinct largest outsiders.
    coef=F(csum,512*168)
    assert coef==F(5,12)
    return len(Aseen),csum,str(coef)


if __name__ == "__main__":
    I,S,CC,special,GL,nmax,kind,types=field3()
    print("field commuting spaces/maxima/tradeoff equality:",len(CC),nmax,len(special))
    print("tradeoff nil/split and maximal unit/square-zero histogram:",dict(sorted(kind.items())),
          sorted(types.items()))
    print("3x3 length-two lifts/total stabilizer/second coefficient, Z4 and F2dual:",
           ring3(I,S,CC,special,GL,False),ring3(I,S,CC,special,GL,True))
