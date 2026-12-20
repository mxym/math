"""Exhaustive unsigned color-quota test for two nondegenerate parallel-root groups."""
from collections import Counter
from itertools import permutations

V = (1,2,4,8,15)
CYCLE = { V[i] ^ V[(i+1)%5] for i in range(5) }
OTHER = {V[i]^V[j] for i in range(5) for j in range(i)} - CYCLE
PRISMS = []
for x in V:
    b, = (p for p in CYCLE if x^p in OTHER)
    PRISMS.append((x,b,x^b))
PERMS = tuple(permutations(range(3)))

def rank(cols, n=4):
    base=[0]*n
    for x in cols:
        while x:
            k=x.bit_length()-1
            if not base[k]:
                base[k]=x
                break
            x^=base[k]
    return sum(bool(x) for x in base)

def finish(S,T,missing):
    if not missing:
        return all(v==0 for row in (*S,*T) for v in row)
    best = None
    for i,j in missing:
        choices = [p for p in PERMS if all(S[3*i+s][p[s]] and T[3*j+p[s]][s] for s in range(3))]
        if not choices:
            return False
        if best is None or len(choices)<len(best[2]):
            best=i,j,choices
    i,j,choices=best
    rest=missing- {(i,j)}
    for p in choices:
        for s,t in enumerate(p):
            S[3*i+s][t]-=1
            T[3*j+t][s]-=1
        hit=finish(S,T,rest)
        for s,t in enumerate(p):
            S[3*i+s][t]+=1
            T[3*j+t][s]+=1
        if hit:
            return True
    return False

def check():
    passive=Counter()
    parity_ok=Counter()
    totals=Counter()
    admitted=[]
    for code in range(1<<16):
        cols=tuple((code>>(4*b))&15 for b in range(4))
        k=rank(cols)
        passive[k]+=1
        val=[0]*16
        for x in range(1,16):
            b=x&-x
            val[x]=val[x^b]^cols[b.bit_length()-1]
        def B(x,y):
            return (val[x]&y).bit_count()%2
        good=True
        for s in range(3):
            same=[[B(x[s],y[s]) for y in PRISMS] for x in PRISMS]
            if any(sum(row)>2 for row in same) or any(sum(col)>2 for col in zip(*same)):
                good=False
                break
        if not good:
            continue
        parity_ok[k]+=1
        S=[[2 if s==i%3 else 4 for s in range(3)] for i in range(15)]
        T=[r[:] for r in S]
        missing=set()
        c=[0,0,0]
        for i,x in enumerate(PRISMS):
            for j,y in enumerate(PRISMS):
                P=[[B(a,b) for b in y] for a in x]
                z=[s for s,row in enumerate(P) if not any(row)]
                if len(z)==3:
                    missing.add((i,j))
                    c[0]+=1
                    continue
                if z:
                    s,=z
                    t,=(t for t,col in enumerate(zip(*P)) if not any(col))
                    P[s][t]=2
                    c[1]+=1
                else:
                    c[2]+=1
                for s in range(3):
                    for t in range(3):
                        S[3*i+s][t]-=P[s][t]
                        T[3*j+t][s]-=P[s][t]
        if any(x<0 or x%2 for row in (*S,*T) for x in row):
            continue
        if finish([[x//2 for x in r] for r in S],[[x//2 for x in r] for r in T],missing):
            totals[(k,tuple(c))]+=1
            admitted.append((cols,k))
    assert [passive[k] for k in range(5)]==[1,225,7350,37800,20160]
    assert [parity_ok[k] for k in range(5)]==[1,0,25,150,20]
    assert totals=={(0,(25,0,0)):1,(2,(9,0,16)):25,(4,(5,0,20)):20}
    print('bilinear candidates by rank:', [parity_ok[k] for k in range(5)])
    print('(rank, block histogram) -> count:', dict(totals))
    return admitted

def transpose(M):
    return tuple(sum(((z>>i)&1)<<j for j,z in enumerate(M)) for i in range(4))

def check_triples(admitted):
    before=Counter()
    after=Counter()
    for AB,a in admitted:
        ABt=transpose(AB)
        for AC,b in admitted:
            ACt=transpose(AC)
            A=tuple((x<<4)|(y<<8) for x,y in zip(AB,AC))
            if rank(A,12)!=4:
                continue
            for BC,c in admitted:
                BCt=transpose(BC)
                B=tuple(x|(y<<8) for x,y in zip(ABt,BC))
                C=tuple(x|(y<<4) for x,y in zip(ACt,BCt))
                if rank(B,12)!=4 or rank(C,12)!=4:
                    continue
                pat=tuple(sorted((a,b,c)))
                before[pat]+=1
                if rank(A+B+C,12)==8:
                    after[pat]+=1
    assert before=={(0,4,4):1200,(2,2,2):8000,(2,2,4):30000,(2,4,4):30000,(4,4,4):8000}
    assert after=={(0,4,4):1200,(2,2,4):6000,(2,4,4):3000}
    print('three-pair candidate counts by rank pattern:',dict(after))

if __name__=='__main__':
    check_triples(check())
