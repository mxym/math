"""Finite-residue and local-global checks; includes F2[t] arithmetic."""
from itertools import product
from math import gcd
from random import Random


def tiny_mul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B))
                 for row in A)


def scalar_lemma():
    trials=accepted=sampled=0
    for q in (2,3,4):
        scalar={(u,v):any((c*c-u*c-v)%q==0 for c in range(q))
                for u,v in product(range(q),repeat=2)}
        for x in product(range(q),repeat=9):
            A=(x[:3],x[3:6],x[6:])
            A2=tiny_mul(A,A)
            trials+=1
            for u in range(q):
                v=(A2[0][0]-u*A[0][0])%q
                if all((A2[i][j]-u*A[i][j]-(v if i==j else 0))%q==0
                       for i in range(3) for j in range(3)):
                    assert scalar[u,v]
                    accepted+=1
    rng=Random(72177)
    for q in (8,16,27,64,125,144,325):
        for _ in range(30):
            c,u=(rng.randrange(q) for _ in range(2))
            v=(c*c-u*c)%q
            A=((c,0,0),(0,0,v),(0,1,u))
            A2=tiny_mul(A,A)
            assert all((A2[i][j]-u*A[i][j]-(v if i==j else 0))%q==0
                       for i in range(3) for j in range(3))
            assert any((w*w-u*w-v)%q==0 for w in range(q))
            sampled+=1
    print(f"odd-dimensional residue witnesses: {trials} exhaustive matrices, {accepted} congruences, {sampled} higher-modulus samples")


def powers_mod(A,k,m):
    n=len(A)
    ans=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
    def modmul(X,Y):
        C=[[0]*n for _ in range(n)]
        for i,row in enumerate(X):
            for t,x in enumerate(row):
                if x:
                    for j,y in enumerate(Y[t]):
                        if y: C[i][j]=(C[i][j]+x*y)%m
        return tuple(tuple(line) for line in C)
    while k:
        if k&1: ans=modmul(ans,A)
        k>>=1
        if k: A=modmul(A,A)
    return ans


def pdivs(N):
    p=2
    while p*p<=N:
        if N%p==0:
            yield p
            while N%p==0: N//=p
        p+=1
    if N>1: yield N


def target_interleaved(k,q,m):
    return tuple(tuple(int(i==j) + (pow(q,i//2,m) if i%2==0 and j==i+1 else 0)
                       for j in range(2*k)) for i in range(2*k))


def shifted_examples():
    tests=obstructions=fast=0
    for k in range(3,31):
        q=k-1
        for p in pdivs(k):
            for e in (1,2,4):
                m=p**e
                B=[[0]*(2*k) for _ in range(2*k)]
                # Transport cyclic block shift by S_i=diag(q^i,1).
                for i in range(1,k):
                    B[2*i][2*i-2]=q%m
                    B[2*i+1][2*i-1]=1
                B[0][-2]=pow(pow(q,k-1,m),-1,m)
                B[0][-1]=B[1][-1]=1
                assert powers_mod(B,k,m)==target_interleaved(k,q,m)
                tests+=1
        for p in (2,3,5,7):
            if k%p==0: continue
            m=p**3
            B=[[int(i==j) for j in range(2*k)] for i in range(2*k)]
            for i in range(k):
                B[2*i][2*i+1]=pow(q,i,m)*pow(k,-1,m)%m
            assert powers_mod(B,k,m)==target_interleaved(k,q,m)
            fast+=1
        for d in range(3,k+1):
            if k%d: continue
            p=next(p for p in pdivs(q) if (p-1)%d)
            assert gcd(p,k)==1
            assert not any(pow(t,d,p)==1 and all(pow(t,d//l,p)!=1 for l in pdivs(d))
                           for t in range(1,p))
            obstructions+=1
        assert k//gcd(k,2)>1
    print(f"all-power local examples: {tests} ramified replays, {fast} other replays, {obstructions} cyclotomic exclusions")


def fmul(a,b):
    z=0
    while b:
        if b&1: z^=a
        a<<=1; b>>=1
    return z


def divrem(a,b):
    result=0
    while a and a.bit_length()>=b.bit_length():
        k=a.bit_length()-b.bit_length()
        result^=1<<k; a^=b<<k
    return result,a


def pmul(A,B):
    n=len(A); C=[[0]*n for _ in range(n)]
    for i,j,k in product(range(n),repeat=3):
        C[i][j]^=fmul(A[i][k],B[k][j])
    return C


def char2():
    good=bad=0
    for q in range(1,16):
        modulus=1<<(q.bit_length()-1)
        for u,v in product(range(8),repeat=2):
            choices=[c for c in range(modulus) if not divrem(fmul(c,c)^fmul(u,c)^v,q)[1]]
            if not choices:
                bad+=1
                continue
            c=choices[0]; t=v^fmul(u,c)^fmul(c,c)
            w,rem=divrem(t,q)
            assert rem==0
            B=[[c,1,0,0],[t,u^c,1,0],[0,0,c,q],[0,0,w,u^c]]
            P=pmul(B,B)
            C=[[P[i][j]^fmul(u,B[i][j])^(v if i==j else 0)
                for j in range(4)] for i in range(4)]
            assert C==[[0,0,1,0],[0,0,0,q],[0,0,0,0],[0,0,0,0]]
            good+=1
    assert divrem(2,2)==(1,0)  # t ≡ 0 modulo t for X^2+X+t.
    assert not any(divrem(fmul(c,c)^c^2,3)[1]==0 for c in (0,1))  # But not modulo t+1.
    print(f"polynomial PID in characteristic two: {good} constructed lifts, {bad} rootless scalar tests")


if __name__=="__main__":
    scalar_lemma()
    shifted_examples()
    char2()
