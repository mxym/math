#!/usr/bin/env python3
"""Exact small checks of simultaneous chain substitution and signatures."""
from itertools import combinations, combinations_with_replacement, product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def coords(x):
    while x:
        yield (x&-x).bit_length()-1
        x &= x-1


def dot(a,b):
    return (a&b).bit_count()&1


def bad(H,E):
    return next((s for s in range(1,1<<len(H))
                 if not any(dot(s,e) for e in E) and not any(dot(H[i],s) for i in coords(s))),0)


def mk_bits(tags,k):
    return [sum(((x>>j)&1)<<i for i,x in enumerate(tags))for j in range(k)]


def expand(H, tags, grows):
    """Each grows element is (u,v, rows of a bipartite rectangle, columns)."""
    n=len(H)
    count=[1]*n
    for u,v,B,b in grows:
        count[u]=len(B)
        count[v]=b
    family=[i for i in range(n)for _ in range(count[i])]
    maps=[[] for _ in H]
    for j,i in enumerate(family):maps[i].append(j)
    F=[int(H[i]>>i&1)<<j for j,i in enumerate(family)]
    for x,y in combinations(range(len(F)),2):
        i,j=family[x],family[y]
        z=1^(H[i]>>i&1) if i==j else H[i]>>j&1
        if z:
            F[x]|=1<<y
            F[y]|=1<<x
    for u,v,B,b in grows:
        for x,a in enumerate(maps[u]):
            for y,z in enumerate(maps[v]):
                missing=(F[a]>>z&1)^(B[x]>>y&1)
                if missing:
                    F[a]^=1<<z
                    F[z]^=1<<a
    return F,[tags[i] for i in family], family


def variants(H,grows):
    possible=[sorted({row>>j&1 for row in B for j in range(b)}) for u,v,B,b in grows]
    for va in product(*possible):
        F=H[:]
        for (u,v,B,b),value in zip(grows,va):
            if (F[u]>>v&1)!=value:
                F[u]^=1<<v
                F[v]^=1<<u
        yield F


def types(H,e):
    return [(x,H[i]>>i&1) for i,x in enumerate(e)]


def checks_core(H,e):
    T=types(H,e)
    classes=[sum((1<<i) for i,q in enumerate(T)if q==tag)for tag in sorted(set(T))]
    assert all(any((c>>i&1)==0 and H[i]&c not in (0,c) for c in classes)
               for i in range(len(H)))
    for i,j in combinations(range(len(H)),2):
        if T[i]==T[j]:
            assert (H[i]^H[j]) & ~((1<<i)|(1<<j))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def neg(a,e):
    return (-a[0],-a[1]) if e else a


def sig(B,b,u,v,da,db):
    a=len(B)
    k0={}
    for col in range(b):
        p=next((i for i in range(a)if B[i]>>col&1),a)
        assert all((B[i]>>col&1)==(i>=p)for i in range(a))
        k0.setdefault(p,[]).append(col)
    T=[(1,0),(0,0),(0,0),(0,0)]
    for i in range(a+1):
        for j in k0.get(i,[]):
            U=[(0,0)]*4
            for state,x in enumerate(T):
                U[state]=add(U[state],mul(x,v[j][0]))
                y=mul(x,neg(v[j][1],db*(state>>1)))
                U[state^2]=add(U[state^2],y)
            T=U
        if i==a:break
        V=[(0,0)]*4
        for state,x in enumerate(T):
            V[state]=add(V[state],mul(x,u[i][0]))
            y=mul(x,neg(u[i][1],((state&1)*da)^(state>>1)))
            V[state^1]=add(V[state^1],y)
        T=V
    return T


def sig_brute(B,b,u,v,da,db):
    a=len(B)
    out=[(0,0)]*4
    for x in range(1<<a):
        for y in range(1<<b):
            parity=(da*len(list(combinations(coords(x),2)))+
                    db*len(list(combinations(coords(y),2)))+
                    sum(dot(B[i],y)for i in coords(x)))&1
            z=(-1,0) if parity else (1,0)
            for i in range(a):z=mul(z,u[i][x>>i&1])
            for j in range(b):z=mul(z,v[j][y>>j&1])
            e=(x.bit_count()&1)|((y.bit_count()&1)<<1)
            out[e]=add(out[e],z)
    return out


def main():
    rg=Random(43375343)
    probe=[377,290,364,3661,593,3815,3709,3232,1287,632,1512,2280]
    ta=[1<<(i//3) for i in range(12)]
    E=mk_bits(ta,4)
    flipped=probe[:]
    flipped[0]^=1<<9
    flipped[9]^=1
    assert not bad(probe,E) and not bad(flipped,E)
    checks_core(probe,ta)
    for r in (2,3,4,16,64):
        B=[((1<<r)-1)^((1<<i)-1)for i in range(r)]
        H,ts,ps=expand(probe,ta,[(0,9,B,r)])
        checks_core(H,ts)
        if r<=4:assert not bad(H,mk_bits(ts,4))
    total=no=parallel=0
    sigcount=0
    for _ in range(240):
        n=rg.randrange(3,7)
        tags=[1<<rg.randrange(3)for _ in range(n)]
        d=[rg.randrange(2)for _ in range(n)]
        H=[d[i]<<i for i in range(n)]
        for i,j in combinations(range(n),2):
            z=(1^d[i]) if (tags[i],d[i])==(tags[j],d[j]) else rg.randrange(2)
            H[i] |= z<<j
            H[j] |= z<<i
        left=list(range(n))
        rg.shuffle(left)
        grows=[]
        while len(left)>=2 and len(grows)<2:
            i=left.pop()
            js=[j for j in left if (tags[j],d[j])!=(tags[i],d[i])]
            if not js:continue
            j=rg.choice(js);left.remove(j)
            a,b=rg.randrange(1,4),rg.randrange(1,4)
            threshold=sorted(rg.randrange(a+1)for _ in range(b))
            B=[sum((p<=k)<<l for l,p in enumerate(threshold))for k in range(a)]
            grows.append((i,j,B,b))
            weights=lambda q:[tuple((rg.randrange(-2,3),rg.randrange(-2,3))for _ in range(2))for _ in range(q)]
            U,V=weights(a),weights(b)
            assert sig(B,b,U,V,1^d[i],1^d[j])==sig_brute(B,b,U,V,1^d[i],1^d[j])
            sigcount+=4
        Eg=mk_bits(tags,3)
        F,tg,_=expand(H,tags,grows)
        after=not bad(F,mk_bits(tg,3))
        assert after==all(not bad(Q,Eg)for Q in variants(H,grows))
        total+=1
        no+=not after
        parallel+=len(grows)==2
    # A 2x2 checkerboard invalidates two uniform edge variants with two tags.
    F,ts,_=expand([1,2],[1,2],[(0,1,[1,2],2)])
    assert bad(F,mk_bits(ts,2))
    assert all(not bad(Q,[1,2])for Q in variants([1,2],[(0,1,[1,2],2)]))
    assert 0<no<total and parallel>100
    print("uniform/nonuniform blow-ups",total-no,no,"two simultaneous pairs",parallel)
    print("Gaussian parity signatures",sigcount,"unpeelable four types through",2*64+10,"sites")
    print("PASS chain-pair substitution")


if __name__ == "__main__":
    main()
