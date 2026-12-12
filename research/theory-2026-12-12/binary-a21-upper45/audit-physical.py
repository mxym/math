from itertools import combinations
from math import comb
from pathlib import Path

def subsets(n,k):
    for S in combinations(range(n),k):
        yield sum(1 << t for t in S)

def critical(p):
    # Bit 1 = minus sign. x=0, y=the lower 16 bits. Use full 21-bit words.
    all21=(1<<21)-1
    y=(1<<16)-1
    shared=all21^y
    x_neighbors=[all21^31,all21^(31<<5)]
    for i in range(p):
        F=(1<<i)|(1<<(5+i))
        F |= sum(1<<j for j in range(10,16) if j//2!=5+i)
        x_neighbors.append(all21^F^(1<<(16+i)))
    def good(a,b):
        return (a^b).bit_count()==10
    assert all(good(a,b) for a,b in combinations(x_neighbors,2))
    def candidates(k):
        for mask in subsets(16,k):
            for j in (range(5) if k==6 else [-1]):
                v=shared^mask
                if j>=0: v^=1<<(16+j)
                if all(good(v,x) for x in x_neighbors):
                    yield v
    L=list(candidates(5))
    V=list(candidates(6))
    nb=[sum(1<<i for i,z in enumerate(V) if good(v,z)) for v in V]
    nodes=0
    # Greedy independent color classes give an upper bound on clique size.
    def clique(bits,need):
        nonlocal nodes
        nodes+=1
        if need==0: return True
        if bits.bit_count()<need: return False
        col=0
        left=bits
        order=[]
        while left:
            col+=1
            this=left
            while this:
                v=(this&-this).bit_length()-1
                left ^= 1<<v
                this &= left & ~nb[v]
                order.append((col,v))
        for color,v in reversed(order):
            if color<need: return False
            if clique(bits&nb[v],need-1): return True
            bits ^= 1<<v
        return False
    tested=0
    for q in L:
        pool=sum(1<<i for i,z in enumerate(V) if good(q,z))
        tested+=len(V)
        assert not clique(pool,8-p)
    print("actual-21-bit",p,"L",len(L),"V",len(V),"joint",tested,"color nodes",nodes)
    assert (len(L),len(V))==({2:(72,1161),3:(12,528)})[p]

def dual():
    z={}
    for line in Path("weights.txt").read_text().splitlines():
        *key,value=map(int,line.split())
        assert tuple(key) not in z
        z[tuple(key)]=value
    assert len(z)==690
    rows=[]
    used=set()
    worst=-10**9
    glob=0
    for g in (0,1):
        for h in range(2-g):
            for k in range(1 if g or h else 5):
                cap=0 if g else 6 if h else [15,10,6,3,0][k]
                for p in range(cap+1):
                    glob+=1
                    for q in range(46):
                        counts=(45-q-p-k-h-g,q,p,k,h,g)
                        if counts[0]<0: continue
                        a=q+2*p+3*k+4*h+5*g
                        r=2*a-33
                        if abs(r)>29: continue
                        F=21**2-46*21+sum((1-4*d)**2*counts[d] for d in range(6))
                        inc={}
                        for d in range(1,6):
                            if counts[d]==0: continue
                            key=(d,p,k,r) if d in (3,4) else (d,-1,-1,r)
                            used.add(key)
                            inc[d]=z[key]
                        m=153*F-72*r*r-1142*r-sum(counts[d]*w for d,w in inc.items())
                        assert m<=2625
                        worst=max(m,worst)
                        rows.append((p,k,r,inc))
    assert used==set(z)
    checks=[0]*6
    loose=10**20
    for i,(p,k,r,dv) in enumerate(rows):
        for j in range(i+1):
            b,t,s,ev=rows[j]
            for d in dv:
                if d not in ev: continue
                if d==4 and p+b>10: continue
                if d==3:
                    if k==4 and t!=1 or t==4 and k!=1: continue
                    if k+t==5 and p+b>7: continue
                    if k+t==6 and p+b>4: continue
                slack=8*d*r*s-dv[d]-ev[d]
                assert slack>=0
                loose=min(loose,slack)
                checks[d]+=1
    print("integer witness",len(used),"profiles",len(rows),"max",worst,"expanded endpoint checks",checks,sum(checks),"min slack",loose)
    assert 46*worst<153*800

if __name__=="__main__":
    critical(2)
    critical(3)
    dual()
