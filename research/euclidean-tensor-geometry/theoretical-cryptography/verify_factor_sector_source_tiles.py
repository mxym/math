"""Exact eight-wire tile preparation for the frozen 18/10 sector panel."""
from fractions import Fraction
from verify_factor_moving_sector_arena import pair_flags, subs, N, H, L
from verify_factor_terminal_permutation import direct_original

U=sum(1<<i for i in (1,3,5,6,7,8,14,15))
M=(N-1)^U

def sign(x):
    return (-1)**(x.bit_count()&1)

def direct(A,u,c):
    # Signed integer local kernel. A reflection increases the common
    # denominator by exactly two, even in sectors where its guard is off.
    if u.bit_count()==1:
        return {(x^u if x&c==c else x):v for x,v in A.items()}
    B={}
    for x,v in A.items():
        if x&c!=c:B[x]=B.get(x,0)+2*v
        else:
            for w in subs(u):
                p=x^w
                B[p]=B.get(p,0)+v*((2 if not w else 0)-sign(w))
    return {x:a for x,a in B.items() if a}

def tiles(A,G):
    # Process the entire eight-wire tile as an integer vector, not a
    # path expansion. Static addresses are checked independently.
    allu=sorted(subs(U))
    ci={u:i for i,u in enumerate(allu)}
    B={}
    for x,v in A.items():
        q=B.setdefault(x&M,[0]*256)
        q[ci[x&U]]=v
    out={}
    hist=[0,0,0]
    counts=[]
    for p,V in B.items():
        if p&8192:hist[0]+=1
        if p&4:hist[1]+=1
        for j in (13,14,16,21):
            u,c=G[j]
            assert u&U==u
            W=[2*x for x in V]
            if p&(c&~U)==(c&~U):
                for key in subs(U^u):
                    if key&(c&U)!=(c&U):continue
                    w=sum(sign(s)*V[ci[key|s]] for s in subs(u))
                    for s in subs(u):W[ci[key|s]]-=sign(s)*w
            V=W
        for r,v in zip(allu,V):
            if v:out[p|r]=v
    hist[2]=len(B)
    return out,hist

def enumerate_emits(A,G):
    # Nonzero structural routes counted before interference, for a separate
    # deliberately literal comparison. Not used to construct the tile.
    counts=[0]*4
    def step(x,j):
        u,c=G[j]
        assert u.bit_count()==2
        if x&c!=c:return (x,)
        return (x^m for m in subs(u))
    for x in A:
        for y in step(x,13):
            for z in step(y,14):
                for w in step(z,16):
                    m0=(w>>3)&1
                    m1=((w>>4)&1)^(((w>>14)&1)&((w>>15)&1))
                    if w&64:
                        counts[2*m1]+=2;counts[2*m1+1]+=2
                    else:counts[m0+2*m1]+=1
    assert counts==[223836,230616,273244,282076]
    assert 2*sum(counts)==2019544 and 2*sum(counts)<=(1<<21)

def verify():
    import sys
    assert __debug__
    T,G=pair_flags()
    assert G[12]==(512,24) and G[13]==(32896,8192) and G[14]==(16386,32) and G[16]==(320,4)
    assert G[21]==(40,64) and G[22]==(16,49152)
    for i in (15,17):
        assert G[i][0].bit_count()==1
        assert all(not ((G[i][0]|G[i][1])&(G[j][0]|G[j][1])) for j in (21,22))
    A={x:1 for x in subs((N-1)^H)}
    for u,c in G[:12]:A=direct(A,u,c)
    assert len(A)==21440 and max(map(abs,A.values()))==64
    assert sum(u.bit_count()==2 for u,c in G[:12])==6
    # Compare literal full local gate order to two-bank source / tile factor.
    R=A
    for i in list(range(12,18))+[21,22]:R=direct(R,*G[i])
    A=direct(A,*G[12])
    enumerate_emits(A,G)
    B,hist=tiles(A,G)
    for i in (22,15,17):B=direct(B,*G[i])
    assert B==R and sum(v*v for v in B.values())==1<<29
    assert hist[2]==768
    assert 14*L==917504
    assert 21440*4+3072<2*L
    print("actual local tiles, enabled guard counts",hist,
          "and exact signed equality at whole boundary",len(B),flush=True)
    if "--full-reference" in sys.argv:
        assert direct_original(18,10,T)==Fraction(42647995605099,281474976710656)
        print("independent full original-frame exact bias",Fraction(42647995605099,281474976710656),flush=True)
if __name__=="__main__":verify()
