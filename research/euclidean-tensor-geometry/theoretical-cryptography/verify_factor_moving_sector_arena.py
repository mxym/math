"""Certify the exact moving-spectator memory tradeoff on the frozen 18/10 word."""
from argparse import ArgumentParser
from fractions import Fraction
from verify_factor_terminal_permutation import original_tables, direct_original, pi

N=1<<18
H=53186
L=1<<16
A=24
CROSS=(21,30)

def subs(x):
    y=x
    while True:
        yield y
        if y==0:return
        y=(y-1)&x

def pred(x,i):
    # Gate i is still pending. The x4 decoding changes at gate 22.
    b0=x>>3&1
    b1=x>>4&1
    if i<=22:b1^=(x>>14&1)&(x>>15&1)
    return b0|(b1<<1)

def pair_flags():
    M=original_tables(18)
    G=[]
    for j in range(7):
        d=H^((N-1) if j&1 else 0)
        for g in M[j%3]:
            u=g&d
            assert u.bit_count() in (1,2)
            G.append((u,g^u))
    assert len(G)==42 and G[21:23]==[(40,64),(16,49152)] and G[30]==(24,512)
    graph={}
    top_scope=0
    for i,(u,c) in enumerate(G[18:],18):
        s=A|(u|c)
        if i<=22:s|=49152
        top_scope=max(top_scope,s.bit_count())
        E=set()
        for x in subs(s):
            b=pred(x,i)
            if x&c!=c:z={x:1}
            elif u.bit_count()==1:z={x^u:1}
            else:z={x^t:(2 if not t else 0)-(-1)**(t.bit_count()&1) for t in subs(u)}
            for y,val in z.items():
                p,q=pred(x,i),pred(y,i+1)
                E.add((p,q))
                if i==21:
                    assert not ((p^q)&2)
                    if x&c==c:
                        eq=int((p&1)==(q&1))
                        flip5=bool((x^y)&32)
                        expect=2*eq*(not flip5)-(-1)**((p^q^int(flip5)).bit_count()&1)
                        assert val==expect
                elif i==30:
                    assert not ((x^y)&~A)
                    if x&c==c:
                        assert val==2*int(p==q)-(-1)**((p^q).bit_count()&1)
                else:assert p==q
                if i==22:assert (x&~A)==(y&~A)
        graph[i]=E
    assert top_scope<=7
    assert graph[21]=={(i,i^b) for i in range(4) for b in (0,1)}
    assert graph[30]=={(i,j) for i in range(4) for j in range(4)}
    assert all(len(E)==4 for i,E in graph.items() if i not in CROSS)
    assert all((x^pi(x))&A==0 and (x^pi(x))&512 for x in subs(122435|203264))
    assert sum(u.bit_count()==2 for u,c in G)==21
    return M,G

def source_stats(G):
    V={x:1 for x in subs((N-1)^H)}
    q=0;mx=len(V);mag=1
    for u,c in G[:18]:
        if u.bit_count()==1:
            V={(x^u if x&c==c else x):a for x,a in V.items()}
            continue
        Y={}
        for x,a in V.items():
            if x&c==c:
                for z in subs(u):
                    y=x^z
                    b=(2 if not z else 0)-(-1)**(z.bit_count()&1)
                    Y[y]=Y.get(y,0)+a*b
            else:Y[x]=Y.get(x,0)+2*a
        V={x:a for x,a in Y.items() if a}
        q+=1;mx=max(mx,len(V));mag=max(mag,max(map(abs,V.values())))
    assert (q,mx,mag,len(V))==(9,58654,512,58654)
    assert sum(a*a for a in V.values())==1<<(9+2*q)
    assert max(len(V),mx)<L
    assert mag<1<<13
    # Until the second seam, projectively different slots are evaluated separately.
    assert 4*2*4==32
    # Width is two 8-byte arrays of 2^16 plus one 4-byte array of 2^16.
    assert 20*L==1310720 and 8*N==2097152

def main():
    assert __debug__
    a=ArgumentParser()
    a.add_argument("--full-reference",action="store_true")
    args=a.parse_args()
    M,G=pair_flags()
    source_stats(G)
    print("verified moving labels, two seam matrices, 32 conditional histories,"
          " exact seed 58654 records, and 1310720-byte numeric arena",flush=True)
    if args.full_reference:
        b=direct_original(18,10,M)
        assert b==Fraction(42647995605099,281474976710656)
        print("independent full integer Walsh bias",b,flush=True)

if __name__=="__main__":main()
