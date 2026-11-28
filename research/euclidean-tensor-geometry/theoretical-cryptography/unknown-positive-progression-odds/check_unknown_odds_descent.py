"""Exact fixtures for the Galois and sparse-residue parts of the theorem."""
from fractions import Fraction as Q
from itertools import product

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def inv(a):
    n=a[0]*a[0]-2*a[1]*a[1]
    return (Q(a[0],n),Q(-a[1],n))
def pw(x,n):
    out=(1,0)
    while n:
        if n%2:out=mul(out,x)
        x=mul(x,x);n//=2
    return out
def conv(P,R):
    S={}
    for a,w in P.items():
        for b,v in R.items():
            S[a+b]=add(S.get(a+b,(0,0)),mul(w,v))
    return {a:w for a,w in S.items() if w!=(0,0)}
def factor(a,q,m):return {j*a:pw(q,j) for j in range(m)}
def rational(P):
    assert all(b==0 for a,b in P.values())
    return {s:w[0] for s,w in P.items()}

def rem(P,M):
    # M has bounded numerical degree. Only used on the grade-compressed
    # component, never on a dense array at the original exponent.
    d=len(M)-1
    assert M[-1]==1
    A=[Q(0)]*(1+max(P))
    for s,w in P.items():A[s]=Q(w)
    for i in range(len(A)-1,d-1,-1):
        c=A[i]
        if c:
            for j in range(d+1):A[i-d+j]-=M[j]*c
    return tuple(A[:d])

def div_exact(A,B):
    Qr=[0]*(len(A)-len(B)+1); W=list(A)
    for s in range(len(Qr)-1,-1,-1):
        c=Qr[s]=Q(W[s+len(B)-1],B[-1])
        for j,b in enumerate(B):W[s+j]-=c*b
    assert not any(W)
    return tuple(Qr)
def over_rank(A):
    rows=[list(map(Q,r)) for r in A]; piv=0
    for j in range(len(rows[0])):
        r=next((i for i in range(piv,len(rows)) if rows[i][j]),None)
        if r is None:continue
        rows[piv],rows[r]=rows[r],rows[piv]
        for i in range(piv+1,len(rows)):
            c=rows[i][j]/rows[piv][j]
            rows[i]=[a-c*b for a,b in zip(rows[i],rows[piv])]
        piv+=1
    return piv

panels=0; splits=0; signed_matches=0; resultant_hits=0; projected_bits=0
for S in [1,7,2**90+3]:
    for u in [2,3,4,5,6,7]:
        q=(u,1); qc=(u,-1)
        G=factor(S,q,4); H=factor(S,qc,4)
        R=conv(G,H)
        assert rational(R)
        # For either conjugate: c = i/q. Its squared coordinate is -q^-2.
        c2=mul((-1,0),pw(inv(q),2))
        assert over_rank([[1,c2[0]],[0,c2[1]]])==2
        c2c=mul((-1,0),pw(inv(qc),2))
        M=(mul(c2,c2c)[0],0,-add(c2,c2c)[0],0,1)
        # The absence of real c and the two distinct c² with quadratic
        # field generated above imply the four conjugate roots ±i/q, ±i/qc.
        assert c2[1] and c2c[1] and c2!=c2c
        assert rem({i//S:w for i,w in rational(R).items()},M)==(0,0,0,0)
        # Resultant with Φ4(YT)=1+Y²T² equals (1−M2*Y²+M0*Y⁴)^2.
        h=(1,0,-M[2],0,M[0])
        minq=(u*u-2,-2*u,1)
        quot=div_exact(h,minq)
        assert quot==tuple(Q(v,(u*u-2)**2) for v in (u*u-2,2*u,1))
        # Full fibre preserves the choices in the two order-labelled copies:
        # q and qc each independently choose one length 4 or two length 2.
        K=conv(factor(S,q,2),factor(2*S,pw(q,2),2))
        L=conv(factor(S,qc,2),factor(2*S,pw(qc,2),2))
        assert (K,L)==(G,H)
        opts=[G,K]; optc=[H,L]
        for i,j in product(range(2),repeat=2):
            assert conv(opts[i],optc[j])==R
            splits+=1
            signed_matches+=(i==j)
        # Source orbit q and its squared/fourth-power orbit have distinct
        # positive roots in the same order; the copy index is unchanged.
        assert all(v[1]>0 for v in [q,pw(q,2),pw(q,4)])
        # A separate factor at step S+1 affects other residuals. A valid
        # sparse grade-zero test still sees M exactly.
        if S>6:
            mix=conv(R,{0:(1,0),S+1:(6,0)})
            compressed={i//S:w for i,w in rational(mix).items() if i%S==0}
            assert compressed=={i//S:w for i,w in rational(R).items()}
        panels+=1;resultant_hits+=1
        projected_bits=max(projected_bits,max(R).bit_length())

print("positive quadratic Galois panels / sparse resultant checks / max exponent bits:",panels,resultant_hits,projected_bits)
print("independent lifted choices / Galois-symmetric choices:",splits,signed_matches)
