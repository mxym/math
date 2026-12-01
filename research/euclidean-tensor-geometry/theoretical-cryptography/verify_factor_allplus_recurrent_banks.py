"""Exact local checks and legal symbolic wiring for all-plus full banks.
The uniform recurrence search is polynomial but not meant to run at large precision."""
from fractions import Fraction
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def edges(B):
    return {tuple(sorted(p)) for T in B for p in combinations(T, 2)}


def mask(T):
    return sum(1<<i for i in T)


def fs(B,z):
    return (-1)**sum(z & T == T for T in map(mask,B))


def sw(a,b,c,ap,u,v,axis):
    assert len({a,b,c,ap,u,v}) == 6
    return axis, ((a,b,c),(ap,u,v)), ((ap,b,c),(a,u,v))


def rails(j):
    return list(range(4*j,4*j+4))


def make_ideal(k, gates, out):
    """H, X, CCZ logical program -> exact abstract six-wire trade word."""
    route, clock, help_c, help_b, zero = list(range(k)),k,k+1,k+2,k+3
    spare = list(range(4*(k+4),4*(k+4)+5))
    N = max(81,9*((spare[-1]+9)//9))
    word = []
    def zphase(blocks):
        used = []
        for b in blocks:
            used.append(rails(b)[sum(x in rails(b) for x in used)])
        word.append(sw(*used,*rails(zero)[:3],"X"))
    def xphase(a,b,c):
        assert len({a,b,c})==3
        A,B,C = rails(a),rails(b),rails(c)
        u,v = spare[:2]
        for i in (0,2):
            for j in (0,2):
                for w in C:
                    word.append(sw(A[i],B[j],w,A[i+1],u,v,"Z"))
                    word.append(sw(A[i],B[j+1],w,A[i+1],u,v,"Z"))
    def xcz(a,b):
        xphase(a,b,help_c)
        zphase([help_c]*3)
        xphase(a,b,help_c)
        zphase([help_c]*3)
    for name,*log in gates:
        data=[route[i] for i in log]
        if name=="CCZ":
            zphase(data)
        elif name=="H":
            a,=data
            zphase([a,a,clock])
            xcz(a,clock)
            zphase([a,a,clock])
            i,=log
            route[i],clock=clock,a
        elif name=="X":
            a,=data
            xcz(a,help_b)
            zphase([help_b]*3)
            xcz(a,help_b)
            zphase([help_b]*3)
        else:
            raise ValueError(name)
    t=rails(route[out])[0]
    D=(t,*spare)
    def form(*Q):
        return tuple(tuple(D[i] for i in T) for T in Q)
    # Signed physical Z on spare[4] equals logical Z bias divided by 4.
    word.append(("Z",form((0,3,5),(1,2,4)),form((0,4,5),(1,2,3))))
    word.append(("X",form((0,1,5),(2,3,4)),form((0,2,5),(1,3,4))))
    return N,word,spare[4]


def chunk(seq,n):
    seq=list(seq)
    assert len(seq)%n==0
    return [tuple(seq[i:i+n]) for i in range(0,len(seq),n)]


def row_column(cell):
    return chunk(cell,3),[tuple(cell[j::3]) for j in range(3)]


def recurrence_tiles(A,B):
    assert len(A)==len(B)==3 and all(len(e)==3 for e in A+B)
    assert set(sum(map(list,A),[]))==set(sum(map(list,B),[]))
    assert all(len(set(a)&set(b))==1 for a in A for b in B)


def trade_completion(N,T,S):
    six=sorted(sum(map(list,T),[]))
    assert len(set(six))==6 and sorted(sum(map(list,S),[]))==six
    spare=[i for i in range(N) if i not in six]
    M=list(T)+[tuple(spare[:3])]
    B=list(S)+[tuple(spare[:3])]
    pairs=[p for p in combinations(six,2) if p not in edges(T)|edges(S)]
    p=None
    for a,b,c in combinations(pairs,3):
        if len(set(a+b+c))==6:
            p=(a,b,c)
            break
    assert p is not None
    C=[(*p[i],spare[i]) for i in range(3)]
    recurrence_tiles(M,C)
    recurrence_tiles(B,C)
    for cell in chunk(spare[3:],9):
        R,K=row_column(cell)
        recurrence_tiles(R,K)
        M+=R
        B+=R
        C+=K
    return M,B,C


def bridges(N,before,after):
    """Find 9-wire cells independent in both neighboring bank edge sets."""
    F=edges(before)|edges(after)
    adj=[set() for _ in range(N)]
    for a,b in F:
        adj[a].add(b)
        adj[b].add(a)
    assert max(map(len,adj))<=4
    G=[list(x) for x in chunk(range(N),9)]
    loc=[i//9 for i in range(N)]
    for u,v in sorted(F):
        if loc[u]!=loc[v]:
            continue
        A=loc[u]
        skip={A,*[loc[i] for i in adj[u]]}
        forbid=set.union(*(adj[i] for i in G[A] if i!=u))
        w=next(i for i in range(N) if loc[i] not in skip and i not in forbid)
        B=loc[w]
        G[A][G[A].index(u)]=w
        G[B][G[B].index(w)]=u
        loc[u],loc[w]=B,A
    assert all(loc[a]!=loc[b] for a,b in F)
    P,Q=[],[]
    for cell in G:
        R,S=row_column(cell)
        recurrence_tiles(R,S)
        P+=R
        Q+=S
    assert not edges(before)&edges(P)
    assert not edges(Q)&edges(after)
    return P,Q


def layout(N,word,q):
    """Explicit bank list for a supplied recurrence exponent q >= 2."""
    assert q>=2
    seq=[]
    for axis,T,S in word:
        M,B,C=trade_completion(N,T,S)
        if axis=="Z":
            W=[B,C]+[M,C]*(q-1)
        else:
            W=[C,B]*(q-1)+[C,M]
        if seq:
            P,Q=bridges(N,seq[-1],W[0])
            seq.extend([P,Q]*q)
        seq+=W
    return seq


def walsh(v):
    v=v[:]
    h=1
    while h<len(v):
        for a in range(0,len(v),2*h):
            for j in range(a,a+h):
                x,y=v[j],v[j+h]
                v[j],v[j+h]=x+y,x-y
        h*=2
    return v


def u(B,v):
    """Integer numerator of U_B = K D_B."""
    return walsh([x*fs(B,z) for z,x in enumerate(v)])


def ut(B,v):
    return [x*fs(B,z) for z,x in enumerate(walsh(v))]


def Gnum(A,B,v):
    return u(B,u(A,v))


def exact_return(delta):
    """Uniform mathematical algorithm. No empirical useful-time claim."""
    assert 0 < delta < 1
    rows,cols=row_column(tuple(range(9)))
    D=512
    signs_a=[fs(rows,x) for x in range(D)]
    signs_b=[fs(cols,x) for x in range(D)]
    def gn(v):
        w=walsh([a*b for a,b in zip(signs_a,v)])
        return walsh([a*b for a,b in zip(signs_b,w)])
    columns=[[int(x==y) for y in range(D)] for x in range(D)]
    den=1
    a,b=delta.numerator,delta.denominator
    q=0
    while True: # proved terminating in polynomial 1/delta, with enormous constant exponent.
        columns=[gn(c) for c in columns]
        den*=D
        q+=1
        if q>=2 and 2*(D*den-sum(c[i] for i,c in enumerate(columns)))*b*b<=den*a*a:
            return q



def compile_for_eta(k, gates, out, eta):
    """Explicit uniform compiler; the proved recurrence may be enormous."""
    eta=Fraction(eta)
    assert 0<eta<1
    N,word,s=make_ideal(k,gates,out)
    q=exact_return(eta/(4*len(word)*(N//9)))
    return N,layout(N,word,q),s


def readout_check():
    # Here coordinates are in the physical X chart, so Z5 reads X5.
    A,B=((0,3,5),(1,2,4)),((0,4,5),(1,2,3))
    C,D=((0,1,5),(2,3,4)),((0,2,5),(1,3,4))
    kernel=walsh([fs(A,x)*fs(B,x) for x in range(64)])
    states=[[kernel[x^seed]*fs(C,x)*fs(D,x) for x in range(64)] for seed in (0,1)]
    R=[Fraction(sum(v[x]*v[x^32] for x in range(64)),64**2) for v in states]
    assert R==[Fraction(1,4),Fraction(-1,4)]
    return R



def verify_logical_primitives(r):
    # Native computational logical Z, CZ and CCZ from X-basis six-wire trades.
    for roles in ((0,0,0),(0,0,1),(0,1,2)):
        A=[]
        for b in roles:
            A.append(rails(b)[sum(t in rails(b) for t in A)])
        _,U,V=sw(*A,12,13,14,"X")
        for x in range(8):
            z=sum((15<<(4*b)) for b in range(3) if x>>b&1)
            expected=(-1)**int(all(x>>b&1 for b in roles))
            assert fs(U,z)*fs(V,z)==expected
    def rnum(v,bit):
        return walsh([x*(-1)**int(i&bit==bit) for i,x in enumerate(walsh(v))])
    def z(v,j):
        return [x*(-1)**(i>>j&1) for i,x in enumerate(v)]
    for _ in range(16):
        v=[r.randrange(-5,6) for _ in range(8)]
        actual=z(rnum(z(rnum(v,7),2),7),2)
        assert actual==[8*x for x in rnum(v,3)]
        v=v[:4]
        assert z(rnum(z(rnum(v,3),1),3),1)==[16*v[i^1] for i in range(4)]
        cz=lambda v:[x*(-1)**int(i==3) for i,x in enumerate(v)]
        actual=cz(rnum(cz(v),3))
        swapped=[v[i] for i in [0,2,1,3]]
        assert actual==[2*x for x in walsh(swapped)]


def verify():
    tiny=Random(2026120103)
    verify_logical_primitives(tiny)
    # Rectangle cancellation on all 12 active and two ancilla computational bits.
    A,B,C=rails(0),rails(1),rails(2)
    prog=[]
    for i in (0,2):
        for j in (0,2):
            for c in C:
                prog.extend([sw(A[i],b,c,A[i+1],12,13,"Z") for b in (B[j],B[j+1])])
    poly=set()
    for _,T,S in prog:
        poly ^= set(map(mask,T+S))
    intended={mask((a,b,c)) for a in A for b in B for c in C}
    assert poly==intended and len(poly)==64
    for z in range(1<<14):
        pred=((z&15).bit_count() & (z&240).bit_count() & (z&3840).bit_count() & 1)
        assert (sum(z&t==t for t in poly)&1)==pred

    # Complete physical local matrix identities for signed vectors and varied trades.
    for _ in range(24):
        a,b,c,ap,u0,v0=tiny.sample(range(9),6)
        _,T,S=sw(a,b,c,ap,u0,v0,"Z")
        M,Bank,C0=trade_completion(9,T,S)
        v=[tiny.randrange(-8,9) for _ in range(512)]
        out=ut(M,ut(C0,Gnum(Bank,C0,v)))
        assert out==[512**2*fs(M,z)*fs(Bank,z)*x for z,x in enumerate(v)]
        inv=ut(C0,ut(Bank,v))
        out=Gnum(C0,M,inv)
        pre=walsh(v)
        hard=walsh([x*fs(M,z)*fs(Bank,z) for z,x in enumerate(pre)])
        assert out==[512*x for x in hard]
        # Independent Frobenius-numerator certificate identity at a small power.
        diag=[fs(M,x) for x in range(512)]
        W=walsh([fs(C0,x) for x in range(512)])
        ge=lambda x,y: W[x^y]*diag[y]
        s=sum((ge(x,y)-512*int(x==y))**2 for x in range(16) for y in range(512))
        assert s==sum(2*512**2-2*512*ge(x,x) for x in range(16))
    one=readout_check()

    N,word,out=make_ideal(18,[("H",0),("CCZ",0,4,9),("X",7),("H",4),("H",0)],0)
    assert N==99 and out<N
    for q in (2,5): # legal layout tests only; not recurrence estimates.
        seq=layout(N,word,q)
        assert len(seq)==(4*len(word)-2)*q and len(seq)%2==0
        assert all(sorted(i for T in B for i in T)==list(range(N)) for B in seq)
        assert all(not edges(A)&edges(B) for A,B in zip(seq,seq[1:]))
    print("64-term logical parity identity, 16 independent logical gadget checks, 24 physical trades")
    print("physical Z-readout eigenbranch responses",one)
    print("legal paired trade/bridge templates",N,"wires",len(word),"trades")
    print("No claim of practical recurrence size; no frozen case simulated.")


if __name__=="__main__":
    verify()
