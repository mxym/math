from collections import Counter
from functools import lru_cache
from itertools import product

n=6
Id=tuple(int(i==j) for i in range(n) for j in range(n))
# Coordinates (e0,e1,e2,f0,f1,f2) and Q=sum e_i f_i.
J=tuple(int(abs(i-j)==3) for i in range(n) for j in range(n))
pairs=tuple((i,j) for i in range(n) for j in range(i+1,n))
N=tuple(int((i<3 and j==i-1) or (i>=3 and j==i+1))
        for i in range(n) for j in range(n))
# The formula includes only the two length-3 nilpotent chains.
assert sum(N)==4

def trans(A):
    return tuple(A[j*n+i] for i in range(n) for j in range(n))

def mult(A,B,b):
    return tuple(sum(A[i*n+k]*B[k*n+j] for k in range(n))%b
                 for i in range(n) for j in range(n))

def orth_inv(A,b):
    return mult(mult(J,trans(A),b),J,b)

def red(A):
    return tuple(x&1 for x in A)

def q(v,b):
    return sum(v[i]*v[i+3] for i in range(3))%b

def polar(v,w,b):
    return sum(v[i]*w[i+3]+v[i+3]*w[i] for i in range(3))%b

def cols(A):
    return tuple(tuple(A[i*n+j] for i in range(n)) for j in range(n))

def isom(A,b):
    L=cols(A)
    return all(q(x,b)==0 for x in L) and mult(mult(trans(A),J,b),A,b)==J

def lift(A):
    L=cols(A)
    C=tuple(q(L[i],4)//2 if i==j else
            (polar(L[i],L[j],4)-J[i*n+j])%4//2 if i<j else 0
            for i in range(n) for j in range(n))
    R=mult(J,C,2)
    U=mult(A,tuple(Id[i]+2*R[i] for i in range(n*n)),4)
    assert red(U)==A and isom(U,4)
    return U

assert mult(N,N,2)!=tuple([0]*36)
assert mult(N,mult(N,N,2),2)==tuple([0]*36)
assert trans(mult(J,N,2))==mult(J,N,2)
assert not any(mult(J,N,2)[i*n+i] for i in range(n))

def chain_mat(a,b,c,d):
    # Independent A-linear maps for the two length-3 chains.
    # The f chain is ordered (f2,f1,f0) to match the e chain.
    words=(a,b,c,d)
    xp=tuple(range(3))+(5,4,3)
    L=[[0]*n for _ in range(n)]
    for i,j in product(range(2),repeat=2):
        t=words[2*i+j]
        for r,s in product(range(3),repeat=2):
            if r>=s:
                L[xp[3*i+r]][xp[3*j+s]]=(t>>(r-s))&1
    return tuple(x for row in L for x in row)

H=[]
for a,b,c,d in product(range(8),repeat=4):
    G=chain_mat(a,b,c,d)
    assert mult(G,N,2)==mult(N,G,2)
    if isom(G,2): H.append(G)
H=tuple(H); ix={A:i for i,A in enumerate(H)}
assert len(H)==len(ix)
one=ix[Id]
L=tuple(map(lift,H))
Li=tuple(orth_inv(g,4) for g in L)
bform=mult(J,N,2)
def ls(D):
    Z=tuple((x-y)%4//2 for x,y in zip(D,Id))
    assert red(D)==Id
    S=mult(Z,J,2)
    assert S==trans(S) and not any(S[i*n+i] for i in range(n))
    return sum(bform[i*n+j]*S[i*n+j] for i,j in pairs)&1

@lru_cache(None)
def prod(a,b):
    c=ix[mult(H[a//2],H[b//2],2)]
    M=mult(mult(L[a//2],L[b//2],4),Li[c],4)
    return 2*c+(ls(M)^ (a&1)^ (b&1))

U=[2*i for i in range(len(H))]
inv={a:next(b for b in U+[c+1 for c in U] if prod(a,b)==2*one) for a in U}
S=set(prod(prod(prod(a,b),inv[a]),inv[b]) for a,b in product(U,repeat=2))
K={2*one};back=[2*one]
for a in back:
    for b in S:
        c=prod(a,b)
        if c not in K:K.add(c);back.append(c)
assert 2*one+1 not in K
print("O6 two length-three chains / stabilizer / tested commutators / derived:",
      2,len(H),len(H)**2,len(K))

# Verify actual parity of singular counts and the terminal rank-two constraint
# for both Q signs in dimensions 2,4,6,8.
stats=[]
for r in range(1,5):
    for s in (0,1):
        zero=sum(((sum((x>>j&1)*(x>>(r+j)&1) for j in range(r))+
                   s*((x&1)+(x>>r&1)))&1)==0 for x in range(1<<(2*r)))
        assert (zero&1)==int(r==1)
        stats.append(zero)
print("singular-space zero counts, split/nonsplit:", *stats)
