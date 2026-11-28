"""Exact finite verifier for connected cubic-gap recognition and normalization."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")
RNG=Random(637481)


def term(*x):
    return tuple(sorted(x))


def visit(adj,x):
    seen={x}
    todo=[x]
    while todo:
        u=todo.pop()
        for v in adj[u]-seen:
            seen.add(v)
            todo.append(v)
    return seen


def roots(adj):
    used=set()
    out=[]
    for k in adj:
        if k not in used:
            t=visit(adj,k)
            used|=t
            out.append(t)
    return out


def recognize(N, terms):
    if len(set(terms))!=len(terms):
        raise ValueError("ANF")
    if any(not 1<=len(x)<=3 or len(x)!=len(set(x)) for x in terms):
        raise ValueError("arity")
    occ=Counter(x for t in terms for x in t)
    if set(occ)!=set(range(N)) or any(x>3 for x in occ.values()):
        raise ValueError("occurrence")
    check={}
    q={x:set() for x in range(N)}
    inc={x:set() for x in range(N)}
    for p in terms:
        for j in p:
            inc[j].update(set(p)-{j})
        for ab in combinations(p,2):
            if ab in check:
                raise ValueError("nonlinear incidence")
            check[ab]=p
        if len(p)==2:
            a,b=p
            q[a].add(b); q[b].add(a)
    if len(roots(inc))!=1 or any(sum(len(q[x]) for x in p)!=2*(len(p)-1)
                                for p in roots(q)):
        raise ValueError("connected/forest")
    if any(v>1 for v in Counter(x for p in terms if len(p)==3 for x in p).values()):
        raise ValueError("cubic matching")
    centers={k for k,v in q.items() if len(v)==3}
    bad=set()
    for b in centers:
        if occ[b]!=3 or q[b]&centers:
            raise ValueError("center")
        leaves=[a for a in q[b] if occ[a]==1]
        if len(leaves)!=1 or leaves[0] in bad:
            raise ValueError("leaf")
        bad.add(leaves[0])
    bad|=centers
    clean=[p for p in terms if not bad.intersection(p)]
    qq={x: q[x]-bad for x in range(N) if x not in bad}
    qts=roots(qq)
    wires=[]
    marker={p[0] for p in clean if len(p)==1}
    where={}
    for component in qts:
        if len(component)==1:
            continue
        endpoints=[x for x in component if len(qq[x])==1]
        if len(endpoints)!=2 or len(set(endpoints)&marker)!=1:
            raise ValueError("wire orientation")
        v=[]
        x=next(iter(set(endpoints)&marker))
        prev=None
        while True:
            v.append(x)
            n=qq[x]-{prev}
            if not n:
                break
            if len(n)!=1:
                raise ValueError("path")
            prev,x=x,next(iter(n))
        if set(v)!=component:
            raise ValueError("path")
        for j,x in enumerate(v):
            where[x]=len(wires),j
        wires.append(v)
    w=len(wires)
    if not w:
        raise ValueError("no wire")
    old=[p for p in clean if all(x in where for x in p)]
    cal=[p for p in clean if all(x not in where for x in p)]
    calib=[p for p in cal if len(p)==3]
    if len(old)+len(cal)!=len(clean) or len(calib)!=w or len(cal)!=2*w:
        raise ValueError("calibration")
    all_vars=set()
    for p in calib:
        isolated=[t for t in cal if set(t).intersection(p) and t!=p]
        if len(isolated)!=1 or len(isolated[0])!=1 or all_vars.intersection(p):
            raise ValueError("calibration form")
        all_vars.update(p)
    if all_vars!=set(qq)-set(where):
        raise ValueError("uncovered isolated variable")
    events={}
    arcs=defaultdict(set)
    degree=Counter()
    def link(u,v):
        if v not in arcs[u]:
            arcs[u].add(v)
            degree[v]+=1
    for i,z in enumerate(wires):
        for j in range(len(z)+1):
            u=("H",i,j)
            events[u]=("H",(i,))
            if j:
                link(("H",i,j-1),u)
    marked=set()
    for p in old:
        m=len(p)
        if m==2:
            continue
        if any(x in marked for x in p):
            raise ValueError("two diagonal events")
        marked.update(p)
        xys=[where[x] for x in p]
        rows=tuple(y for y,_ in xys)
        if len(set(rows))!=m:
            raise ValueError("same wire")
        u=(("Z" if m==1 else "CCZ"),p)
        events[u]=(u[0],rows)
        for x,j in xys:
            link(("H",x,j),u); link(u,("H",x,j+1))
    queue=deque(k for k in events if not degree[k])
    schedule=[]
    while queue:
        u=queue.popleft()
        schedule.append(events[u])
        for v in arcs[u]:
            degree[v]-=1
            if not degree[v]:
                queue.append(v)
    if len(schedule)!=len(events):
        raise ValueError("cycle")
    expected=w+len(where)
    assert sum(x=="H" for x,_ in schedule)==expected
    return w,len(where),len(centers),schedule,old,sorted(where)


def attach(W,terms):
    W=[list(w) for w in W]
    N=sum(map(len,W))
    order=[]
    for v in W:
        order.append((v[0],v[-1]))
        p,q,r=range(N,N+3)
        N+=3
        terms.extend([(p,),term(p,q,r)])
        order.append((q,r))
    for (p,x),(y,q) in zip(order,order[1:]):
        a,b=N,N+1
        N+=2
        terms.extend([term(a,b),term(b,x),term(b,y)])
    return N,terms


def build(w,raw):
    padded=[]
    for x in range(w):
        padded.extend((op,(x,)) for op in ("H","Z","H","H","Z","H"))
    for key, rows in raw:
        if key!="H":
            for x in rows:
                padded += [("H",(x,))]*2
        padded.append((key,rows))
    for x in range(w):
        padded += [("H",(x,))]*2
    left=Counter(rows[0] for op,rows in padded if op=="H")
    ptr=[None]*w
    W=[[] for _ in range(w)]
    terms=[]
    i=0
    for op,rows in padded:
        if op=="H":
            x=rows[0]
            left[x]-=1
            k=ptr[x]
            j=i if left[x] else None
            if j is not None:
                W[x].append(j)
                i+=1
            if j is not None and k is not None:
                terms.append(term(j,k))
            ptr[x]=j
        else:
            terms.append(term(*(ptr[x] for x in rows)))
    assert ptr==[None]*w
    return attach(W,terms)


def raw_amplitude(w,schedule):
    v=[1]+[0]*((1<<w)-1)
    H=0
    for op,rows in schedule:
        if op=="H":
            H+=1
            m=1<<rows[0]
            for j in range(1<<w):
                if j&m==0:
                    v[j],v[j|m]=v[j]+v[j|m],v[j]-v[j|m]
        else:
            m=sum(1<<x for x in rows)
            for j in range(1<<w):
                if j&m==m:
                    v[j]=-v[j]
    return v[0],H


def exact_gap(N,T):
    """Direct bit-parallel Boolean truth-table count, no circuit operations."""
    count=1<<N
    def cv(j):
        b=1<<j
        v=((1<<b)-1)<<b
        b*=2
        while b<count:
            v|=v<<b
            b*=2
        return v
    C=[cv(j) for j in range(N)]
    ans=0
    for t in T:
        v=C[t[0]]
        for x in t[1:]:
            v &= C[x]
        ans ^= v
    return count-2*ans.bit_count()


def schedules():
    named=[(1,[]),(1,[("Z",(0,))]),(1,[("H",(0,))]),
           (1,[(o,(0,)) for o in ("H","Z","H","Z","H","Z","H")]),
           (2,[("H",(0,)),("Z",(1,)),("H",(1,)),("H",(1,))]),
           (3,[("CCZ",(0,1,2))]),(3,[("H",(0,)),("CCZ",(0,1,2)),("H",(0,))])]
    E=0; NN=0; ranges=set(); direct_full=0
    for w in (1,2,3):
        for j in range(18):
            raw=[]
            for _ in range(j):
                op=RNG.choice(["H","Z"]+["CCZ"]*(w==3))
                rows=tuple(RNG.sample(range(w),3 if op=="CCZ" else 1))
                raw.append((op,rows))
            named.append((w,raw))
    for w,raw in named:
        N,f=build(w,raw)
        W,n,m,U,old,key=recognize(N,f)
        assert W==w and m==2*w-1 and N==n+3*w+2*m
        v,h=raw_amplitude(w,raw)
        q,g=raw_amplitude(w,U)
        assert g>=h and (g-h)%2==0 and q==v*(1<<((g-h)//2))
        ranges.add((v>0)-(v<0))
        if n<=24:
            trans={x:i for i,x in enumerate(key)}
            assert exact_gap(n,[term(*(trans[x] for x in p)) for p in old])==q
            E+=1
        if N<=24:
            assert exact_gap(N,f)==q*(1<<(m+w))
            direct_full+=1
        NN+=1
    assert ranges=={-1,0,1} and direct_full>0
    return NN,E,direct_full


def cycle_negative():
    W=[[4*i+j for j in range(4)] for i in range(3)]
    core=[(x[0],) for x in W]+[term(u,v) for x in W for u,v in zip(x,x[1:])]
    core+=[term(W[0][1],W[1][2],W[2][1]),term(W[0][2],W[1][1],W[2][2])]
    N,F=attach(W,core)
    try:
        recognize(N,F)
        raise AssertionError("accepted incompatible orientations")
    except ValueError as exc:
        assert str(exc)=="cycle"
    return 1


if __name__=="__main__":
    assert exact_gap(3,[(0,),(0,1,2)])==2
    for x,y in product((0,1),repeat=2):
        assert sum((-1)**(a*b+b*(x^y)) for a,b in product((0,1),repeat=2))==2
    print(schedules(),cycle_negative(),"connected Boolean gap exact normalization PASS")
