"""Independent linear tests of common right multiples over finite fields."""
from itertools import product

def words(d):return ["".join(x) for n in range(d+1) for x in product("ab",repeat=n)]
def rank(A,p,n):
    h=0
    for i in range(n):
        k=next((k for k in range(h,len(A)) if A[k][i]),None)
        if k is None:continue
        A[h],A[k]=A[k],A[h]
        B=A[h]
        inv=pow(B[i],-1,p)
        for k in range(h+1,len(A)):
            C=A[k]
            if not C[i]:continue
            c=C[i]*inv%p
            C[i]=0
            for j in range(i+1,n):C[j]=(C[j]-c*B[j])%p
        h+=1
    return h
W=words(3); V=W[1:]
tests=0; yes=0; rotations=0; comparable=0
for p in (2,3):
    for u,v,a,b in product(V,V,range(1,p),range(1,p)):
        idx={w:i for i,w in enumerate(words(3+max(len(u),len(v))))}
        m=len(W); A=[[0]*(2*m) for _ in idx]
        for j,w in enumerate(W):
            A[idx[w]][j]=1
            A[idx[u+w]][j]=a
            A[idx[w]][m+j]=p-1
            A[idx[v+w]][m+j]=-b%p
        A=[r for r in A if any(r)]
        common=rank(A,p,2*m)<2*m
        expected=u+v==v+u
        assert common==expected
        tests+=1; yes+=common
        rotations+=u!=v and len(u)==len(v) and u in v+v
        comparable+=not common and (u.startswith(v) or v.startswith(u))
print("finite-field panels / nonzero common multiples / strict rotations / incomparable-after-remainder:",tests,yes,rotations,comparable)
