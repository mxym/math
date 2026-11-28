"""Exact replay for the neutral homogeneous pin and bare stripping."""
from itertools import combinations, permutations, product
from collections import Counter
from random import Random

from verify_factor_connected_cubic_gap import build as source_build, recognize as source_test

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

MISSING={tuple(int(c)-1 for c in s) for s in ("126","136","145","234","235","456")}
G=set(combinations(range(6),3))-MISSING
PH=G | {(0,5,6),(3,6,7)}  # six internal vertices 0..5, port 6, leaf 7
R=Random(4135017)


def term(xs):
    return tuple(sorted(xs))


def gap_bits(n,F):
    return sum((-1)**sum(all(z>>i&1 for i in t) for t in F) for z in range(1<<n))


def check_pin():
    weights=[0]*7
    tab=Counter()
    for u in range(64):
        f=sum(all(u>>i&1 for i in t) for t in G)&1
        weights[u.bit_count()] += f
        if not u>>3&1:
            tab[u&1,u>>5&1]+=f^(u&1)*(u>>5&1)
    assert weights==[0,0,0,14,12,6,0]
    assert [tab[x,y] for x,y in product((0,1),repeat=2)]==[0,4,4,4]
    signed=[0,0]
    for a in range(256):
        sign=(-1)**sum(all(a>>i&1 for i in t) for t in PH)
        signed[a>>6&1]+=sign
    assert signed==[0,16]
    assert Counter(x for e in G for x in e)=={i:7 for i in range(6)}
    return signed


def homogenize(n,F):
    out=[]
    p=0
    for t in F:
        w=list(t)
        while len(w)<3:
            out.extend(tuple(n+i for i in e) for e in PH)
            w.append(n+6)
            n+=8
            p+=1
        out.append(term(w))
    return n,out,p


def neighbors(n,F):
    ad=[set() for _ in range(n)]
    for e in F:
        for i in e:
            ad[i].update(j for j in e if i!=j)
    return ad


def component(ad,start):
    done={start}; todo=[start]
    while todo:
        u=todo.pop()
        for v in ad[u]-done:
            done.add(v)
            todo.append(v)
    return done


def strip(n,F):
    L=list(F)
    F=set(L)
    if len(L)!=len(F):
        raise ValueError('not simple')
    occ=Counter(x for e in F for x in e)
    if not n or set(occ)!=set(range(n)) or any(x>8 for x in occ.values()):
        raise ValueError("vertex degree")
    if any(len(e)!=3 or len(set(e))!=3 for e in F):
        raise ValueError("not 3-uniform")
    if len(component(neighbors(n,F),0))!=n:
        raise ValueError("not connected")
    high={x for x,o in occ.items() if o>=7}
    A=neighbors(n,[e for e in F if set(e)<=high])
    new=set(high)
    bad=set()
    ports=set()
    inside=high.copy()
    pins=[]
    while new:
        C=component(A,next(iter(new)))
        new-=C
        if len(C)!=6:
            raise ValueError("not six")
        E={e for e in F if set(e)<=C}
        boundary=[e for e in F if set(e)&C and e not in E]
        if sorted(len(set(e)&C) for e in boundary)!=[1,2]:
            raise ValueError("boundary")
        hi2=next(e for e in boundary if len(set(e)&C)==2)
        hi1=next(e for e in boundary if len(set(e)&C)==1)
        t=next(x for x in hi2 if x not in C)
        if t not in hi1 or t in high or t in bad or t in ports or occ[t]!=3:
            raise ValueError("port")
        v=next(x for x in hi1 if x!=t and x not in C)
        if v in high or v in bad or v in ports or occ[v]!=1:
            raise ValueError("leaf")
        if any(set(e)&high for e in F if t in e and e not in boundary):
            raise ValueError("port has mixed other edge")
        if not any({term(q[i] for i in g) for g in G}==E and
                   term((q[0],q[5],t))==hi2 and term((q[3],t,v))==hi1
                   for q in permutations(C)):
            raise ValueError("wrong pin interior")
        bad.add(v)
        ports.add(t)
        pins.append((C,v,t))
    all_low=[e for e in F if not set(e)&inside]
    if any(set(e)&bad for e in all_low):
        raise ValueError("leaked leaf")
    recovered=[tuple(x for x in e if x not in ports) for e in all_low]
    if any(not e for e in recovered) or len(set(recovered))!=len(recovered):
        raise ValueError("bad bundle")
    old=sorted(set(range(n))-inside-bad-ports)
    ID={x:i for i,x in enumerate(old)}
    out=[term(ID[x] for x in e) for e in recovered]
    source_test(len(old),out)
    return old,recovered,pins


def factor_value(n,F,prior=()):
    """Direct integer elimination of Boolean factors; no pin identity used."""
    factors=[(e,(1,)*7+(-1,)) for e in F]
    left=set(range(n))
    for order in (list(prior),None):
        if order is None:
            order=[]
            while left:
                def degree(x):
                    return len({y for d,_ in factors if x in d for y in d})
                x=min(left,key=degree)
                one_step(x,factors)
                left.remove(x)
        else:
            for x in order:
                one_step(x,factors)
                left.remove(x)
    ans=1
    for d,t in factors:
        assert not d
        ans*=t[0]
    return ans


def one_step(x,F):
    take=[(d,t) for d,t in F if x in d]
    F[:]=[(d,t) for d,t in F if x not in d]
    base=sorted({a for d,t in take for a in d if a!=x})+[x]
    indices=[[base.index(a) for a in d] for d,t in take]
    vals=[]
    for T in range(1<<(len(base)-1)):
        total=0
        for y in (0,1):
            w=T|(y<<(len(base)-1))
            m=1
            for (_,tab),ind in zip(take,indices):
                ss=sum((w>>s&1)<<j for j,s in enumerate(ind))
                m*=tab[ss]
            total+=m
        vals.append(total)
    F.append((tuple(base[:-1]),tuple(vals)))


def factor_value_old(n,F):
    factors=[(e,(1,)*((1<<len(e))-1)+(-1,)) for e in F]
    left=set(range(n))
    while left:
        x=min(left,key=lambda x:len({y for e,t in factors if x in e for y in e}))
        one_step(x,factors)
        left.remove(x)
    v=1
    for e,t in factors:
        assert not e
        v*=t[0]
    return v


def instances():
    src=[(1,[]),(1,[("H",(0,))]),(1,[("H",(0,)),("Z",(0,)),("H",(0,))]),
         (1,[(x,(0,)) for x in ("H","Z","H","Z","H","Z","H")]),
         (2,[("H",(0,)),("H",(1,)),("Z",(0,))]),
         (3,[("CCZ",(0,1,2)),("H",(0,)),("Z",(1,))])]
    nre=ngap=0
    by_pins=0
    malformed=0
    for j,(w,C) in enumerate(src):
        n,F=source_build(w,C)
        new,edges,m=homogenize(n,F)
        by_pins+=m
        new_edges=list(edges)
        for it in range(3):
            perm=R.sample(range(new),new)
            EE=[term(perm[x] for x in e) for e in edges]
            old,recovered,pins=strip(new,EE)
            pin_vars=[x for c,v,t in pins for x in (*sorted(c),v,t)]
            assert set(old)==set(perm[:n]) and len(pins)==m
            assert set(recovered)=={term(perm[x] for x in e) for e in F}
            nre+=1
            if it==0:
                assert factor_value(new,EE,pin_vars)==factor_value_old(n,F)*16**m
                ngap+=1
                # Permutation can conceal a wrong internal triple but not pass structural stripping.
                e=next(e for e in EE if set(e)<=pins[0][0])
                t=pins[0][2]
                bad=set(EE)-{e}|{term((e[0],e[1],t))}
                try:
                    strip(new,bad)
                    raise AssertionError("accepted malformed pin")
                except ValueError:
                    malformed+=1
    return nre,ngap,by_pins,malformed


if __name__=="__main__":
    print(check_pin(),instances(),"homogeneous calibrated gap exact PASS")
