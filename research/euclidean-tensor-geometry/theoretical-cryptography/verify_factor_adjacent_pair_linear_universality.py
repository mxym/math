
"""Exact H/CCZ compiler into alternating, adjacent-pair-linear cubic banks."""
from fractions import Fraction
from itertools import combinations
from random import Random
import sys


def x0(bank):
    return {tuple(sorted(p)) for g in bank for p in combinations(g,2)}


def matching(L,R,allowed):
    """Deterministic augmenting paths in an equally sized bipartite graph."""
    assert len(L)==len(R)
    E=[[i for i,r in enumerate(R) if allowed(l,r)] for l in L]
    inv=[None]*len(R)
    def dfs(l,S):
        for r in E[l]:
            if r in S:continue
            S.add(r)
            if inv[r] is None or dfs(inv[r],S):
                inv[r]=l
                return True
        return False
    for l in range(len(L)):
        assert dfs(l,set())
    out=[None]*len(L)
    for r,l in enumerate(inv):out[l]=R[r]
    return out


def fill(p,guards,active,previous,next_active):
    """Use one matching guard in every filler triple, avoiding both lists."""
    forbidden=x0(previous)|x0((next_active,) if next_active else ())
    def ok(x,y):return tuple(sorted((x,y))) not in forbidden
    active=tuple(active)
    assert not (x0((active,))&forbidden)
    assert all(w<p for w in active)
    h=p-bool(active)
    G=list(guards)[:h]
    Gset=set(G)|set(active)
    Q=[w for w in range(3*p) if w not in Gset]
    U,V=Q[:h],Q[h:]
    B=matching(G,U,ok)
    P=list(zip(G,B))
    B2=matching(P,V,lambda x,y:all(ok(v,y) for v in x))
    out=(([active] if active else [])+[(*q,w) for q,w in zip(P,B2)])
    assert sorted(sum(map(list,out),[]))==list(range(3*p))
    assert not (x0(out)&forbidden)
    return tuple(out)


def compile_bank_program(q,commands,target):
    """Commands are ('H',i) or ('D',i,j,k), with D=CCZ."""
    assert 0<=target<q
    p=max(17,q+4)
    loc=list(range(q))
    pos,other,neg,scratch=range(q,q+4)
    active=[(0,(pos,other,neg))]
    hcount=0
    for name,*ws in commands:
        assert all(0<=w<q for w in ws)
        if name=='D':
            assert len(set(ws))==len(ws)==3
            active.append((0,tuple(loc[w] for w in ws)))
        elif name=='H':
            i,=ws;v=loc[i]
            active.extend(((0,(v,scratch,pos)),(1,(v,scratch,neg)),(0,(v,scratch,pos))))
            loc[i],scratch=scratch,v
            hcount+=1
        else:raise ValueError(name)
    chronological={0:active[0][1]}
    j=0
    for odd,a in active[1:]:
        j+=2
        j+=(j%2!=odd)
        chronological[j]=a
    d=j+1
    d+=d%2
    banks=[]
    for j in range(d):
        B=range(p if not j%2 else 2*p,2*p if not j%2 else 3*p)
        banks.append(fill(p,B,chronological.get(j,()),banks[-1] if banks else (),
                     chronological.get(j+1,())))
    assert d<=3*len(active)
    return p,tuple(banks),chronological,tuple(loc),scratch,hcount%2


def direct(q,which,events):
    """Unnormalized integer numerator and sqrt(2)-denominator exponent."""
    A=[0]*(1<<q);A[which]=1;e=0
    def H(w):
        nonlocal e
        s=1<<w
        for base in range(0,len(A),2*s):
            for r in range(base,base+s):
                l,z=A[r],A[r+s]
                A[r],A[r+s]=l+z,l-z
        e+=1
    for name,*ws in events:
        if name=='H':
            w,=ws;H(w)
        elif name=='D':
            mask=sum(1<<w for w in ws)
            for j,x in enumerate(A):
                if j&mask==mask:A[j]=-x
        else:raise ValueError(name)
    return A,e


def exact_probability(A,e,target):
    return Fraction(sum(x*x for i,x in enumerate(A) if i>>target&1),1<<e)


def test_h():
    # Integer matrices scaled by sqrt(4)=2 for the two-qubit H.
    W=[[(-1)**(i&j).bit_count() for j in range(4)] for i in range(4)]
    sg=(1,1,1,-1)
    swap=(0,2,1,3)
    for i in range(4):
        for j in range(4):
            actual=sg[i]*sum(W[i][k]*sg[k]*W[k][j] for k in range(4))*sg[j]
            assert actual==2*W[i][swap[j]]


def physical_check(R,rounds=24):
    # Full small physical circuits (no compiler) cross-check frame/readout parity.
    for _ in range(rounds):
        q=6;d=2*R.randint(1,4);t=R.randrange(q);start=R.randrange(1<<q)
        B=[]
        for j in range(d):
            z=R.sample(range(q),q);B.append([tuple(z[:3]),tuple(z[3:])])
        physical=[];frame=[]
        for j,G in enumerate(B):
            if j:physical.extend(('H',i) for i in range(q))
            physical.extend(('D',*g) for g in G)
            for g in G:
                H=[('H',i) for i in g] if j%2 else []
                frame+=H+[('D',*g)]+H
        physical.append(('H',t))
        A,e=direct(q,start,physical);C,f=direct(q,start,frame)
        assert exact_probability(A,e,t)==exact_probability(C,f,t)
    return rounds


def program_check(R,rounds=54):
    maxdepth=maxwidth=0
    for k in range(rounds):
        q=3+k%3;t=R.randrange(q)
        bits=R.randrange(1<<q)
        ops=[('H',R.randrange(q)) if R.randrange(3)==0 else ('D',*R.sample(range(q),3))
             for _ in range(1+R.randrange(18))]
        p,bank,active,loc,scratch,s=compile_bank_program(q,ops,t)
        assert len(bank)%2==0
        maxdepth=max(maxdepth,len(bank));maxwidth=max(maxwidth,3*p)
        for j,B in enumerate(bank):
            assert sorted(w for Q in B for w in Q)==list(range(3*p))
            if j:assert not(x0(B)&x0(bank[j-1]))
            for Q in B:
                if Q!=active.get(j):
                    assert any(w in range(p+(j%2)*p,2*p+(j%2)*p) for w in Q)
            if j in active:assert active[j] in B
        # Independently evolve all q+4 active/pin/scratch wires using
        # integer Hadamard butterflies before/after every odd active gate.
        prep=[('H',q+2)]
        for j,Q in sorted(active.items()):
            H=[('H',v) for v in Q] if j%2 else []
            prep+=H+[('D',*Q)]+H
        A,e=direct(q+4,bits|(3<<q),prep)
        C,f=direct(q,bits,ops)
        assert exact_probability(A,e,loc[t])==exact_probability(C,f,t)
        rem=e-f-1-s
        assert rem>=0 and rem%2==0
        fscale=1<<(rem//2)
        for idx,a in enumerate(A):
            if (idx>>q)&3!=3 or (not s and ((idx>>scratch)&1)):
                assert a==0
            else:
                phi=sum(((idx>>v)&1)<<i for i,v in enumerate(loc))
                assert a==C[phi]*fscale*(-1 if (idx>>(q+2))&1 else 1)
    return rounds,maxwidth,maxdepth


def large_planning(R):
    q=41
    ops=[('H',R.randrange(q)) if j%2==0 else ('D',*R.sample(range(q),3))
         for j in range(60)]
    p,M,A,loc,scratch,s=compile_bank_program(q,ops,7)
    for j,B in enumerate(M[1:],1):
        assert not(x0(B)&x0(M[j-1]))
    return (3*p,len(M),len(A))


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('Run without flags.')
    R=Random(191991)
    test_h()
    print('Exact full physical frame controls:',physical_check(R))
    print('Exact complete active-state compiler controls (count,width,max banks):',program_check(R))
    print('Larger structural check (wires, banks, active banks):',large_planning(R))
