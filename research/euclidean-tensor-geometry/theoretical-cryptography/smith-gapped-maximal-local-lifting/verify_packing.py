"""Independent finite-field and combinatorial profile checks."""
from collections import Counter
from itertools import product
from random import Random


def align(e,f,a):
    # Reconstruct from the successive quotient dimensions, not from floor/remainder.
    tail=[e*f]
    for h in range(a+2):
        tail.append(f*sum(h*e<=j<(h+1)*e for j in range(a)))
    return tuple(sorted(h for h in range(len(tail)-1)
                        for _ in range(tail[h]-tail[h+1])))


def decide(types,target):
    sizes=Counter(target)
    peak=max(target,default=0)
    choices=[(j,b) for j,(e,_,_) in enumerate(types) for b in range(e)]
    states={(tuple(0 for _ in types),0)}
    for h in range(peak+1):
        out=set()
        for nums,pending in states:
            avail=[n-u for u,(_,_,n) in zip(nums,types)]
            for raw in product(*(range(avail[j]+1) for j,b in choices)):
                used=[0]*len(types)
                lo=hi=0
                for z,(j,b) in zip(raw,choices):
                    e,f,_=types[j]
                    used[j]+=z
                    lo+=z*f*(e-b); hi+=z*f*b
                if lo+pending==sizes[h] and all(k<=l for k,l in zip(used,avail)):
                    out.add((tuple(u+k for u,k in zip(nums,used)),hi))
        states=out
    return (tuple(n for e,f,n in types),0) in states


def trim(a):
    a=list(a)
    while a and not a[-1]: a.pop()
    return a


def mod_reduce(a,b,p):
    a=list(a)
    for j in range(len(a)-1,len(b)-2,-1):
        u=a[j]*pow(b[-1],-1,p)%p
        for k,c in enumerate(b): a[j-len(b)+1+k]=(a[j-len(b)+1+k]-u*c)%p
    return trim(a[:len(b)-1])


def multiply(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return trim(c)


def minus(a,b,p):
    return trim([(x-y)%p for x,y in
                 zip(a+[0]*max(0,len(b)-len(a)),b+[0]*max(0,len(a)-len(b)))])


def pgcd(a,b,p):
    while b: a,b=b,mod_reduce(a,b,p)
    if not a: return []
    c=pow(a[-1],-1,p)
    return [c*x%p for x in a]


def pwr(a,k,b,p):
    res=[1]
    while k:
        if k&1: res=mod_reduce(multiply(res,a,p),b,p)
        a=mod_reduce(multiply(a,a,p),b,p)
        k>>=1
    return res


def irreducible(g,p):
    a=[0,1]; t=[0,1]; d=len(g)-1
    for j in range(1,d+1):
        a=pwr(a,p,g,p)
        if j<=d//2 and len(pgcd(g,minus(a,t,p),p))>1: return False
    return a==mod_reduce(t,g,p)


def first_example(d,p):
    # Used only to find the specific small tester polys, not by the reduction.
    for k in range(1,5000):
        a=[]
        for _ in range(d):
            a.append(k%p); k//=p
        a.append(1)
        if irreducible(a,p): return a
    raise AssertionError("small fixture search failed")


def shift(g,v,p):
    a=[]
    for c in reversed(g):
        a=multiply(a,[v,1],p)+[0]
        a[0]=(a[0]+c)%p
        a=trim(a)
    return a


def degrees(g,p):
    a=[0,1]; t=a; dp={}
    for h in range(1,len(g)):
        a=pwr(a,p,g,p)
        L=len(pgcd(g,minus(a,t,p),p))-1
        L-=sum(j*k for j,k in dp.items() if h%j==0)
        assert L>=0 and L%h==0
        if L: dp[h]=L//h
    return dp


def subset_criterion(deg,s):
    m=len(deg)
    return any(sum(a for j,a in enumerate(deg) if mask>>j&1)==s
               for mask in range(1<<m))


def reductions():
    p=31; fixtures=((4,4,4,7,5,6),(4,4,4,6,6,6))
    outcomes=[]
    for ds in fixtures:
        used=Counter(); ambient=[1]; groups={}
        for d in ds:
            if d not in groups: groups[d]=first_example(d,p)
            g=shift(groups[d],used[d],p)
            used[d]+=1
            assert irreducible(g,p)
            ambient=multiply(ambient,g,p)
        deriv=trim([i*c%p for i,c in enumerate(ambient)][1:])
        assert pgcd(ambient,deriv,p)==[1]
        cnt=degrees(ambient,p)
        assert cnt==Counter(ds)
        lift=ambient[:-1]
        for i in range(len(lift)):
            lift[i]+=p*((int(i==0)*2-lift[i])*pow(p,-1,4)%4)
        lift.append(1)
        assert lift[0]%4==2 and all(c%2==0 for c in lift[:-1])
        assert [c%p for c in lift]==ambient
        profile=(0,)*15+(1,)*15
        test=decide([(1,j,n) for j,n in cnt.items()],profile)
        assert test==subset_criterion(ds,15)
        outcomes.append(int(test))
    assert outcomes==[1,0]
    print("explicit 2-Eisenstein degree-30 reductions at p=31: yes/no = 1/0")


def independent_profiles():
    rng=Random(474)
    tested=pos=0
    for _ in range(110):
        types=tuple((rng.randint(1,3),rng.randint(1,2),rng.randint(1,2))
                    for _ in range(rng.randint(1,2)))
        items=[(e,f) for e,f,k in types for _ in range(k)]
        hmax=rng.randint(1,2)
        poss=set()
        for exps in product(*(range(e*hmax+1) for e,f in items)):
            poss.add(tuple(sorted(x for (e,f),a in zip(items,exps) for x in align(e,f,a))))
        r=sum(e*f for e,f in items)
        extras=set(tuple(sorted(rng.randrange(hmax+1) for _ in range(r))) for _ in range(8))
        for profile in poss|extras:
            ans=decide(types,profile)
            assert ans==(profile in poss)
            tested+=1;pos+=int(ans)
    print(f"independent ramified layer DP / exhaustive profiles: {tested} tested, {pos} feasible")



def mat_mul(A,B,q=None):
    G=[[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
    return G if q is None else [[x%q for x in row] for row in G]


def target(v):
    r=len(v)
    return [[v[i] if i<r and j==r+i else 0 for j in range(2*r)] for i in range(2*r)]


def mat_poly(poly,A,q):
    n=len(A); W=[[0]*n for _ in A]
    for c in reversed(poly):
        W=mat_mul(W,A,q)
        for i in range(n): W[i][i]=(W[i][i]+c)%q
    return W


def scalar_eval(f,x):
    z=0
    for c in reversed(f): z=x*z+c
    return z


def untyped_hasse():
    nchecks=0
    for m in range(3,10):
        g=first_example(m-1,3)
        modf=[0]+g; f=modf[:-1]
        for i,c in enumerate(f):
            f[i]=c+3*((2*int(i==0)-c)*pow(3,-1,4)%4)
        f.append(1)
        if m==3:
            f=[6,4,0,1]   # The explicit example in the proof.
            modf=[0,1,0,1]
        assert f[0]%4==2 and all(c%2==0 for c in f[:-1])
        assert [c%3 for c in f]==modf
        assert degrees(modf,3)=={1:1,m-1:1}
        assert not decide([(1,1,1),(1,m-1,1)],tuple(range(m)))
        v=[3**i for i in range(m)]
        N=target(v)
        df=[i*f[i] for i in range(1,len(f))]
        lam=0; q=3
        for _ in range(5):
            assert scalar_eval(f,lam)%q==0
            t=next(j for j in range(3) if scalar_eval(f,lam+j*q)%(3*q)==0)
            lam+=t*q; q*=3
            assert scalar_eval(df,lam)%3!=0
            b=pow(scalar_eval(df,lam),-1,q)
            B=[[(lam*int(i==j)+b*N[i][j])%q for j in range(2*m)]
               for i in range(2*m)]
            assert mat_poly(f,B,q)==[[x%q for x in row] for row in N]
            nchecks+=1
        X=[[int(i==j+1) if j<m-1 else -f[i] for j in range(m)] for i in range(m)]
        for p in (2,5,7):
            q=p**3
            Z=[[X[i][j]*v[j]*pow(v[i],-1,q)%q for j in range(m)] for i in range(m)]
            C=[[v[-1] if i==0 and j==m-1 else 0 for j in range(m)] for i in range(m)]
            B=[a+c for a,c in zip(X,C)]+[[0]*m+z for z in Z]
            assert mat_poly(f,B,q)==[[x%q for x in row] for row in N]
            nchecks+=1
    print(f"untyped irreducible local/global failures: 7 degrees, {nchecks} exact local replays")


def typed_case():
    from fractions import Fraction as Q
    X=[[0,2],[1,0]]
    U=[[0,1],[0,0]]
    B=[a+b for a,b in zip(X,U)]+[[0,0]+a for a in X]
    N=target([1,1])
    assert mat_mul(B,B)==[[2*int(i==j)+N[i][j] for j in range(4)] for i in range(4)]
    translated=0
    for k in range(1,9):
        def S(t):
            A=[[int(i==j) for j in range(4)] for i in range(4)]
            A[0][1]=A[2][3]=t
            return A
        A=S(Q(1,6**k))
        Ai=S(Q(-1,6**k))
        B0=mat_mul(mat_mul(A,B),Ai)
        assert mat_mul(B0,A)==mat_mul(A,B)
        assert mat_mul(N,A)==mat_mul(A,N)
        assert any(x.denominator>1 for row in B0 for x in row if isinstance(x,Q))
        # Global L has basis (3^k/2^k)A. At 2 the chosen local basis
        # A/2^k differs by a scalar unit; at 3 the local basis 3^k A does too.
        # For every other prime it is already a unimodular integer local lattice.
        G=[[x*Q(3**k,2**k) for x in row] for row in A]
        assert mat_mul(B0,G)==mat_mul(G,B)
        assert mat_mul(N,G)==mat_mul(G,N)
        assert (3**k)%2 and (2**k)%3
        translated+=1
    print(f"typed lattice glue in mixed rational coordinates: {translated} exact examples")


if __name__=="__main__":
    reductions()
    independent_profiles()
    untyped_hasse()
    typed_case()
