#!/usr/bin/env python3
"""Fixed-parameter marking versus direct exact frame enumeration."""
from fractions import Fraction as F
from random import Random
import verify_factor_transparent_fault_frames as V

if not __debug__: raise RuntimeError("Run without -O")

def find(n,C,out,k):
    N=len(C)
    stack=[(0,0,[],[],frozenset())]
    branch=visited=0
    def cut(S,E,R,v,d):
        L=V.stab(R,v,d)
        return [V.bv(S,u) for u in L],[V.frame_prod(E,n,u) for u in L]
    while stack:
        j,h,S,E,M=stack.pop()
        while h-len(S)<=k:
            visited+=1
            if j==N:
                S,E=cut(S,E,[V.axis_mat(e,n) for e in E],1<<(n+out),2*n)
                if h-len(S)<=k:
                    assert branch<=((1<<(k+1))-1)
                    return M,h-len(S),visited
                break
            g=C[j]
            op,*w=g
            if op=="H":
                i=w[0]
                Sm,Em=cut(S,E,[V.axis_mat(e,n) for e in E],1<<i,2*n)
                if len(Sm)<len(S):
                    branch+=1
                    Su,Eu=cut(S,E,[e[0] for e in E],1<<i,n)
                    if h+1-len(Su)<=k:
                        stack.append((j+1,h+1,Su,[V.conj_frame(e,g,n) for e in Eu],M))
                E=[V.conj_frame(e,g,n) for e in Em]
                E.append((V.eye(n),0,frozenset([1<<i])))
                S=Sm+[1<<len(M)]
                M=M|{j}
                h+=1
            else:
                if op=="D" and len(w)==3 and any(e[0]!=V.eye(n) for e in E):
                    ts=[x for x in range(1<<n) if x.bit_count()==3]
                    v=1<<ts.index(sum(1<<i for i in w))
                    S,E=cut(S,E,[V.tensor_rep(e[0],n) for e in E],v,len(ts))
                E=[V.conj_frame(e,g,n) for e in E]
            j+=1
    assert branch<=((1<<(k+1))-1)
    return None

def compare(n,C,out):
    hs=[j for j,g in enumerate(C) if g[0]=="H"]
    h=len(hs)
    allm={}
    for code in range(1<<h):
        M=frozenset(j for p,j in enumerate(hs) if code>>p&1)
        D=V.brute(n,C,M,out)
        L=len(D)
        assert L>0 and L&(L-1)==0
        allm[M]=h-(L.bit_length()-1)
    k=min(allm.values())
    for b in range(k):
        assert find(n,C,out,b) is None
    M,a,_=find(n,C,out,k)
    assert a==allm[M]==k
    return k,len(allm)

def opt_tests():
    r=Random(206003)
    counts=[0,0]
    for j in range(34):
        n=r.randrange(2,5)
        C=[]
        for i in range(r.randrange(4,9)):
            op=r.choice(["H","H","H","D","D","C","X"])
            size={"H":1,"D":r.randrange(1,min(n,3)+1),"C":2,"X":1}[op]
            C.append((op,*r.sample(range(n),size)))
        hh=sum(g[0]=="H" for g in C)
        if not 1<=hh<=5:continue
        k,v=compare(n,C,r.randrange(n))
        counts[0]+=1
        counts[1]+=v
    b=2
    C=[("H",i) for i in range(1,b+1) for _ in (0,1)]+[
            ("D",0,i,b+i) for i in range(1,b+1)]+[("H",0)]
    k,v=compare(2*b+1,C,1)
    assert k==1
    return tuple(counts),v

def explicit_toffoli(x,g):
    a,b,i=g[1:]
    return x^((((x>>a)&(x>>b))&1)<<i)

def pair_score(C,a,p,d,o):
    k=0;x=y=a;sg=1
    for g in C:
        op,i,*_=g
        if op=="H":
            b=p>>k&1;c=b^(d>>k&1);k+=1
            sg*=(-1 if ((x>>i&1)*b)^((y>>i&1)*c) else 1)
            x=(x&~(1<<i))|(b<<i)
            y=(y&~(1<<i))|(c<<i)
        elif op=="T":
            x=explicit_toffoli(x,g);y=explicit_toffoli(y,g)
        else:
            x,a1=V.monomial(x,g);y,a2=V.monomial(y,g)
            sg*=a1*a2
    return 0 if x!=y else sg*(-1 if x>>o&1 else 1)

def direct_toffoli(C,x,w,o):
    k=0
    A={x:1}
    for g in C:
        if g[0]=="H":
            A=V.had(A,g[1],w>>k&1);k+=1
        elif g[0]=="T":
            A={explicit_toffoli(x,g):s for x,s in A.items()}
        else:
            A={y:s*t for x,s in A.items() for y,t in [V.monomial(x,g)]}
    return F(sum(v*v*(-1 if (x>>o&1) else 1) for x,v in A.items()),1<<k)

def path_tests():
    r=Random(206477)
    total=0
    for _ in range(40):
        n=3
        C=[("H",0),("T",0,1,2)]
        for j in range(r.randrange(2,8)):
            op=r.choice(["H","H","T","C","X","D"])
            m={"H":1,"T":3,"C":2,"X":1,"D":r.randrange(1,4)}[op]
            C.append((op,*r.sample(range(n),m)))
        H=1<<sum(g[0]=="H" for g in C)
        a=r.randrange(1<<n)
        o=r.randrange(n)
        A=[direct_toffoli(C,a,w,o) for w in range(H)]
        for d in range(H):
            f=sum(g*V.sgn(w&d) for w,g in enumerate(A))/H
            s=F(sum(pair_score(C,a,p,d,o) for p in range(H)),H)
            assert f==s
            total+=1
    C=[("H",0),("H",1),("T",0,1,2)]
    assert {direct_toffoli(C,0,w,2) for w in range(4)}=={F(1,2)}
    return total

if __name__=="__main__":
    print("PASS marking search",opt_tests(),"; nonlinear exact pair scores",path_tests())
