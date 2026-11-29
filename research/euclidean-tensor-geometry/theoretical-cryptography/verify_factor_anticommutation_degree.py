#!/usr/bin/env python3
"""Exact cyclotomic checks for the degree-two/three Pauli occurrence boundary."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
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

def paths():
    rng=random.Random(188991)
    observed=cases=0
    for n in range(3,9):
        for cycle in [0,1]:
            edges={frozenset((j-1,j)) for j in range(1,n)}
            if cycle:
                edges.add(frozenset((0,n-1)))
            pa=[(1<<j,sum(1<<k for k in range(j) if frozenset((j,k)) in edges)) for j in range(n)]
            for t in range(7):
                root=rng.randrange(n)
                gates=[(p,rng.choice([-3,-2,-1,1,2,3])) for j,p in enumerate(pa) if j!=root]
                rng.shuffle(gates)
                ax=[p for p,_ in gates]+[pa[root]]
                g=graph(ax)
                assert max(map(len,g))<=2
                R=n-1
                basis=[rng.choice("XYZ") for _ in range(n)]
                for j in range(n):
                    # Some deliberately choose the root's own product eigenstate.
                    if t==0:
                        x,z=pa[root]
                        basis[j]="Y" if ((x&z)>>j)&1 else ("X" if (x>>j)&1 else "Z")
                init=[]
                for j,b in enumerate(basis):
                    if b=="X": init.append(((1<<j,1<<j),2))
                    if b=="Y": init.append(((1<<j,0),-2))
                prob=eval_pauli(sim(gates,vec=sim(init)),pa[root])
                agg=Z
                for m in range(n):
                    for choice in combinations(range(n-1),m):
                        live=set(choice)|{R}
                        seen={R}
                        for _ in range(n):
                            seen|={j for i in seen for j in g[i]&live}
                        if seen!=live:
                            continue
                        K=pa[root]
                        amp=ONE
                        for j in range(n-2,-1,-1):
                            p,th=gates[j]
                            if comm(p,K):
                                c,tau=operator(2*th)
                                if j in live:
                                    K,fac=pauli(p,K)
                                    amp=mul(amp,mul(sc(-1,tau),fac))
                                else:
                                    amp=mul(amp,c)
                            else:
                                if j in live:
                                    amp=Z
                                    break
                        if amp!=Z:
                            # Evaluate the final unsigned Pauli in the same product state.
                            agg=add(agg,mul(amp,eval_pauli(sim(init),K)))
                assert agg==prob
                observed+=prob!=Z
                cases+=1
    assert observed>0
    return cases

def pulseZ(i,t): return [((1<<i,1<<i),2),((1<<i,0),t),((1<<i,1<<i),-2)]
def pulseH(i): return pulseZ(i,4)+[((1<<i,1<<i),2)]
def V(a,b):
    x=(1<<a)|(1<<b)
    return [((x,0),2),((x,x),2)]

def local_identities():
    count=0
    for b in range(4):
        v=sim(V(0,1),b)
        a0,a1=b&1,(b>>1)&1
        assert v=={2*a0+a1:ww(-4 if a0!=a1 else 0)}
        # Horizontal G = (S tensor S) V, up to the expected global phase.
        g=V(0,1)+pulseZ(0,2)+pulseZ(1,2)
        out=sim(g,b)
        assert out=={2*a0+a1:ww(-4+8*a0*a1)}
        G=lambda: g[:]
        cword=pulseH(0)+G()+pulseH(1)+pulseZ(1,2)+pulseH(1)+G()+pulseH(0)+pulseZ(0,-2)+pulseZ(1,-2)
        expect=sim(cword,0)[0]
        assert sim(cword,b)=={b:mul(expect,ww(8*a0*a1))}
        count+=3
    return count

def make_grid(w,logical):
    marks=[]
    def mark_local(seq):
        marks.extend(("p",p,t) for p,t in seq)
    def mark_g(a,b):
        marks.append(("h",a,b))
        mark_local(pulseZ(a,2))
        mark_local(pulseZ(b,2))
    for op,a,*bs in logical:
        if op=="H":
            mark_local(pulseH(a))
        elif op=="T":
            mark_local(pulseZ(a,1))
        else:
            b=bs[0]
            mark_local(pulseH(a))
            mark_g(a,b)
            mark_local(pulseH(b)+pulseZ(b,2)+pulseH(b))
            mark_g(a,b)
            mark_local(pulseH(a)+pulseZ(a,-2)+pulseZ(b,-2))
    circuit=[]
    horizontal=[]
    end=4*(len(marks)+1)
    last=0
    for row in range(end+1):
        if row and row%4==0 and row<end:
            typ,p,t=marks[last]
            last+=1
            if typ=="h":
                horizontal.extend((len(circuit),len(circuit)+1))
                circuit+=V(row*w+p,row*w+t)
            else:
                x,z=p
                circuit.append(((x<<(row*w),z<<(row*w)),t))
        if row<end:
            for c in range(w):
                circuit+=V(row*w+c,(row+1)*w+c)
    return circuit, horizontal, (end+1)*w, (0,1<<(end*w))

def split(circ,h,n,Q):
    orig=graph([ax for ax,_ in circ]+[Q])
    hh=set(h)
    multis={}
    later={}
    for j in h:
        assert len(orig[j])==4
        nbr=tuple(k for k in orig[j] if k>j)
        assert len(nbr)==2
        assert not any(k in hh or k==len(circ) or k in later for k in nbr)
        flag=1<<(n+len(multis))
        multis[j]=flag
        for k in nbr:
            later[k]=flag
    assert max(map(len,orig))<=4
    assert all(len(xs)<=3 or i in hh for i,xs in enumerate(orig))
    updated=[]
    for j,((x,z),t) in enumerate(circ):
        if j in multis:
            f=multis[j]
            updated.append(((x,z|f),t))
            updated.append(((f,0),2))
        elif j in later:
            f=later[j]
            # exp(-i pi X/4) Z exp(i pi X/4) = -Y, absorb the minus angle.
            updated.append(((x|f,z|f),-t))
        else:
            updated.append(((x,z),t))
    new=graph([ax for ax,_ in updated]+[Q])
    assert max(map(len,new))<=3
    assert all(not (new[j]&new[i]) for i,s in enumerate(new) for j in s)
    assert all((x|z).bit_count()<=3 for (x,z),_ in updated)
    return updated,multis

def grids():
    count=0
    eg=[(2,[("H",0),("H",1),("C",0,1),("H",0),("T",1)])]
    rng=random.Random(188001)
    for w in (2,3,4):
        for _ in range(4):
            d=[]
            for k in range(4):
                if rng.getrandbits(1):
                    a=rng.randrange(w-1)
                    d.append(("C",a,a+1))
                else:
                    d.append((rng.choice("HT"),rng.randrange(w)))
            eg.append((w,d))
    for i,(w,logical) in enumerate(eg):
        orig,hor,n,Q=make_grid(w,logical)
        out,flags=split(orig,hor,n,Q)
        if i==0:
            aa=sim(orig)
            bb=sim(out)
            assert eval_pauli(aa,Q)==eval_pauli(bb,Q)
            # All flag-zero amplitudes are scaled by (1/sqrt2)^number of flags.
            scale=ONE
            for _ in flags:
                scale=mul(scale,operator(2)[0])
            assert {x:v for x,v in bb.items() if x>>n==0}=={x:mul(scale,v) for x,v in aa.items()}
        count+=1
    return count

def split_basis():
    ax=((1|2,0),1)
    u1=((1|4,1|4),3)
    u2=((2|8,2|8),-1)
    f=16
    circ=[ax,u1,u2]
    change=[((ax[0][0],f),ax[1]),((f,0),2),
            ((u1[0][0]|f,u1[0][1]|f),-u1[1]),
            ((u2[0][0]|f,u2[0][1]|f),-u2[1])]
    for x in range(16):
        v=sim(circ,x)
        w={}
        c0,c1=operator(2)
        for k,a in v.items():
            w[k]=mul(a,c0)
            w[k|f]=mul(a,c1)
        assert sim(change,x)==w
    return 16

if __name__=="__main__":
    print("PASS",paths(),"path/cycle exact expectations,",local_identities(),"transfer/gadget columns,",
          grids(),"compiled grid graphs,",split_basis(),"flag basis columns")
