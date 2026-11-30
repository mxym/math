"""Unconditional affine-guard FPT search and exact guard minima of two echo phases."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average, gauss,
       ix, lin, mul, odd, out, rank, sample_poly, subst)
from verify_factor_exterior_guard_recovery import contraction,space,qrstar,sum_chart
from verify_factor_affine_quadratic_guards import delta,wedge_ann
from verify_factor_signed_gauss_census import residuals


def xor(values):
    q=0
    for p in values:q^=p
    return q

def echelon(B):
    D={}
    for w in B:
        while w and w.bit_length() in D:w^=D[w.bit_length()]
        if w:D[w.bit_length()]=w
    L=list(sorted(D))
    for i in L:
        for j in L:
            if j>i and D[j]>>(i-1)&1:D[j]^=D[i]
    return tuple(D[i] for i in L)

def contraction_matrix(T):
    R={}
    for m in T:
        for i in ix(m):
            q=m^(1<<i)
            R[q]=R.get(q,0)^(1<<i)
    return {x:r for x,r in R.items() if r}

def directions(T):
    # Base domain directions with independent contraction images.
    R=contraction_matrix(T)
    columns={}
    for i,row in enumerate(R.values()):
        for b in ix(row):columns[b]=columns.get(b,0)^(1<<i)
    P={};B=[]
    for b,C in sorted(columns.items()):
        r=C
        while r and r.bit_length() in P:r^=P[r.bit_length()]
        if r:
            P[r.bit_length()]=r;B.append(1<<b)
    assert len(B)==rank(R.values())
    return B

def witness_forms(F,nf):
    mask=(1<<nf)-1
    K={}
    for m in F:
        g=m&mask
        if g.bit_count()>=3:K.setdefault(m>>nf,set()).add(g)
    answer=[]
    for j,C in sorted(K.items()):
        d=max(x.bit_count() for x in C)
        P={t for t in C if t.bit_count()==d}
        if d==3:answer.append(P);continue
        reps={sum(1<<i for i in R) for t in P for R in combinations(ix(t),d-3)}
        for A in reps:
            t={u^A for u in P if (u&A)==A}
            assert t
            answer.append(t)
    return answer

def candidate_guards(T,q):
    Sl=echelon(contraction_matrix(T).values())
    assert Sl
    if len(Sl)<=q:return space(Sl)[1:]
    D=directions(T)[:q+1]
    assert len(D)==q+1
    C=set()
    for v in space(D)[1:]:
        B=contraction(T,v)
        assert B
        L=echelon(contraction_matrix(B).values())
        if len(L)>2*q:continue
        C.update(space(L)[1:])
    return sorted(C)

def subst_exterior(F,forms):
    res=set()
    for t in F:
        p={0}
        for i in ix(t):
            q=set()
            for a in p:
                for b in forms[i]:
                    if not a&b:q.symmetric_difference_update({a|b})
            p=q
        res^=p
    return res

def split_chart(F,nf,n,cov,exterior=False):
    # Replace old free variable pivot with (new guard) XOR the other requested readouts.
    j=next(ix(cov));forms=[]
    nfree=nf-1
    rel=[i-(i>j) for i in range(nf) if i!=j and cov>>i&1]
    for i in range(n):
        if i==j:forms.append({1<<nfree}|{1<<r for r in rel})
        elif i<nf:forms.append({1<<(i-(i>j))})
        else:forms.append({1<<i})
    return (subst_exterior if exterior else subst)(F,forms)

def search(F,n,k,quota=None,exterior=False):
    visited=Counter();memo=set()
    def rec(F,nf,q):
        if quota is not None and sum(visited.values())>=quota:
            raise RuntimeError("search budget stopped, not a mathematical negative")
        visited[q]+=1
        masks=(1<<nf)-1
        if all((t&masks).bit_count()<=2 for t in F):
            return F,nf,()
        if not q:return None
        key=(nf,frozenset(F),q)
        if key in memo:return None
        Tlist=witness_forms(F,nf)
        assert Tlist
        # Disjoint necessary support spaces consume independent guard directions.
        packs=sorted({echelon(contraction_matrix(T).values()) for T in Tlist},key=lambda S:(len(S),S))
        span=[];needed=0
        for S in packs:
            if rank(span+list(S))==len(span)+len(S):
                span+=list(S);needed+=1
                if needed>q:return None
        # Every chosen witness gives a complete branch. Pick a shortest set.
        clamps=None
        for T in Tlist:
            J=candidate_guards(T,q)
            if clamps is None or len(J)<len(clamps):clamps=J
            if len(clamps)<=1:break
        for c in clamps:
            R=rec(split_chart(F,nf,n,c,exterior),nf-1,q-1)
            if R is not None:return R[0],R[1],(c,)+R[2]
        memo.add(key)
        return None
    return rec(F,n,k),visited

def apply(B,x):return xor(B[i] for i in ix(x))

@lru_cache(None)
def spaces(n,k):
    if k==0:return ((),)
    A=set()
    for s in spaces(n,k-1):
        z=set(space(list(s)))
        for e in range(1,1<<n):
            if e not in z:A.add(echelon(list(s)+[e]))
    return tuple(sorted(A))

def independent_judge(F0,n,A):
    tf=len(A);dy=n-tf
    if dy<=2:return True
    for x in range(1<<tf):
        b,W=affine(((u,(x>>i)&1) for i,u in enumerate(A)),n)
        assert len(W)==dy
        z=[out(F0,b^w) for w in space(W)]
        for i in range(dy):
            h=1<<i
            for j in range(1<<dy):
                if j&h:z[j]^=z[j^h]
        if any(f and t.bit_count()>2 for t,f in enumerate(z)):return False
    return True

def small_exhaustion():
    rng=Random(391);seen=Counter()
    for j in range(62):
        n=3+j%4
        F0=sample_poly(n,rng,3+j%3)
        if j%3==0 and n>3:F0^={15}
        k=next(r for r in range(n-1) if any(independent_judge(F0,n,u) for u in spaces(n,r)))
        ans,states=search(F0,n,k)
        assert ans is not None
        P,nf,path=ans
        assert len(path)==n-nf<=k
        if k:assert search(F0,n,k-1)[0] is None
        assert average(F0,n)==sum_chart(P,nf,n-nf)
        seen[k]+=1
    assert seen[0] and seen[1] and seen[2]
    return 62,sorted(seen.items())

def no_gap_examples():
    rows=[]
    for p in (2,3,5,8,12):
        q,n,A,_=qrstar(2,4,p,4)
        r,m,B,_=qrstar(1,4,p,3)
        F0=q^{x<<n for x in r}
        # The global top contraction radical includes every lower-cubic block direction.
        for i in range(n,n+m):assert not contraction(q,1<<i)
        z,stat=search(F0,n+m,2)
        assert z is None
        T,stat=search(F0,n+m,3)
        assert T is not None and T[1]==n+m-3
        s=sum_chart(T[0],T[1],3)
        assert s==(F(3)+F(1,1<<p))*(1+F(1,1<<p))/8>F(3,8)
        rows.append((p,n+m,s))
    return rows

def divided(O,r):
    A=[set() for _ in range(r+1)];A[0]={0}
    for u in sorted(O):
        for j in range(r,0,-1):
            A[j]^={u|v for v in A[j-1] if not u&v}
    return A[r]

def equivariance():
    rng=Random(913)
    for j in range(36):
        n=8+j%5
        atoms=[sum(1<<i for i in t) for t in combinations(range(n),4)]
        Om=set(rng.sample(atoms,rng.randrange(6,20)))
        rows=[1<<i for i in range(n)]
        for _ in range(5*n):
            i,j=rng.sample(range(n),2)
            rows[i]^=rows[j]
        L=[lin(r) for r in rows]
        z=subst_exterior(Om,L)
        for r in range(1,n//4+1):
            assert divided(z,r)==subst_exterior(divided(Om,r),L)
    return 36

def parts(Om,n):
    D={}
    for m in Om:
        for i in ix(m):D[i]=D.get(i,0)|m
    K=set(D);parts=[]
    while K:
        mask=1<<min(K)
        while True:
            h=mask
            for i in ix(h):mask|=D[i]
            if h==mask:break
        K-=set(ix(mask))
        A=list(ix(mask));j={a:b for b,a in enumerate(A)}
        P={sum(1<<j[i] for i in ix(t)) for t in Om if t&mask}
        parts.append((A,P,mask))
    return parts

def actual():
    old_book=[2,2,2,4,6,2,2]
    new_book=[2,8,2,3,4,2,2,2]
    report=[]
    for echo,f,a,d,p in residuals():
        n=a+d
        O={t for t in f if t.bit_count()==4}
        Pts=parts(O,n)
        bs=old_book if echo==9 else new_book
        assert len(Pts)==len(bs)
        assert [len(A) for A,T,C in Pts]==([4,4,4,10,12,4,4] if echo==9 else [4,16,4,7,10,4,4,4])
        for i,(g,(V,T,S)) in enumerate(zip(bs,Pts)):
            if g%2==0:assert divided(T,g//2) # invariant lower bound
            else:
                assert (echo,i,g)==(12,3,3) and len(wedge_ann(T,len(V)))==1
            cd=sum(1<<j for j,x in enumerate(V) if x<a)
            if echo==12 and i==4:cd=sum(1<<j for j in (0,4,6,9))
            assert cd.bit_count()==g and all((x&~cd).bit_count()<=2 for x in T) # sharp local upper
        total=sum(bs);top=sum(S for V,T,S in Pts)
        assert (total,top.bit_count())==({9:(20,42),12:(25,53)}[echo])
        rest=set(ix(((1<<n)-1)^top))
        cube={m for m in f if m.bit_count()==3 and not m&top}
        assert cube==({(1<<18)|(1<<45)|(1<<46)} if echo==9 else {(1<<0)|(1<<29)|(1<<31)})
        assert len(rest)==(5 if echo==9 else 7)
        low=total+1
        if echo==12:
            # Saturation: outside guard is supported in {0,29,31}. The other four
            # outside directions are free and the following third differences force data guards.
            assert rest=={0,29,31,36,38,39,40}
            for i,j,t in ((36,38,11),(39,40,10)):
                v=delta(delta(f,1<<i),1<<j)
                assert v-{0}=={1<<t}
            V,T,S=Pts[4]
            assert len(V)==10 and V[:2]==[10,11]
            Z={x for x in T if not x&3}
            rep={(1<<4)|(1<<9)|(1<<2)|(1<<5),(1<<4)|(1<<9)|(1<<3)|(1<<8)}
            assert Z==rep
            assert span_set(wedge_ann(Z,len(V)))=={0,1<<4,1<<9,(1<<4)|(1<<9)}
            bad=(1<<0)|(1<<2)|(1<<5)|(1<<6)
            assert bad in T and (bad&(3|(1<<4)|(1<<9))).bit_count()==1
            low+=1
        assert low==a and all((m>>a).bit_count()<=2 for m in f)
        report.append((echo,total,low))
    return report

def span_set(X):return set(space(X))

if __name__=="__main__":
    print("unconditional guard FPT versus exhaustive truth tables:",small_exhaustion(),flush=True)
    print("worked physical signed charts outside the separation promise:",no_gap_examples(),flush=True)
    print("naturality of divided exterior coefficients:",equivariance(),flush=True)
    print("exact affine guard minima on fixed echo phases:",actual(),flush=True)
    print("fixed affine guards without a separation promise: exact PASS")
