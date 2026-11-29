"""Exact local sector tests for FactorFixedLocalityIncidenceSimulation.md (stdlib)."""
from itertools import combinations, product
from random import Random
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("run in normal Python mode, not with -O")


def zero(n):
    return [[0]*n for _ in range(n)]


def tr(a):
    return [list(x) for x in zip(*a)]


def mm(a,b):
    n=len(a)
    c=zero(n)
    for i,row in enumerate(a):
        for k,x in enumerate(row):
            if x:
                for j,y in enumerate(b[k]):
                    if y:
                        c[i][j]+=x*y
    return c


def add(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]


def ms(a,b):
    return [[b*x for x in r] for r in a]


def sub(a,b):
    return add(a,ms(b,-1))


def idm(n,e=1):
    return [[e*int(i==j) for j in range(n)] for i in range(n)]


def mix_index(x,d):
    z=0
    for v in x:
        z=d*z+v
    return z


def emb(z,d,Y,h):
    if tuple(Y)==tuple(range(z)):
        return h
    z0=list(product(range(d),repeat=z))
    a=zero(len(z0))
    out=[i for i in range(z) if i not in Y]
    aff=[(tuple(x[i] for i in out),mix_index((x[i] for i in Y),d)) for x in z0]
    for i,(i0,i1) in enumerate(aff):
        for j,(j0,j1) in enumerate(aff):
            if i0==j0:
                a[i][j]=h[i1][j1]
    return a


def histogram(n,d):
    return [sum(x!=0 for x in s) for s in product(range(d),repeat=n)]


def psd(a):
    a=[[F(x) for x in r] for r in a]
    assert tr(a)==a
    while a:
        assert all(r[i]>=0 for i,r in enumerate(a))
        l=next((i for i,r in enumerate(a) if r[i]),None)
        if l is None:
            assert not any(x for r in a for x in r)
            return
        b=a[l][l]
        I=[i for i in range(len(a)) if i!=l]
        a=[[a[i][j]-a[i][l]*a[l][j]/b for j in I] for i in I]


def data(n,d,k,rng,num):
    ans=[]
    if num==0 and d==2:
        # The two true local terms keep different supports. Their vacuum
        # creation at site 0 cancels but the total operator is not zero.
        ans.append(((0,),[[0,1],[1,0]]))
        ans.append(((0,1),[[0,0,-1,0],[0,0,0,0],[-1,0,0,0],[0,0,0,0]]))
        # A huge exactly preserving piece has no incidence charge.
        ans.append(((1,2),[[(-1)**i*(1<<95) if i==j else 0
                            for j in range(4)] for i in range(4)]))
    else:
        masks=[x for q in range(1,k+1) for x in combinations(range(n),q)]
        for u in (rng.sample(masks,min(7,len(masks)))+[tuple(range(k))]):
            l=d**len(u)
            a=zero(l)
            for i in range(l):
                for j in range(i+1):
                    a[i][j]=a[j][i]=rng.randrange(-3,4)
            ans.append((tuple(u),a))
    return ans


def split_fixtures(n,d,k,num,rng):
    l=d**n
    ts=data(n,d,k,rng,num)
    lhs=zero(l)
    raw=zero(l)
    residual=zero(l)
    all_cre={}
    sector=histogram(n,d)
    for X,h in ts:
        raw=add(raw,emb(n,d,X,h))
        sums=histogram(len(X),d)
        off=[[a if sums[i]!=sums[j] else 0 for j,a in enumerate(r)] for i,r in enumerate(h)]
        lhs=add(lhs,emb(n,d,X,off))
        by={}
        for i,a in enumerate(off):
            if not a[0]:
                continue
            state=list(product(range(d),repeat=len(X)))[i]
            Y=tuple(x for x,s in zip(X,state) if s)
            w=mix_index((s for s in state if s),d)
            if Y not in by:
                by[Y]=zero(d**len(Y))
            by[Y][w][0]+=a[0]
        res=off
        for Y,c in by.items():
            loc=tuple(X.index(y) for y in Y)
            res=sub(res,emb(len(X),d,loc,add(c,tr(c))))
            all_cre[Y]=c if Y not in all_cre else add(all_cre[Y],c)
        assert tr(res)==res and not any(res[0]) and not any(r[0] for r in res)
        residual=add(residual,emb(n,d,X,res))
    assert all(lhs[i][j]==(raw[i][j] if sector[i]!=sector[j] else 0)
               for i,j in product(range(l),repeat=2))
    reconstructed=residual
    variance=sum(r[0]**2 for r in lhs)
    power=0
    length2=0
    exact_cre=0
    overlaps=0
    commchecks=0
    for b in range(1,k+1):
        these={Y:A for Y,A in all_cre.items() if len(Y)==b and any(r[0] for r in A)}
        C=zero(l)
        for Y,V in these.items():
            C=add(C,emb(n,d,Y,V))
            exact_cre+=1
        reconstructed=add(reconstructed,add(C,tr(C)))
        assert all(not C[i][j] or sector[i]-sector[j]==b
                   for i,j in product(range(l),repeat=2))
        fb2=sum(r[0]**2 for r in C)
        power += fb2
        assert fb2==sum(r[0]**2 for a in these.values() for r in a)
        gram=mm(tr(C),C)
        lower=mm(C,tr(C))
        direct=sub(gram,lower)
        shift=zero(l)
        cmax=max((sum(sum(abs(r[0]) for r in c) for Y,c in these.items() if i in Y)
                  for i in range(n)),default=0)
        for (Y,c),(Z,a) in product(these.items(),repeat=2):
            if set(Y).isdisjoint(Z):
                continue
            S=tuple(sorted(set(Y)|set(Z)))
            sy=tuple(S.index(x) for x in Y)
            sz=tuple(S.index(x) for x in Z)
            a0=emb(len(S),d,sy,tr(c))
            a1=emb(len(S),d,sz,a)
            zc=sub(mm(a0,a1),mm(a1,a0))
            zc=sub(zc,idm(len(zc),zc[0][0]))
            assert not any(zc[0]) and not any(r[0] for r in zc)
            mark=histogram(len(S),d)
            assert all(not zc[i][j] or mark[i]==mark[j]
                       for i,j in product(range(len(zc)),repeat=2))
            shift=add(shift,emb(n,d,S,zc))
            overlaps+=1
        assert shift==sub(direct,idm(l,fb2))
        cap={}
        for j in range(n+1):
            I=[i for i in range(l) if sector[i]==j]
            cc=8*b*d**(2*b)*j*cmax*cmax
            assert all(sum(abs(shift[i][k]) for k in I)<=cc for i in I)
            cap[j]=cap.get(j-b,0)+fb2+cc
            psd([[cap[j]*int(i==k)-gram[i][k] for k in I] for i in I])
            commchecks+=1
            length2+=len(I)**2
    assert power==variance and reconstructed==lhs
    if num==0 and d==2:
        assert variance==0 and lhs!=zero(l)
    return len(ts),exact_cre,overlaps,commchecks,length2


if __name__=="__main__":
    rng=Random(152)
    sums=[0]*5
    for n,d,k in ((4,2,3),(4,2,4),(3,3,3)):
        for num in range(3):
            v=split_fixtures(n,d,k,num,rng)
            sums=[a+b for a,b in zip(sums,v)]
    print("supplied terms, grouped creators, overlapping commutators, positive sector caps, sector entries:",
          *sums)
    print("PASS")
