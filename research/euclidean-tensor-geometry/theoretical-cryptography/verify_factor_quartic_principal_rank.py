"""Exact rank-moment, quartic estimator, and coherent bent-gauge checks."""
if not __debug__:
    raise RuntimeError("Run without -O")
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random

def ix(z):
    while z:
        a=z&-z;z^=a;yield a.bit_length()-1

def basis(rows):
    piv={}
    for row in rows:
        while row and row.bit_length() in piv:row^=piv[row.bit_length()]
        if row:piv[row.bit_length()]=row
    return piv

def rank(rows):return len(basis(rows))

def system(rows,n):
    piv={}
    for a,b in rows:
        while a and a.bit_length() in piv:
            x,y=piv[a.bit_length()];a,b=a^x,b^y
        if a:piv[a.bit_length()]=(a,b)
        elif b:return None
    ids=sorted(piv)
    def sol(x,homogeneous):
        for i in ids:
            a,b=piv[i]
            if (a&x).bit_count()%2 != (0 if homogeneous else b):x^=1<<(i-1)
        return x
    return sol(0,False),[sol(1<<j,True) for j in range(n) if j+1 not in piv]

def space(u):
    s=[0]
    for v in u:s += [t^v for t in s]
    return s

def polar(q,n):
    A=[0]*n
    for p in q:
        if p.bit_count()==2:
            u,v=ix(p);A[u]^=1<<v;A[v]^=1<<u
    return A

def value(p,x):return sum((z&x)==z for z in p)&1

def add(p,q):return set(p)^set(q)

def mul(p,q):
    T=set()
    for u in p:
        for v in q:T.symmetric_difference_update({u|v})
    return T

def lin(s):return {1<<i for i in ix(s)}

def gauss(f):
    p=set(f)
    n=0
    while (q:=next((z for z in p if z.bit_count()==2),None)) is not None:
        a=q&-q;b=q^a
        L={u^a for u in p if u&a and not u&b}
        R={u^b for u in p if u&b and not u&a}
        p={u for u in p if not u&q}^mul(L,R)
        n+=1
    assert all(u.bit_count()<=1 for u in p)
    return F(0) if p-{0} else F(1-2*(0 in p),1<<n)

def coeffs(q,m):
    A=polar(q,m)
    _,K=system(((u,0) for u in A),m)
    q0=int(0 in q)
    s,C=system(((v,value(q,v)^q0) for v in K),m)
    for b in space(C):
        z=s^b
        w=gauss(q^lin(z))
        assert abs(w)==F(1,1<<(len(C)//2))
        yield z,w

def quartic(q,U,R):
    out=F(0)
    for s,v in coeffs(q,len(U)):
        f=set(R)
        for j in ix(s):f^=U[j]
        out+=v*gauss(f)
    return out

def conditional_rank(A,B,y):
    return rank(v^((a&y) if (y>>i&1) else 0)
                      for i,(a,v) in enumerate(zip(A,B)))

def all_small_ranks():
    count=0
    for n in range(1,7):
        edges=list(combinations(range(n),2))
        size=range(1<<n)
        pw=[(3**(n-i.bit_count())) for i in size] # Bernoulli p=1/4
        for m in range(1<<len(edges)):
            A=[0]*n
            for i in ix(m):
                u,v=edges[i];A[u]^=1<<v;A[v]^=1<<u
            k=rank(A)//2
            P=[0]*(k+1);Q=[0]*(k+1)
            for s in size:
                j=rank(A[i]&s for i in ix(s))//2
                P[j]+=1;Q[j]+=pw[s]
            for B,b in ((P,2),(Q,4)):
                c=0;u=0
                for j in range(k+1):
                    c+=B[j];u+=comb(k,j)*(b*b-1)**(k-j)
                    assert c*(b**(2*k))<=u*(b**n)
            N=sum(t<<(k-j) for j,t in enumerate(P))
            assert (N*(8**k)==(7**k)*(1<<(n+k)))==all(x.bit_count()<=1 for x in A)
            count+=1
    assert count==33867
    print("PASS all",count,"binary alternating matrices through order six; two Bernoulli laws + equality")

def randpoly(n,rng):
    return {p for p in [0]+[1<<j for j in range(n)]+[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
                 if rng.randrange(3)==0}

def walsh(u):
    out=u[:]
    for k in range((len(out)-1).bit_length()):
        j=1<<k
        for s in range(0,len(out),2*j):
            for i in range(s,s+j):
                a,b=out[i],out[i+j]
                out[i],out[i+j]=a+b,a-b
    return out

def mobius(u):
    out=u[:]
    for i in range((len(out)-1).bit_length()):
        t=1<<i
        for k in range(len(out)):
            if k&t:out[k]^=out[k^t]
    return {i for i,b in enumerate(out) if b}

def bent(q,m,rng):
    p=set(q)-{0}
    A=polar(p,m)
    _,K=system(((a,0) for a in A),m)
    h=m+len(K)
    for i in range(len(K)):
        a,_=system(((v,int(i==j)) for j,v in enumerate(K)),m)
        p.symmetric_difference_update({(1<<(m+i))|(1<<x) for x in ix(a)})
    P=polar(p,h)
    assert rank(P)==h and h%2==0
    c=1<<(h//2)
    g=[1-2*value(p,t) for t in range(1<<h)]
    w=walsh(g)
    assert {abs(x) for x in w}=={c}
    dual=mobius([int(t<0) for t in w])
    assert all(z.bit_count()<=2 for z in dual)
    W=walsh([1-2*value(dual,t) for t in range(1<<h)])
    assert W==[c*x for x in g]
    for x in [0,(1<<m)-1]+[rng.randrange(1<<m) for _ in range(6)]:
        for ctrl in (0,1):
            u=x if ctrl else 0
            # H followed by the dual correction leaves constant raw sign for all outcomes t.
            ans=[W[t^u]*(1-2*(value(p,t)^(value(p,t^u)^value(p,t)^value(p,u))))
                 for t in range(1<<h)]
            # The unnormalized sum carries c before the two exterior H scalings.
            assert ans==[c*(1-2*value(p,u))]*(1<<h)
            res=walsh(ans)
            assert res[0]==c*(1<<h)*(1-2*value(p,u)) and set(res[1:])<={0}
    return h

def random_tests():
    S=Random(378)
    for t in range(86):
        m=1+t%5;N=2*m+(t%2)
        q=randpoly(m,S)
        R=randpoly(N,S)
        U=[{(1<<i)|(1<<(m+i))}^p for i,p in enumerate(
              {1<<i for i in list(range(m))+list(range(2*m,N)) if S.randrange(2)}|
              ({0} if S.randrange(2) else set()) for j in range(m))]
        direct=F(sum(1-2*(value(q,sum(value(u,v)<<i for i,u in enumerate(U)))^value(R,v))
                              for v in range(1<<N)),1<<N)
        z=quartic(q,U,R)
        assert z==direct
        A=polar(q,m)
        B=[(r>>m)&((1<<m)-1) for r in polar(R,N)[m:2*m]]
        k=rank(A)//2
        norm=sum(F(1,1<<(conditional_rank(A,B,v)//2)) for v in range(1<<m))/(1<<m)
        assert abs(z)<=norm<=F(31,32)**k
        if not any(B):assert norm<=F(7,8)**k
        if t<31:bent(q,m,S)
    print("PASS 86 exact quartic comparisons, conditional rank screens, and 31 coherent bent gauges")

def big():
    for k in (1,3,5,9,21):
        m=2*k
        qa={(1<<a)|(1<<b) for a in range(k) for b in range(k,m)}
        L={1<<a for a in range(k)}
        R={1<<b for b in range(k,m)}
        U=[{(1<<j)|(1<<(m+j))}|(R if j<k else L) for j in range(m)]
        ans=quartic(qa,U,set())
        assert ans==F((1<<m)-1,1<<(m+1))>F(1,3)
    assert F(7,8)**64<F(1,1000)
    print("PASS five dense rank-two constant-gap fixtures through m=42; rank-128 screen below 1e-3")

if __name__=="__main__":
    all_small_ranks();random_tests();big()
