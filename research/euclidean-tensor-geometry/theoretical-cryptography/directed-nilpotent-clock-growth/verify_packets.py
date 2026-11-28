"""Independent exact packet and directed averaging checks."""
from math import comb, gcd
from random import Random

def pmul(a, b, s):
    out = {}
    for x,u in a.items():
        for y,v in b.items():
            if len(x)+len(y)<=s:
                out[x+y] = out.get(x+y,0)+u*v
    return {x:v for x,v in out.items() if v}

def pinv(a,s):
    q = {x:-u for x,u in a.items() if x}
    prod = {'':1}
    out = prod.copy()
    for _ in range(s):
        prod = pmul(prod,q,s)
        for x,u in prod.items():
            out[x] = out.get(x,0)+u
    return {x:v for x,v in out.items() if v}

def image(w,m,s):
    p = {'':1}
    for x in w:
        p = pmul(p,{x*j:comb(m,j) for j in range(min(m,s)+1)},s)
    return p

def ppower(a,n,s):
    out = {'':1}
    while n:
        if n%2:
            out = pmul(out,a,s)
        a = pmul(a,a,s)
        n //= 2
    return out

u,v = 'x','y'
magnus_scalings = 0
magnus_packets = 0
for s in range(2,6):
    u,v = u+v,v+u
    diff = pmul(image(v,1,s),pinv(image(u,1,s),s),s)
    assert diff[''] == 1 and len(diff)>1
    top = {x:a for x,a in diff.items() if x}
    assert all(len(x)==s for x in top)
    assert [u.count(a) for a in 'xy'] == [v.count(a) for a in 'xy']
    for m in range(1,13):
        d = pmul(image(v,m,s),pinv(image(u,m,s),s),s)
        assert d == {'':1, **{x:a*m**s for x,a in top.items()}}
        magnus_scalings += 1
    radix = 2**s
    packets = [(image(u,2**j,s),image(v,2**j,s)) for j in range(4)]
    baseline = {'':1}
    for U,V in packets:
        baseline = pmul(baseline,
                        pmul(ppower(U,radix-1,s),ppower(V,radix-1,s),s),s)
    for target in (-radix**4+1,-radix**3-3,-radix**2-7,-17,-1,0,1,19,radix**2+7,radix**3+5,radix**4-1):
        q = abs(target)
        altered = {'':1}
        for U,V in packets:
            q, d = divmod(q,radix)
            a = radix-1+(-d if target>=0 else d)
            b = radix-1+(d if target>=0 else -d)
            altered = pmul(altered,pmul(ppower(U,a,s),ppower(V,b,s),s),s)
        assert q==0
        assert pmul(altered,pinv(baseline,s),s) == {
            '':1, **{x:a*target for x,a in top.items() if target}
        }
        magnus_packets += 1

def mul(a,b):
    x,y,z = a
    i,j,k = b
    return x+i,y+j,z+k+x*j

gen = ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0))
ident = (0,0,0)
ball={ident}
h_ball_checks = 0
clock_checks = 0
for r in range(1,11):
    ball |= {mul(x,a) for x in ball for a in gen}
    ms = []
    m=1
    while not ms or 4**len(ms)-1<5*r*r:
        ms.append(m)
        m*=2
    reserve_packet = ident
    for m in ms:
        # 3 each of xy (z=m*m), yx (z=0).
        for k in range(6):
            reserve_packet = mul(reserve_packet,(m,m,m*m if k<3 else 0))
    center = mul((r,r,r*r),reserve_packet)
    for x,y,z in ball:
        p = (r+x,r+y,(r+x)*(r+y))
        diff = z+r*r+x*r-p[2]
        q = abs(diff)
        packet = ident
        for m in ms:
            q,d = divmod(q,4)
            num_xy = 3+(d if diff>=0 else -d)
            for k in range(6):
                packet=mul(packet,(m,m,m*m if k<num_xy else 0))
        assert q==0
        candidate=mul(p,packet)
        assert candidate==mul((x,y,z),center)
        h_ball_checks+=1
        if 2*x+3*y==0:
            assert 2*candidate[0]+3*candidate[1]==2*center[0]+3*center[1]
            clock_checks+=1

# Separate, elementary graph checks for the scalar horizontal projection.
rng = Random(1231441)
cycle_removals = 0
exact_block_checks = 0
periods = []
for regime in range(2):
    arcs = [(u,u^1,rng.randrange(-4,5)) for u in range(4)]
    arcs += [(0,3,-2),(3,0,4),(2,1,3),(1,2,-5)]
    if regime:
        arcs += [(2,0,3),(1,1,1),(0,2,-1)]
    adj = [[i for i,(v,w,h) in enumerate(arcs) if v==u] for u in range(4)]

    def dest(path,u=0):
        for i in path:
            p,q,h=arcs[i]
            assert p==u
            u=q
        return u

    def weight(path):
        return sum(arcs[i][2] for i in path)

    def arcs_to(start):
        paths={start:()}
        queue=[start]
        while queue:
            u=queue.pop(0)
            for i in adj[u]:
                v=arcs[i][1]
                if v not in paths:
                    paths[v]=paths[u]+(i,)
                    queue.append(v)
        return paths

    cycles=[]
    def visit(origin,u,used,path):
        for i in adj[u]:
            v=arcs[i][1]
            if v==origin:
                cycles.append((origin,path+(i,)))
            elif v not in used and v>=origin:
                visit(origin,v,used|{v},path+(i,))
    for u in range(4):
        visit(u,u,{u},())
    g=0
    for _,P in cycles:
        g=gcd(g,len(P))
    periods.append(g)
    assert g == (1 if regime else 2)

    for trial in range(1000):
        start=rng.randrange(4)
        vertices=[start]
        reduced=[]
        removed=[]
        raw=[]
        for _ in range(rng.randrange(150)):
            e=rng.choice(adj[vertices[-1]])
            raw.append(e)
            u=arcs[e][1]
            if u in vertices:
                j=vertices.index(u)
                seen=reduced[j:]+[e]
                assert dest(seen,u)==u and len(seen)<=4
                removed.extend(seen)
                reduced=reduced[:j]
                vertices=vertices[:j+1]
                cycle_removals+=1
            else:
                vertices.append(u)
                reduced.append(e)
        assert len(reduced)<4 and len(removed)+len(reduced)==len(raw)
        assert weight(removed)+weight(reduced)==weight(raw)
        assert dest(reduced,start)==dest(raw,start)

    outgoing=arcs_to(0)
    incoming={u:arcs_to(u)[0] for u in range(4)}
    connector=sum(len(outgoing[u])+len(incoming[u]) for u,P in cycles)
    R=connector+20
    maxpad=R+sum(len(P) for u,P in cycles)
    parents=[{} for _ in range(maxpad+1)]
    parents[0][0]=()
    for n in range(maxpad):
        for u,W in parents[n].items():
            for i in adj[u]:
                parents[n+1].setdefault(arcs[i][1],W+(i,))
    assert all(0 in parents[n] for n in range(20,maxpad+1) if n%g==0)
    edge_bound=max(abs(z) for u,v,z in arcs)
    for trial in range(150):
        b=g*rng.randint(R+1,R+200)
        counts=[rng.randint(0,12) for _ in cycles]
        denom=sum(counts)
        assert denom
        path=()
        desired_scaled=0
        for (u,P),a in zip(cycles,counts):
            rounds=((b-R)*a)//(denom*len(P))
            if rounds:
                path+=outgoing[u]+P*rounds+incoming[u]
            from fractions import Fraction
            desired_scaled += Fraction(b*a*weight(P),len(P))
        rem=b-len(path)
        assert 20<=rem<=maxpad and rem%g==0 and dest(path)==0
        path+=parents[rem][0]
        assert len(path)==b and dest(path)==0
        # Sum signed error: shrink/round the chosen cycle part, then add padding/connectors.
        assert abs(denom*weight(path)-desired_scaled) <= 2*denom*maxpad*edge_bound
        exact_block_checks+=1

print("Magnus top-weight scalings / signed digit packets:", magnus_scalings,magnus_packets)
print("whole Heisenberg signed-ball points / preserved clock-zero cases:",h_ball_checks,clock_checks)
print("directed cycle removals / exactly padded blocks / periods:",
      cycle_removals,exact_block_checks,*periods)
