"""Exact replay of occurrence-two Boolean gap sign and residual interpolation."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
from collections import Counter, defaultdict

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

R=Random(551829)
M=((2,1),(1,1))
I=((1,0),(0,1))
K=((1,1),(1,-1))


def dyad(j):
    return F(2**j) if j>=0 else F(1,2**(-j))


def inv_field(x):
    return x!=0 and x<=1 and x>=-2 and (abs(x)<2 or x==-2) and all(
        y&(y-1)==0 for y in (abs(x.numerator),x.denominator))


def exact(fields,E):
    vs=sorted(fields)
    ans=F(0)
    for a in product((0,1),repeat=len(vs)):
        z=dict(zip(vs,a))
        q=F(1)
        for i,x in z.items():
            if x:
                q*=fields[i]
        for u,v in E:
            q*=M[z[u]][z[v]]
        ans+=q
    return ans


def peel(r,E):
    r=dict(r); E=list(E); c=F(1); typ=Counter()
    assert all(inv_field(x) for x in r.values())
    while True:
        new=[]
        for u,v in E:
            if u==v:
                c*=2
                r[u]/=2
                typ["loop"]+=1
            else:
                new.append((u,v))
        E=new
        assert all(inv_field(x) for x in r.values())
        nb={i:[] for i in r}
        for u,v in E:
            nb[u].append(v);nb[v].append(u)
        isolated=next((u for u in r if not nb[u]),None)
        if isolated is not None:
            c*=1+r.pop(isolated)
            typ["isolated"]+=1
            if not c:
                typ["zero"]+=1
                return c,{},[],typ
            continue
        v=next((u for u in r if r[u]==-2 and len(nb[u])<=2),None)
        if v is None:
            break
        del r[v]
        if len(nb[v])==1:
            u=nb[v][0]
            c*=-r.pop(u)
            E=[ij for ij in E if u not in ij]
            typ["leaf pin"]+=1
        else:
            u,w=nb[v]
            E=[ij for ij in E if v not in ij]
            c*=2
            r[u]/=-2
            if u!=w:
                r[u]*=r.pop(w)
                E=[tuple(u if x==w else x for x in ij) for ij in E]
                typ["merge"]+=1
            else:
                typ["double link"]+=1
    degree=Counter(x for t in E for x in t)
    assert all(di>=1 and (r[v]!=-2 or di>=3) for v,di in degree.items())
    assert set(degree)==set(r)
    # Raise the analytic bound |lambda| <= 2^{-d/6} to power six.
    assert all(abs(r[v])**6 <= 2**(2*di) for v,di in degree.items())
    return c,r,E,typ


def gtruth(n,E):
    Q=[sum(1<<i for i in t) for t in E]
    return sum((-1)**sum(z&m==m for m in Q) for z in range(1<<n))


def from_formula(n,terms):
    occ=[[] for _ in range(n)]
    d={}
    c=F(1)
    for i,t in enumerate(terms):
        if not t:
            c=-c
            continue
        d[i]=len(t)
        for u in t:
            occ[u].append(i)
    assert max(map(len,occ),default=0)<=2
    av={v:[] for v in d}
    target={}
    at={v:"sign" for v in d if d[v]==1}
    ix=len(terms)
    for k,I0 in enumerate(occ):
        if not I0:
            c*=2
            continue
        if len(I0)==1:
            I0=I0+[ix]
            at[ix]="free"
            d[ix]=1;av[ix]=[]
            ix+=1
        u,v=I0
        target[k]=(u,v)
        av[u].append(k); av[v].append(k)
    wanted={}
    for i,t in d.items():
        if t>=3:
            wanted[i]=i
    def find(i):
        while wanted[i]!=i:
            i=wanted[i]
        return i
    def join(i,j):
        wanted[find(i)]=find(j)
    used=set(); links=[]; ends=[]
    def other(k,v):
        i,j=target[k]
        assert v in (i,j)
        return j if i==v else i
    def follow(v,k):
        used.add(k)
        u=other(k,v); moves=0
        while d[u]==2:
            moves+=1
            ed=next(i for i in av[u] if i!=k)
            used.add(ed)
            k=ed; u=other(k,u)
        return u,moves
    def prod0(a,b):
        return sum(a[i]*b[i] for i in (0,1))
    def mul(A,x):
        return tuple(prod0(a,x) for a in A)
    def unary(i):
        return (1,1) if at[i]=="free" else (1,-1)
    for v,d0 in d.items():
        if d0==2:
            continue
        for k in av[v]:
            if k in used:
                continue
            u,L=follow(v,k)
            c*=2**(L//2)
            A=K if L%2 else I
            if u in wanted and v in wanted:
                links.append((u,v,L%2))
                if L%2:
                    join(u,v)
            elif u in wanted or v in wanted:
                pp,q=(u,v) if u in wanted else (v,u)
                W=mul(A,unary(q))
                ends.append((pp,(sum(W),W[1])))
            else:
                c*=prod0(unary(v),mul(A,unary(u)))
    left=set(target)-used
    while left:
        e=left.pop(); u,v=target[e]; atv=v
        assert d[u]==d[v]==2
        length=1
        while atv!=u:
            q=next(k for k in av[atv] if k!=e)
            left.remove(q)
            atv=other(q,atv)
            length+=1;e=q
        c*=0 if length%2 else 2**(length//2+1)
    if not c:
        return F(0),{},[]
    groups={find(u):[F(1),F(1)] for u in wanted}
    for u in wanted:
        groups[find(u)][1]*=-2
    for u,V in ends:
        for i in (0,1):
            groups[find(u)][i]*=V[i]
    E=[]
    for u,v,L in links:
        a,b=find(u),find(v)
        if a==b:
            groups[a][0]*=2
            groups[a][1]*=(-1 if L else 1)
        else:
            assert not L
            E.append((a,b))
    if any(not any(v) for v in groups.values()):
        return F(0),{},[]
    fixed={u:int(not v[0]) for u,v in groups.items() if not all(v)}
    for u,z in fixed.items():
        c*=groups[u][z]
    edge=[]
    for u,v in E:
        if u in fixed and v in fixed:
            c*=M[fixed[u]][fixed[v]]
        elif u in fixed or v in fixed:
            a,b=(u,v) if u in fixed else (v,u)
            for bit in (0,1):
                groups[b][bit]*=M[fixed[a]][bit]
        else:
            edge.append((u,v))
    fields={}
    for u,v in groups.items():
        if u in fixed:
            continue
        c*=v[0]
        fields[u]=v[1]/v[0]
    assert all(inv_field(x) for x in fields.values())
    return c,fields,edge


def supported(E,vs,k):
    ar={v:[] for v in vs}
    for u,v in E:
        ar[u].append(v);ar[v].append(u)
    deg={u:len(v) for u,v in ar.items()}
    now=set()
    for v in vs:
        if deg[v]>k:
            continue
        def go(S,F,inc,b):
            if not inc:
                now.add(frozenset(S))
                return
            u,*tail=inc
            if u in S or u in F:
                go(S,F,tail,b)
            else:
                go(S,F|{u},tail,b)
                if b+deg[u]<=k:
                    go(S|{u},F,tail+ar[u],b+deg[u])
        go({v},set(),ar[v],deg[v])
    return now,deg


def coeff(r,E,allow,k,d):
    b=[F(0)]*(k+1)
    for bits in product((0,1),repeat=len(allow)):
        S={u for u,z in zip(allow,bits) if z}
        p=sum(d[u] for u in S)
        if p>k:
            continue
        cut=sum((u in S)!=(v in S) for u,v in E)
        assert (p+cut)%2==0
        a=dyad(-(p+cut)//2)
        for v in S:
            a*=r[v]
        b[p]+=a
    return b


def log(b):
    l=[F(0)]*len(b);v=[F(0)]*len(b)
    assert b[0]==1
    for j in range(1,len(b)):
        v[j]=j*b[j]-sum(v[i]*b[j-i] for i in range(1,j))
        l[j]=v[j]/j
    return l


def check_logs(r,E,k,full=True):
    sets,d=supported(E,list(r),k)
    if full:
        brute=set()
        for i in range(1,len(r)+1):
            for S in combinations(r,i):
                if sum(d[u] for u in S)>k:
                    continue
                L={S[0]}
                while True:
                    W=L|{v for e in E if set(e)<=set(S) and set(e)&L for v in e}
                    if W==L:
                        break
                    L=W
                if L==set(S):
                    brute.add(frozenset(S))
        assert sets==brute
    x=[F(0)]*(k+1)
    for S in sets:
        for i in range(len(S)+1):
            for T in combinations(sorted(S),i):
                sg=(-1)**(len(S)-i)
                x=[a+sg*b for a,b in zip(x,log(coeff(r,E,T,k,d)))]
    if full:
        y=log(coeff(r,E,list(r),k,d))
        assert x==y
    return len(sets)


def main():
    M0=Counter()
    L=0
    for size in range(1,9):
        for j in range(65):
            r={i:R.choice([-F(2),-F(1),F(1),-F(1,2),F(1,2),F(1,4)]) for i in range(size)}
            E=[tuple(R.choices(range(size),k=2)) for _ in range(R.randrange(2*size+1))]
            V=exact(r,E)
            c,R0,E0,k=peel(r,E)
            got=exact(R0,E0)
            assert c*got==V and got>0
            M0.update(k)
            if j%7==0:
                L+=check_logs(R0,E0,7)
    # Force a high-degree collapse without an exponential full selector sum.
    r={i:F(1,2) for i in range(45)}
    r.update({0:-F(2),1:-F(2),2:-F(2)})
    E=[(0,2),(2,1)]+[(0,j) for j in range(3,25)]+[(1,j) for j in range(25,45)]
    w,V,S,Q=peel(r,E)
    assert w==2 and len(V)==43 and max(Counter(j for e in S for j in e).values())==42
    wide=check_logs(V,S,7,False)
    assert wide==42
    count=0
    for n in range(1,11):
        for j in range(40):
            T=[tuple(t) for k in range(min(n,5)+1) for t in combinations(range(n),k)]
            R.shuffle(T)
            E=[];loc=Counter()
            for t in T:
                if any(loc[v]>=2 for v in t) or R.random()<.3:
                    continue
                E.append(t);loc.update(t)
            c,r,G=from_formula(n,E)
            assert gtruth(n,E)==c*exact(r,G)
            c2,r2,G2,D0=peel(r,G)
            assert gtruth(n,E)==c*c2*exact(r2,G2)
            count+=1
    assert all(M0[k]>0 for k in ("loop","isolated","leaf pin","merge","double link","zero"))
    print(count,dict(M0),L,wide,"occurrence-two Boolean sign exact PASS")


if __name__=="__main__":
    main()
