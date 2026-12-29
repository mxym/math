"""All arithmetic here is exact. Check literal physical 39+10 Gram matrices on complete assignments."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import sys
def matrix_rank_witness(M,witness=None):
    """Fraction-free inertia/PSD test. Returns (False,k) only on an actual negative direction."""
    A=[r.copy() for r in M];n=len(A);den=1;rank=0
    for j in range(n):
        v=A[j][j]
        if v<0:
            if witness is not None:witness.append(f'negative@{j}:{v}')
            return False,rank
        if v==0:
            if any(A[j][k] for k in range(j+1,n)):
                k=next(k for k in range(j+1,n) if A[j][k])
                if witness is not None:witness.append(f'zero@{j},{k}:{A[j][k]}')
                return False,rank
            continue
        for l in range(j+1,n):
            a=A[j][l]
            for k in range(l,n):
                b=v*A[l][k]-a*A[j][k]
                assert b%den==0
                A[l][k]=b//den
        den=v;rank+=1
    return True,rank
def check(path,out=None):
    import hashlib
    s=None;K=None;core=[];rows={};counts=Counter();cert=Counter()
    for raw in open(path):
        a=raw.split();group=a[0]
        if group=='graph':
            s=tuple(map(int,a[1:6]));v=[tuple(map(int,x.split(':'))) for x in a[6:]]
            assert len(v)==39;core=[j for j,_,_ in v];masks=[h<<64|l for _,h,l in v]
            assert len(set(core))==39 and all(((masks[i]>>core[j]&1)==(masks[j]>>core[i]&1)) for i in range(39) for j in range(i))
            K=[[7*(27*(i==j)+1-9*((masks[i]>>u)&1)) for j,u in enumerate(core)] for i in range(39)]
            assert matrix_rank_witness(K)[0];rows={}
        elif group=='row':
            assert tuple(map(int,a[1:6]))==s
            i,r,*b=map(int,a[6:]);assert len(b)==8
            b=[h<<64|l for h,l in zip(b[::2],b[1::2])]
            rows[i,r]=tuple(zip(b[::2],b[1::2]))
            assert all(p.bit_count()==2 and n.bit_count()==24 and not p&n for p,n in rows[i,r])
        elif group=='chart':assert tuple(map(int,a[1:]))==s
        elif group=='set':
            ks=[tuple(map(int,k.split(':'))) for k in a[1:]];assert len(ks)==len(set(i for i,_ in ks))==5
            F=sum((rows[k] for k in ks),()); assert len(F)==10
            if any(n>>99 or p>>99 for p,n in F):raise AssertionError
            C=[[7*(2+9*((p>>j&1)-(n>>j&1))) for p,n in F] for j in core]
            J=[[9*((p&q).bit_count()+(n&m).bit_count()-(p&m).bit_count()-(n&q).bit_count())-44 for q,m in F]for p,n in F]
            D=[r+c for r,c in zip(K,C)]+[list(z)+j for z,j in zip(zip(*C),J)]
            witness=[];yes,rank=matrix_rank_witness(D,witness)
            if out is not None:print(*s,*a[1:],rank,*witness,file=out)
            counts[s]+=1;cert[s,yes,rank]+=1
    print('assignments:',dict(counts),'by terminal test:',dict(cert),flush=True)
    return counts,cert
if __name__=='__main__':
    if len(sys.argv)==3:
        with open(sys.argv[2],'w') as out:ns,cs=check(sys.argv[1],out)
    else:ns,cs=check(sys.argv[1])
    assert ns and all(not yes for (_,yes,r) in cs)
