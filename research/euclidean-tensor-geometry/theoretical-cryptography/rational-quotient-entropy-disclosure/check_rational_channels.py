#!/usr/bin/env python3
from collections import Counter
from decimal import Decimal as Dec, localcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

cnt=Counter()
def dec(x):
    return Dec(x.numerator)/Dec(x.denominator)

def proj(q,lab):
    out={}
    for a,x in zip(lab,q):
        out[a]=out.get(a,F(0))+x
    return tuple(out.values())

@lru_cache(None)
def search_entropy(q):
    with localcontext() as c:
        c.prec=85
        x=[dec(y) for y in q if y]
        return F(-sum((y*y.ln() for y in x),Dec(0)))

@lru_cache(None)
def log_interval(x, terms=30):
    """Rational endpoints, no numerical log."""
    def small(y):
        z=(y-1)/(y+1)
        assert 0<=z<=F(1,3)
        power=z; acc=F(0)
        for j in range(terms):
            acc+=2*power/(2*j+1); power*=z*z
        return acc,acc+2*power/((2*terms+1)*(1-z*z))
    power=0
    while x<1:
        x*=2;power-=1
    while x>=2:
        x/=2;power+=1
    lo,hi=small(x)
    lo2,hi2=small(F(2))
    if power<0: lo2,hi2=hi2,lo2
    return lo+power*lo2,hi+power*hi2

def H(q):
    lo=hi=F(0)
    for x in q:
        if x:
            u,v=log_interval(x)
            lo-=x*v;hi-=x*u
    return lo,hi

def dep(Q):
    N=len(Q); M=[list(v) for v in zip(*Q)]
    R=len(M);row=0;piv=[]
    for k in range(N):
        i=next((i for i in range(row,R) if M[i][k]),None)
        if i is None:continue
        M[row],M[i]=M[i],M[row];a=M[row][k]
        M[row]=[v/a for v in M[row]]
        for i in range(R):
            if i!=row:
                a=M[i][k]
                M[i]=[x-a*y for x,y in zip(M[i],M[row])]
        piv.append(k);row+=1
    k=next(j for j in range(N) if j not in piv)
    d=[F(0)]*N;d[k]=F(1)
    for i,j in enumerate(piv):d[j]=-M[i][k]
    assert sum(d)==0 and min(d)<0<max(d)
    return d

def canonical(lab):
    a={};return tuple(a.setdefault(x,len(a)) for x in lab)

def driver(p,levels,labs,r,b):
    s0=len(p); L=len(labs); eps=F(1,1<<b)
    labs=[canonical(t) for t in labs]; assert labs[0]==tuple(range(s0))
    meet=[[labs.index(canonical(tuple(zip(a,b)))) for b in labs] for a in labs]
    comparable=lambda a,b: meet[a][b]==a
    assert all(r[i]<r[j] for i in range(L) for j in range(L) if i!=j and comparable(i,j))
    kappa=min(r[j]-r[i] for i in range(L) for j in range(L) if i!=j and comparable(i,j))
    s=min(F(1,2),eps/(8*(1+levels[0]*max(r))))
    t=[(1-s)*x for x in levels if x]
    m=len(t)
    topp=next(v for v in range(L) if all(comparable(u,v) for u in range(L)))
    ds=[F(1,64),eps/(128*(L+1)),s*min((x for x in levels if x),default=F(1))*min(r[1:])/(32*(L+1))]
    if m>=2:ds.append(kappa*min(a-b for a,b in zip(t,t[1:]))/64)
    delta=F(1)
    while delta>min(ds):delta/=2
    h=(delta/4)**2; eta=delta/8
    A=lambda q,j,i:search_entropy(proj(q,labs[i]))+t[j]*r[i]
    C=[min(A(p,j,i) for i in range(L))-eta for j in range(m)]
    cnt["configs"]+=1
    frontier=[(F(1),p)]
    for j,rho in enumerate(levels):
        next_=[]
        all_lower=F(0)
        for prob,prior in frontier:
            if not rho:
                groups={}
                for ar,w in enumerate(prior):
                    if w:groups.setdefault(labs[topp][ar],[]).append(ar)
                PC={C:sum(prior[i] for i in I) for C,I in groups.items()}
                stops={F(0),F(1)};ends={}
                for C,I in groups.items():
                    a=F(0);ends[C]=[]
                    for i in I:
                        a+=prior[i]/PC[C];ends[C].append((a,i));stops.add(a)
                curr=[]
                Z=sorted(stops)
                for a,b in zip(Z,Z[1:]):
                    z=[F(0)]*s0
                    for C in groups:
                        i=next(i for x,i in ends[C] if x>a)
                        z[i]=PC[C]
                    curr.append((b-a,tuple(z)))
                assert len(curr)<=s0
                assert proj(prior,labs[topp])==proj(p,labs[topp])
                cnt["zero-level channels"]+=1
            else:
                pairs=list(product(range(j,m),range(L)))
                qset=[(F(1),prior,False)]
                for rnd in range(s0+len(pairs)+1):
                    temp=[]
                    for w,q,done in qset:
                        if done:temp.append((w,q,True));continue
                        G={a for a in pairs if A(q,*a)<=C[a[0]]+4*delta}
                        W=min(range(L),key=lambda i:A(q,j,i)); M=W
                        for i,u in sorted(G):
                            if i==j:M=meet[M][u]
                        assert all(comparable(M,v) for i,v in G)
                        move=next(((u,v) for u in range(s0) for v in range(u)
                                   if q[u] and q[v] and labs[M][u]==labs[M][v]),None)
                        if move is None:
                            temp.append((w,q,True));continue
                        u,v=move;children=[];cnt["splits"]+=1
                        for inc, decr in ((u,v),(v,u)):
                            def point(z):
                                a=list(q);a[inc]+=z;a[decr]-=z;return tuple(a)
                            def ok(z):
                                p0=point(z)
                                return all(A(p0,i,v)>=C[i]+2*delta for i,v in pairs if (i,v) not in G)
                            lo,hi=F(0),q[decr]
                            assert ok(lo)
                            if ok(hi):lo=hi;cnt["atom endpoints"]+=1
                            else:
                                while hi-lo>h:
                                    mid=(hi+lo)/2
                                    if ok(mid):lo=mid
                                    else:hi=mid
                                cnt["guard endpoints"]+=1
                            assert lo>0
                            z=point(lo)
                            G1={a for a in pairs if A(z,*a)<=C[a[0]]+4*delta}
                            assert G<=G1 and (G<G1 or sum(x>0 for x in z)<sum(x>0 for x in q))
                            children.append((lo,z))
                        S1=sum(x for x,y in children)
                        for a,z in children:temp.append((w*(S1-a)/S1,z,False))
                    while len(temp)>s0:
                        d=dep([q for w,q,done in temp])
                        xi=min(w/li for (w,q,done),li in zip(temp,d) if li>0)
                        temp=[(w-xi*li,q,done) for (w,q,done),li in zip(temp,d) if w-xi*li]
                        cnt["deleted"]+=1
                    assert sum(w for w,q,done in temp)==1 and all(w>0 for w,q,d in temp)
                    assert tuple(sum(w*q[i] for w,q,d in temp) for i in range(s0))==prior
                    qset=temp
                    if all(d for w,q,d in qset):break
                else:raise AssertionError("height bound")
                curr=[(w,q) for w,q,d in qset]
            for w,q in curr:
                lo,hi=H(q)
                if rho:
                    for v in range(1,L):
                        assert hi-H(proj(q,labs[v]))[0]<=rho*r[v]
                        cnt["certified caps"]+=1
                else:
                    assert len({labs[topp][i] for i,x in enumerate(q) if x})==sum(x>0 for x in q)
                    assert proj(q,labs[topp])==proj(p,labs[topp])
                    cnt["zero-level leaves"]+=1
                all_lower+=prob*w*lo
                next_.append((prob*w,q))
                cnt["posterior leaves"]+=1
        Fupper=min(H(proj(p,labs[v]))[1]+rho*r[v] for v in range(L))
        if rho:assert Fupper-all_lower<=eps
        else:assert all_lower==H(proj(p,labs[topp]))[0]
        assert sum(w for w,q in next_)==1
        assert tuple(sum(w*q[i] for w,q in next_) for i in range(s0))==p
        cnt["certified stages"]+=1
        frontier=next_

def part(n):
    P=[(0,)]
    while len(P[0])<n:P=[a+(j,) for a in P for j in range(max(a)+2)]
    return sorted(P,key=lambda a: max(a),reverse=True)

binary=[[0,1],[0,0]]
driver((F(1,2),)*2,[F(2,5),F(1,6),F(0)],binary,[0,1],6)
driver((F(1,2**31),F(1)-F(1,2**31)),[F(2,2**32),F(1,2**32)],binary,[0,1],7)
driver((F(7,19),F(12,19)),[F(1,2),F(1,2)-F(1,2**27),F(1,4)],binary,[0,1],15)

diamond=[[0,1,2,3],[0,0,1,1],[0,1,0,1],[0,1,1,0],[0,0,0,0]]
for w in [(1,1,1,1),(2,5,8,17),(0,2,4,7)]:
    driver(tuple(F(x,sum(w)) for x in w),[F(7,10),F(2,5),F(1,9),F(0)],diamond,[0,1,1,1,2],8)
P=part(4)
driver((F(1,19),F(2,19),F(5,19),F(11,19)),[F(2,5),F(1,8)],P,[3-max(p) for p in P],8)
driver((F(1,7),F(1,7),F(2,7),F(3,7)),[F(4,9),F(1,3)],P,[3-max(p) for p in P],6)
nonconstant_top=[[0,1,2,3,4],[0,0,1,1,2]]
driver(tuple(F(x,19) for x in [1,3,4,5,6]),[F(5,11),F(1,9),F(0)],nonconstant_top,[0,1],10)
driver(tuple(F(x,13) for x in [1,2,3,0,7]),[F(0)],nonconstant_top,[0,1],8)
assert all(cnt[s] for s in ("atom endpoints","guard endpoints","deleted"))
print("guarded rational channels:", ", ".join(str(cnt[k])+" "+k for k in sorted(cnt)))
