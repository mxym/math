from collections import Counter
from itertools import combinations, product
from math import prod, lcm

def rref_spaces(d):
    for k in range(d+1):
        for pivs in combinations(range(d),k):
            cells=[(i,j) for i,p in enumerate(pivs) for j in range(p+1,d) if j not in pivs]
            for c in range(1<<len(cells)):
                B=[1<<p for p in pivs]
                for h,(i,j) in enumerate(cells):
                    B[i]|=((c>>h)&1)<<j
                yield tuple(B)

def lin(B):
    T={0}
    for row in B:
        T|={x^row for x in T}
    return frozenset(T)

def red(z,B):
    for row in B:
        p=(row&-row).bit_length()-1
        if (z>>p)&1: z^=row
    return z

def tuple_reduce(z,B):
    z=list(z)
    for row in B:
        p=(row&-row).bit_length()-1
        a=z[p]
        for j in range(len(z)):
            if (row>>j)&1: z[j]^=a
    return any(z)

def alpha(z,m):
    ans=0
    for j in range(m):
        x=(z>>(2*j))&1
        y=(z>>(2*j+1))&1
        ans|=((y|((x^y)<<1))<<(2*j))
    return ans

def theta_vec(z,m,t):
    # Coefficients in F8 in its binary vector basis, using only 0,1,t,1+t.
    # theta=1+t*alpha and alpha^2=alpha+1.
    ret=[]
    for j in range(m):
        x=(z>>(2*j))&1
        y=(z>>(2*j+1))&1
        ret.extend((x^(t if y else 0),y^(t if (x^y) else 0)))
    return ret

B=list(rref_spaces(4))
R={U for U in B if all(not red(alpha(z,2),U) for z in U)}
assert len(B)==67 and len(R)==7
tests=hits=0
for t in range(8):
    out=set()
    for U in B:
        for V in B:
            if len(U)!=len(V): continue
            tests+=1
            if all(not tuple_reduce(theta_vec(z,2,t),U) for z in V):
                out.add((U,V)); hits+=1
    if t in (0,1): assert len(out)==len(B)
    else: assert out=={(U,U) for U in R}
print('Two-form common rational subspaces / scalar controls / ordered pair tests / matches:',len(R),len(B),tests,hits)

def ent(P,B,L):
    return prod(t**((L//len(P))*t) for t in Counter(red(x,B) for x in P).values())

# Functional checks every subspace, not only generated candidates.
# 3 equal class probabilities: A 2-dimensional, B and F singletons.
P=[(0,1,2,3),(2,6),(5,13)]  # per-class translations in F2^4
L=lcm(*(len(x) for x in P))
def exp_h(Q):
    return prod(ent(x,Q,L) for x in P)
J=(1,2,4,8); F=frozenset({0,8})
top=exp_h(J)
crit={}; tested=relative=0
for Q in rref_spaces(4):
    Qset=lin(Q)
    score=exp_h(Q)
    assert score**4<=top**len(Q)
    if score**4==top**len(Q): crit[Qset]=len(Q)
    if F<=Qset:
        # First project away F. The relative entropies in units 1/12 are exact.
        rel=[tuple(sorted({x&7 for x in X})) for X in P]
        Qrel={x&7 for x in Qset}
        Qr=next(B for B in rref_spaces(3) if lin(B)==Qrel)
        assert score==exp_h((8,))*prod(ent(Y,Qr,L) for Y in rel)
        relative+=1
    tested+=1
assert sorted(Counter(crit.values()).items())==[(0,1),(1,5),(2,8),(3,5),(4,1)]
n_above=sum(F<=Q for Q in crit)
assert n_above==10
print('Translated three-block subspaces / criticals / bottom-containing tests / relative criticals:',
      tested,len(crit),relative,n_above)

def parts(n):
    if n==0:
        yield ()
    else:
        for P0 in parts(n-1):
            yield P0+((n-1,),)
            for j,A in enumerate(P0):
                yield P0[:j]+(A+(n-1,),)+P0[j+1:]

N=7
labels=[0]+[1<<(i-1) for i in range(1,N)]
partct=0
for partition in parts(N):
    dif=[labels[A[j]]^labels[A[0]] for A in partition for j in range(1,len(A))]
    assert len(lin(dif))==1<<(N-len(partition))
    partct+=1
assert partct==877

T=[0,1,2,4] # affinely independent in dimension 3
S=[(0,1),(0,2),(2,3),(1,3)]
Z=[u|(c<<2) for c,P in zip(T,S) for u in P]
cross=0
for Q in rref_spaces(5):
    Ps=lin(row>>2 for row in Q)
    Pr=next(B for B in rref_spaces(3) if lin(B)==Ps)
    Qus={a for a in lin(Q) if a<4}
    Qur=next(B for B in rref_spaces(2) if lin(B)==Qus)
    left=ent(Z,Q,8)
    right=ent(T,Pr,8)*prod(ent(H,Qur,2) for H in S)
    assert left<=right
    if len(Ps)==1: assert left==right
    cross+=1
print('Simplex partitions / exact projected chain bounds:',partct,cross)

# Whole ambient clone: active 2D panel with support 4 and 1D panel with support 2.
# 12 four-letter copies and 24 two-letter copies, all 96 letters equiprobable.
D=96; copies=(12,24); sizes=(4,2)
N=sum(copies)
assert sum(a*b for a,b in zip(copies,sizes))==D
assert [a*b*2 for a,b in zip(copies,sizes)]==[D,D]
# eta * N log_2(N)/(N-1) < 1/2 as an exact power comparison.
assert N**(2*max(sizes)*N)<2**(D*(N-1))
print('Uniform clone labels / letters:',N,D)
