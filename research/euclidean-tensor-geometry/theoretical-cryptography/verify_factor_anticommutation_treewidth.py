#!/usr/bin/env python3
"""Exact cyclotomic checks for the treewidth/precision obstruction."""
from fractions import Fraction as F
from itertools import combinations, product
import random
if not __debug__:
    raise RuntimeError("Run without -O")

Z=(0,)*8
ONE=(1,)+(0,)*7
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(a,b): return tuple(a*x for x in b)
def ww(i):
    i%=16
    w=[0]*8
    w[i%8]=1 if i<8 else -1
    return tuple(w)
def conj(a):
    acc=Z
    for i,v in enumerate(a):
        if v:
            acc=add(acc,sc(v,ww(-i)))
    return acc
def mul(a,b):
    t=[0]*8
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    ij=i+j
                    t[ij%8]+=x*y*(1 if ij<8 else -1)
    return tuple(t)
def operator(t):
    return sc(F(1,2),add(ww(t),ww(-t))),sc(F(1,2),add(ww(-t),sc(-1,ww(t))))
def comm(a,b):
    return ((a[0]&b[1]).bit_count()+(a[1]&b[0]).bit_count())&1
def pauli(a,b):
    x,z=a[0]^b[0],a[1]^b[1]
    k=((a[0]&a[1]).bit_count()+(b[0]&b[1]).bit_count()-
       (x&z).bit_count()+2*(a[1]&b[0]).bit_count())%4
    return (x,z),ww(4*k)
def pauli_basis(ax,b):
    x,z=ax
    return x^b,ww(4*((x&z).bit_count()+2*(b&z).bit_count()))
def matstep(vec,ax,t):
    out={}
    c,s=operator(t)
    for k,v in vec.items():
        if c!=Z:
            out[k]=add(out.get(k,Z),mul(c,v))
        if s!=Z:
            l,p=pauli_basis(ax,k)
            out[l]=add(out.get(l,Z),mul(s,mul(p,v)))
    return {x:v for x,v in out.items() if v!=Z}
def sim(circ,b=0,vec=None):
    if vec is None:
        vec={b:ONE}
    for ax,t in circ:
        vec=matstep(vec,ax,t)
    return vec
def eval_pauli(vec,ax):
    ans=Z
    for b,v in vec.items():
        l,p=pauli_basis(ax,b)
        ans=add(ans,mul(conj(vec.get(l,Z)),mul(p,v)))
    return ans
def graph(axes):
    g=[set() for _ in axes]
    for i,a in enumerate(axes):
        for j in range(i):
            if comm(a,axes[j]):
                g[i].add(j)
                g[j].add(i)
    return g

def xor_phase(axis,k):
    return (axis[0]&axis[1]).bit_count()+2*(axis[1]&k).bit_count()

def exception_phase_tests():
    rng=random.Random(189020)
    count=0
    for _ in range(24):
        n=4
        gates=[((0,rng.randrange(1,1<<n)),rng.randrange(-3,4)) for j in range(6)]
        insert=[]
        for _ in range(3):
            insert.append(((rng.randrange(1,1<<n),rng.randrange(1<<n)),rng.choice([-2,-1,1,2])))
        gates+=insert
        rng.shuffle(gates)
        special=[j for j,(ax,t) in enumerate(gates) if ax[0]]
        rank={j:i for i,j in enumerate(special)}
        select=range(1<<len(special))
        Q=(rng.randrange(1<<n),rng.randrange(1<<n))
        Init={x:sc(F(1,4),ww(4*x.bit_count())) for x in range(1<<n)}
        direct=eval_pauli(sim(gates,vec=Init),Q)
        expect=Z
        for v,w in product(select,repeat=2):
            def prepare(c):
                shift=0
                coeff=ONE
                affine=[]
                phase_shift=[]
                for j,(ax,t) in enumerate(gates):
                    if j in rank:
                        u,b=operator(t)
                        if c>>rank[j]&1:
                            coeff=mul(coeff,b)
                            affine.append((ax,shift))
                            shift^=ax[0]
                        else:
                            coeff=mul(coeff,u)
                    else:
                        phase_shift.append((ax[1],t,shift))
                return coeff,shift,affine,phase_shift
            a,va,pa,da=prepare(v)
            b,vb,pb,db=prepare(w)
            s=va^vb^Q[0]
            term=Z
            for x,val in Init.items():
                y=x^s
                exponent=0
                for (sz,ta,sa),(tz,tb,sb) in zip(da,db):
                    assert (sz,ta)==(tz,tb)
                    left=(-1)**((sz&(x^sa)).bit_count())
                    right=(-1)**((sz&(y^sb)).bit_count())
                    diff=ta*(right-left)
                    assert diff%2==0
                    exponent+=diff
                pp=sum(xor_phase(ax,x^tr) for ax,tr in pa)-sum(
                    xor_phase(ax,y^tr) for ax,tr in pb)+xor_phase(Q,x^va)
                term=add(term,mul(mul(val,conj(Init[y])),ww(exponent+4*pp)))
            expect=add(expect,mul(mul(a,conj(b)),term))
            count+=1
        assert expect==direct
    return count

def sz(k,t): return ((0,1<<k),t)
def sx(k,t): return ((1<<k,0),t)
def sy(k,t): return ((1<<k,1<<k),t)
def had(k): return [sz(k,4),sy(k,2)]
def diag(n,axes,negatives):
    assert n==len(axes) and n in (2,3)
    res=[]
    for m in range(1,1<<n):
        mask=sum(1<<a for j,a in enumerate(axes) if (m>>j)&1)
        sign=(-1)**(m.bit_count()-1+(m&negatives).bit_count())
        res.append(((0,mask),sign*(1 if n==3 else 2)))
    return res
def cn(a,b):
    return [sz(a,2),sx(b,2),((1<<b,1<<a),-2)]
def tof(a,b,c,neg):
    return had(c)+diag(3,[a,b,c],neg)+had(c)
def ch0(a,b):
    return [sy(b,-1)]+diag(2,[a,b],1)+[sy(b,1)]

def addflag(circ,n,j,neighbors):
    f=1<<n
    before=all(i<j for i in neighbors)
    assert before or all(i>j for i in neighbors)
    out=[]
    ids=[]
    for i,((x,z),t) in enumerate(circ):
        if i==j and before:
            new_id=len(out)
            out.append(((f,0),2))
        ids.append(len(out))
        if i==j:
            # J after flag flip when earlier neighbors selected; signed -Y.
            out.append(((x|f,z|f),-t) if before else ((x,z|f),t))
            if not before:
                new_id=len(out)
                out.append(((f,0),2))
        elif i in neighbors:
            out.append(((x,z|f),t) if before else ((x|f,z|f),-t))
        else:
            out.append(((x,z),t))
    return out,ids,new_id

def local_flags():
    count=0
    # Two neighbors before or after; allow the neighbors to anticommute.
    for j,g,neighbors in [(0,[((1,0),2),((0,1),3),((1,1),1)],[1,2]),
                           (2,[((0,1),2),((1,1),3),((1,0),-1)],[0,1])]:
        h,ids,new_id=addflag(g,1,j,neighbors)
        for b in range(2):
            v=sim(g,b)
            w={}
            c0,c1=operator(2)
            for k,a in v.items():
                w[k]=mul(a,c0)
                w[k|2]=mul(a,c1)
            assert sim(h,b)==w
            count+=1
    return count

def cnf_circuit(c,clauses):
    circ=[]
    bags=[]
    contacts=[]
    leaves=[]
    n=c
    for cl in clauses:
        n+=3
        scratch,flag,t=n-3,n-2,n-1
        roots=[abs(x)-1 for x in cl]
        neg=sum(1<<j for j,x in enumerate(cl) if x>0)  # unsat for a positive literal at zero
        a,b,d=roots
        l=tof(a,b,scratch,neg&3)+tof(scratch,d,flag,(neg>>1)&2)+tof(a,b,scratch,neg&3)+ch0(flag,t)+had(t)
        bags.append(set(range(len(circ),len(circ)+len(l))))
        contacts.append(t)
        leaves.append(t)
        circ+=l
    tree=[]
    while len(leaves)>1:
        c0=leaves.pop(0)
        c1=leaves.pop(0)
        parent=n
        n+=1
        for child in [c0,c1]:
            tree.append((child,parent,len(circ)))
            circ+=cn(child,parent)
        leaves.append(parent)
    root=leaves[0]
    tree.append((root,n,len(circ)))
    circ+=cn(root,n)+cn(n,root)
    q=(0,1<<n)
    n+=1
    for a,b,j in tree:
        for u in (a,b):
            if u not in contacts:
                bags.append(set())
                contacts.append(u)
            bidx=contacts.index(u)
            count=6 if b==n-1 else 3
            bags[bidx].update(range(j,j+count))
    bags[contacts.index(n-1)].add(len(circ))
    return circ,n,q,bags,contacts,tree

def verify_bags(g,bags,contacts,tree):
    for i in range(len(g)):
        assert any(i in x for x in bags)
        for j in g[i]:
            assert any(i in x and j in x for x in bags)
        occurs={c for c,b in zip(contacts,bags) if i in b}
        # Each occurrence is either a clause-local node or one tree edge.
        assert len(occurs)==1 or (len(occurs)==2 and any({u,v}==occurs for u,v,_ in tree))
    return max(map(len,bags))

def reduce_all(circ,n,Q,bags):
    origins=list(range(len(circ)))
    sizes={i:1 for i in origins}
    while True:
        g=graph([P for P,t in circ]+[Q])
        K=len(circ)
        j=next((j for j in range(K) if len(g[j])>3),None)
        if j is None:
            assert len(g[-1])<=3
            for i,ns in enumerate(g):
                for j in ns:
                    u=origins[i] if i<K else len(sizes)
                    v=origins[j] if j<K else len(sizes)
                    assert any(u in row and v in row for row in bags)
            return sum(sizes.values())-len(sizes)
        prev=[i for i in g[j] if i<j]
        after=[i for i in g[j] if j<i<K]
        later=after[:2] if len(after)>=2 else prev[:2]
        assert len(later)==2
        t,ids,p=addflag(circ,n,j,later)
        n+=1
        expect=[set() for _ in range(K+2)]
        ids.append(K+1)
        for u in range(K+1):
            for v in g[u]:
                if (u==j and v in later) or (v==j and u in later):
                    continue
                expect[ids[u]].add(ids[v])
        for v in [j]+later:
            expect[ids[v]].add(p)
            expect[p].add(ids[v])
        assert graph([P for P,T in t]+[Q])==expect
        origin=origins[j]
        origins.insert(p,origin)
        sizes[origin]+=1
        circ=t

def clause_tests():
    cnt=changes=0
    entries=[(3,[(1,2,3),(-1,-2,-3)]),
             (4,[(1,-2,3),(2,3,-4),(-1,3,4)]),
             (4,[(1,2,-3)])]
    for c,cs in entries:
        circ,n,Q,bags,con,tree=cnf_circuit(c,cs)
        orig=graph([P for P,t in circ]+[Q])
        assert len(orig[-1])==2
        assert verify_bags(orig,bags,con,tree)<100
        C=(1<<c)-1
        assert all(not (P[0]&C) for P,t in circ)
        transformed=[((x|(z&C),z&~C),t) for ((x,z),t) in circ]
        assert graph([P for P,t in transformed]+[Q])==orig
        val=eval_pauli(sim(transformed),Q)
        def good(z):
            return all(any(((z>>(abs(a)-1))&1)==(a>0) for a in cl) for cl in cs)
        target=F(sum(good(z) for z in range(1<<c)),1<<c)
        assert val==sc(target,ONE)
        changes+=reduce_all(transformed,n,Q,bags)
        cnt+=1
    return cnt,changes

if __name__=="__main__":
    print("PASS",exception_phase_tests(),"paired monomial phase terms,",local_flags(),
          "local flag columns, clause networks and degree reductions:",clause_tests())
