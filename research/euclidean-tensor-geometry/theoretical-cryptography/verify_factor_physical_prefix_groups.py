#!/usr/bin/env python3
"""Gate-time signed equivalence groups and physical projection errors."""
from collections import Counter,defaultdict
from fractions import Fraction
from random import Random
from verify_factor_aligned_cubic_inventory import solve
from verify_factor_cubic_conditional_interfaces import upper_sqrt
from verify_factor_echo_quadratic_aggregation import exact_circuit
from verify_factor_signed_multi_orbit import ev, fold, indices, pow2
from verify_factor_triangular_pencil_group import polar

if not __debug__:
    raise RuntimeError("Run without -O.")

class Future:
    def __init__(self,n,V):
        last={w:i for i,(op,w,*_) in enumerate(V) if op=='H'}
        self.used=sum(1<<w for w in last)
        self.n=n
        cur=[(1<<w if w in last else 0) for w in range(n)]
        f=set()
        next_var=n
        def term(v):
            if all(v):
                t=0
                for q in v:
                    t |= q
                f.symmetric_difference_update([t])
        for j,(op,*ls) in enumerate(V):
            if op=='H':
                w=ls[0]
                if j==last[w]:
                    new=0
                else:
                    new=1<<next_var
                    next_var+=1
                term([cur[w],new])
                cur[w]=new
            else:
                term([cur[w] for w in ls])
        base=(1<<n)-1
        self.inside={p for p in f if not p&~base}
        self.cross=[(p&base,p&~base) for p in f if p&base and p&~base]
        self.gf={}
        self.sizes=None
        self.lb={}
        self.coef=defaultdict(set)
        for b,z in self.cross:
            self.coef[z].add(b)
        eq=[(1<<j,0) for j in range(n) if not self.used>>j&1]
        self.K=solve(n,eq+[(w,0) for p in self.coef.values() for w in polar(n,p)])[1]
    def label(self,u):
        if u&~self.used:
            return None
        if u not in self.gf:
            f=set()
            for b,p in self.cross:
                if b&u==b:
                    f.symmetric_difference_update([p])
            self.gf[u]=frozenset(f),1-2*ev(self.inside,u)
        return self.gf[u]
    def group_sizes(self):
        if self.sizes is None:
            self.sizes=Counter(s[0] for x in range(1<<self.n) if (s:=self.label(x)) is not None)
        return self.sizes
    def lower_size(self,w):
        if w in self.lb:
            return self.lb[w]
        K=self.K
        if not K:
            return 1
        rows=[sum((ev(p,w^d)^ev(p,w))<<j for j,d in enumerate(K)) for p in self.coef.values()]
        rem=solve(len(K),((v,0) for v in rows))[1]
        self.lb[w]=1<<len(rem)
        return self.lb[w]

def circuit_run(n,V,cap=None,do_virtual=False,actual_group_sizes=True,cache=None):
    if cache is None:
        cache=[Future(n,V[i:]) for i in range(len(V)+1)]
    F=cache[0]
    l,s=F.label(0)
    tab={l:(s,0)}
    H=0
    total=Fraction(0)
    peak=1
    removed=0
    virt=[Fraction(1)]+[Fraction(0)]*((1<<n)-1) if do_virtual else None
    for i,(op,*ls) in enumerate(V):
        nxt=cache[i+1]
        mask=sum(1<<w for w in ls)
        if op=='H':
            H+=1
        def trans(x):
            if op=='H':
                for b in (0,1):
                    yield (x&~mask)|(mask if b else 0),1-2*(b and bool(x&mask))
            else:
                yield x,1-2*(x&mask==mask)
        nxt_tab={}
        for k,(v,u) in tab.items():
            ok,old=F.label(u)
            assert ok==k
            for y,t in trans(u):
                z=nxt.label(y)
                if z is not None:
                    lab,sy=z
                    if lab not in nxt_tab:
                        oldv,w=0,y
                    else:
                        oldv,w=nxt_tab[lab]
                    nxt_tab[lab]=oldv+v*old*t*sy,w
        if virt is not None:
            vtt=[Fraction(0)]*(1<<n)
            for x,v in enumerate(virt):
                if v:
                    for y,t in trans(x):
                        vtt[y]+=v*t
            virt=vtt
            check=defaultdict(Fraction)
            for x,v in enumerate(virt):
                if (s:=nxt.label(x)) is not None:
                    lab,sy=s
                    check[lab]+=v*sy
            assert {k:v for k,v in check.items() if v}=={k:v for k,(v,_) in nxt_tab.items() if v}
        nxt_tab={k:s for k,s in nxt_tab.items() if s[0]}
        peak=max(peak,len(nxt_tab))
        if cap is not None and len(nxt_tab)>cap:
            if actual_group_sizes or virt is not None:
                sizes=nxt.group_sizes()
            else:
                sizes={k:nxt.lower_size(u) for k,(v,u) in nxt_tab.items()}
            want=sorted(nxt_tab,key=lambda k:(-Fraction(nxt_tab[k][0]**2,sizes[k]),nxt_tab[k][1]))
            drop=set(want[cap:])
            err=pow2(-H)*sum(Fraction(nxt_tab[k][0]**2,sizes[k]) for k in drop)
            total+=upper_sqrt(err,48)
            removed+=len(drop)
            if virt is not None:
                dsq=Fraction(0)
                gd=nxt.group_sizes()
                for x in range(1<<n):
                    if (ss:=nxt.label(x)) is not None and ss[0] in drop:
                        key,sy=ss
                        dd=Fraction(nxt_tab[key][0]*sy,gd[key])
                        virt[x]-=dd
                        dsq+=dd**2
                assert dsq*pow2(-H)==err
            nxt_tab={key:a for key,a in nxt_tab.items() if key not in drop}
        tab,F=nxt_tab,nxt
    assert H%2==0 and len(tab)<=1
    val=tab.get(frozenset(),(0,0))[0]*pow2(-H//2)
    return val,total,peak,removed

def random_checks():
    rng=Random(342)
    exact=dec=0
    for _ in range(36):
        n=rng.randrange(2,6)
        U=[]
        for j in range(rng.randrange(2,12)):
            key=rng.randrange(3)
            if key==2 and n>=3:
                U.append(('T',*rng.sample(range(n),3)))
            else:
                U.append(('H' if key else 'P',rng.randrange(n)))
        t=rng.randrange(n)
        V=U+[('P',t)]+list(reversed(U))
        val=exact_circuit(n,U,t)
        out,*_=circuit_run(n,V,None,True)
        assert out==val
        exact+=1
        out,e,k,d=circuit_run(n,V,1,True)
        assert abs(out-val)<=e
        dec+=d>0
    return exact,dec

def deep():
    M=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    n=9
    t=6
    U=[('H',j) for j in range(n)]
    for i in range(6):
        U += [('T',*x) for x in M[i%3]]
        if i!=5:
            U += [('H',j) for j in range(n)]
    U += [('H',t)]
    V=U+[('P',t)]+list(reversed(U))
    truth=exact_circuit(n,U,t)
    assert truth==Fraction(3309,8192)
    cache=[Future(n,V[i:]) for i in range(len(V)+1)]
    a,e,p,d=circuit_run(n,V,cache=cache)
    assert a==truth and not e
    print("EXACT",truth,"peak",p)
    out=[]
    for k in (64,128,256,384,480,496,504,508,510,511):
        zz,ee,peak,dd=circuit_run(n,V,k,actual_group_sizes=False,cache=cache)
        assert abs(zz-truth)<=ee
        out.append((k,zz,ee,dd))
    tbl={cap:(v,e) for cap,v,e,dd in out}
    assert tbl[504][0]>tbl[504][1] and tbl[504][1]<Fraction(1,3)
    assert tbl[511][1]<Fraction(1,12)
    assert abs(tbl[64][0]-truth)>Fraction(1,3)
    return out

def main():
    n,d=random_checks()
    print("PASS",n,"explicit virtual-state replays;",d,"with clipping")
    for k,a,e,d in deep():
        print("CAP",k,"bias",a,"norm certificate",float(e),"dropped",d)
if __name__=="__main__":
    main()
