from itertools import product
from random import Random

p=3
rng=Random(115049)

def phi(x,k=2):
    return tuple(t for j in range(k+1) for a in product(x,repeat=j)
                 for t in [mul(a)%p])
def mul(a):
    r=1
    for x in a:r*=x
    return r
def basis(X,feature=lambda x:x):
    piv={}; keep=[]
    for x in sorted(X):
        v=list(feature(x))
        for i,b in sorted(piv.items()):
            if v[i]:v=[(z-v[i]*c)%p for z,c in zip(v,b)]
        i=next((i for i,z in enumerate(v) if z),None)
        if i is not None:
            z=pow(v[i],-1,p);piv[i]=[(r*z)%p for r in v];keep.append(x)
    return set(keep)

ALL=list(product(range(p), repeat=2))
def table(co):
    # The first coordinate is affine in the two child vector blocks.
    # The second is separately affine with an independent hidden term.
    return {(a,b):tuple(sum(r*y for r,y in zip(c,phi_aff(a,b)))%p for c in co)
            for a,b in product(ALL,repeat=2)}
def phi_aff(a,b):
    return (1,*a,*b,*(x*y for x,y in product(a,b)))
def eval_map(m,x,r=2):
    return tuple((m[3*i]+sum(m[3*i+j+1]*x[j] for j in range(2)))%p for i in range(r))
def coeff(vals):
    t,u,v=vals
    return tuple(z for a,b,c in zip(t,u,v) for z in (a,(b-a)%p,(c-a)%p))
E=((0,0),(1,0),(0,1))
I=(0,1,0,0,0,1)

def core(seed,g,based=False):
    X=set(seed)
    while True:
        Y=X|{g[a,b] for a,b in product(X,repeat=2)}
        if based:Y=basis(Y,phi)
        if len(Y)==len(X): return Y
        X=Y

def contexts(X,g,based=False):
    T={I}
    while True:
        W=set(T)
        for a,m in product(X,T):
            z=[eval_map(m,x) for x in E]
            W.add(coeff([g[b,a] for b in z]))
            W.add(coeff([g[a,b] for b in z]))
        if based: W=basis(W,lambda m:phi(m,1))
        if len(W)==len(T): return W
        T=W

def root_row(m,l0,l1):
    return tuple((l0*a+l1*b)%p for a,b in zip(m[:3],m[3:]))
def nulls(T):
    return {x for x in ALL if all((b*x[0]+c*x[1])%p==0 for a,b,c in T)}
def difference(a,b):return tuple((x-y)%p for x,y in zip(a,b))
def quotient(v,ns):
    return min(tuple((x+y)%p for x,y in zip(v,n)) for n in ns)

cases=checks=states=marksets=hidden=0
for hidden_design in (False,True):
    for it in range(22):
        coeffs=[[rng.randrange(p) for j in range(9)] for i in range(2)]
        if hidden_design:
            coeffs[0]=[x if k in (0,1,3,5) else 0 for k,x in enumerate(coeffs[0])]
        f=table(coeffs)
        X=core(E,f)
        Xb=core(basis(E,phi),f,True)
        assert len(Xb)==len(basis(X,phi))
        # To compute linear context coefficients it is sufficient to use
        # degree-1 genuine basis (E is such a basis here).
        T=contexts(X,f)
        T1=contexts(E,f,True)
        assert len(T1)==len(basis(T,lambda x:phi(x,1)))
        l=(1,0) if hidden_design else rng.choice(((1,0),(0,1),(1,1),(1,2)))
        raw={root_row(t,*l) for t in T}; small={root_row(t,*l) for t in T1}
        N=nulls(raw)
        assert N==nulls(small)
        for a,b in product(ALL,repeat=2):
            assert (quotient(a,N)==quotient(b,N))==all(
                eval_map(t,a,1)==eval_map(t,b,1) for t in raw)
            assert quotient(f[a,b],N)==quotient(f[quotient(a,N),quotient(b,N)],N)
            checks+=2
        assert {eval_map((0,*l),x,1) for x in X}=={eval_map((0,*l),quotient(x,N),1) for x in X}
        hidden+=len(N)>1
        cases+=1;states+=len(X);marksets+=len(T)
print("Finite multi-affine grammars / actual states / actual crossed contexts / quotient checks / nontrivial invisible spaces:",cases,states,marksets,checks,hidden)
